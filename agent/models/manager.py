"""Gestionnaire de pool de modèles LLM."""
import json
import gc
import logging
from typing import Optional
from pathlib import Path
from models.base import ModelWrapper
from models.ollama_wrapper import OllamaWrapper
from models.embedder import EmbedderWrapper

logger = logging.getLogger("svarog.models.manager")

WRAPPERS: dict[str, type] = {
    "phi3-mini": OllamaWrapper,
    "deepseek-coder": OllamaWrapper,
    "qwen-coder": OllamaWrapper,
    "gemma": OllamaWrapper,
    "smollm": OllamaWrapper,
}


class ModelManager:
    """Pool de modèles LLM. Charge et gère les instances à la demande."""

    def __init__(self, config_path: str = "config/models.json"):
        with open(config_path, "r") as f:
            configs = json.load(f)["models"]

        self.modeles: dict[str, ModelWrapper] = {}
        for cfg in configs:
            wrapper_cls = WRAPPERS.get(cfg["nom"])
            if wrapper_cls:
                self.modeles[cfg["nom"]] = wrapper_cls(cfg)

        self.embedder: EmbedderWrapper = EmbedderWrapper({
            "nom": "embedder",
            "role": "embedding",
            "chemin_gguf": "",
            "contexte_max": 512,
            "priorite": 0,
        })

    def obtenir(self, nom: str) -> ModelWrapper:
        """Retourne un wrapper par son nom. Lève ValueError si inconnu."""
        modele = self.modeles.get(nom)
        if modele is None:
            raise ValueError(f"Modèle inconnu: {nom}")
        return modele

    def obtenir_ou_fallback(self, nom: str) -> Optional[ModelWrapper]:
        """Retourne un modèle ou le fallback (gemma) si indisponible."""
        modele = self.modeles.get(nom)
        if modele is not None:
            return modele
        logger.warning(f"Modèle {nom} introuvable, fallback sur gemma")
        return self.modeles.get("gemma")

    def charger_tous(self) -> None:
        """Charge tous les modèles en mémoire avec le système prompt Svarog."""
        for nom, modele in self.modeles.items():
            try:
                modele.charger()
                modele.charger_system_prompt()
                logger.info(f"✓ {nom} chargé")
            except Exception as e:
                logger.warning(f"✗ {nom} non chargé: {e}")

    def charger_si_besoin(self, nom: str) -> None:
        """Charge un modèle spécifique si pas déjà en mémoire."""
        modele = self.obtenir(nom)
        if modele._model is None:
            modele.charger()

    def lister_par_role(self, role: str) -> list[ModelWrapper]:
        """Filtre les modèles par rôle."""
        return [m for m in self.modeles.values() if m.role == role]

    def decharger(self, nom: str) -> None:
        """Libère un modèle de la mémoire."""
        modele = self.modeles.get(nom)
        if modele and modele._model is not None:
            del modele._model
            modele._model = None
            gc.collect()
