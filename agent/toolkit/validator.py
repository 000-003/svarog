"""Validation des entrées/sorties : chemins, formats, taille."""
import json
import re
from typing import Optional
from pathlib import Path


class ValidatorToolkit:
    """Validation de fichiers, parsing JSON, troncature sécurisée."""

    EXTENSIONS_AUTORISEES: set[str] = {
        ".py", ".js", ".ts", ".jsx", ".tsx", ".html", ".css", ".json",
        ".md", ".txt", ".yaml", ".yml", ".toml", ".ini", ".cfg",
        ".sh", ".bash", ".zsh", ".env", ".sql", ".xml",
        ".c", ".cpp", ".h", ".hpp", ".java", ".rs", ".go", ".rb",
        ".png", ".jpg", ".jpeg", ".gif", ".svg", ".ico",
        ".pdf", ".csv", ".tsv",
    }

    EXTENSIONS_BINAIRES: set[str] = {".png", ".jpg", ".jpeg", ".gif", ".ico", ".pdf"}

    def __init__(self, config: dict):
        self.taille_max: int = config.get("max_file_size_mb", 10) * 1024 * 1024

    def valider_lecture(self, chemin: str) -> dict:
        """Vérifie qu'un fichier est lisible et autorisé."""
        p = Path(chemin)
        if not p.exists():
            return {"valide": False, "raison": "Fichier introuvable"}
        if p.suffix.lower() not in self.EXTENSIONS_AUTORISEES:
            return {"valide": False, "raison": f"Extension non autorisée: {p.suffix}"}
        taille = p.stat().st_size
        if taille > self.taille_max:
            return {"valide": False, "raison": f"Taille {taille} > max {self.taille_max}"}
        return {"valide": True}

    def valider_ecriture(self, contenu: str) -> dict:
        """Vérifie qu'un contenu n'est pas trop volumineux."""
        if len(contenu.encode("utf-8")) > self.taille_max:
            return {"valide": False, "raison": "Contenu trop volumineux"}
        return {"valide": True}

    @staticmethod
    def est_binaire(chemin: str) -> bool:
        """Vérifie si un fichier est binaire selon son extension."""
        return Path(chemin).suffix.lower() in ValidatorToolkit.EXTENSIONS_BINAIRES

    @staticmethod
    def nettoyer_json(texte: str) -> dict:
        """Extrait et parse un bloc JSON depuis une réponse textuelle."""
        texte = texte.strip()
        if texte.startswith("```"):
            lignes = texte.split("\n")
            texte = "\n".join(lignes[1:-1])
        try:
            return json.loads(texte)
        except json.JSONDecodeError:
            match = re.search(r'\{.*\}', texte, re.DOTALL)
            if match:
                return json.loads(match.group())
            raise ValueError(f"JSON invalide")

    @staticmethod
    def tronquer(contenu: str, max_lignes: int = 3000) -> str:
        """Tronque un texte à N lignes avec message."""
        lignes = contenu.split("\n")
        if len(lignes) <= max_lignes:
            return contenu
        return "\n".join(lignes[:max_lignes] + [f"... tronqué ({len(lignes) - max_lignes} lignes en moins)"])
