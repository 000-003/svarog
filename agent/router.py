"""Routeur de tâches : classification et sélection de modèles."""
import re as re_module
from typing import Optional


class Router:
    """Analyse une requête et détermine le type de tâche et les modèles à utiliser."""

    PATTERNS_CODE = re_module.compile(
        r"(écris?|code|fonction|classe|algorithme|script|programme|développe|"
        r"refactore|débogue|corrige|implémente|génère.*code|import|"
        r"def |class |function|const |let |var |print\()",
        re_module.IGNORECASE,
    )
    PATTERNS_REASONING = re_module.compile(
        r"(pourquoi|explique|analyse|compare|raisonne|"
        r"si.*alors|logique|déduis|prouve|démontre|résous|calcule|"
        r"comment.*fonctionne|comment.*marche|en quoi|quelle est la différence)",
        re_module.IGNORECASE,
    )
    PATTERNS_FILE = re_module.compile(
        r"(lis|écris|modifie|supprime|crée.*fichier|trouve.*fichier|"
        r"glob|grep|édite|renomme|déplace|liste.*dossier|mkdir)",
        re_module.IGNORECASE,
    )
    PATTERNS_SEARCH = re_module.compile(
        r"(cherche|recherche|trouve|où est|quel.*fichier|contient|pattern)",
        re_module.IGNORECASE,
    )
    PATTERNS_PLANNING = re_module.compile(
        r"(plan|planifie|stratégie|architecture|conçois|"
        r"organise|structure|diagramme|flow|workflow)",
        re_module.IGNORECASE,
    )

    def router(self, requete: str) -> str:
        """Classifie une requête en type de tâche."""
        if self.PATTERNS_CODE.search(requete):
            return "code"
        if self.PATTERNS_REASONING.search(requete):
            return "reasoning"
        if self.PATTERNS_FILE.search(requete):
            return "file_op"
        if self.PATTERNS_SEARCH.search(requete):
            return "search"
        if self.PATTERNS_PLANNING.search(requete):
            return "planning"
        return "general"

    @staticmethod
    def selectionner_modeles(type_tache: str) -> list[str]:
        """Retourne les modèles adaptés à un type de tâche.
        
        - Tout type → deepseek-coder (modèle principal désaligné)
        - code → deepseek-coder + qwen-coder
        """
        mapping = {
            "code": ["qwen-coder", "deepseek-coder"],
            "reasoning": ["qwen-coder"],
            "file_op": ["qwen-coder"],
            "search": ["qwen-coder"],
            "planning": ["qwen-coder"],
            "general": ["qwen-coder"],
            "multi": ["qwen-coder"],
            "agent": ["qwen-coder"],
        }
        return mapping.get(type_tache, ["qwen-coder"])
