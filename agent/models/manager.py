"""Gestionnaire de pool de modèles LLM."""
import json, gc, logging
from typing import Optional
from pathlib import Path
from models.base import ModelWrapper
from models.ollama_wrapper import OllamaWrapper
from models.openai_wrapper import OpenAIWrapper
from models.embedder import EmbedderWrapper

logger = logging.getLogger("svarog.models.manager")

WRAPPERS: dict[str, type] = {
    "llama3.1": OllamaWrapper,
    "qwen2.5": OllamaWrapper,
    "deepseek-coder": OpenAIWrapper,
    "qwen-coder": OpenAIWrapper,
    "smollm": OllamaWrapper,
}

CONFIG_PATH = Path(__file__).parent.parent / "config" / "models.json"


class ModelManager:
    def __init__(self, config_path: str = ""):
        path = Path(config_path) if config_path else CONFIG_PATH
        try:
            with open(path) as f:
                data = json.load(f)
        except FileNotFoundError:
            logger.warning(f"Config modèles introuvable: {path} — aucun modèle chargé")
            self.modeles: dict[str, ModelWrapper] = {}
            self.embedder = EmbedderWrapper({"nom": "embedder", "role": "embedding",
                                             "chemin_gguf": "", "contexte_max": 512, "priorite": 0})
            return
        except json.JSONDecodeError as e:
            logger.warning(f"Config modèles invalide: {e} — aucun modèle chargé")
            self.modeles = {}
            self.embedder = EmbedderWrapper({"nom": "embedder", "role": "embedding",
                                             "chemin_gguf": "", "contexte_max": 512, "priorite": 0})
            return

        configs = data.get("models", [])
        self.modeles: dict[str, ModelWrapper] = {}
        for cfg in configs:
            wrapper_cls = WRAPPERS.get(cfg.get("nom", ""))
            if wrapper_cls:
                self.modeles[cfg["nom"]] = wrapper_cls(cfg)

        self.embedder: EmbedderWrapper = EmbedderWrapper({
            "nom": "embedder",
            "role": "embedding",
            "chemin_gguf": "",
            "contexte_max": 512,
            "priorite": 0,
        })

    def obtenir_embedder(self):
        return self.embedder

    def obtenir(self, nom: str) -> ModelWrapper:
        modele = self.modeles.get(nom)
        if modele is None:
            raise ValueError(f"Modèle inconnu: {nom}")
        return modele

    def obtenir_ou_fallback(self, nom: str) -> Optional[ModelWrapper]:
        modele = self.modeles.get(nom)
        if modele is not None:
            return modele
        fallback = next((m for m in self.modeles.values() if m._model is not None), None)
        if fallback:
            logger.warning(f"Modèle {nom} introuvable, fallback sur {fallback}")
        return fallback

    def charger_tous(self) -> None:
        try:
            self.embedder.charger()
            logger.info(f"✓ embedder chargé")
        except Exception as e:
            logger.warning(f"✗ embedder non chargé: {e}")
        for nom, modele in self.modeles.items():
            try:
                modele.charger()
                modele.charger_system_prompt()
                logger.info(f"✓ {nom} chargé")
            except Exception as e:
                logger.warning(f"✗ {nom} non chargé: {e}")

    def charger_si_besoin(self, nom: str) -> None:
        modele = self.obtenir(nom)
        if modele._model is None:
            modele.charger()

    def lister_par_role(self, role: str) -> list[ModelWrapper]:
        return [m for m in self.modeles.values() if m.role == role]

    def decharger(self, nom: str) -> None:
        modele = self.modeles.get(nom)
        if modele and modele._model is not None:
            del modele._model
            modele._model = None
            gc.collect()
