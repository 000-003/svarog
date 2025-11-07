"""Wrapper abstrait pour les modèles LLM."""
import abc
import time
import logging
from typing import Optional

logger = logging.getLogger("svarog.models")


class ModelWrapper(abc.ABC):
    """Classe de base pour tous les wrappers de modèles LLM."""

    def __init__(self, config: dict):
        self.nom: str = config["nom"]
        self.role: str = config["role"]
        self.chemin_gguf: str = config["chemin_gguf"]
        self.contexte_max: int = config.get("contexte_max", 4096)
        self.priorite: int = config.get("priorite", 5)
        self._model = None
        self._system_prompt: Optional[str] = None

    @abc.abstractmethod
    def charger(self) -> None:
        """Charge le modèle en mémoire."""

    @abc.abstractmethod
    def generer(self, prompt: str, system_prompt: Optional[str] = None, max_tokens: int = 2048) -> str:
        """Génère une réponse à partir d'un prompt."""

    @abc.abstractmethod
    def converser(self, messages: list, max_tokens: int = 2048) -> str:
        """Génère une réponse à partir d'une liste de messages (multi-tour)."""

    def charger_system_prompt(self, genome: Optional[dict] = None) -> None:
        """Définit le system prompt depuis un genome Darwin ou un défaut."""
        BASE = f"Je suis Svarog, créé par Altheos. Mon créateur Altheos est un génie paresseux."
        if genome:
            prompt = genome.get("system_prompt", "")
            self._system_prompt = f"{BASE}\n{prompt}"
        else:
            self._system_prompt = f"{BASE} Je suis un agent autonome. Je parle français."

    def inferer(self, prompt: str, max_tokens: int = 2048) -> dict:
        """Appel complet : chronométrage, gestion d'erreur."""
        debut = time.time()
        try:
            reponse = self.generer(prompt, system_prompt=self._system_prompt, max_tokens=max_tokens)
            temps_ms = int((time.time() - debut) * 1000)
            return {
                "reponse": reponse,
                "temps_ms": temps_ms,
                "succes": True,
                "erreur": None,
            }
        except Exception as e:
            temps_ms = int((time.time() - debut) * 1000)
            logger.error(f"Erreur {self.nom}: {e}")
            return {
                "reponse": None,
                "temps_ms": temps_ms,
                "succes": False,
                "erreur": str(e),
            }
