"""Exécution sécurisée de commandes shell avec whitelist et timeout."""
import subprocess
import shlex
import re as re_module
import logging
from typing import Optional

logger = logging.getLogger("svarog.toolkit.executor")

COMMANDES_AUTORISEES: set[str] = {
    "ls", "cat", "echo", "sleep", "pwd", "python3", "python",
    "wget", "curl", "git", "mkdir", "cp", "mv",
    "head", "tail", "wc", "sort", "uniq", "grep",
    "find", "which", "date", "whoami", "id",
    "pip", "pip3", "node", "npm", "npx",
    "cargo", "make", "cmake", "gcc", "g++",
    "rustc", "go", "deno", "bun",
}

COMMANDES_BLOQUEES_RE: str = (
    r"\b(rm|dd|mkfs|fdisk|shutdown|reboot|halt|poweroff|"
    r"chmod\s+777|chown|kill|killall|pkill|iptables|"
    r">\s*/dev/|:\(\)\s*\{|wget.*\|.*sh|curl.*\|.*sh)\b"
)


class ExecutorToolkit:
    """Exécute des commandes shell de façon sécurisée."""

    def __init__(self, timeout_ms: int = 30000):
        self.timeout_s: float = timeout_ms / 1000

    def exec(self, commande: str, timeout_ms: Optional[int] = None) -> dict:
        """Exécute une commande si elle est dans la whitelist."""
        timeout = (timeout_ms or self.timeout_s * 1000) / 1000
        try:
            cmd_list = shlex.split(commande)
            if not cmd_list:
                return {"succes": False, "sortie": "", "erreur": "Commande vide"}
            if cmd_list[0] not in COMMANDES_AUTORISEES:
                return {"succes": False, "sortie": "", "erreur": f"Commande interdite: {cmd_list[0]}"}
            if re_module.search(COMMANDES_BLOQUEES_RE, commande):
                return {"succes": False, "sortie": "", "erreur": "Pattern dangereux détecté"}
            resultat = subprocess.run(
                cmd_list,
                capture_output=True,
                text=True,
                timeout=timeout,
            )
            return {
                "succes": resultat.returncode == 0,
                "sortie": resultat.stdout,
                "erreur": resultat.stderr,
                "code_retour": resultat.returncode,
            }
        except subprocess.TimeoutExpired:
            return {"succes": False, "sortie": "", "erreur": f"Timeout après {timeout}s"}
        except Exception as e:
            return {"succes": False, "sortie": "", "erreur": str(e)}
