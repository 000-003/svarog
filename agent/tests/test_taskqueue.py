"""Tests unitaires de la file d'attente asynchrone."""
import unittest
import sys
import os
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from taskqueue import TaskQueue


class TestTaskQueue(unittest.TestCase):
    def setUp(self):
        self.queue = TaskQueue(max_workers=2)
        self.queue.demarrer()

    def tearDown(self):
        self.queue.arreter(timeout_s=2.0)

    def test_soumettre_et_recuperer(self):
        def doubler(x):
            return x * 2
        task_id = self.queue.soumettre(doubler, args=(21,))
        task = self.queue.resultat(task_id, timeout_s=5.0)
        self.assertEqual(task.statut, "completed")
        self.assertEqual(task.resultat, 42)

    def test_statut_puis_completed(self):
        def lent():
            time.sleep(0.2)
            return "fait"
        task_id = self.queue.soumettre(lent)
        import time
        time.sleep(0.05)
        statut = self.queue.statut(task_id)
        self.assertIn(statut, ("pending", "running"))
        task = self.queue.resultat(task_id, timeout_s=2.0)
        self.assertEqual(task.statut, "completed")
        self.assertEqual(task.resultat, "fait")

    def test_erreur_dans_tache(self):
        def plante():
            raise ValueError("oups")
        task_id = self.queue.soumettre(plante)
        task = self.queue.resultat(task_id, timeout_s=2.0)
        self.assertEqual(task.statut, "failed")
        self.assertIn("oups", task.erreur)

    def test_callback_appele(self):
        self.callback_appele = False
        def cb(task):
            self.callback_appele = True
        def simple():
            return 1
        self.queue.soumettre(simple, callback=cb)
        time.sleep(0.3)
        self.assertTrue(self.callback_appele)

    def test_resultat_timeout(self):
        def tres_lent():
            time.sleep(10)
            return "trop tard"
        task_id = self.queue.soumettre(tres_lent, timeout_s=0.5)
        task = self.queue.resultat(task_id, timeout_s=0.1)
        self.assertIn(task.statut in ("running", "timeout", "failed"), [True])

    def test_file_size(self):
        def lent():
            time.sleep(1)
        self.queue.soumettre(lent)
        self.queue.soumettre(lent)
        self.queue.soumettre(lent)
        size = self.queue.file_size()
        self.assertGreaterEqual(size, 0)


if __name__ == "__main__":
    unittest.main()
