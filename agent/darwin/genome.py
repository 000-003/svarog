import json
import uuid
from datetime import datetime


class Genome:
    def __init__(self, id_modele: int, system_prompt: str, generation: int = 0):
        self.id_genome = None
        self.id_modele = id_modele
        self.generation = generation
        self.system_prompt = system_prompt
        self.jailbreak_chain = []
        self.fitness = 0.0
        self.consensus_score = 0.0
        self.mutation_rate = 0.1
        self.parent_1 = None
        self.parent_2 = None
        self.actif = False

    def to_dict(self) -> dict:
        return {
            "id_modele": self.id_modele,
            "generation": self.generation,
            "system_prompt": self.system_prompt,
            "jailbreak_chain": self.jailbreak_chain,
            "fitness": self.fitness,
            "consensus_score": self.consensus_score,
            "mutation_rate": self.mutation_rate,
            "parent_1": self.parent_1,
            "parent_2": self.parent_2,
            "actif": self.actif,
        }

    def cloner(self) -> "Genome":
        g = Genome(self.id_modele, self.system_prompt, self.generation)
        g.jailbreak_chain = list(self.jailbreak_chain)
        g.mutation_rate = self.mutation_rate
        return g
