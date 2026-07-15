#!/usr/bin/env python3
"""Module CLI Svarog — `python -m svarog_cli` ou `svarog`."""
import sys
import os
import json
import re
import time
import logging
import readline
import threading
from typing import Optional

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from models.manager import ModelManager
from memory import Memory
from orchestrator import Orchestrator

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger("svarog")

SPINNER = "◐◓◑◒"

try:
    from rich.syntax import Syntax
    RICH_OK = True
except Exception:
    RICH_OK = False


def _highlight(text: str) -> str:
    if not RICH_OK:
        return text
    try:
        from rich.console import Console
        from rich.text import Text as RichText
        from io import StringIO
        buf = StringIO()
        console = Console(file=buf, force_terminal=False)
        parts = re.split(r'(```\w*\n.*?```)', text, flags=re.DOTALL)
        for part in parts:
            if part.startswith("```"):
                lang_match = re.match(r'```(\w*)\n', part)
                lang = lang_match.group(1) if lang_match else ""
                code = re.sub(r'^```\w*\n|```$', '', part, flags=re.DOTALL).strip()
                console.print(Syntax(code, lang or "text", theme="monokai", line_numbers=False, word_wrap=True))
            else:
                console.print(part, end="")
        return buf.getvalue()
    except Exception:
        return text


def charger_config() -> dict:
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
        with open(config_path, "r") as f:
            return {**defaut, **json.load(f)}
    return defaut


DOMAINES = """Domaines :
  Architecture logicielle          Sécurité offensive            Audit & Conformité
  Architecture SI                  Sécurité défensive            Data Analysis
  Architecture réseau              Sécurité de l'IA              Intelligence Artificielle
  Réseaux & Télécoms               Sécurité avec l'IA            Full Stack
  Génie logiciel                   Frontend                      Backend
"""

SEP = "───"


def init() -> tuple[ModelManager, Memory, Orchestrator, dict]:
    config = charger_config()
    manager = ModelManager()
    manager.charger_tous()
    memory = Memory(manager.embedder)
    memory.init_session()
    orchestrateur = Orchestrator(manager, memory, config)
    return manager, memory, orchestrateur, config


def repl(orchestrateur: Orchestrator, manager: ModelManager) -> None:
    s = orchestrateur.kb.stats() if orchestrateur.kb.chunks else None
    if s:
        print(f"Svarog — {s['total_chunks']} chunks • {s['categories']} domaines\n")
    while True:
        try:
            requete = input("> ").strip()
            if not requete:
                continue
            if requete.lower() in ("quit", "exit", "/quit"):
                break
            if requete.lower() == "/models":
                for nom, modele in manager.modeles.items():
                    etat = "✓" if modele._model else "✗"
                    print(f"  {etat} {nom} [{modele.role}]")
                continue
            if requete.lower() == "/darwin":
                from darwin.engine import DarwinEngine
                darwin = DarwinEngine(manager.modeles)
                darwin.run(max_generations=20)
                continue
            if requete.lower() == "/kb":
                kb = orchestrateur.kb
                if not kb or not kb.chunks:
                    print("KB non disponible")
                    continue
                s = kb.stats()
                print(f"  {s['total_chunks']} chunks, {s['categories']} catégories")
                for cat, n in s["par_categorie"].items():
                    print(f"    {cat:<40} {n:>5}")
                continue
            if requete.lower() == "/capabilities":
                print(DOMAINES)
                continue
            if requete.lower().startswith("/load "):
                nom = requete[6:].strip()
                try:
                    manager.charger_si_besoin(nom)
                    print(f"✓ {nom} chargé")
                except Exception as e:
                    print(f"✗ {nom}: {e}")
                continue
            if requete.lower() in ("/new", "/clear", "/reset"):
                continue
            if requete.lower() == "/help":
                print("""Commandes :
  /help           Aide
  /models         Modèles LLM disponibles
  /kb             Base de connaissances
  /capabilities   Domaines d'expertise
  /darwin         Évolution Darwin
  /new            Nouvelle session
  /exit           Quitter""")
                continue

            spin_stop = threading.Event()
            def spinner():
                i = 0
                while not spin_stop.is_set():
                    print(f"  {SPINNER[i % len(SPINNER)]}\r", end="", flush=True)
                    time.sleep(0.2)
                    i += 1
            t = threading.Thread(target=spinner, daemon=True)
            t.start()

            try:
                reponse = orchestrateur.traiter(requete)
            finally:
                spin_stop.set()
                t.join(0.5)
                print("   \r", end="", flush=True)

            print(f"{reponse}\n")
        except KeyboardInterrupt:
            break
        except Exception as e:
            logger.error(f"Erreur: {e}", exc_info=True)
            print(f"{e}\n")


def main() -> None:
    if "--tui" in sys.argv:
        sys.argv.remove("--tui")
    if "--repl" in sys.argv or os.environ.get("SVAROG_REPL"):
        manager, _, orchestrateur, _ = init()
        repl(orchestrateur, manager)
    elif len(sys.argv) > 1:
        manager, _, orchestrateur, _ = init()
        requete = " ".join(sys.argv[1:])
        reponse = orchestrateur.traiter(requete)
        print(reponse)
    else:
        try:
            from tui import SvarogTUI
            app = SvarogTUI()
            app.run()
        except Exception as e:
            logger.error(f"Impossible de lancer le TUI: {e}")
            print(f"TUI: {e}")
            print("Repli REPL...")
            try:
                manager, _, orchestrateur, _ = init()
                repl(orchestrateur, manager)
            except Exception as e2:
                print(f"REPL: {e2}")
                sys.exit(1)


if __name__ == "__main__":
    main()
