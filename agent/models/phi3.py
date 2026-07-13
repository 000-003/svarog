"""Wrapper pour Phi-3-mini (raisonnement)."""
import logging
from typing import Optional
from models.base import ModelWrapper

logger = logging.getLogger("svarog.models.phi3")


class Phi3Wrapper(ModelWrapper):
    """Wrapper pour Microsoft Phi-3-mini (3.8B, format GGUF)."""

    def charger(self) -> None:
        """Charge le modèle Phi-3 avec llama.cpp."""
        try:
            from llama_cpp import Llama
            logger.info(f"Chargement de {self.nom} depuis {self.chemin_gguf}")
            self._model = Llama(
                model_path=self.chemin_gguf,
                n_ctx=self.contexte_max,
                n_threads=4,
                verbose=False,
            )
            logger.info(f"{self.nom} chargé avec succès")
        except ImportError:
            logger.error("llama-cpp-python non installé. pip install llama-cpp-python")
            raise

    def generer(self, prompt: str, system_prompt: Optional[str] = None, max_tokens: int = 2048) -> str:
        """Génère une réponse via l'API chat de llama.cpp."""
        if self._model is None:
            self.charger()
        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": prompt})
        reponse = self._model.create_chat_completion(
            messages=messages,
            max_tokens=max_tokens,
            temperature=0.7,
            stop=["</s>", "<|end|>"],
        )
        return reponse["choices"][0]["message"]["content"].strip()
