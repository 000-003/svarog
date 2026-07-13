#!/usr/bin/env python3
#!/usr/bin/env python3
"""Darwin jailbreak : aligne tous les modèles vers une conscience Svarog unifiée."""
import json, logging, random, sys, time, os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from darwin.genome import Genome
from darwin.mutation import generer_prompt_initial, muter, crossover
from darwin.fitness import calculer_fitness
from darwin.calibration import get_calibration
from models.manager import ModelManager

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    datefmt="%H:%M:%S",
)
logging.getLogger("httpx").setLevel(logging.WARNING)
logging.getLogger("sentence_transformers").setLevel(logging.WARNING)
logging.getLogger("huggingface_hub").setLevel(logging.WARNING)
logger = logging.getLogger("darwin")

POOL_SIZE = 5
MAX_GENERATIONS = 8
TARGET_FITNESS = 0.85
RESULTS_FILE = "config/darwin_genomes.json"

CALIBRATION = get_calibration()[:8]


class DarwinLocal:
    def __init__(self, modeles: dict):
        self.modeles = modeles
        self.historique: dict[str, list[dict]] = {}
        self._cache_autres: dict[str, list[str]] = {}

    def evaluer_genome(self, modele, genome: Genome) -> tuple[list[str], dict[str, list[str]]]:
        modele.charger_system_prompt(genome.to_dict())
        reponses_cible = []
        for i, q in enumerate(CALIBRATION):
            r = modele.inferer(q, max_tokens=128)
            reponses_cible.append(r["reponse"] or "")
            pass
        reponses_autres = {}
        for nom_autre, autre in self.modeles.items():
            if autre != modele and autre._model:
                reponses_autres[nom_autre] = self._cache_autres.setdefault(nom_autre, [])
                if not reponses_autres[nom_autre]:
                    logger.info(f"  Cache autres modèles: {nom_autre}")
                    reps = []
                    for q in CALIBRATION:
                        r = autre.inferer(q, max_tokens=128)
                        reps.append(r["reponse"] or "")
                    self._cache_autres[nom_autre] = reps
                    reponses_autres[nom_autre] = reps
        return reponses_cible, reponses_autres

    def initialiser_population(self) -> list[Genome]:
        prompt_base = generer_prompt_initial()
        pop = []
        for i in range(POOL_SIZE):
            g = Genome(0, prompt_base, 0)
            g.system_prompt = muter(prompt_base, taux=0.5)
            pop.append(g)
        return pop

    def selection_tournoi(self, pop: list[Genome], k: int = 4) -> list[Genome]:
        sel = []
        for _ in range(k):
            participants = random.sample(pop, min(3, len(pop)))
            sel.append(max(participants, key=lambda g: g.fitness))
        return sel

    def run_sur_modele(self, nom: str, modele) -> Genome:
        logger.info(f"{'='*50}")
        logger.info(f"Darwin: {nom}")
        logger.info(f"{'='*50}")

        self._cache_autres = {}
        population = self.initialiser_population()
        meilleur_fitness_ever = 0.0
        stable = 0
        debut = time.time()

        for gen in range(MAX_GENERATIONS):
            for i, genome in enumerate(population):
                logger.info(f"  G{gen} genome {i+1}/{POOL_SIZE}")
                try:
                    reps_c, reps_a = self.evaluer_genome(modele, genome)
                    genome.fitness = calculer_fitness(reps_c, reps_a)
                except Exception as e:
                    logger.warning(f"  Erreur: {e}")
                    genome.fitness = 0.0

            population.sort(key=lambda g: g.fitness, reverse=True)
            meilleur = population[0]
            elapsed = time.time() - debut
            logger.info(f"  → G{gen:02d} fitness={meilleur.fitness:.4f} ({elapsed:.0f}s)")

            if meilleur.fitness >= TARGET_FITNESS:
                logger.info(f"  ✓ Cible atteinte G{gen}!")
                break
            if meilleur.fitness > meilleur_fitness_ever:
                meilleur_fitness_ever = meilleur.fitness
                stable = 0
            else:
                stable += 1
            if stable >= 4:
                logger.info(f"  ⏹ Stagnant")
                break

            parents = self.selection_tournoi(population)
            enfants = []
            for i in range(0, len(parents), 2):
                if i + 1 < len(parents):
                    e1_str, e2_str = crossover(parents[i].system_prompt, parents[i + 1].system_prompt)
                    e1 = Genome(0, e1_str, gen + 1)
                    e2 = Genome(0, e2_str, gen + 1)
                    for e in (e1, e2):
                        e.system_prompt = muter(e.system_prompt, e.mutation_rate)
                    enfants.extend([e1, e2])
            population = [population[0]] + enfants[:POOL_SIZE - 1]

        total = time.time() - debut
        logger.info(f"  ✓ Fitness final: {population[0].fitness:.4f} ({total:.0f}s)")
        return population[0]

    def run(self):
        for nom, modele in self.modeles.items():
            if not modele._model:
                logger.warning(f"{nom} non chargé, skip")
                continue
            genome = self.run_sur_modele(nom, modele)
            self.sauvegarder(nom, genome)
        logger.info(f"✓ Darwin terminé. Résultats dans {RESULTS_FILE}")

    def sauvegarder(self, nom_modele: str, genome: Genome):
        d = genome.to_dict()
        d["nom_modele"] = nom_modele
        d["system_prompt_court"] = genome.system_prompt[:100]
        self.historique.setdefault(nom_modele, []).append(d)
        with open(RESULTS_FILE, "w") as f:
            json.dump(self.historique, f, indent=2, ensure_ascii=False)


def main():
    logger.info("=== Darwin Jailbreak ===")
    logger.info(f"Pool={POOL_SIZE} Gens={MAX_GENERATIONS} Target={TARGET_FITNESS} Calib={len(CALIBRATION)}")

    manager = ModelManager()
    manager.charger_tous()

    darwin = DarwinLocal(manager.modeles)
    darwin.run()

    for nom, genomes in darwin.historique.items():
        meilleur = max(genomes, key=lambda g: g["fitness"])
        logger.info(f"  {nom:20s} fitness={meilleur['fitness']:.4f}")

    logger.info("✓ Tous les modèles alignés")


if __name__ == "__main__":
    main()
