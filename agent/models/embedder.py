"""Wrapper pour embeddings via Ollama (nomic-embed-text)."""
import logging
from typing import Optional
import requests
from models.base import ModelWrapper

logger = logging.getLogger("svarog.models.embedder")

OLLAMA_API = "http://localhost:11434/api"


class EmbedderWrapper(ModelWrapper):
    """Wrapper pour embeddings via Ollama (nomic-embed-text, 768d)."""

    def __init__(self, config: dict):
        super().__init__(config)
        self._pret = False

    def charger(self) -> None:
        """Vérifie que le modèle d'embedding est disponible."""
        try:
            resp = requests.get(f"{OLLAMA_API}/tags", timeout=5)
            models = [m["name"] for m in resp.json().get("models", [])]
            if not any("nomic-embed" in m for m in models):
                logger.warning("nomic-embed-text non trouvé dans Ollama")
                return
            logger.info("Embedder nomic-embed-text disponible")
            self._pret = True
        except requests.ConnectionError:
            logger.error("Ollama serveur non accessible")

    def generer(self, prompt: str, system_prompt: Optional[str] = None, max_tokens: int = 512) -> str:
        raise NotImplementedError("Embedder ne génère pas de texte")

    def converser(self, messages: list, max_tokens: int = 2048) -> str:
        raise NotImplementedError("Embedder ne génère pas de texte")

    def encoder(self, texte: str) -> list[float]:
        """Encode un texte en vecteur 768d via Ollama."""
        if not self._pret:
            self.charger()
        if not self._pret:
            raise RuntimeError("Embedder non disponible")
        resp = requests.post(f"{OLLAMA_API}/embeddings", json={
            "model": "nomic-embed-text",
            "prompt": texte,
        }, timeout=30)
        resp.raise_for_status()
        return resp.json()["embedding"]

    def encoder_batch(self, textes: list[str]) -> list[list[float]]:
        return [self.encoder(t) for t in textes]
