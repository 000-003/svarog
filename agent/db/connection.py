"""Pool de connexions PostgreSQL avec support de contexte."""
import os
import json
import logging
from typing import Optional
from contextlib import contextmanager
import psycopg2
from psycopg2 import pool
from psycopg2.extras import RealDictCursor

logger = logging.getLogger("svarog.db")

DB_CONFIG: dict = {
    "host": os.environ.get("SVAROG_DB_HOST", "localhost"),
    "port": int(os.environ.get("SVAROG_DB_PORT", "5432")),
    "dbname": os.environ.get("SVAROG_DB_NAME", "svarog_agent"),
    "user": os.environ.get("SVAROG_DB_USER", "svarog"),
    "password": os.environ.get("SVAROG_DB_PASSWORD", ""),
}

_pool: Optional[pool.ThreadedConnectionPool] = None


class ConnexionDB:
    """Gestionnaire de connexion PostgreSQL utilisable comme contexte."""

    def __init__(self, config: Optional[dict] = None):
        self.config: dict = config or DB_CONFIG
        self._conn = None

    def __enter__(self):
        global _pool
        if _pool is None:
            _pool = pool.ThreadedConnectionPool(minconn=2, maxconn=10, **self.config)
        self._conn = _pool.getconn()
        return self._conn

    def __exit__(self, exc_type, exc_val, exc_tb):
        if _pool and self._conn:
            _pool.putconn(self._conn)
        return False


@contextmanager
def connexion():
    """Yield une connexion PostgreSQL depuis le pool."""
    with ConnexionDB() as conn:
        yield conn


def _safe_execute(fn, query, params, fetch_one_result=False):
    """Exécute une opération DB et retourne None vide si la DB est indisponible."""
    try:
        return fn(query, params)
    except Exception as e:
        logger.warning(f"DB indisponible: {e}")
        return None if fetch_one_result else []


def fetch_one(query: str, params: Optional[tuple] = None) -> Optional[dict]:
    """Exécute une requête SELECT et retourne la première ligne."""
    try:
        with ConnexionDB() as conn:
            with conn.cursor(cursor_factory=RealDictCursor) as cur:
                cur.execute(query, params or ())
                return cur.fetchone()
    except Exception as e:
        logger.warning(f"DB indisponible: {e}")
        return None


def fetch_all(query: str, params: Optional[tuple] = None) -> list[dict]:
    """Exécute une requête SELECT et retourne toutes les lignes."""
    try:
        with ConnexionDB() as conn:
            with conn.cursor(cursor_factory=RealDictCursor) as cur:
                cur.execute(query, params or ())
                return cur.fetchall()
    except Exception as e:
        logger.warning(f"DB indisponible: {e}")
        return []


def execute(query: str, params: Optional[tuple] = None) -> Optional[int]:
    """Exécute une requête INSERT/UPDATE/DELETE et retourne le rowcount."""
    try:
        with ConnexionDB() as conn:
            with conn.cursor() as cur:
                cur.execute(query, params or ())
                conn.commit()
                return cur.rowcount
    except Exception as e:
        logger.warning(f"DB indisponible: {e}")
        return None


def execute_fetchone(query: str, params: Optional[tuple] = None) -> Optional[dict]:
    """Exécute une requête avec RETURNING et retourne la ligne."""
    try:
        with ConnexionDB() as conn:
            try:
                with conn.cursor(cursor_factory=RealDictCursor) as cur:
                    cur.execute(query, params or ())
                    conn.commit()
                    return cur.fetchone()
            except Exception:
                conn.rollback()
                raise
    except Exception as e:
        logger.warning(f"DB indisponible: {e}")
        return None


def init_schema() -> None:
    """Initialise le schéma PostgreSQL depuis schema.sql."""
    schema_path = os.path.join(os.path.dirname(__file__), "schema.sql")
    with open(schema_path, "r") as f:
        execute(f.read())
    logger.info("Schéma PostgreSQL initialisé")
