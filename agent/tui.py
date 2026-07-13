#!/usr/bin/env python3
"""TUI Svarog — interface terminal interactive inspirée d'OpenCode."""
from __future__ import annotations

import sys
import os
import re
import json
import subprocess
import asyncio
import logging
from pathlib import Path
from typing import Optional
from concurrent.futures import ThreadPoolExecutor

from textual.app import App, ComposeResult
from textual.containers import Horizontal, Vertical
from textual.widgets import Input, RichLog, Static, Label
from textual.binding import Binding
from textual.worker import get_current_worker
from rich.text import Text

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from models.manager import ModelManager
from memory import Memory
from orchestrator import Orchestrator

logger = logging.getLogger("svarog.tui")

BANNER = "╔═══════════════════════════════════════════════╗\n║               SVAROG v2.0                     ║\n║        Agent IA Multi-LLM Autonome            ║\n║    \"Forgé par Darwin — Créé par Altheos\"      ║\n╚═══════════════════════════════════════════════╝"

HELP_TEXT = """Commandes disponibles:
  /help       Affiche cette aide
  /models     Liste les modèles disponibles
  /new        Nouvelle session (réinitialise)
  /darwin     Lance Darwin (évolution génétique)
  /exit       Quitter

Raccourcis:
  !<cmd>      Exécute une commande bash
  @<fichier>  Référence un fichier
  Ctrl+C      Quitter
  Ctrl+L      Effacer l'écran
  Ctrl+N      Nouvelle session"""


class SvarogTUI(App):
    CSS = """
    Screen { layout: vertical; }

    #conversation {
        height: 1fr;
        min-height: 1;
        border: none;
        padding: 0 1;
        overflow-y: auto;
    }

    #bottom-bar {
        height: 2;
        dock: bottom;
        layout: vertical;
    }

    #input-row {
        height: 1;
        background: $surface;
    }

    #prompt {
        width: 10;
        content-align: left middle;
        padding: 0 0 0 1;
        background: $accent;
        color: $text;
        text-style: bold;
    }

    Input {
        width: 1fr;
        padding: 0 1;
        background: $surface;
        color: $text;
    }

    Input:focus {
        background: $boost;
    }

    #status-bar {
        height: 1;
        background: $panel;
        color: $text-disabled;
        padding: 0 2;
    }
    """

    BINDINGS = [
        Binding("ctrl+c", "quit", "Quitter"),
        Binding("ctrl+l", "clear_screen", "Effacer"),
        Binding("ctrl+n", "new_session", "Nouveau"),
    ]

    def __init__(self):
        super().__init__()
        self.manager: Optional[ModelManager] = None
        self.memory: Optional[Memory] = None
        self.orchestrator: Optional[Orchestrator] = None
        self._executor = ThreadPoolExecutor(max_workers=1)

    def compose(self) -> ComposeResult:
        yield Static(BANNER, id="banner")
        yield RichLog(id="conversation", highlight=True, markup=True, wrap=True)
        with Vertical(id="bottom-bar"):
            with Horizontal(id="input-row"):
                yield Label(" svarog> ", id="prompt")
                yield Input(id="input", placeholder="Tapez votre message...")
            yield Label(" Ctrl+C: quit  |  @file  !cmd  /help  |  Svarog v2.0", id="status-bar")

    def on_mount(self) -> None:
        self._init_svarog()
        conv = self.query_one("#conversation", RichLog)
        conv.write(Text("  Svarog prêt. Tapez /help pour les commandes.\n", style="italic cyan"))
        self.query_one("#input", Input).focus()

    def _init_svarog(self) -> None:
        config = self._charger_config()

        try:
            from db.connection import init_schema
            init_schema()
        except Exception as e:
            self._status(f"PostgreSQL: {e} (mode dégradé)")

        try:
            self.manager = ModelManager()
            self.manager.charger_tous()
            self.memory = Memory(self.manager.embedder)
            self.memory.init_session()
            self.orchestrator = Orchestrator(self.manager, self.memory, config)
        except Exception as e:
            self._log("error", f"Init: {e}")
            logger.error("Init échouée", exc_info=True)

    def _charger_config(self) -> dict:
        config_path = os.environ.get(
            "SVAROG_CONFIG",
            os.path.join(os.path.dirname(__file__), "config", "paths.json"),
        )
        defaut = {
            "allowed_dirs": [os.path.expanduser("~"), "/tmp"],
            "max_file_size_mb": 10,
            "max_exec_timeout_ms": 30000,
            "max_parallel_models": 3,
        }
        if os.path.exists(config_path):
            with open(config_path) as f:
                return {**defaut, **json.load(f)}
        return defaut

    def _status(self, msg: str) -> None:
        sb = self.query_one("#status-bar", Label)
        sb.update(msg)

    def _log(self, role: str, content: str) -> None:
        conv = self.query_one("#conversation", RichLog)
        if role == "user":
            conv.write(Text(f"\n  Vous: ", style="bold cyan") + Text(content))
        elif role == "assistant":
            m = re.match(r'^\[Svarog/([\w-]+)\]\s*\n?(.*)', content, re.DOTALL)
            if m:
                model_nom = m.group(1)
                body = m.group(2).strip()
                conv.write(
                    Text(f"\n  {model_nom}: ", style="bold green") + Text(body)
                )
            else:
                conv.write(Text(f"\n  Svarog: ", style="bold green") + Text(content))
        elif role == "error":
            conv.write(Text(f"\n  ⚠ Erreur: {content}", style="bold red"))
        else:
            conv.write(Text(f"\n  {content}", style="italic yellow"))

    def _set_loading(self, active: bool) -> None:
        inp = self.query_one("#input", Input)
        if active:
            inp.disabled = True
            self._status(" Svarog réfléchit...")
        else:
            inp.disabled = False
            self._status(" Ctrl+C: quit  |  @file  !cmd  /help  |  Svarog v2.0")
            inp.focus()

    def on_input_submitted(self, event: Input.Submitted) -> None:
        inp = self.query_one("#input", Input)
        requete = inp.value.strip()
        if not requete:
            return
        inp.clear()

        if requete.startswith("/"):
            self._handle_slash(requete)
            return
        if requete.startswith("!"):
            self._exec_bash(requete[1:])
            return

        self._log("user", requete)

        expanded = requete
        for match in re.findall(r'@(\S+)', expanded):
            path = os.path.abspath(os.path.expanduser(match))
            if os.path.isfile(path):
                try:
                    with open(path) as f:
                        content = f.read()
                    expanded = expanded.replace(f"@{match}", f"\n--- {path} ---\n{content}\n---")
                except Exception as e:
                    expanded = expanded.replace(f"@{match}", f"\n--- {path} (erreur: {e}) ---\n")

        self._set_loading(True)
        self.run_worker(self._process_async(expanded), exclusive=True)

    async def _process_async(self, requete: str) -> None:
        worker = get_current_worker()
        loop = asyncio.get_event_loop()

        def _run():
            if not self.orchestrator:
                return "Orchestrateur non initialisé."
            return self.orchestrator.traiter(requete)

        reponse = await loop.run_in_executor(self._executor, _run)
        if worker.is_cancelled:
            return

        self._set_loading(False)
        self._log("assistant", reponse)

    def _handle_slash(self, command: str) -> None:
        cmd = command.lower().strip().split()[0]

        if cmd in ("/exit", "/quit", "/q"):
            self.exit()
        elif cmd == "/help":
            self._log("system", HELP_TEXT)
        elif cmd == "/models":
            if not self.manager:
                self._log("error", "Manager non initialisé")
                return
            for nom, modele in self.manager.modeles.items():
                etat = "✓" if modele._model else "✗"
                self._log("system", f"  {etat}  {nom:<20} [{modele.role}]")
        elif cmd in ("/new", "/clear", "/reset"):
            conv = self.query_one("#conversation", RichLog)
            conv.clear()
            if self.memory:
                self.memory.init_session()
            self._log("system", "Session réinitialisée.")
        elif cmd == "/darwin":
            self._log("system", "Lancement de Darwin...")
            self._set_loading(True)
            self.run_worker(self._darwin_async(), exclusive=True)
        else:
            self._log("error", f"Commande inconnue: {cmd}. /help")

    async def _darwin_async(self) -> None:
        worker = get_current_worker()
        loop = asyncio.get_event_loop()

        def _run():
            try:
                from darwin.engine import DarwinEngine
                if not self.manager:
                    return "Manager non initialisé."
                darwin = DarwinEngine(self.manager.modeles)
                darwin.run(max_generations=20)
                return "Darwin terminé."
            except Exception as e:
                return f"Darwin: {e}"

        reponse = await loop.run_in_executor(self._executor, _run)
        if not worker.is_cancelled:
            self._set_loading(False)
            self._log("assistant", reponse or "Darwin terminé.")

    def _exec_bash(self, command: str) -> None:
        self._log("user", f"$ {command}")
        try:
            result = subprocess.run(
                command, shell=True, capture_output=True, text=True, timeout=30
            )
            output = result.stdout or result.stderr or "(aucune sortie)"
            self._log("assistant", f"$ {command}\n{output[:2000]}")
        except subprocess.TimeoutExpired:
            self._log("error", "Commande bash expirée (30s)")
        except Exception as e:
            self._log("error", f"Bash: {e}")

    def action_clear_screen(self) -> None:
        self.query_one("#conversation", RichLog).clear()

    def action_new_session(self) -> None:
        conv = self.query_one("#conversation", RichLog)
        conv.clear()
        if self.memory:
            self.memory.init_session()
        self._log("system", "Nouvelle session démarrée.")


if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
        datefmt="%H:%M:%S",
    )
    SvarogTUI().run()
