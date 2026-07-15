"""Planificateur de tâches récurrentes et sessions background."""
from __future__ import annotations
import os, sys, time, uuid, logging, threading
from typing import Optional, Callable
from dataclasses import dataclass, field

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

logger = logging.getLogger("svarog.scheduler")


@dataclass
class ScheduledTask:
    id: str = field(default_factory=lambda: f"sched_{uuid.uuid4().hex[:8]}")
    name: str = ""
    prompt: str = ""
    interval_sec: int = 3600
    last_run: Optional[float] = None
    next_run: float = field(default_factory=time.time)
    enabled: bool = True
    runs: int = 0
    last_result: Optional[str] = None

    def to_dict(self) -> dict:
        return {"id": self.id, "name": self.name, "prompt": self.prompt[:60],
                "interval": self.interval_sec, "enabled": self.enabled,
                "runs": self.runs, "last_run": self.last_run}


@dataclass
class BackgroundSession:
    id: str = field(default_factory=lambda: f"bg_{uuid.uuid4().hex[:8]}")
    goal: str = ""
    status: str = "running"
    result: Optional[str] = None
    created_at: float = field(default_factory=time.time)
    completed_at: Optional[float] = None

    def to_dict(self) -> dict:
        return {"id": self.id, "goal": self.goal[:60], "status": self.status,
                "created_at": self.created_at, "completed_at": self.completed_at}


class Scheduler:
    def __init__(self, orchestrator=None):
        self._orchestrator = orchestrator
        self._scheduled: dict[str, ScheduledTask] = {}
        self._background: dict[str, BackgroundSession] = {}
        self._running = False
        self._thread: Optional[threading.Thread] = None
        self._lock = threading.Lock()

    def add_scheduled(self, name: str, prompt: str, interval_sec: int = 3600) -> ScheduledTask:
        task = ScheduledTask(name=name, prompt=prompt, interval_sec=interval_sec)
        with self._lock:
            self._scheduled[task.id] = task
        logger.info(f"Tâche planifiée: {name} (toutes les {interval_sec}s)")
        return task

    def remove_scheduled(self, task_id: str) -> bool:
        with self._lock:
            return bool(self._scheduled.pop(task_id, None))

    def list_scheduled(self) -> list[dict]:
        with self._lock:
            return [t.to_dict() for t in self._scheduled.values()]

    def start_bg(self, goal: str) -> BackgroundSession:
        session = BackgroundSession(goal=goal)
        with self._lock:
            self._background[session.id] = session
        threading.Thread(target=self._run_bg, args=(session,), daemon=True).start()
        logger.info(f"Background session: {session.id[:8]} → {goal[:60]}")
        return session

    def _run_bg(self, session: BackgroundSession) -> None:
        try:
            if self._orchestrator:
                result = self._orchestrator.traiter(session.goal)
                session.result = result
                session.status = "completed"
            else:
                session.result = "Aucun orchestrateur"
                session.status = "failed"
        except Exception as e:
            session.result = str(e)
            session.status = "failed"
        finally:
            session.completed_at = time.time()

    def list_bg(self) -> list[dict]:
        with self._lock:
            return [s.to_dict() for s in sorted(self._background.values(),
                    key=lambda s: s.created_at, reverse=True)]

    def start_loop(self) -> None:
        if self._running:
            return
        self._running = True
        self._thread = threading.Thread(target=self._loop, daemon=True)
        self._thread.start()

    def _loop(self) -> None:
        while self._running:
            now = time.time()
            with self._lock:
                tasks = list(self._scheduled.values())
            for task in tasks:
                if task.enabled and now >= task.next_run:
                    logger.info(f"Exécution planifiée: {task.name}")
                    try:
                        if self._orchestrator:
                            task.last_result = self._orchestrator.traiter(task.prompt)
                        task.runs += 1
                    except Exception as e:
                        task.last_result = f"Erreur: {e}"
                        logger.error(f"Planifié échoué: {task.name} → {e}")
                    task.last_run = now
                    task.next_run = now + task.interval_sec
            time.sleep(5)

    def stop(self) -> None:
        self._running = False


_scheduler: Optional[Scheduler] = None
_scheduler_lock = threading.Lock()


def get_scheduler(orchestrator=None) -> Scheduler:
    global _scheduler
    if _scheduler is None:
        with _scheduler_lock:
            if _scheduler is None:
                _scheduler = Scheduler(orchestrator)
    return _scheduler
