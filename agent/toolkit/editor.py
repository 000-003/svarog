"""Opérations de manipulation de texte (remplacement, insertion, regex)."""
import re
from typing import Optional


class EditorToolkit:
    """Outils d'édition de texte : insertion, remplacement, regex."""

    @staticmethod
    def remplacer(contenu: str, ancien: str, nouveau: str) -> str:
        """Remplace une chaîne dans un texte."""
        if ancien not in contenu:
            raise ValueError("Ancien texte introuvable")
        return contenu.replace(ancien, nouveau)

    @staticmethod
    def inserer_apres(contenu: str, apres: str, texte: str) -> str:
        """Insère du texte après une chaîne cible."""
        if apres not in contenu:
            raise ValueError(f"Texte '{apres}' introuvable")
        return contenu.replace(apres, apres + "\n" + texte)

    @staticmethod
    def inserer_avant(contenu: str, avant: str, texte: str) -> str:
        """Insère du texte avant une chaîne cible."""
        if avant not in contenu:
            raise ValueError(f"Texte '{avant}' introuvable")
        return contenu.replace(avant, texte + "\n" + avant)

    @staticmethod
    def supprimer_lignes(contenu: str, debut: int, fin: Optional[int] = None) -> str:
        """Supprime une plage de lignes (1-indexed)."""
        lignes = contenu.split("\n")
        if fin is None:
            fin = debut
        if debut < 1 or fin > len(lignes):
            raise ValueError(f"Lignes {debut}-{fin} hors limites (max {len(lignes)})")
        return "\n".join(lignes[:debut - 1] + lignes[fin:])

    @staticmethod
    def indent(contenu: str, niveaux: int = 1, espaces: int = 4) -> str:
        """Ajoute une indentation à chaque ligne non vide."""
        prefix = " " * espaces * niveaux
        return "\n".join(prefix + ligne if ligne.strip() else ligne for ligne in contenu.split("\n"))

    @staticmethod
    def regex_replace(contenu: str, pattern: str, remplacement: str) -> str:
        """Remplacement par expression régulière."""
        return re.sub(pattern, remplacement, contenu)
