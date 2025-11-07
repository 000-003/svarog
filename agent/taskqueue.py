"""File d'attente asynchrone pour tâches longues (inférences, Darwin, snapshots)."""
import threading
import queue
import time
import logging
from typing import Callable, Optional
from uuid import uuid4

logger = logging.getLogger("svarog.taskqueue")


class Task:
    """Tâche asynchrone avec callback et timeout."""

    def __init__(self, fn: Callable, args: tuple = None, kwargs: dict = None,
                 timeout_s: float = 300.0, callback: Optional[Callable] = None):
        self.id: str = str(uuid4())[:8]
        self.fn = fn
        self.args = args or ()
        self.kwargs = kwargs or {}
        self.timeout_s = timeout_s
        self.callback = callback
        self.resultat = None
        self.erreur: Optional[str] = None
        self.statut: str = "pending"
        self.debut: Optional[float] = None
        self.fin: Optional[float] = None

    def __repr__(self) -> str:
        return f"Task({self.id}, {self.fn.__name__}, {self.statut})"


class TaskQueue:
    """File d'attente avec workers parallèles."""

    def __init__(self, max_workers: int = 2):
        self.max_workers: int = max_workers
        self._queue: queue.Queue = queue.Queue()
        self._workers: list[threading.Thread] = []
        self._running: bool = False
        self._resultats: dict[str, Task] = {}

    def demarrer(self) -> None:
        """Lance les workers dans des threads séparés."""
        self._running = True
        for i in range(self.max_workers):
            t = threading.Thread(target=self._boucle_worker, daemon=True, name=f"worker-{i}")
            t.start()
            self._workers.append(t)
        logger.info(f"TaskQueue: {self.max_workers} workers démarrés")

    def arreter(self, timeout_s: float = 5.0) -> None:
        """Arrête proprement les workers."""
        self._running = False
        for _ in self._workers:
            self._queue.put(None)
        for t in self._workers:
            t.join(timeout=timeout_s)
        logger.info("TaskQueue: workers arrêtés")

    def soumettre(self, fn: Callable, args: tuple = None, kwargs: dict = None,
                  timeout_s: float = 300.0, callback: Optional[Callable] = None) -> str:
        """Ajoute une tâche à la file. Retourne son id."""
        task = Task(fn, args, kwargs, timeout_s, callback)
        self._queue.put(task)
        self._resultats[task.id] = task
        logger.debug(f"Tâche soumise: {task}")
        return task.id

    def resultat(self, task_id: str, timeout_s: Optional[float] = None) -> Optional[Task]:
        """Attend et retourne le résultat d'une tâche."""
        task = self._resultats.get(task_id)
        if not task:
            return None
        debut = time.time()
        while task.statut in ("pending", "running"):
            if timeout_s and (time.time() - debut) > timeout_s:
                task.statut = "timeout"
                task.erreur = f"Timeout après {timeout_s}s"
                return task
            time.sleep(0.1)
        return task

    def statut(self, task_id: str) -> Optional[str]:
        """Retourne le statut d'une tâche."""
        task = self._resultats.get(task_id)
        return task.statut if task else None

    def _boucle_worker(self) -> None:
        """Boucle interne du worker : dépile et exécute."""
        while self._running:
            try:
                task = self._queue.get(timeout=1.0)
                if task is None:
                    break
                task.statut = "running"
                task.debut = time.time()
                try:
                    task.resultat = task.fn(*task.args, **task.kwargs)
                    task.statut = "completed"
                except Exception as e:
                    task.statut = "failed"
                    task.erreur = str(e)
                    logger.error(f"Tâche {task.id} échouée: {e}")
                task.fin = time.time()
                if task.callback:
                    try:
                        task.callback(task)
                    except Exception as e:
                        logger.error(f"Callback échoué pour {task.id}: {e}")
            except queue.Empty:
                continue
            except Exception as e:
                logger.error(f"Erreur worker: {e}")

    def file_size(self) -> int:
        """Retourne le nombre de tâches en attente."""
        return self._queue.qsize()


QUEUE_GLOBALE: Optional[TaskQueue] = None


def get_queue(max_workers: int = 2) -> TaskQueue:
    """Retourne la file d'attente globale (singleton)."""
    global QUEUE_GLOBALE
    if QUEUE_GLOBALE is None:
        QUEUE_GLOBALE = TaskQueue(max_workers=max_workers)
        QUEUE_GLOBALE.demarrer()
    return QUEUE_GLOBALE
