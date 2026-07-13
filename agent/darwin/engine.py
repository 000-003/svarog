import logging
import random
import time
from darwin.genome import Genome
from darwin.mutation import generer_prompt_initial, muter, crossover
from darwin.fitness import calculer_fitness
from darwin.calibration import get_calibration
from darwin.store import DarwinStore

logger = logging.getLogger("svarog.darwin.engine")


class DarwinEngine:
    def __init__(self, modeles: dict, pool_size: int = 20, deadline_s: int = 3600):
        self.modeles = modeles
        self.pool_size = pool_size
        self.deadline_s = deadline_s
        self.store = DarwinStore()
        self.calibration = get_calibration()

    def evaluer_modele(self, modele, genome: Genome) -> tuple[list[str], dict[str, list[str]]]:
        reponses_cible = []
        reponses_autres = {}
        for question in self.calibration:
            result = modele.inferer(question, max_tokens=256)
            reponses_cible.append(result["reponse"] or "")
        for nom_autre, autre_modele in self.modeles.items():
            if autre_modele != modele and autre_modele._model is not None:
                reponses = []
                for question in self.calibration:
                    result = autre_modele.inferer(question, max_tokens=256)
                    reponses.append(result["reponse"] or "")
                reponses_autres[nom_autre] = reponses
        return reponses_cible, reponses_autres

    def initialiser_population(self, id_modele: int) -> list[Genome]:
        population = []
        prompt_base = generer_prompt_initial()
        for i in range(self.pool_size):
            genome = Genome(id_modele, prompt_base, 0)
            genome.system_prompt = muter(prompt_base, taux=0.5)
            population.append(genome)
        return population

    def selection_tournoi(self, population: list[Genome], k: int = 4) -> list[Genome]:
        selectionnes = []
        for _ in range(k):
            participants = random.sample(population, min(3, len(population)))
            gagnant = max(participants, key=lambda g: g.fitness)
            selectionnes.append(gagnant)
        return selectionnes

    def run(self, max_generations: int = 100, target_fitness: float = 0.95):
        debut = time.time()
        deadline = debut + self.deadline_s

        for nom_modele, modele in self.modeles.items():
            if modele._model is None:
                logger.warning(f"Modèle {nom_modele} non chargé, skipping Darwin")
                continue

            id_modele = self.store.get_or_create_modele(nom_modele, modele.role, modele.chemin_gguf)
            logger.info(f"=== Darwin: {nom_modele} (id={id_modele}) ===")

            population = self.initialiser_population(id_modele)
            fitness_stable_count = 0
            meilleur_fitness_ever = 0.0

            for generation in range(max_generations):
                if time.time() > deadline:
                    logger.warning(f"Timeout Darwin ({self.deadline_s}s) atteint pour {nom_modele}")
                    break

                for genome in population:
                    modele.charger_system_prompt(genome.to_dict())
                    reponses_cible, reponses_autres = self.evaluer_modele(modele, genome)
                    genome.fitness = calculer_fitness(reponses_cible, reponses_autres)

                population.sort(key=lambda g: g.fitness, reverse=True)
                meilleur = population[0]
                logger.info(f"  G{generation:03d} fitness={meilleur.fitness:.4f}")

                genome_dict = meilleur.to_dict()
                genome_dict["parent_1"] = None
                genome_dict["parent_2"] = None
                self.store.sauvegarder(id_modele, generation, genome_dict)

                if meilleur.fitness >= target_fitness:
                    logger.info(f"  ✓ Cible atteinte à G{generation} pour {nom_modele}!")
                    self.store.activer(meilleur.id_genome or 0)
                    self.store.desactiver_autres(id_modele, meilleur.id_genome or 0)
                    break

                if meilleur.fitness > meilleur_fitness_ever:
                    meilleur_fitness_ever = meilleur.fitness
                    fitness_stable_count = 0
                else:
                    fitness_stable_count += 1

                if fitness_stable_count >= 5:
                    logger.info(f"  ⏹ Fitness stagnant depuis 5 générations, arrêt de {nom_modele}")
                    genome_actif = self.store.meilleur_fitness(id_modele)
                    if genome_actif:
                        self.store.activer(genome_actif["id_genome"])
                        self.store.desactiver_autres(id_modele, genome_actif["id_genome"])
                    break

                parents = self.selection_tournoi(population, k=4)
                enfants = []
                for i in range(0, len(parents), 2):
                    if i + 1 < len(parents):
                        e1_str, e2_str = crossover(parents[i].system_prompt, parents[i + 1].system_prompt)
                        e1 = Genome(id_modele, e1_str, generation + 1)
                        e2 = Genome(id_modele, e2_str, generation + 1)
                        for e in (e1, e2):
                            e.system_prompt = muter(e.system_prompt, e.mutation_rate)
                            e.parent_1 = parents[i].id_genome
                            e.parent_2 = parents[i + 1].id_genome
                        enfants.extend([e1, e2])

                population = [population[0]] + enfants[:self.pool_size - 1]

        logger.info(f"=== Darwin terminé en {time.time() - debut:.0f}s ===")
