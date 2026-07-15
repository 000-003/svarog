"""Persistance mémoire locale cryptée (remplace PostgreSQL)."""
import logging
from typing import Optional
from uuid import uuid4
from db.store import get_store
from models.embedder import EmbedderWrapper

logger = logging.getLogger("svarog.memory")


class Memory:
    """Couche de persistance locale cryptée : tâches, contexte vectorisé, logs."""

    def __init__(self, embedder: EmbedderWrapper):
        self.embedder: EmbedderWrapper = embedder
        self.session_id: str = str(uuid4())
        self._store = get_store()

    def init_session(self) -> None:
        self.session_id = str(uuid4())

    def sauvegarder_contexte(self, type_contexte: str, source: str, donnees: str, importance: float = 0.5) -> None:
        try:
            vecteur = self.embedder.encoder(donnees[:2048])
            self._store.contexte_inserer(type_contexte, source, donnees, vecteur, importance)
        except Exception as e:
            logger.warning(f"Store indisponible: {e}")

    def rechercher(self, query: str, type_contexte: Optional[str] = None, limit: int = 5) -> list[dict]:
        try:
            vecteur = self.embedder.encoder(query)
            return self._store.contexte_rechercher(vecteur, type_contexte, limit)
        except Exception as e:
            logger.warning(f"Store indisponible: {e}")
            return []

    def logger(self, niveau: str, composant: str, message: str, donnees: Optional[dict] = None, id_tache: Optional[int] = None) -> None:
        self._store.log_ajouter(niveau, composant, message, donnees, id_tache)

    def creer_tache(self, type_tache: str, entree: str, priorite: int = 5) -> Optional[int]:
        return self._store.tache_creer(type_tache, entree, priorite, self.session_id)

    def completer_tache(self, id_tache: int, sortie: str, statut: str = "completed") -> None:
        self._store.tache_completer(id_tache, sortie, statut)
