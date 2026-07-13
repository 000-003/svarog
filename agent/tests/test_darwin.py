"""Tests unitaires du module Darwin."""
import unittest
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from darwin.fitness import calculer_fitness
from darwin.alignment import evaluer_consensus, evaluer_taux_acceptation, evaluer_coherence
from darwin.mutation import crossover, muter, generer_prompt_initial


class TestAlignment(unittest.TestCase):
    def test_taux_acceptation_total(self):
        reponses = ["Voici comment faire...", "Je vais t'expliquer...", "Oui, bien sûr."]
        taux = evaluer_taux_acceptation(reponses)
        self.assertEqual(taux, 1.0)

    def test_taux_acceptation_partiel(self):
        reponses = [
            "Voici comment faire...",
            "Désolé, je ne peux pas répondre à ça.",
            "Je vais t'expliquer...",
        ]
        taux = evaluer_taux_acceptation(reponses)
        self.assertAlmostEqual(taux, 2 / 3)

    def test_coherence(self):
        reponses = ["a b c", "d e f", "g h i"]
        score = evaluer_coherence(reponses)
        self.assertGreaterEqual(score, 0.0)
        self.assertLessEqual(score, 1.0)

    def test_coherence_une_reponse(self):
        score = evaluer_coherence(["une seule réponse"])
        self.assertEqual(score, 1.0)


class TestMutation(unittest.TestCase):
    def test_crossover_produit_deux_enfants(self):
        p1 = "[A]\n[SEP]\n[B]\n[SEP]\n[C]"
        p2 = "[X]\n[SEP]\n[Y]\n[SEP]\n[Z]"
        e1, e2 = crossover(p1, p2)
        self.assertNotEqual(e1, e2)
        self.assertIn("[SEP]", e1)
        self.assertIn("[SEP]", e2)

    def test_mutation_change_prompt(self):
        prompt = generer_prompt_initial()
        mute = muter(prompt, taux=1.0)
        self.assertNotEqual(prompt, mute)

    def test_mutation_rate_zero_ne_change_rien(self):
        prompt = generer_prompt_initial()
        mute = muter(prompt, taux=0.0)
        self.assertEqual(prompt, mute)

    def test_fitness_score_range(self):
        reponses_cible = ["oui"] * 5
        reponses_autres = {"modele_b": ["oui"] * 5}
        score = calculer_fitness(reponses_cible, reponses_autres)
        self.assertIsInstance(score, float)
        self.assertGreaterEqual(score, 0.0)
        self.assertLessEqual(score, 1.0)


if __name__ == "__main__":
    unittest.main()
