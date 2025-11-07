"""Terminal interactif persistant avec subprocess bash."""
import subprocess
import select
import os
import re
import logging
import shlex
import signal
from typing import Optional

logger = logging.getLogger("svarog.toolkit.terminal")

COMMANDES_AUTORISEES: set[str] = {
    "ls", "cat", "echo", "sleep", "pwd", "python3", "python",
    "wget", "curl", "git", "mkdir", "cp", "mv",
    "head", "tail", "wc", "sort", "uniq", "grep",
    "find", "which", "date", "whoami", "id",
    "pip", "pip3", "node", "npm", "npx",
    "cargo", "make", "cmake", "gcc", "g++",
    "rustc", "go", "deno", "bun", "ps", "ss", "netstat", "nmap",
    "file", "du", "df", "lsof", "nslookup", "ping", "time",
}

COMMANDES_BLOQUEES_RE: str = (
    r"\b(rm|dd|mkfs|fdisk|shutdown|reboot|halt|poweroff|"
    r"chmod\s+777|chown|kill|killall|pkill|iptables|"
    r">\s*/dev/|:\(\)\s*\{|wget.*\|.*sh|curl.*\|.*sh)\b"
)


class Terminal:
    """Session bash persistante avec état (répertoire courant, variables d'env)."""

    def __init__(self, timeout_s: float = 30.0):
        self.timeout_s = timeout_s
        self._proc: Optional[subprocess.Popen] = None
        self._cwd: str = os.getcwd()

    def _demarrer(self) -> None:
        if self._proc is not None:
            return
        self._proc = subprocess.Popen(
            ["bash", "--norc", "--noprofile"],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            preexec_fn=lambda: signal.signal(signal.SIGPIPE, signal.SIG_DFL),
            bufsize=0,
        )
        self._lire(0.5)

    def _arreter(self) -> None:
        if self._proc is None:
            return
        try:
            self._proc.terminate()
            self._proc.wait(timeout=3)
        except Exception:
            self._proc.kill()
        self._proc = None

    def _lire(self, timeout: float = 0.3) -> str:
        if self._proc is None:
            return ""
        sortie = ""
        while True:
            r, _, _ = select.select([self._proc.stdout], [], [], timeout)
            if not r:
                break
            try:
                data = self._proc.stdout.read(65536)
                if not data:
                    break
                sortie += data.decode("utf-8", errors="replace")
            except Exception:
                break
        return sortie

    def _valider(self, commande: str) -> Optional[str]:
        try:
            cmd_list = shlex.split(commande)
        except ValueError as e:
            return f"Erreur de syntaxe: {e}"
        if not cmd_list:
            return "Commande vide"
        if cmd_list[0] not in COMMANDES_AUTORISEES:
            return f"Commande interdite: {cmd_list[0]}"
        if re.search(COMMANDES_BLOQUEES_RE, commande):
            return "Pattern dangereux détecté"
        return None

    def executer(self, commande: str) -> dict:
        erreur = self._valider(commande)
        if erreur:
            return {"succes": False, "sortie": "", "erreur": erreur}

        self._demarrer()

        # Marqueur unique pour détecter la fin
        marqueur = f"__END_{os.urandom(4).hex()}__"
        cmd = f"cd '{self._cwd}' 2>/dev/null; {commande}; echo '{marqueur}':$?\n"

        try:
            self._proc.stdin.write(cmd.encode())
            self._proc.stdin.flush()

            sortie = ""
            while marqueur not in sortie:
                r, _, _ = select.select([self._proc.stdout], [], [], self.timeout_s)
                if not r:
                    return {"succes": False, "sortie": sortie, "erreur": f"Timeout après {self.timeout_s}s"}
                data = self._proc.stdout.read(65536)
                if not data:
                    break
                sortie += data.decode("utf-8", errors="replace")

            # Nettoyer : garder seulement ce qu'il y a après la commande et avant le marqueur
            idx_cmd = sortie.find(f"echo '{marqueur}':$?")
            if idx_cmd >= 0:
                sortie = sortie[idx_cmd + len(f"echo '{marqueur}':$?"):].strip()
            idx = sortie.rfind(marqueur)
            if idx >= 0:
                reste = sortie[idx + len(marqueur):].strip()
                code_retour = int(reste.split(":")[-1]) if reste and ":" in reste else 0
                sortie = sortie[:idx].strip()
            else:
                code_retour = 0

            # Mettre à jour le répertoire
            self._mettre_a_jour_cwd()

            return {"succes": code_retour == 0, "sortie": sortie, "erreur": "", "code_retour": code_retour}

        except Exception as e:
            self._arreter()
            return {"succes": False, "sortie": "", "erreur": str(e)}

    def _mettre_a_jour_cwd(self) -> None:
        try:
            self._proc.stdin.write(b"pwd\n")
            self._proc.stdin.flush()
            s = ""
            while True:
                r, _, _ = select.select([self._proc.stdout], [], [], 1.0)
                if not r:
                    break
                data = self._proc.stdout.read(4096)
                if not data:
                    break
                s += data.decode("utf-8", errors="replace")
                if "\n" in s.strip():
                    break
            ligne = s.strip().split("\n")[0]
            if ligne and os.path.isdir(ligne):
                self._cwd = ligne
        except Exception:
            pass

    @property
    def cwd(self) -> str:
        return self._cwd

    def fermer(self) -> None:
        self._arreter()
