"""TUI Svarog — interface complète avec sub-agents, hooks, thèmes."""
from __future__ import annotations
import sys, os, re, json, time, asyncio, logging, subprocess
from pathlib import Path
from typing import Optional, Callable
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from dataclasses import dataclass, field

from textual.app import App, ComposeResult
from textual.containers import Horizontal, Vertical, ScrollableContainer
from textual.widgets import Input, RichLog, Static, Label, ListView, ListItem
from textual.binding import Binding
from textual.worker import get_current_worker
from textual.reactive import reactive
from textual.screen import ModalScreen
from textual import on
from rich.text import Text
from rich.syntax import Syntax
from rich.panel import Panel
from rich.table import Table
from rich import box

try:
    import pyperclip
    CLIP = True
except Exception:
    CLIP = False

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from models.manager import ModelManager
from memory import Memory
from orchestrator import Orchestrator
from toolkit.hooks import hooks as hook_sys
from scheduler import get_scheduler
from agent_runtime import get_runtime

logger = logging.getLogger("svarog.tui")

SPINNER_CHARS = ["◐", "◓", "◑", "◒"]
THEMES = {
    "default": {"accent": "#00d4aa", "bg": "#0d1117", "bg2": "#161b22", "bg3": "#1c2333",
                "fg": "#e6e6e6", "subtle": "#888888", "code_bg": "#1a1a2e", "error": "#ff6b6b",
                "warning": "#ffd93d", "success": "#00d4aa", "border": "#30363d", "user_bg": "#0d2818",
                "assistant_bg": "#111827", "system_bg": "#1c2333"},
    "dark": {"accent": "#58a6ff", "bg": "#0d1117", "bg2": "#161b22", "bg3": "#1c2333",
             "fg": "#c9d1d9", "subtle": "#8b949e", "code_bg": "#1a1a2e", "error": "#f85149",
             "warning": "#d29922", "success": "#3fb950", "border": "#30363d", "user_bg": "#0d1117",
             "assistant_bg": "#111827", "system_bg": "#1c2333"},
    "light": {"accent": "#0969da", "bg": "#ffffff", "bg2": "#f6f8fa", "bg3": "#eaeef2",
              "fg": "#24292f", "subtle": "#656d76", "code_bg": "#f6f8fa", "error": "#cf222e",
              "warning": "#9a6700", "success": "#1a7f37", "border": "#d0d7de", "user_bg": "#f0f9ff",
              "assistant_bg": "#fafafa", "system_bg": "#f6f8fa"},
    "monokai": {"accent": "#a6e22e", "bg": "#272822", "bg2": "#2d2e27", "bg3": "#383830",
                "fg": "#f8f8f2", "subtle": "#75715e", "code_bg": "#1e1f1c", "error": "#f92672",
                "warning": "#fd971f", "success": "#a6e22e", "border": "#49483e", "user_bg": "#1e1f1c",
                "assistant_bg": "#2d2e27", "system_bg": "#383830"},
    "dracula": {"accent": "#ff79c6", "bg": "#282a36", "bg2": "#2d2f3d", "bg3": "#373844",
                "fg": "#f8f8f2", "subtle": "#6272a4", "code_bg": "#21222c", "error": "#ff5555",
                "warning": "#f1fa8c", "success": "#50fa7b", "border": "#44475a", "user_bg": "#21222c",
                "assistant_bg": "#2d2f3d", "system_bg": "#373844"},
    "nord": {"accent": "#88c0d0", "bg": "#2e3440", "bg2": "#3b4252", "bg3": "#434c5e",
             "fg": "#eceff4", "subtle": "#81a1c1", "code_bg": "#2e3440", "error": "#bf616a",
             "warning": "#ebcb8b", "success": "#a3be8c", "border": "#4c566a", "user_bg": "#3b4252",
             "assistant_bg": "#3b4252", "system_bg": "#434c5e"},
    "tokyo-night": {"accent": "#7aa2f7", "bg": "#1a1b26", "bg2": "#24283b", "bg3": "#2f3345",
                    "fg": "#c0caf5", "subtle": "#565f89", "code_bg": "#1a1b26", "error": "#f7768e",
                    "warning": "#e0af68", "success": "#9ece6a", "border": "#33467c", "user_bg": "#1e2030",
                    "assistant_bg": "#24283b", "system_bg": "#2f3345"},
    "catppuccin": {"accent": "#89b4fa", "bg": "#1e1e2e", "bg2": "#313244", "bg3": "#45475a",
                   "fg": "#cdd6f4", "subtle": "#6c7086", "code_bg": "#1e1e2e", "error": "#f38ba8",
                   "warning": "#f9e2af", "success": "#a6e3a1", "border": "#585b70", "user_bg": "#232535",
                   "assistant_bg": "#313244", "system_bg": "#45475a"},
}

PERSONA_DOMAINES = """
  Architecture logicielle          Sécurité offensive            Audit & Conformité
  Architecture SI                  Sécurité défensive            Data Analysis
  Architecture réseau              Sécurité de l'IA              Intelligence Artificielle
  Réseaux & Télécoms               Sécurité avec l'IA            Full Stack
  Génie logiciel                   Frontend                      Backend
"""

COMMANDS = {
    "/help": "Aide",
    "/models": "Modèles LLM",
    "/kb": "Base de connaissances",
    "/capabilities": "Domaines",
    "/theme": "Changer le thème",
    "/focus": "Mode focus",
    "/plan": "Mode plan",
}
SESSION = {
    "/new": "Nouvelle session",
    "/save": "Sauvegarder",
    "/resume": "Reprendre",
    "/export": "Exporter",
    "/compact": "Compresser contexte",
    "/summarize": "Résumer",
    "/exit": "Quitter",
}
INFO = {
    "/context": "Utilisation contexte",
    "/usage": "Stats session",
    "/log": "Logs récents",
}
DEV = {
    "/run": "Exécuter commande",
    "/read": "Lire fichier",
    "/search": "Rechercher dans fichiers",
    "/git": "Git (log, status, diff)",
    "/review": "Code review",
    "/test": "Lancer tests",
    "/lint": "Analyse code",
}
KALI = {
    "/kali": "Lister outils",
    "/recon": "Reconnaissance",
    "/scan": "Scan web",
    "/crack": "Craquage",
    "/sniff": "Sniffing",
    "/exploit": "Exploitation",
}
AGENTS = {
    "/tasks": "Tâches & sub-agents",
    "/schedule": "Planifiées",
    "/hooks": "Hooks actifs",
    "/darwin": "Évolution Darwin",
}


@dataclass
class ToolCallEntry:
    kind: str
    data: dict
    time: float = field(default_factory=time.time)


@dataclass
class MessageEntry:
    role: str
    content: str
    time: float = field(default_factory=time.time)
    tool_calls: list = field(default_factory=list)


class SessionStore:
    def __init__(self, directory: str = ""):
        self._dir = directory or os.path.join(os.path.dirname(__file__), "data", "sessions")
        os.makedirs(self._dir, exist_ok=True)

    def save(self, session_id: str, messages: list[dict]) -> None:
        path = os.path.join(self._dir, f"{session_id}.json")
        with open(path, "w") as f:
            json.dump({"id": session_id, "time": time.time(), "messages": messages}, f)

    def load(self, session_id: str) -> Optional[list[dict]]:
        path = os.path.join(self._dir, f"{session_id}.json")
        if os.path.exists(path):
            with open(path) as f:
                return json.load(f).get("messages", [])
        return None

    def list_sessions(self) -> list[dict]:
        sessions = []
        if not os.path.isdir(self._dir):
            return sessions
        for fname in sorted(os.listdir(self._dir), reverse=True):
            if fname.endswith(".json"):
                path = os.path.join(self._dir, fname)
                try:
                    with open(path) as f:
                        data = json.load(f)
                        sessions.append({"id": data["id"], "time": data.get("time", 0),
                                         "preview": (data.get("messages") or [{}])[0].get("content", "")[:60]})
                except Exception:
                    continue
        return sessions


def code_blocks(text: str, theme: str = "monokai") -> list:
    parts = re.split(r'(```\w*\n.*?```)', text, flags=re.DOTALL)
    if len(parts) == 1:
        return [text]
    result = []
    for part in parts:
        if part.startswith("```"):
            lang_match = re.match(r'```(\w*)\n', part)
            lang = lang_match.group(1) if lang_match else ""
            code = re.sub(r'^```\w*\n|```$', '', part, flags=re.DOTALL).strip()
            try:
                result.append(Syntax(code, lang or "text", theme=theme, line_numbers=False, word_wrap=True))
            except Exception:
                result.append(Text(code, style="#e6e6e6"))
        else:
            result.append(Text(part))
    return result


class SpinnerWidget(Static):
    _frame = reactive(0)
    def on_mount(self) -> None:
        self.set_interval(0.2, self._avancer)
    def _avancer(self) -> None:
        self._frame = (self._frame + 1) % len(SPINNER_CHARS)
        self.update(Text(f" {SPINNER_CHARS[self._frame]} \u23f3"))


# ---- Modal Screens ---------------------------------------------------------

class TranscriptScreen(ModalScreen):
    def __init__(self, tool_calls: list[ToolCallEntry], theme: dict):
        super().__init__()
        self._calls = tool_calls
        self._t = theme

    def compose(self) -> ComposeResult:
        container = ScrollableContainer(id="transcript-scroll")
        container.mount(Label("Transcript — Tool Calls (Esc ferme)", id="transcript-header"))
        if not self._calls:
            container.mount(Label("Aucun tool call dans cette session."))
            return container
        for i, tc in enumerate(self._calls):
            t = time.strftime("%H:%M:%S", time.localtime(tc.time))
            if tc.kind == "bash":
                header = Text(f"  [{t}] $ {tc.data.get('cmd', '')[:80]}", style=self._t["accent"])
                sortie = tc.data.get('sortie', '')[:300]
                detail = Text(f"  {sortie}") if sortie else Text("  (vide)")
            elif tc.kind == "web":
                header = Text(f"  [{t}] web {tc.data.get('instruction', '')[:80]}", style=self._t["warning"])
                detail = Text(f"  {tc.data.get('resultat', '')[:300]}")
            elif tc.kind == "model_output":
                header = Text(f"  [{t}] ← {tc.data.get('modele', '?')}", style=self._t["success"])
                detail = Text(f"  {tc.data.get('reponse', '')[:300]}")
            else:
                continue
            container.mount(header)
            container.mount(detail)
            container.mount(Static(""))
        return container

    def key_escape(self) -> None:
        self.dismiss()


class ThemeScreen(ModalScreen):
    def compose(self) -> ComposeResult:
        yield Vertical(
            Label("  Choisir un thème :", id="theme-header"),
            ListView(*[ListItem(Label(f"    {name}"), id=f"t-{name}") for name in THEMES]),
            id="theme-screen"
        )

    def on_list_view_selected(self, event: ListView.Selected) -> None:
        name = event.item.id.replace("t-", "") if event.item.id else "default"
        self.dismiss(name)

    def key_escape(self) -> None:
        self.dismiss()


class ContextScreen(ModalScreen):
    def __init__(self, messages: list, theme: dict):
        super().__init__()
        self._msgs = messages
        self._t = theme

    def compose(self) -> ComposeResult:
        container = ScrollableContainer(id="ctx-scroll")
        container.mount(Label("Utilisation du contexte (Esc ferme)", id="ctx-header"))
        total_chars = sum(len(m.content) for m in self._msgs) or 1
        colors = {"user": self._t["accent"], "assistant": self._t["success"],
                  "system": self._t["subtle"], "error": self._t["error"]}
        for m in self._msgs:
            pct = len(m.content) / total_chars
            filled = max(1, int(50 * pct))
            bar = "█" * filled + "░" * (50 - filled)
            color = colors.get(m.role, self._t["subtle"])
            label = f"{m.role[:8]:>8}"
            pct_s = f"{pct*100:5.1f}%"
            char_s = f"{len(m.content):>6}B"
            container.mount(Label(f"  {label} {pct_s} {char_s} |[{color}]{bar}[/]"))
        return container

    def key_escape(self) -> None:
        self.dismiss()


class TasksScreen(ModalScreen):
    def __init__(self, bg_sessions: list, sub_agents: list):
        super().__init__()
        self._bg = bg_sessions
        self._agents = sub_agents

    def compose(self) -> ComposeResult:
        container = ScrollableContainer(id="tasks-scroll")
        container.mount(Label("  Tâches & Sub-agents (Esc ferme)", id="tasks-header"))

        if self._bg:
            container.mount(Label("\n  [Background]", style="bold"))
            for s in self._bg[:10]:
                t = time.strftime("%H:%M", time.localtime(s.get("created_at", 0)))
                stat = s.get("status", "?")
                goal = s.get("goal", "")[:60]
                container.mount(Label(f"    [{t}] {stat:<10} {goal}"))
        else:
            container.mount(Label("\n  Aucune session background."))

        if self._agents:
            container.mount(Label("\n  [Sub-agents]", style="bold"))
            for a in self._agents[:10]:
                t = time.strftime("%H:%M", time.localtime(a.get("created_at", 0)))
                stat = a.get("status", "?")
                goal = a.get("goal", "")[:60]
                container.mount(Label(f"    [{t}] {stat:<10} {goal}"))
        else:
            container.mount(Label("\n  Aucun sub-agent."))

        return container

    def key_escape(self) -> None:
        self.dismiss()


class ResumeScreen(ModalScreen):
    def __init__(self, sessions: list[dict]):
        super().__init__()
        self._sessions = sessions

    def compose(self) -> ComposeResult:
        if not self._sessions:
            yield Label("  Aucune session sauvegardée.")
            return
        items = [ListItem(Label(f"  [{time.strftime('%Y-%m-%d %H:%M', time.localtime(s['time']))}] {s.get('preview', '')[:60]}"),
                         id=s["id"]) for s in self._sessions]
        yield Vertical(Label("  Sessions sauvegardées :"), ListView(*items), id="resume-screen")

    def on_list_view_selected(self, event: ListView.Selected) -> None:
        self.dismiss(event.item.id)

    def key_escape(self) -> None:
        self.dismiss()


# ---- Main App --------------------------------------------------------------

class SvarogTUI(App):
    ENABLE_MOUSE = False

    CSS = """
    Screen { layout: vertical; background: #0d1117; }
    #conversation { height: 1fr; border: none; padding: 2 1; }
    #conversation > * { margin: 0 0 1 0; }
    #input-area { dock: bottom; layout: vertical; height: auto; max-height: 8; }
    #status-row { height: 1; }
    #info-bar { height: 1; background: #161b22; padding: 0 2; color: #888888; text-opacity: 0.8; }
    #status-bar { height: 1; background: #0d1117; padding: 0 2; color: #888888; }
    #prompt { width: 3; content-align: left middle; padding: 0 0 0 1; text-style: bold; color: #00d4aa; }
    Input { width: 1fr; height: 3; border: none; padding: 0 1; background: #161b22; color: #e6e6e6; }
    Input:focus { background: #1c2333; }
    #spinner { width: 4; height: 1; content-align: center middle; color: #00d4aa; }
    #suggestions { height: auto; max-height: 3; background: #1c2333; padding: 0 1 0 3; color: #888888; }

    ModalScreen { background: #0d1117; }
    ModalScreen Label { padding: 0 2; }
    .modal-header { background: #161b22; padding: 1 2; text-style: bold; border-bottom: solid #30363d; margin: 0 0 1 0; }
    .modal-item { padding: 0 1; margin: 0 0 1 0; }
    #transcript-scroll, #ctx-scroll, #tasks-scroll { height: 100%; padding: 1; overflow-y: auto; }
    #theme-screen { padding: 2; }
    #theme-screen ListView { height: auto; max-height: 15; }
    #theme-screen ListItem { padding: 0 1; }
    #theme-screen ListItem:hover { background: #1c2333; }
    #resume-screen { padding: 2; }
    #resume-screen ListView { height: auto; max-height: 20; }
    #resume-screen ListItem { padding: 0 1; }
    #resume-screen ListItem:hover { background: #1c2333; }

    .separator { height: 1; background: #30363d; margin: 1 0; }
    """

    BINDINGS = [
        Binding("ctrl+c", "interrupt_or_quit", "Interrompre"),
        Binding("ctrl+l", "clear_screen", "Effacer"),
        Binding("ctrl+n", "new_session", "Nouveau"),
        Binding("ctrl+k", "copy_last_response", "Copier dernière réponse"),
        Binding("ctrl+o", "toggle_transcript", "Transcript"),
        Binding("ctrl+r", "history_search", "Historique"),
        Binding("escape", "interrupt", "Interrompre"),
        Binding("ctrl+d", "quit", "Quitter"),
        Binding("ctrl+i", "complete", "Complétion"),
        Binding("ctrl+w", "copy_all", "Copier tout"),
    ]

    def __init__(self):
        super().__init__()
        self.manager: Optional[ModelManager] = None
        self.memory: Optional[Memory] = None
        self.orchestrator: Optional[Orchestrator] = None
        self._executor = ThreadPoolExecutor(max_workers=1)
        self._messages: list[MessageEntry] = []
        self._tool_calls: list[ToolCallEntry] = []
        self._history: list[str] = []
        self._history_idx: int = -1
        self._theme_name: str = "default"
        self._theme: dict = THEMES["default"]
        self._focus_mode: bool = False
        self._plan_mode: bool = False
        self._session_store = SessionStore()
        self._scheduler = None
        self._last_input_text: str = ""
        self._tab_matches: list[str] = []
        self._tab_idx: int = -1

    def _ta(self):
        return self._theme

    def compose(self) -> ComposeResult:
        yield RichLog(id="conversation", highlight=True, markup=True, wrap=True)
        with Vertical(id="input-area"):
            yield Static(id="suggestions")
            with Horizontal(id="status-row"):
                yield Label(id="info-bar")
                yield SpinnerWidget(id="spinner", disabled=True)
            yield Label(id="status-bar")
            with Horizontal(id="input-row"):
                yield Label("> ", id="prompt")
                yield Input(id="input", placeholder="Tapez /help, ou une question...")

    def on_mount(self) -> None:
        self._apply_theme()
        self._init_svarog()
        conv = self.query_one("#conversation", RichLog)
        t = self._ta()
        welcome = (
            f"  Svarog — Agent IA Cybernétique",
            f"  {self._kb_summary()}" if self._kb_summary() else "",
            f"  Tapez /help pour les commandes, ou posez une question.",
        )
        conv.write(Text(f"  ╔══ Svarog ════════════════════════════", style=f"bold {t['accent']}"))
        conv.write(Text(f"  ║  Agent IA Cybernétique", style=t['subtle']))
        if self._kb_summary():
            conv.write(Text(f"  ║  {self._kb_summary()}", style=t['subtle']))
        n_models = len(self.manager.modeles) if self.manager else 0
        conv.write(Text(f"  ║  {n_models} modèles chargés", style=t['subtle']))
        conv.write(Text(f"  ║  Tapez /help pour les commandes", style=t['subtle']))
        conv.write(Text(f"  ╚══════════════════════════════════════", style=f"bold {t['accent']}"))
        self._update_status()
        inp = self.query_one("#input", Input)
        inp.focus()
        self._scheduler = get_scheduler(self.orchestrator)

    def _apply_theme(self) -> None:
        t = self._theme
        self.styles.background = t["bg"]
        for sel, props in {
            "#info-bar": f"background: {t['bg2']}; color: {t['subtle']};",
            "#status-bar": f"background: {t['bg']}; color: {t['subtle']};",
            "#prompt": f"color: {t['accent']};",
            "#input-area": f"background: {t['bg2']};",
            "#input-row": f"background: {t['bg2']};",
            "#suggestions": f"background: {t['bg3']}; color: {t['subtle']};",
            "#spinner": f"color: {t['accent']};",
        }.items():
            try:
                w = self.query_one(sel)
                w.set_styles(props)
            except Exception:
                pass
        try:
            inp = self.query_one("#input", Input)
            inp.set_styles(f"background: {t['bg2']}; color: {t['fg']};")
        except Exception:
            pass

    def action_complete(self) -> None:
        inp = self.query_one("#input", Input)
        text = inp.value
        if not text:
            return
        if not self._tab_matches:
            words = text.split()
            current = words[-1] if words else ""
            if current.startswith("/"):
                all_cmds = self._all_commands()
                self._tab_matches = [c for c in all_cmds if c.startswith(current.lower())][:8]
            elif "@" in current:
                idx = current.rindex("@")
                partial = current[idx+1:].lower()
                try:
                    self._tab_matches = [f"@{f}" for f in os.listdir(".") if partial in f.lower()][:8]
                except Exception:
                    self._tab_matches = []
            self._tab_idx = -1
        if self._tab_matches:
            self._tab_idx = (self._tab_idx + 1) % len(self._tab_matches)
            words = text.split()
            if words:
                words[-1] = self._tab_matches[self._tab_idx]
                inp.value = " ".join(words) + " "
            inp.cursor_position = len(inp.value)

    def _all_commands(self):
        all_cmds = {}
        for d in [COMMANDS, SESSION, INFO, DEV, KALI, AGENTS]:
            all_cmds.update(d)
        return all_cmds

    def on_input_changed(self, event: Input.Changed) -> None:
        self._tab_matches = []
        self._tab_idx = -1
        text = event.input.value
        sugg = self.query_one("#suggestions", Static)
        words = text.split()
        current = words[-1] if words else ""
        if current.startswith("/"):
            all_cmds = self._all_commands()
            matches = [c for c in all_cmds if c.startswith(current.lower())][:8]
            sugg.update("\n".join(f"  {m}" for m in matches) if matches else "")
        elif "@" in current:
            idx = current.rindex("@")
            partial_path = current[idx+1:]
            try:
                files = [f"@{f}" for f in os.listdir(".") if partial_path in f.lower()][:8]
                sugg.update("\n".join(f"  {f}" for f in files) if files else "")
            except Exception:
                sugg.update("")
        else:
            sugg.update("")

    def on_input_submitted(self, event: Input.Submitted) -> None:
        raw = event.value.strip()
        if not raw:
            return
        inp = self.query_one("#input", Input)
        inp.clear()
        inp.focus()
        self._history.append(raw)
        self._history_idx = len(self._history)
        self._tab_matches = []
        self._tab_idx = -1
        self.query_one("#suggestions", Static).update("")

        if raw.startswith("/"):
            self._handle_slash(raw)
            return
        if raw.startswith("!"):
            self._exec_bash(raw[1:])
            return

        self._add_message("user", raw)
        expanded = self._expand_refs(raw)
        self._set_loading(True, "Traitement de la requête...")
        self.run_worker(self._process_async(expanded), exclusive=True)

    def action_history_search(self) -> None:
        if self._history:
            self._history_idx = max(0, self._history_idx - 1)
            inp = self.query_one("#input", Input)
            inp.value = self._history[self._history_idx]
            inp.cursor_position = len(inp.value)

    def _expand_refs(self, text: str) -> str:
        for match in re.findall(r'@(\S+)', text):
            path = os.path.abspath(os.path.expanduser(match))
            if os.path.isfile(path):
                try:
                    with open(path) as f:
                        content = f.read()
                    text = text.replace(f"@{match}", f"\n--- {path} ---\n{content}\n---")
                except Exception as e:
                    text = text.replace(f"@{match}", f"\n--- {path} (erreur: {e}) ---\n")
        return text

    def _orchestrator_cb(self, entry: dict) -> None:
        self._tool_calls.append(ToolCallEntry(kind=entry["kind"], data=entry["data"]))

    async def _process_async(self, requete: str) -> None:
        worker = get_current_worker()
        loop = asyncio.get_event_loop()
        def _run():
            if not self.orchestrator:
                return "Orchestrateur non initialisé."
            return self.orchestrator.traiter(requete)
        if self._plan_mode:
            reponse = "[Mode Plan] Lecture seule. /plan pour désactiver."
        else:
            reponse = await loop.run_in_executor(self._executor, _run)
        if worker.is_cancelled:
            return
        self._set_loading(False)
        self._add_message("assistant", reponse)

    def _add_message(self, role: str, content: str) -> None:
        msg = MessageEntry(role=role, content=content)
        self._messages.append(msg)
        conv = self.query_one("#conversation", RichLog)
        if self._focus_mode and role == "system":
            return
        t = self._ta()
        if role == "user":
            conv.write(Text())
            conv.write(Text(f"  > {content}", style=f"bold {t['fg']}"))
        elif role == "assistant":
            m = re.match(r'^\[Svarog/([\w-]+)\]\s*\n?(.*)', content, re.DOTALL)
            modele = m.group(1) if m else ""
            body = m.group(2).strip() if m else content
            if modele:
                conv.write(Text(f"  Svarog [{modele}]", style=f"bold {t['accent']}"))
            conv.write(Text(f"  {'─' * 40}", style=t['subtle']))
            for item in code_blocks(body, self._theme_name):
                conv.write(item)
        elif role == "error":
            conv.write(Text(f"  \u26a0 {content}", style=f"bold {t['error']}"))
        elif role == "warning":
            conv.write(Text(f"  \u26a0 {content}", style=f"bold {t['warning']}"))
        else:
            conv.write(Text(f"  \u2139 {content}", style=t['subtle']))

    def _set_loading(self, active: bool, message: str = "Réflexion en cours...") -> None:
        inp = self.query_one("#input", Input)
        spinner = self.query_one("#spinner", SpinnerWidget)
        if active:
            inp.disabled = True
            spinner.disabled = False
            self.query_one("#status-bar", Label).update(f"  \u23f3 {message}")
        else:
            inp.disabled = False
            spinner.disabled = True
            self._update_status()
            inp.focus()

    def _update_status(self) -> None:
        t = self._ta()
        status = self.query_one("#status-bar", Label)
        info = self.query_one("#info-bar", Label)
        modes = []
        if self._focus_mode: modes.append("Focus")
        if self._plan_mode: modes.append("Plan")
        mode_str = f" [{','.join(modes)}]" if modes else ""
        active_agents = get_runtime().active_count()
        agent_str = f" agents:{active_agents}" if active_agents else ""
        n_models = len(self.manager.modeles) if self.manager else 0

        info.update(
            f"  \u25b6 messages:{len(self._messages)} outils:{len(self._tool_calls)}"
            f" themes:{self._theme_name}{mode_str}"
        )
        status.update(
            f"  \u25c9 modeles:{n_models}{agent_str}"
            f"  \u2502 /help pour les commandes"
        )

    def _kb_summary(self) -> str:
        if not self.orchestrator:
            return ""
        kb = self.orchestrator.kb
        if not kb or not kb.chunks:
            return ""
        s = kb.stats()
        return f"{s['total_chunks']} chunks • {s['categories']} domaines"

    def _init_svarog(self) -> None:
        config = self._charger_config()
        try:
            self.manager = ModelManager()
            self.manager.charger_tous()
            self.memory = Memory(self.manager.embedder)
            self.memory.init_session()
            self.orchestrator = Orchestrator(self.manager, self.memory, config)
            self.orchestrator.on_tool_call(self._orchestrator_cb)
        except Exception as e:
            self._add_message("error", f"Init: {e}")
            logger.error("Init", exc_info=True)

    def _charger_config(self) -> dict:
        cp = os.environ.get("SVAROG_CONFIG", os.path.join(os.path.dirname(__file__), "config", "paths.json"))
        d = {"allowed_dirs": [os.path.expanduser("~"), "/tmp"], "max_file_size_mb": 10,
             "max_exec_timeout_ms": 30000, "max_parallel_models": 3}
        if os.path.exists(cp):
            with open(cp) as f:
                return {**d, **json.load(f)}
        return d

    def _handle_slash(self, raw: str) -> None:
        cmd = raw.lower().strip().split()[0]
        args = raw.strip().split()[1:]

        if cmd in ("/exit", "/quit", "/q"):
            self.exit()
        elif cmd == "/help":
            t = self._theme
            sections = [
                ("Session", SESSION), ("Info", INFO), ("Dev", DEV),
                ("Kali Linux", KALI), ("Agents", AGENTS), ("Systeme", COMMANDS),
            ]
            lines = ["  Commandes Svarog :"]
            for title, cmds in sections:
                lines.append("")
                lines.append(f"  \u250c {title}")
                for k, v in cmds.items():
                    lines.append(f"  \u2502 {k:<20} {v}")
                lines.append(f"  \u2514{'─' * 36}")
            lines += ["", "  Raccourcis claviers :",
                      "  Tab / Ctrl+I      Complétion automatique",
                      "  Ctrl+O            Transcript des outils",
                      "  Ctrl+R            Navigation dans l'historique",
                      "  Ctrl+K            Copier la dernière réponse",
                      "  Ctrl+W            Copier toute la conversation",
                      "  Ctrl+L            Effacer l'écran",
                      "  Ctrl+N            Nouvelle session",
                      "  Ctrl+C / Esc      Interrompre / Annuler",
                      "  \u2191 / \u2192      Historique des commandes",
                      "  !<commande>       Exécuter une commande shell",
                      "  @<fichier>        Référencer un fichier"]
            self._add_message("system", "\n".join(lines))
        elif cmd == "/models":
            if not self.manager:
                return
            lines = ["Modèles LLM :"]
            for n, m in self.manager.modeles.items():
                lines.append(f"  {'●' if m._model else '○'}  {n:<20} [{m.role}]")
            self._add_message("system", "\n".join(lines))
        elif cmd == "/new":
            self.query_one("#conversation", RichLog).clear()
            self._messages.clear()
            self._tool_calls.clear()
            if self.memory:
                self.memory.init_session()
            self._add_message("system", "Nouvelle session.")
        elif cmd == "/clear":
            self.query_one("#conversation", RichLog).clear()
        elif cmd == "/theme":
            if args:
                n = args[0].lower()
                if n in THEMES:
                    self._theme_name = n
                    self._theme = THEMES[n]
                    self._apply_theme()
                    self._add_message("system", f"Thème: {n}")
                else:
                    self._add_message("system", f"Thèmes: {', '.join(THEMES.keys())}")
            else:
                self.push_screen(ThemeScreen(), self._on_theme)
        elif cmd == "/focus":
            self._focus_mode = not self._focus_mode
            self._update_status()
            self._add_message("system", f"Focus: {'ON' if self._focus_mode else 'OFF'}")
        elif cmd == "/plan":
            self._plan_mode = not self._plan_mode
            self._update_status()
            self._add_message("system", f"Plan: {'ON' if self._plan_mode else 'OFF'}")
        elif cmd == "/context":
            self.push_screen(ContextScreen(self._messages, self._theme))
        elif cmd == "/usage":
            chars = sum(len(m.content) for m in self._messages)
            lines = [f"Messages:      {len(self._messages)}",
                     f"Tool calls:    {len(self._tool_calls)}",
                     f"Taille totale: {chars} car.",
                     f"Thème:         {self._theme_name}",
                     f"Focus/Plan:    {self._focus_mode}/{self._plan_mode}"]
            self._add_message("system", "\n".join(lines))
        elif cmd == "/tasks":
            bg = get_scheduler(self.orchestrator).list_bg()
            agents = get_runtime().list()
            self.push_screen(TasksScreen(bg, agents))
        elif cmd == "/hooks":
            h = hook_sys.list()
            if h:
                self._add_message("system", "\n".join(f"  {e['event']:<15} {e['hooks']} hook(s)" for e in h))
            else:
                self._add_message("system", "Aucun hook enregistré.")
        elif cmd == "/schedule":
            sched = get_scheduler(self.orchestrator).list_scheduled()
            if sched:
                self._add_message("system", "\n".join(f"  {s['name']:<20} {s['interval']}s {s['runs']} runs" for s in sched))
            else:
                self._add_message("system", "Aucune tâche planifiée.")
        elif cmd == "/darwin":
            self._set_loading(True, "Évolution Darwin en cours...")
            self.run_worker(self._darwin_async(), exclusive=True)
        elif cmd == "/kb":
            if not self.orchestrator:
                return
            kb = self.orchestrator.kb
            if not kb or not kb.chunks:
                return
            s = kb.stats()
            lines = [f"  {s['total_chunks']} chunks, {s['categories']} catégories"]
            for cat, n in s["par_categorie"].items():
                lines.append(f"    {cat:<40} {n:>5}")
            self._add_message("system", "\n".join(lines))
        elif cmd == "/capabilities":
            self._add_message("system", PERSONA_DOMAINES)
        elif cmd == "/export":
            lines = [f"# Svarog Session — {datetime.now(timezone.utc).isoformat()}", ""]
            for m in self._messages:
                lines.append(f"## {m.role}")
                lines.append(m.content)
                lines.append("")
            text = "\n".join(lines)
            if CLIP:
                try:
                    pyperclip.copy(text)
                    self._add_message("system", "Conversation copiée.")
                except Exception:
                    self._add_message("system", text[:500])
            else:
                self._add_message("system", text[:500])
        elif cmd == "/compact":
            if self._messages:
                self._messages = [self._messages[-1]]
                self.query_one("#conversation", RichLog).clear()
                self._add_message("system", "Contexte compressé.")
        elif cmd == "/resume":
            self.push_screen(ResumeScreen(self._session_store.list_sessions()), self._on_resume)
        elif cmd == "/agent":
            if args:
                goal = " ".join(args)
                runtime = get_runtime(self.manager)
                t = runtime.submit(goal)
                self._add_message("system", f"Sub-agent lancé: {t.id[:8]} → {goal[:50]}")
            else:
                self._add_message("system", "Usage: /agent <goal>")
        elif cmd == "/run":
            if args:
                self._exec_bash(" ".join(args))
            else:
                self._add_message("error", "Usage: /run <commande>")
        elif cmd == "/read":
            if args:
                path = os.path.expanduser(" ".join(args))
                if os.path.isfile(path):
                    try:
                        with open(path) as f:
                            content = f.read()
                        self._add_message("assistant", f"--- {path} ---\n{content[:5000]}")
                    except Exception as e:
                        self._add_message("error", f"Lecture: {e}")
                else:
                    self._add_message("error", f"Fichier introuvable: {path}")
            else:
                self._add_message("error", "Usage: /read <path>")
        elif cmd == "/git":
            if not args:
                self._add_message("error", "Usage: /git <log|status|diff|pull|add|commit [msg]>")
                return
            sub_cmd = args[0]
            if sub_cmd == "log":
                self._exec_bash("git log --oneline -20")
            elif sub_cmd == "status":
                self._exec_bash("git status --short")
            elif sub_cmd == "diff":
                self._exec_bash("git diff")
            elif sub_cmd == "pull":
                self._exec_bash("git pull")
            elif sub_cmd == "add" and len(args) > 1:
                self._exec_bash(f"git add {' '.join(args[1:])}")
            elif sub_cmd == "commit" and len(args) > 1:
                msg = " ".join(args[1:])
                self._exec_bash(f"git commit -m '{msg}'")
            else:
                self._add_message("error", f"Sous-commande inconnue: {sub_cmd}")
        elif cmd == "/search":
            if not args:
                self._add_message("error", "Usage: /search <pattern> [chemin]")
                return
            pattern = args[0]
            chemin = args[1] if len(args) > 1 else "."
            r = self.orchestrator.fs.grep(pattern, chemin) if self.orchestrator else {"succes": False, "erreur": "Init"}
            if r["succes"] and r.get("resultats"):
                lines = [f"[grep] '{pattern}' — {r['total']} matches"] + [
                    f"  {res['fichier']}:{res['ligne']}  {res['contenu'][:120]}" for res in r["resultats"][:20]
                ]
                self._add_message("assistant", "\n".join(lines))
            else:
                self._add_message("assistant", f"Aucun match pour '{pattern}'")
        elif cmd == "/review":
            self._set_loading(True, "Review de code en cours...")
            self.run_worker(self._sub_agent_async("code_review", "Analyse la qualité du code dans les fichiers .py et .ts : bugs, patterns dangereux, anti-patrons, améliorations."), exclusive=True)
        elif cmd == "/test":
            self._set_loading(True, "Exécution des tests...")
            self.run_worker(self._sub_agent_async("test_runner", "Exécute les tests unitaires du projet (pytest, npm test) et rapporte les résultats. Si aucun framework n'est détecté, signale-le."), exclusive=True)
        elif cmd == "/lint":
            self._set_loading(True, "Analyse de code en cours...")
            self.run_worker(self._sub_agent_async("lint", "Analyse le code avec les linters disponibles (flake8, mypy, ruff, eslint) et rapporte les problèmes."), exclusive=True)
        elif cmd == "/summarize":
            if not self._messages:
                self._add_message("error", "Rien à résumer.")
                return
            lines = ["Résumé de la session :", ""]
            user_msgs = [m for m in self._messages if m.role == "user"]
            assistant_msgs = [m for m in self._messages if m.role == "assistant"]
            lines.append(f"  Messages: {len(self._messages)} (user: {len(user_msgs)}, assistant: {len(assistant_msgs)})")
            lines.append(f"  Tool calls: {len(self._tool_calls)}")
            total_chars = sum(len(m.content) for m in self._messages)
            lines.append(f"  Taille totale: {total_chars} caractères")
            lines.append(f"  Thème: {self._theme_name}")
            if user_msgs:
                lines.append(f"\n  Dernier sujet: {user_msgs[-1].content[:100]}")
            lines.append(f"\n  Session sauvegardée dans data/sessions/")
            self._add_message("assistant", "\n".join(lines))
        elif cmd == "/save":
            data = [{"role": m.role, "content": m.content} for m in self._messages]
            sid = f"svarog_{int(time.time())}"
            self._session_store.save(sid, data)
            self._add_message("system", f"Session sauvegardée: {sid}")
        elif cmd == "/log":
            log_file = os.path.join(os.path.dirname(__file__), "data", "svarog.log")
            if os.path.exists(log_file):
                with open(log_file) as f:
                    tail = f.readlines()[-20:]
                self._add_message("assistant", "Dernières lignes du log:\n" + "".join(tail))
            else:
                self._add_message("error", "Fichier log introuvable")
        elif cmd == "/kali":
            if not self.orchestrator:
                return
            dispo = self.orchestrator.kali.resumer() if hasattr(self.orchestrator, 'kali') else "Kali non init."
            self._add_message("assistant", dispo)
        elif cmd == "/recon":
            if not args:
                self._add_message("error", "Usage: /recon <cible>\nExemple: /recon example.com")
                return
            cible = " ".join(args)
            self._set_loading(True, f"Reconnaissance de '{cible}' en cours...")
            self.run_worker(self._sub_agent_async("recon",
                f"Effectue une reconnaissance complete sur la cible '{cible}'. "
                f"Utilise : whois, dig, dnsrecon, nmap -sV -sC, whatweb, theharvester. "
                f"Execute chaque outil via kali(\"outil\", \"args\") dans des blocs ```web. "
                f"Synthétise les résultats en français."), exclusive=True)
        elif cmd == "/scan":
            if not args:
                self._add_message("error", "Usage: /scan <url>\nExemple: /scan http://target")
                return
            url = " ".join(args)
            self._set_loading(True, f"Scan web de '{url}' en cours...")
            self.run_worker(self._sub_agent_async("web_scan",
                f"Effectue un scan web complet sur '{url}'. "
                f"Utilise : whatweb, nikto, gobuster dir, wpscan (si WordPress detecte), "
                f"sslyze, wafw00f. Execute chaque outil via kali(\"outil\", \"args\") dans des blocs ```web. "
                f"Synthétise les résultats en français."), exclusive=True)
        elif cmd == "/crack":
            if not args:
                self._add_message("error", "Usage: /crack <type> <cible>\nTypes: hash, ssh, ftp, http\nExemple: /crack hash hash.txt")
                return
            self._set_loading(True, f"Craquage en cours...")
            self.run_worker(self._sub_agent_async("crack",
                f"Analyse et tente de craquer : {' '.join(args)}. "
                f"Utilise hashid pour identifier le type, puis john ou hashcat selon disponibilité. "
                f"Execute les outils via kali(\"outil\", \"args\") dans des blocs ```web."), exclusive=True)
        elif cmd == "/sniff":
            if not args:
                self._add_message("error", "Usage: /sniff <interface|pcap>\nExemple: /sniff eth0")
                return
            cible = " ".join(args)
            self._set_loading(True, f"Sniffing sur '{cible}' en cours...")
            self.run_worker(self._sub_agent_async("sniff",
                f"Analyse le trafic sur '{cible}'. "
                f"Utilise tcpdump ou tshark avec filtres appropries. "
                f"Execute via kali(\"outil\", \"args\") dans des blocs ```web. "
                f"Analyse les paquets captures et ressort les elements interessants."), exclusive=True)
        elif cmd == "/exploit":
            if not args:
                self._add_message("error", "Usage: /exploit <cible|recherche>\nExemple: /exploit apache 2.4.49")
                return
            cible = " ".join(args)
            self._set_loading(True, f"Recherche d'exploit pour '{cible}' en cours...")
            self.run_worker(self._sub_agent_async("exploit",
                f"Recherche et propose des exploits pour : {cible}. "
                f"Utilise searchsploit pour trouver les exploits disponibles. "
                f"Execute via kali(\"searchsploit\", \"query\") dans des blocs ```web."), exclusive=True)
        else:
            self._add_message("error", f"Commande inconnue: {raw}")

    def _on_theme(self, name: Optional[str]) -> None:
        if name and name in THEMES:
            self._theme_name = name
            self._theme = THEMES[name]
            self._apply_theme()
            self._add_message("system", f"Thème: {name}")

    def _on_resume(self, session_id: Optional[str]) -> None:
        if not session_id:
            return
        msgs = self._session_store.load(session_id)
        if msgs:
            self.query_one("#conversation", RichLog).clear()
            self._messages.clear()
            for m in msgs:
                self._add_message(m["role"], m["content"])
            self._add_message("system", f"Session reprise: {session_id[:12]}...")

    def action_toggle_transcript(self) -> None:
        self.push_screen(TranscriptScreen(self._tool_calls, self._theme))

    def action_interrupt(self) -> None:
        inp = self.query_one("#input", Input)
        if inp.value.strip():
            inp.clear()
        elif self._messages:
            self._add_message("system", "Interrompu.")

    def action_interrupt_or_quit(self) -> None:
        inp = self.query_one("#input", Input)
        if inp.disabled:
            self._add_message("system", "Interrompu.")
        elif inp.value.strip():
            inp.clear()
        else:
            self.exit()

    def action_clear_screen(self) -> None:
        self.query_one("#conversation", RichLog).clear()

    def action_new_session(self) -> None:
        if self._messages:
            data = [{"role": m.role, "content": m.content} for m in self._messages]
            self._session_store.save(f"svarog_{int(time.time())}", data)
        self.query_one("#conversation", RichLog).clear()
        self._messages.clear()
        self._tool_calls.clear()
        if self.memory:
            self.memory.init_session()
        self._add_message("system", "Session sauvegardée et réinitialisée.")

    def action_copy_last_response(self) -> None:
        if not CLIP:
            self._add_message("error", "pyperclip non installé — sélectionne avec Shift+souris")
            return
        for m in reversed(self._messages):
            if m.role == "assistant":
                try:
                    pyperclip.copy(m.content)
                    self._add_message("system", "Dernière réponse copiée.")
                    return
                except Exception:
                    self._add_message("error", "Échec copie")
                    return
        self._add_message("system", "Aucune réponse à copier.")

    def action_copy_all(self) -> None:
        if not CLIP:
            self._add_message("error", "pyperclip non installé")
            return
        lines = []
        for m in self._messages:
            lines.append(f"## {m.role}")
            lines.append(m.content)
        try:
            pyperclip.copy("\n".join(lines))
            self._add_message("system", f"{len(self._messages)} messages copiés.")
        except Exception:
            self._add_message("error", "Échec copie")

    def _exec_bash(self, command: str) -> None:
        self._add_message("user", f"$ {command}")
        self._set_loading(True, f"Exécution: {command[:50]}...")
        try:
            r = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=30)
            out = (r.stdout or r.stderr or "")[:5000]
            self._set_loading(False)
            self._add_message("assistant", out if out else "(aucune sortie)")
        except subprocess.TimeoutExpired:
            self._set_loading(False)
            self._add_message("error", "Timeout (30s)")
        except Exception as e:
            self._set_loading(False)
            self._add_message("error", f"Bash: {e}")

    async def _darwin_async(self) -> None:
        worker = get_current_worker()
        loop = asyncio.get_event_loop()
        def _run():
            try:
                from darwin.engine import DarwinEngine
                if not self.manager:
                    return "Manager non init."
                DarwinEngine(self.manager.modeles).run(max_generations=20)
                return "Darwin terminé."
            except Exception as e:
                return f"Darwin: {e}"
        r = await loop.run_in_executor(self._executor, _run)
        if not worker.is_cancelled:
            self._set_loading(False)
            self._add_message("system", r or "Darwin OK")


    async def _sub_agent_async(self, goal: str, details: str) -> None:
        worker = get_current_worker()
        loop = asyncio.get_event_loop()
        def _run():
            if not self.orchestrator:
                return "Svarog non initialisé."
            return self.orchestrator.traiter(f"[{goal}] {details}")
        r = await loop.run_in_executor(self._executor, _run)
        if not worker.is_cancelled:
            self._set_loading(False)
            self._add_message("assistant", r)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s: %(message)s", datefmt="%H:%M:%S")
    SvarogTUI().run()
