"""Toolkit Kali Linux : interface unifiée vers tous les outils pentest installés."""
import os
import re
import json
import logging
import subprocess
import tempfile
from typing import Optional
from pathlib import Path

logger = logging.getLogger("svarog.toolkit.kali")

TIMEOUT_SEC = 120
MAX_OUTPUT = 10000

TOOLS = {
    "recon": {
        "nmap": {"bin": "nmap", "desc": "Scan de ports et découverte de services", "timeout": 300},
        "masscan": {"bin": "masscan", "desc": "Scan de ports massif", "timeout": 300},
        "dnsrecon": {"bin": "dnsrecon", "desc": "Enumération DNS avancée", "timeout": 120},
        "dnsenum": {"bin": "dnsenum", "desc": "Enumération DNS", "timeout": 120},
        "fierce": {"bin": "fierce", "desc": "Scan DNS par force brute", "timeout": 120},
        "amass": {"bin": "amass", "desc": "Cartographie de surface d'attaque DNS", "timeout": 300},
        "whatweb": {"bin": "whatweb", "desc": "Identification de technos web", "timeout": 60},
        "wpscan": {"bin": "wpscan", "desc": "Scanner de vulnérabilités WordPress", "timeout": 300},
        "nikto": {"bin": "nikto", "desc": "Scan de vulnérabilités web", "timeout": 300},
        "theharvester": {"bin": "theharvester", "desc": "OSINT : emails, sous-domaines, IPs", "timeout": 120},
        "recon-ng": {"bin": "recon-ng", "desc": "Framework de reconnaissance", "timeout": 120},
        "whois": {"bin": "whois", "desc": "Requête WHOIS", "timeout": 30},
        "dig": {"bin": "dig", "desc": "Requête DNS", "timeout": 30},
        "netdiscover": {"bin": "netdiscover", "desc": "Découverte de réseaux passifs ARP", "timeout": 60},
        "arp-scan": {"bin": "arp-scan", "desc": "Scan ARP de réseau local", "timeout": 60},
        "amap": {"bin": "amap", "desc": "Détection d'applications sur ports", "timeout": 120},
    },
    "web": {
        "dirb": {"bin": "dirb", "desc": "Brute-force de répertoires web", "timeout": 300},
        "dirbuster": {"bin": "dirbuster", "desc": "Brute-force de répertoires (GUI)", "timeout": 300},
        "gobuster": {"bin": "gobuster", "desc": "Brute-force multi-mode (dirs, DNS, vhost)", "timeout": 300},
        "ffuf": {"bin": "ffuf", "desc": "Fuzzing web rapide", "timeout": 300},
        "wfuzz": {"bin": "wfuzz", "desc": "Fuzzing web", "timeout": 300},
        "wafw00f": {"bin": "wafw00f", "desc": "Détection de WAF", "timeout": 60},
        "sslyze": {"bin": "sslyze", "desc": "Analyse de configuration SSL/TLS", "timeout": 120},
        "sslscan": {"bin": "sslscan", "desc": "Scan SSL/TLS", "timeout": 120},
        "davtest": {"bin": "davtest", "desc": "Test WebDAV", "timeout": 60},
        "arjun": {"bin": "arjun", "desc": "Découverte de paramètres HTTP", "timeout": 120},
        "dotdotpwn": {"bin": "dotdotpwn", "desc": "Fuzzer directory traversal", "timeout": 120},
    },
    "exploit": {
        "sqlmap": {"bin": "sqlmap", "desc": "Détection et exploitation d'injections SQL", "timeout": 300},
        "commix": {"bin": "commix", "desc": "Exploitation d'injection de commandes", "timeout": 300},
        "searchsploit": {"bin": "searchsploit", "desc": "Recherche dans l'Exploit Database", "timeout": 30},
        "bettercap": {"bin": "bettercap", "desc": "Framework MITM tout-en-un", "timeout": 120},
        "responder": {"bin": "responder", "desc": "Serveur LLMNR/NBT-NS/mDNS empoisonné", "timeout": 120},
        "metasploit": {"bin": "msfconsole", "desc": "Framework d'exploitation Metasploit", "timeout": 120},
        "certipy-ad": {"bin": "certipy-ad", "desc": "Attaque AD Certificate Services", "timeout": 120},
    },
    "password": {
        "hydra": {"bin": "hydra", "desc": "Brute-force de mots de passe en ligne", "timeout": 600},
        "john": {"bin": "john", "desc": "Craqueur de hashs hors-ligne", "timeout": 600},
        "hashcat": {"bin": "hashcat", "desc": "Craqueur de hashs GPU-acceleré", "timeout": 600},
        "crunch": {"bin": "crunch", "desc": "Générateur de wordlists", "timeout": 60},
        "hashid": {"bin": "hashid", "desc": "Identification de type de hash", "timeout": 30},
        "cewl": {"bin": "cewl", "desc": "Génération de wordlists customisée", "timeout": 120},
        "hash-identifier": {"bin": "hash-identifier", "desc": "Identification de hash", "timeout": 30},
    },
    "sniff": {
        "tcpdump": {"bin": "tcpdump", "desc": "Capture de paquets réseau", "timeout": 60},
        "tshark": {"bin": "tshark", "desc": "Analyse de paquets CLI (Wireshark)", "timeout": 60},
        "dsniff": {"bin": "dsniff", "desc": "Suite de sniffing réseau", "timeout": 120},
        "ettercap": {"bin": "ettercap", "desc": "MITM et sniffing", "timeout": 120},
        "tcpreplay": {"bin": "tcpreplay", "desc": "Rejeu de trafic réseau", "timeout": 120},
    },
    "post": {
        "netexec": {"bin": "netexec", "desc": "Post-exploitation réseau (ex crackmapexec)", "timeout": 120},
        "smbclient": {"bin": "smbclient", "desc": "Client SMB", "timeout": 60},
        "smbmap": {"bin": "smbmap", "desc": "Énumération SMB", "timeout": 60},
        "enum4linux": {"bin": "enum4linux", "desc": "Énumération Linux/Windows via SMB", "timeout": 120},
        "enum4linux-ng": {"bin": "enum4linux-ng", "desc": "Énumération moderne SMB", "timeout": 120},
        "bloodhound-python": {"bin": "bloodhound-python", "desc": "Ingestor BloodHound AD", "timeout": 120},
        "evil-winrm": {"bin": "evil-winrm", "desc": "Remote shell WinRM", "timeout": 120},
    },
    "forensic": {
        "binwalk": {"bin": "binwalk", "desc": "Analyse de firmwares/binaires", "timeout": 120},
        "bulk-extractor": {"bin": "bulk-extractor", "desc": "Extraction de données sans filesystem", "timeout": 300},
        "guymager": {"bin": "guymager", "desc": "Imagerie forensique", "timeout": 60},
        "strings": {"bin": "strings", "desc": "Extraction de chaînes d'un binaire", "timeout": 60},
        "exiftool": {"bin": "exiftool", "desc": "Métadonnées de fichiers", "timeout": 30},
        "scalpel": {"bin": "scalpel", "desc": "Récupération de fichiers", "timeout": 300},
        "testdisk": {"bin": "testdisk", "desc": "Récupération de partitions", "timeout": 60},
        "foremost": {"bin": "foremost", "desc": "Restauration de fichiers", "timeout": 300},
    },
    "wireless": {
        "aircrack-ng": {"bin": "aircrack-ng", "desc": "Craquage WEP/WPA", "timeout": 600},
        "kismet": {"bin": "kismet", "desc": "Détecteur de réseaux sans-fil", "timeout": 60},
        "reaver": {"bin": "reaver", "desc": "Attaque WPS", "timeout": 300},
        "bully": {"bin": "bully", "desc": "Attaque WPS bruteforce", "timeout": 300},
        "pixiewps": {"bin": "pixiewps", "desc": "Attaque WPS pixie-dust", "timeout": 60},
    },
    "reverse": {
        "radare2": {"bin": "r2", "desc": "Framework de rétro-ingénierie", "timeout": 120},
    },
}

TOOL_ALIASES = {
    "nmap": "recon", "masscan": "recon",
    "dirb": "web", "gobuster": "web", "ffuf": "web", "wfuzz": "web",
    "sqlmap": "exploit", "commix": "exploit",
    "hydra": "password", "john": "password", "hashcat": "password",
    "tcpdump": "sniff", "tshark": "sniff",
    "netexec": "post", "smbmap": "post", "enum4linux": "post",
    "binwalk": "forensic", "exiftool": "forensic", "strings": "forensic",
    "aircrack-ng": "wireless", "kismet": "wireless",
    "radare2": "reverse", "whois": "recon", "dig": "recon",
    "whatweb": "recon", "wpscan": "recon", "nikto": "recon",
    "theharvester": "recon", "recon-ng": "recon",
    "dnsrecon": "recon", "dnsenum": "recon",
    "bettercap": "exploit", "responder": "exploit",
    "searchsploit": "exploit", "metasploit": "exploit",
    "certipy-ad": "exploit",
    "smbclient": "post", "bloodhound-python": "post",
    "evil-winrm": "post", "enum4linux-ng": "post",
    "arjun": "web", "davtest": "web", "dotdotpwn": "web",
    "wafw00f": "web", "sslyze": "web", "sslscan": "web",
    "hashid": "password", "crunch": "password", "cewl": "password",
    "hash-identifier": "password",
    "ettercap": "sniff", "dsniff": "sniff", "tcpreplay": "sniff",
    "reaver": "wireless", "bully": "wireless", "pixiewps": "wireless",
    "kismet": "wireless",
    "radare2": "reverse",
    "dirbuster": "web", "fierce": "recon", "amass": "recon",
    "netdiscover": "recon", "arp-scan": "recon",
    "guymager": "forensic", "bulk-extractor": "forensic",
    "scalpel": "forensic", "testdisk": "forensic", "foremost": "forensic",
}

CATEGORY_DESC = {
    "recon": "Reconnaissance et OSINT",
    "web": "Tests d'intrusion web",
    "exploit": "Exploitation",
    "password": "Craquage de mots de passe",
    "sniff": "Sniffing et spoofing réseau",
    "post": "Post-exploitation",
    "forensic": "Forensic",
    "wireless": "Tests sans-fil",
    "reverse": "Rétro-ingénierie",
}

_CACHE_TOOLS = None


def _detecter_outils() -> dict:
    global _CACHE_TOOLS
    if _CACHE_TOOLS is not None:
        return _CACHE_TOOLS
    disponibles = {}
    for cat, outils in TOOLS.items():
        for nom, info in outils.items():
            path = _which(info["bin"])
            if path:
                disponibles[f"{cat}/{nom}"] = {**info, "path": path}
    _CACHE_TOOLS = disponibles
    return disponibles


def _which(bin_name: str) -> Optional[str]:
    try:
        r = subprocess.run(["command", "-v", bin_name], capture_output=True, text=True, timeout=5)
        path = r.stdout.strip()
        return path if path else None
    except Exception:
        try:
            r = subprocess.run(["which", bin_name], capture_output=True, text=True, timeout=5)
            path = r.stdout.strip()
            return path if path else None
        except Exception:
            return None


def _exec(cmd: list[str], timeout: int = 120, input_data: Optional[str] = None) -> dict:
    try:
        r = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=timeout,
            input=input_data,
        )
        sortie = (r.stdout or "")[:MAX_OUTPUT]
        erreur = (r.stderr or "")[:MAX_OUTPUT]
        return {
            "succes": r.returncode == 0,
            "sortie": sortie,
            "erreur": erreur,
            "code": r.returncode,
        }
    except subprocess.TimeoutExpired:
        return {"succes": False, "sortie": "", "erreur": f"Timeout ({timeout}s)", "code": -1}
    except FileNotFoundError:
        return {"succes": False, "sortie": "", "erreur": "Outil non trouvé", "code": -2}
    except Exception as e:
        return {"succes": False, "sortie": "", "erreur": str(e), "code": -3}


def _formater_resultat(nom: str, cmd: str, r: dict, timeout: int) -> str:
    lignes = [f"[kali] {nom} -- {cmd}"]
    if r["sortie"]:
        lignes.append(r["sortie"][:8000])
    if r["erreur"] and not r["sortie"]:
        lignes.append(f"[Erreur] {r['erreur']}")
    if r["code"] == -1:
        lignes.append(f"[Timeout] depasse ({timeout}s)")
    return "\n".join(lignes)


class KaliToolkit:
    """Accès unifié à tous les outils Kali Linux installés."""

    def __init__(self):
        self._dispo = _detecter_outils()

    @property
    def disponibles(self) -> dict:
        return self._dispo

    def resumer(self) -> str:
        dispo = _detecter_outils()
        if not dispo:
            return "Aucun outil Kali detecte."
        par_cat = {}
        for cle, info in dispo.items():
            cat = cle.split("/")[0]
            par_cat.setdefault(cat, []).append(cle.split("/")[1])
        lignes = ["Outils Kali detectes :"]
        for cat in ["recon", "web", "exploit", "password", "sniff", "post", "forensic", "wireless", "reverse"]:
            if cat in par_cat:
                noms = ", ".join(sorted(par_cat[cat]))
                desc = CATEGORY_DESC.get(cat, cat)
                lignes.append(f"  [{cat}] {desc}")
                lignes.append(f"    {noms}")
        return "\n".join(lignes)

    def executer(self, nom: str, args: str = "") -> dict:
        """Execute un outil Kali par son nom avec des arguments."""
        dispo = _detecter_outils()
        best = None
        for cle, info in dispo.items():
            if cle.endswith(f"/{nom}") or cle == nom:
                best = info
                break
        if best is None:
            # fallback: essayer comme commande directe
            path = _which(nom)
            if path:
                best = {"path": path, "timeout": TIMEOUT_SEC, "desc": ""}
            else:
                return {"succes": False, "erreur": f"Outil '{nom}' non trouve", "sortie": ""}

        cmd_str = f"{best['path']} {args}"
        timeout = best.get("timeout", TIMEOUT_SEC)
        cmd_parts = [best["path"]] + (args.split() if args else [])
        r = _exec(cmd_parts, timeout=timeout)
        sortie_formatee = _formater_resultat(nom, cmd_str, r, timeout)
        return {
            "succes": r["succes"],
            "sortie": sortie_formatee,
            "sortie_brute": r["sortie"],
            "erreur": r["erreur"],
            "code": r["code"],
        }

    def nmap(self, cibles: str, options: str = "-sV -sC") -> dict:
        """Scan de ports TCP avec détection de services."""
        return self.executer("nmap", f"{options} {cibles}")

    def masscan(self, cibles: str, ports: str = "1-1000", rate: str = "1000") -> dict:
        """Scan de ports massif."""
        return self.executer("masscan", f"{cibles} -p{ports} --rate={rate}")

    def gobuster_dir(self, url: str, wordlist: str = "/usr/share/wordlists/dirb/common.txt") -> dict:
        """Brute-force de répertoires web avec dirbuster-style wordlist."""
        return self.executer("gobuster", f"dir -u {url} -w {wordlist}")

    def ffuf(self, url: str, wordlist: str = "/usr/share/wordlists/dirb/common.txt", options: str = "") -> dict:
        """Fuzzing web rapide."""
        return self.executer("ffuf", f"-u {url} -w {wordlist} {options}")

    def sqlmap(self, url: str, options: str = "--batch --level=2") -> dict:
        """Détection et exploitation d'injection SQL."""
        return self.executer("sqlmap", f"-u {url} {options}")

    def hydra(self, cible: str, service: str, user: str = "", wordlist: str = "") -> dict:
        """Brute-force de mots de passe en ligne."""
        opts = f"-l {user}" if user else "-L /usr/share/wordlists/metasploit/common_users.txt"
        opts += f" -P {wordlist}" if wordlist else " -P /usr/share/wordlists/rockyou.txt.gz"
        return self.executer("hydra", f"{opts} {cible} {service}")

    def dnsrecon(self, domaine: str, options: str = "-d") -> dict:
        """Enumeration DNS."""
        return self.executer("dnsrecon", f"{options} {domaine}")

    def dnsenum(self, domaine: str) -> dict:
        """Enumeration DNS detailee."""
        return self.executer("dnsenum", domaine)

    def whatweb(self, url: str) -> dict:
        """Identification des technologies web."""
        return self.executer("whatweb", url)

    def wpscan(self, url: str, options: str = "") -> dict:
        """Scan de securite WordPress."""
        return self.executer("wpscan", f"--url {url} {options}")

    def nikto(self, url: str) -> dict:
        """Scan de vulnerabilites web."""
        return self.executer("nikto", f"-h {url}")

    def theharvester(self, domaine: str, sources: str = "all") -> dict:
        """OSINT : collecte d'emails, sous-domaines, IPs."""
        return self.executer("theharvester", f"-d {domaine} -b {sources}")

    def recon_ng(self, workspace: str = "default") -> dict:
        """Lance le framework recon-ng (mode interactif non supporte)."""
        return self.executer("recon-ng", f"-w {workspace}")

    def netexec(self, cible: str, module: str = "smb", options: str = "") -> dict:
        """Post-exploitation multi-protocole (ex crackmapexec)."""
        return self.executer("netexec", f"{module} {cible} {options}")

    def enum4linux(self, cible: str) -> dict:
        """Enumeration SMB."""
        return self.executer("enum4linux", cible)

    def smbmap(self, cible: str, options: str = "-H") -> dict:
        """Enumeration SMB partages."""
        return self.executer("smbmap", f"{options} {cible}")

    def bloodhound_python(self, options: str = "") -> dict:
        """Ingestor BloodHound pour Active Directory."""
        return self.executer("bloodhound-python", options)

    def certipy_ad(self, options: str = "") -> dict:
        """Attaques AD Certificate Services."""
        return self.executer("certipy-ad", options)

    def responder(self, interface: str = "eth0", options: str = "-I") -> dict:
        """Serveur LLMNR/NBT-NS/mDNS empoisonne."""
        return self.executer("responder", f"{options} {interface}")

    def searchsploit(self, query: str) -> dict:
        """Recherche dans l'Exploit Database."""
        return self.executer("searchsploit", query)

    def john(self, hash_file: str, wordlist: str = "") -> dict:
        """Craquage de hashs avec John the Ripper."""
        opts = f"--wordlist={wordlist}" if wordlist else ""
        return self.executer("john", f"{hash_file} {opts}")

    def hashcat(self, hash_file: str, mode: str = "0", wordlist: str = "") -> dict:
        """Craquage de hashs avec hashcat."""
        opts = f"-m {mode} -a 0 {hash_file}"
        opts += f" {wordlist}" if wordlist else " /usr/share/wordlists/rockyou.txt.gz"
        return self.executer("hashcat", opts)

    def crunch(self, min_len: str = "6", max_len: str = "8", charset: str = "abcdefghijklmnopqrstuvwxyz") -> dict:
        """Generateur de wordlists."""
        return self.executer("crunch", f"{min_len} {max_len} {charset}")

    def cewl(self, url: str, depth: str = "2") -> dict:
        """Generation de wordlists customisee depuis une URL."""
        return self.executer("cewl", f"-d {depth} -m 5 {url}")

    def hashid(self, hash_str: str) -> dict:
        """Identification du type de hash."""
        return self.executer("hashid", f"'{hash_str}'")

    def exiftool(self, fichier: str) -> dict:
        """Extraction de metadonnees."""
        return self.executer("exiftool", fichier)

    def binwalk(self, fichier: str) -> dict:
        """Analyse de firmwares/binaires."""
        return self.executer("binwalk", fichier)

    def strings(self, fichier: str, options: str = "") -> dict:
        """Extraction de chaines d'un binaire."""
        return self.executer("strings", f"{options} {fichier}")

    def radare2(self, binaire: str, commande: str = "aaa") -> dict:
        """Retro-ingenierie avec radare2."""
        return self.executer("radare2", f"-q -c '{commande}' {binaire}")

    def tcpdump(self, interface: str = "any", options: str = "-c 10 -n") -> dict:
        """Capture de paquets reseau."""
        return self.executer("tcpdump", f"-i {interface} {options}")

    def tshark(self, interface: str = "any", options: str = "-c 10") -> dict:
        """Analyse de paquets CLI."""
        return self.executer("tshark", f"-i {interface} {options}")

    def aircrack_ng(self, capture: str, wordlist: str = "") -> dict:
        """Craquage WEP/WPA."""
        opts = f"-w {wordlist}" if wordlist else ""
        return self.executer("aircrack-ng", f"{opts} {capture}")

    def bettercap(self, options: str = "-eval 'help'") -> dict:
        """Framework MITM."""
        return self.executer("bettercap", options)

    def evil_winrm(self, cible: str, options: str = "-i") -> dict:
        """Remote shell WinRM."""
        return self.executer("evil-winrm", f"{options} {cible}")


_instance: Optional[KaliToolkit] = None


def get_kali() -> KaliToolkit:
    global _instance
    if _instance is None:
        _instance = KaliToolkit()
    return _instance
