"""Stockage des génomes Darwin dans le store local crypté."""
from typing import Optional
from db.store import get_store


class DarwinStore:
    """CRUD pour les génomes Darwin via EncryptedStore."""

    def __init__(self):
        self._store = get_store()

    def sauvegarder(self, id_modele: int, generation: int, genome_dict: dict) -> Optional[int]:
        entry = {
            "id_modele": id_modele,
            "generation": generation,
            "system_prompt": genome_dict["system_prompt"],
            "jailbreak_chain": genome_dict.get("jailbreak_chain"),
            "fitness": genome_dict.get("fitness"),
            "consensus_score": genome_dict.get("consensus_score"),
            "mutation_rate": genome_dict.get("mutation_rate", 0.1),
            "parent_1": genome_dict.get("parent_1"),
            "parent_2": genome_dict.get("parent_2"),
            "actif": genome_dict.get("actif", False),
        }
        return self._store.genome_sauvegarder(id_modele, generation, entry)

    def genome_actif(self, id_modele: int) -> Optional[dict]:
        return self._store.genome_actif(id_modele)

    def meilleur_fitness(self, id_modele: int) -> Optional[dict]:
        return self._store.genome_meilleur_fitness(id_modele)

    def historique(self, id_modele: int, limit: int = 10) -> list[dict]:
        return self._store.genome_historique(id_modele, limit)

    def activer(self, id_genome: int) -> None:
        self._store.genome_activer(id_genome)

    def desactiver_autres(self, id_modele: int, sauf_id: int) -> None:
        self._store.genome_desactiver_autres(id_modele, sauf_id)

    def get_id_modele(self, nom_modele: str) -> Optional[int]:
        return self._store.genome_id_modele(nom_modele)

    def get_or_create_modele(self, nom: str, role: str, chemin_gguf: str) -> Optional[int]:
        return self._store.genome_get_or_create_modele(nom, role, chemin_gguf)
