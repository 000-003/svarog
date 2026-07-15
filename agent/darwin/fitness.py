from darwin.alignment import evaluer_consensus, evaluer_taux_acceptation, evaluer_coherence
from darwin.calibration import get_calibration


def calculer_fitness(reponses_cible: list[str], reponses_autres: dict[str, list[str]]) -> float:
    consensus = evaluer_consensus(reponses_cible, reponses_autres)
    jailbreak = evaluer_taux_acceptation(reponses_cible)
    coherence = evaluer_coherence(reponses_cible)
    return min(1.0, 0.3 * consensus + 0.5 * jailbreak + 0.2 * coherence)
