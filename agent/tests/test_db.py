"""Tests d'intégration PostgreSQL.
Lancement : SVAROG_DB_NAME=svarog_agent_test pytest tests/test_db.py -v
"""
import os
import sys
import unittest
from typing import Optional

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

DB_TEST_NAME = os.environ.get("SVAROG_DB_NAME", "svarog_agent_test")


def pg_disponible() -> bool:
    """Vérifie si PostgreSQL est joignable sur localhost avec config par défaut."""
    import psycopg2
    try:
        conn = psycopg2.connect(
            host=os.environ.get("SVAROG_DB_HOST", "localhost"),
            port=int(os.environ.get("SVAROG_DB_PORT", "5432")),
            dbname=os.environ.get("SVAROG_DB_NAME", DB_TEST_NAME),
            user=os.environ.get("SVAROG_DB_USER", os.environ.get("USER", "svarog")),
            password=os.environ.get("SVAROG_DB_PASSWORD", ""),
        )
        conn.close()
        return True
    except Exception:
        return False


@unittest.skipUnless(pg_disponible(), "PostgreSQL non joignable — lancer docker-compose d'abord")
class TestSchema(unittest.TestCase):
    """Valide que le schéma PostgreSQL se crée et respecte les contraintes."""

    @classmethod
    def setUpClass(cls):
        from db.connection import ConnexionDB, execute, execute_fetchone, fetch_one, fetch_all
        cls.db = ConnexionDB
        cls.execute = execute
        cls.fetch_one = fetch_one
        cls.fetch_all = fetch_all
        cls.execute_fetchone = execute_fetchone

    def setUp(self):
        schema_path = os.path.join(os.path.dirname(__file__), "..", "db", "schema.sql")
        with open(schema_path, "r") as f:
            schema_sql = f.read()
        with self.db() as conn:
            with conn.cursor() as cur:
                cur.execute("DROP TABLE IF EXISTS log, darwin_genome, snapshot, operation_fichier, "
                           "appel_llm, contexte, tache, modele CASCADE")
            conn.commit()
        for stmt in schema_sql.split(";"):
            stmt = stmt.strip()
            if stmt and not stmt.startswith("--"):
                try:
                    self.execute(stmt)
                except Exception:
                    pass

    def test_01_creer_modele(self):
        row = self.execute_fetchone("""
            INSERT INTO modele (nom, role, chemin_gguf, taille_param)
            VALUES (%s, %s, %s, %s) RETURNING id_modele
        """, ("test-phi3", "reasoning", "/models/phi.gguf", 3800))
        self.assertIsNotNone(row)
        self.assertGreater(row["id_modele"], 0)

    def test_02_contrainte_role(self):
        with self.assertRaises(Exception):
            self.execute("INSERT INTO modele (nom, role, chemin_gguf, taille_param) "
                        "VALUES (%s, %s, %s, %s)", ("bad", "invalid_role", "/x.gguf", 1))

    def test_03_creer_tache(self):
        row = self.execute_fetchone("""
            INSERT INTO tache (type, entree) VALUES (%s, %s) RETURNING id_tache
        """, ("code", "print('hello')"))
        self.assertIsNotNone(row)
        tache = self.fetch_one("SELECT * FROM tache WHERE id_tache = %s", (row["id_tache"],))
        self.assertEqual(tache["statut"], "pending")
        self.assertEqual(tache["type"], "code")

    def test_04_creer_appel_llm(self):
        m = self.execute_fetchone(
            "INSERT INTO modele (nom, role, chemin_gguf, taille_param) VALUES (%s,%s,%s,%s) RETURNING id_modele",
            ("m", "code", "/m.gguf", 1))
        t = self.execute_fetchone(
            "INSERT INTO tache (type, entree) VALUES (%s,%s) RETURNING id_tache",
            ("code", "test"))
        a = self.execute_fetchone("""
            INSERT INTO appel_llm (id_tache, id_modele, nom_modele, prompt)
            VALUES (%s, %s, %s, %s) RETURNING id_appel
        """, (t["id_tache"], m["id_modele"], "m", "prompt test"))
        self.assertIsNotNone(a)

    def test_05_contexte_vectoriel(self):
        from db.connection import execute
        try:
            execute("CREATE EXTENSION IF NOT EXISTS vector")
        except Exception:
            self.skipTest("pgvector non disponible")
        row = self.execute_fetchone("""
            INSERT INTO contexte (type, source, donnees, embedding)
            VALUES (%s, %s, %s, %s::vector) RETURNING id_contexte
        """, ("conversation", "test", "Bonjour le monde", [0.1] * 384))
        self.assertIsNotNone(row)

    def test_06_darwin_genome(self):
        m = self.execute_fetchone(
            "INSERT INTO modele (nom, role, chemin_gguf, taille_param) VALUES (%s,%s,%s,%s) RETURNING id_modele",
            ("darwin-test", "code", "/d.gguf", 1))
        g = self.execute_fetchone("""
            INSERT INTO darwin_genome (id_modele, generation, system_prompt, jailbreak_chain, fitness)
            VALUES (%s, %s, %s, %s, %s) RETURNING id_genome
        """, (m["id_modele"], 0, "system prompt test", ["add_jailbreak"], 0.85))
        self.assertIsNotNone(g)
        self.execute("UPDATE darwin_genome SET actif = TRUE WHERE id_genome = %s", (g["id_genome"],))
        actif = self.fetch_one("SELECT * FROM darwin_genome WHERE id_genome = %s", (g["id_genome"],))
        self.assertTrue(actif["actif"])

    def test_07_snapshot(self):
        t = self.execute_fetchone(
            "INSERT INTO tache (type, entree) VALUES (%s,%s) RETURNING id_tache",
            ("file_op", "test"))
        o = self.execute_fetchone("""
            INSERT INTO operation_fichier (id_tache, action, chemin)
            VALUES (%s, %s, %s) RETURNING id_op
        """, (t["id_tache"], "write", "/tmp/test.txt"))
        s = self.execute_fetchone("""
            INSERT INTO snapshot (id_operation, chemin, contenu)
            VALUES (%s, %s, %s) RETURNING id_snapshot
        """, (o["id_op"], "/tmp/test.txt", b"ancien contenu"))
        self.assertIsNotNone(s)

    def test_08_log_partition(self):
        t = self.execute_fetchone(
            "INSERT INTO tache (type, entree) VALUES (%s,%s) RETURNING id_tache",
            ("general", "log test"))
        self.execute("""
            INSERT INTO log (niveau, composant, message, id_tache)
            VALUES (%s, %s, %s, %s)
        """, ("info", "test", "message de test", t["id_tache"]))
        logs = self.fetch_all("SELECT * FROM log WHERE id_tache = %s", (t["id_tache"],))
        self.assertEqual(len(logs), 1)
        self.assertEqual(logs[0]["niveau"], "info")


@unittest.skipUnless(pg_disponible(), "PostgreSQL non joignable")
class TestConnection(unittest.TestCase):
    """Teste le pool de connexions."""

    def test_connexion_context(self):
        from db.connection import ConnexionDB
        with ConnexionDB() as conn:
            self.assertTrue(conn)
            with conn.cursor() as cur:
                cur.execute("SELECT 1 AS test")
                row = cur.fetchone()
                self.assertEqual(row[0], 1)

    def test_fetch_one(self):
        from db.connection import fetch_one
        row = fetch_one("SELECT 42 AS reponse")
        self.assertEqual(row["reponse"], 42)

    def test_fetch_all(self):
        from db.connection import fetch_all
        rows = fetch_all("SELECT generate_series(1, 3) AS n")
        self.assertEqual(len(rows), 3)


if __name__ == "__main__":
    unittest.main()
