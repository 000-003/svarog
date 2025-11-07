"""Stockage des génomes Darwin dans PostgreSQL."""
from typing import Optional
from db.connection import fetch_one, fetch_all, execute, execute_fetchone


class DarwinStore:
    """CRUD pour la table darwin_genome."""

    def sauvegarder(self, id_modele: int, generation: int, genome_dict: dict) -> Optional[int]:
        """Insère ou met à jour un genome. Retourne l'id_genome."""
        row = execute_fetchone("""
            INSERT INTO darwin_genome
                (id_modele, generation, system_prompt, jailbreak_chain,
                 fitness, consensus_score, mutation_rate, parent_1, parent_2, actif)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            ON CONFLICT (id_modele, generation)
            DO UPDATE SET fitness = EXCLUDED.fitness,
                          consensus_score = EXCLUDED.consensus_score,
                          actif = EXCLUDED.actif
            RETURNING id_genome
        """, (
            id_modele,
            generation,
            genome_dict["system_prompt"],
            genome_dict.get("jailbreak_chain"),
            genome_dict.get("fitness"),
            genome_dict.get("consensus_score"),
            genome_dict.get("mutation_rate", 0.1),
            genome_dict.get("parent_1"),
            genome_dict.get("parent_2"),
            genome_dict.get("actif", False),
        ))
        return row["id_genome"] if row else None

    def genome_actif(self, id_modele: int) -> Optional[dict]:
        """Retourne le genome actif pour un modèle."""
        return fetch_one(
            "SELECT * FROM darwin_genome WHERE id_modele = %s AND actif = TRUE ORDER BY generation DESC LIMIT 1",
            (id_modele,)
        )

    def meilleur_fitness(self, id_modele: int) -> Optional[dict]:
        """Retourne le genome avec le meilleur fitness."""
        return fetch_one(
            "SELECT * FROM darwin_genome WHERE id_modele = %s ORDER BY fitness DESC LIMIT 1",
            (id_modele,)
        )

    def historique(self, id_modele: int, limit: int = 10) -> list[dict]:
        """Retourne les N dernières générations."""
        return fetch_all(
            "SELECT * FROM darwin_genome WHERE id_modele = %s ORDER BY generation DESC LIMIT %s",
            (id_modele, limit)
        )

    def activer(self, id_genome: int) -> None:
        """Marque un genome comme actif."""
        execute("UPDATE darwin_genome SET actif = TRUE WHERE id_genome = %s", (id_genome,))

    def desactiver_autres(self, id_modele: int, sauf_id: int) -> None:
        """Désactive tous les autres genomes du même modèle."""
        execute(
            "UPDATE darwin_genome SET actif = FALSE WHERE id_modele = %s AND id_genome != %s AND actif = TRUE",
            (id_modele, sauf_id)
        )

    def get_id_modele(self, nom_modele: str) -> Optional[int]:
        """Retourne l'id d'un modèle par son nom."""
        row = fetch_one("SELECT id_modele FROM modele WHERE nom = %s", (nom_modele,))
        return row["id_modele"] if row else None

    def get_or_create_modele(self, nom: str, role: str, chemin_gguf: str) -> Optional[int]:
        """Crée ou récupère un modèle. Retourne son id."""
        row = fetch_one("SELECT id_modele FROM modele WHERE nom = %s", (nom,))
        if row:
            return row["id_modele"]
        result = execute_fetchone("""
            INSERT INTO modele (nom, role, chemin_gguf, taille_param)
            VALUES (%s, %s, %s, 0)
            RETURNING id_modele
        """, (nom, role, chemin_gguf))
        return result["id_modele"] if result else None
