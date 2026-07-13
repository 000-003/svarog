import unittest
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from router import Router


class TestRouter(unittest.TestCase):
    def setUp(self):
        self.router = Router()

    def test_code(self):
        self.assertEqual(self.router.router("Écris une fonction Python"), "code")
        self.assertEqual(self.router.router("Refactore ce code"), "code")

    def test_reasoning(self):
        self.assertEqual(self.router.router("Pourquoi le ciel est bleu ?"), "reasoning")
        self.assertEqual(self.router.router("Explique le principe de relativité"), "reasoning")

    def test_file_op(self):
        self.assertEqual(self.router.router("Lis le fichier config.json"), "file_op")
        self.assertEqual(self.router.router("Modifie le fichier main.py"), "file_op")

    def test_search(self):
        self.assertEqual(self.router.router("Cherche tous les fichiers .py"), "search")

    def test_planning(self):
        self.assertEqual(self.router.router("Planifie l'architecture du projet"), "planning")

    def test_general(self):
        self.assertEqual(self.router.router("Bonjour, comment ça va ?"), "general")


class TestModelSelection(unittest.TestCase):
    def setUp(self):
        self.router = Router()

    def test_code_modeles(self):
        self.assertIn("deepseek-coder", self.router.selectionner_modeles("code"))

    def test_reasoning_modeles(self):
        self.assertIn("phi3-mini", self.router.selectionner_modeles("reasoning"))


if __name__ == "__main__":
    unittest.main()
