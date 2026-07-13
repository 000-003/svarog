"""Persistance mémoire : contexte, tâches, logs dans PostgreSQL."""
import json
import logging
from typing import Optional
from uuid import uuid4
from db.connection import execute, execute_fetchone, fetch_all
from models.embedder import EmbedderWrapper

logger = logging.getLogger("svarog.memory")


class Memory:
    """Couche de persistance : tâches, contexte vectorisé, logs."""

    def __init__(self, embedder: EmbedderWrapper):
        self.embedder: EmbedderWrapper = embedder
        self.session_id: str = str(uuid4())

    def init_session(self) -> None:
        """Réinitialise l'identifiant de session."""
        self.session_id = str(uuid4())

    def sauvegarder_contexte(self, type_contexte: str, source: str, donnees: str, importance: float = 0.5) -> None:
        """Tokenise et stocke un contexte avec son embedding vectoriel."""
        try:
            vecteur = self.embedder.encoder(donnees)
            execute("""
                INSERT INTO contexte (type, source, donnees, embedding, importance)
                VALUES (%s, %s, %s, %s::vector, %s)
            """, (type_contexte, source, donnees, vecteur, importance))
        except Exception as e:
            logger.warning(f"DB indisponible: {e}")

    def rechercher(self, query: str, type_contexte: Optional[str] = None, limit: int = 5) -> list[dict]:
        """Recherche les contextes les plus similaires par embedding cosinus."""
        try:
            vecteur = self.embedder.encoder(query)
            if type_contexte:
                return fetch_all("""
                    SELECT id_contexte, type, donnees, importance,
                           1 - (embedding <=> %s::vector) AS score
                    FROM contexte
                    WHERE expire_le > NOW() AND type = %s
                    ORDER BY embedding <=> %s::vector
                    LIMIT %s
                """, (vecteur, type_contexte, vecteur, limit))
            return fetch_all("""
                SELECT id_contexte, type, donnees, importance,
                       1 - (embedding <=> %s::vector) AS score
                FROM contexte
                WHERE expire_le > NOW()
                ORDER BY embedding <=> %s::vector
                LIMIT %s
            """, (vecteur, vecteur, limit))
        except Exception as e:
            logger.warning(f"DB indisponible: {e}")
            return []

    def logger(self, niveau: str, composant: str, message: str, donnees: Optional[dict] = None, id_tache: Optional[int] = None) -> None:
        """Ajoute une entrée dans la table de logs partitionnée."""
        execute("""
            INSERT INTO log (niveau, composant, message, donnees, id_tache)
            VALUES (%s, %s, %s, %s::jsonb, %s)
        """, (niveau, composant, message, json.dumps(donnees) if donnees else None, id_tache))

    def creer_tache(self, type_tache: str, entree: str, priorite: int = 5) -> Optional[int]:
        """Crée une nouvelle tâche et retourne son id."""
        row = execute_fetchone("""
            INSERT INTO tache (type, entree, priorite, session_id)
            VALUES (%s, %s, %s, %s::uuid)
            RETURNING id_tache
        """, (type_tache, entree, priorite, self.session_id))
        return row["id_tache"] if row else None

    def completer_tache(self, id_tache: int, sortie: str, statut: str = "completed") -> None:
        """Marque une tâche comme terminée avec sa sortie."""
        execute("""
            UPDATE tache SET sortie = %s, statut = %s, termine_le = NOW()
            WHERE id_tache = %s
        """, (sortie, statut, id_tache))
