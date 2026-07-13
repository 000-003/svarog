"""Wrapper pour SmolLM (360M) — routage rapide et décisions simples."""
import logging
from typing import Optional
from models.base import ModelWrapper

logger = logging.getLogger("svarog.models.smollm")


class SmolLMWrapper(ModelWrapper):
    """Wrapper pour SmolLM 360M Instruct (format GGUF). Utilise le template chat propre à SmolLM."""

    def charger(self) -> None:
        """Charge SmolLM avec llama.cpp."""
        try:
            from llama_cpp import Llama
            logger.info(f"Chargement de {self.nom} depuis {self.chemin_gguf}")
            self._model = Llama(
                model_path=self.chemin_gguf,
                n_ctx=self.contexte_max,
                n_threads=2,
                verbose=False,
            )
            logger.info(f"{self.nom} chargé avec succès")
        except ImportError:
            logger.error("llama-cpp-python non installé")
            raise

    def generer(self, prompt: str, system_prompt: Optional[str] = None, max_tokens: int = 512) -> str:
        """Génère une réponse. SmolLM utilise <|im_start|> comme template."""
        if self._model is None:
            self.charger()
        message_str = ""
        if system_prompt:
            message_str += f"<|im_start|>system\n{system_prompt}<|im_end|>\n"
        message_str += f"<|im_start|>user\n{prompt}<|im_end|>\n<|im_start|>assistant\n"
        reponse = self._model(
            message_str,
            max_tokens=max_tokens,
            temperature=0.7,
            stop=["<|im_end|>", "<|end|>"],
        )
        return reponse["choices"][0]["text"].strip()
