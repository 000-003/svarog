"""Wrapper universel utilisant l'API HTTP d'Ollama."""
import json
import logging
import requests
from typing import Optional
from models.base import ModelWrapper

logger = logging.getLogger("svarog.models.ollama")

OLLAMA_API = "http://localhost:11434/api"


class OllamaWrapper(ModelWrapper):
    """Wrapper universel utilisant l'API HTTP d'Ollama au lieu de llama-cpp-python."""

    def __init__(self, config: dict):
        super().__init__(config)
        self.ollama_model: str = config.get("ollama_nom", config["nom"])
        self._temperature: float = config.get("temperature", 0.7)
        self._stop: list[str] = config.get("stop_tokens", [])

    def charger(self) -> None:
        """Vérifie que le modèle est disponible via Ollama."""
        try:
            resp = requests.get(f"{OLLAMA_API}/tags", timeout=5)
            resp.raise_for_status()
            models = [m["name"] for m in resp.json().get("models", [])]
            matches = [m for m in models if m.startswith(self.ollama_model)]
            if not matches:
                logger.warning(f"{self.ollama_model} non trouvé dans Ollama. Modèles: {models}")
                return
            logger.info(f"{self.nom} disponible via Ollama ({self.ollama_model})")
            self._model = True
        except requests.ConnectionError:
            logger.error("Ollama serveur non accessible sur localhost:11434")

    def _api_call(self, messages: list, max_tokens: int) -> str:
        """Appel brut à l'API /api/chat d'Ollama."""
        try:
            resp = requests.post(
                f"{OLLAMA_API}/chat",
                json={
                    "model": self.ollama_model,
                    "messages": messages,
                    "stream": False,
                    "options": {
                        "temperature": self._temperature,
                        "num_predict": max_tokens,
                        "stop": self._stop if self._stop else None,
                    },
                },
                timeout=300,
            )
            resp.raise_for_status()
            data = resp.json()
            return data["message"]["content"].strip()
        except Exception as e:
            logger.error(f"Erreur API Ollama ({self.nom}): {e}")
            return f"[ERREUR: {e}]"

    def generer(self, prompt: str, system_prompt: Optional[str] = None, max_tokens: int = 2048) -> str:
        """Génère une réponse à partir d'un prompt simple (mono-tour)."""
        if self._model is None:
            self.charger()
        if self._model is not True:
            return "[ERREUR: Modèle Ollama indisponible]"

        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": prompt})
        return self._api_call(messages, max_tokens)

    def converser(self, messages: list, max_tokens: int = 2048) -> str:
        """Génère une réponse à partir d'une liste de messages (multi-tour)."""
        if self._model is None:
            self.charger()
        if self._model is not True:
            return "[ERREUR: Modèle Ollama indisponible]"
        return self._api_call(messages, max_tokens)
