"""Système de sub-agents : exécution parallèle de tâches."""
from __future__ import annotations
import os, sys, time, uuid, logging, threading
from typing import Optional, Callable
from dataclasses import dataclass, field
from concurrent.futures import ThreadPoolExecutor, Future
from queue import Queue

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from orchestrator import Orchestrator
from memory import Memory
from models.manager import ModelManager

logger = logging.getLogger("svarog.agent_runtime")

AGENT_STATUS = ["pending", "running", "completed", "failed", "cancelled"]


@dataclass
class AgentTask:
    id: str = field(default_factory=lambda: f"agent_{uuid.uuid4().hex[:8]}")
    goal: str = ""
    parent_id: Optional[str] = None
    status: str = "pending"
    result: Optional[str] = None
    error: Optional[str] = None
    model: str = "qwen2.5"
    created_at: float = field(default_factory=time.time)
    completed_at: Optional[float] = None
    subtasks: list = field(default_factory=list)

    def to_dict(self) -> dict:
        return {"id": self.id, "goal": self.goal[:100], "status": self.status,
                "model": self.model, "created_at": self.created_at, "completed_at": self.completed_at,
                "parent_id": self.parent_id, "subtasks": len(self.subtasks)}

    def __repr__(self):
        return f"<AgentTask {self.id[:8]} [{self.status}] {self.goal[:50]}>"


class AgentRuntime:
    def __init__(self, model_manager=None, max_workers: int = 4):
        self._pool = ThreadPoolExecutor(max_workers=max_workers)
        self._tasks: dict[str, AgentTask] = {}
        self._futures: dict[str, Future] = {}
        self._model_manager = model_manager
        self._results: Queue = Queue()
        self._lock = threading.Lock()

    def submit(self, goal: str, parent_id: Optional[str] = None, model: str = "qwen2.5") -> AgentTask:
        task = AgentTask(goal=goal, parent_id=parent_id, model=model)
        with self._lock:
            self._tasks[task.id] = task
        task.status = "running"
        fut = self._pool.submit(self._execute, task)
        with self._lock:
            self._futures[task.id] = fut
        logger.info(f"Sub-agent lancé: {task.id[:8]} → {goal[:60]}")
        return task

    def _execute(self, task: AgentTask) -> None:
        try:
            mm = self._model_manager
            if mm is None:
                mm = ModelManager()
                mm.charger_tous()

            mem = Memory(mm.embedder)
            mem.init_session()

            config = {"max_parallel_models": 1, "allowed_dirs": [os.path.expanduser("~"), "/tmp"],
                      "max_file_size_mb": 10, "max_exec_timeout_ms": 60000}
            orch = Orchestrator(mm, mem, config)

            result = orch.traiter(task.goal)
            with self._lock:
                task.result = result
                task.status = "completed"
            logger.info(f"Sub-agent terminé: {task.id[:8]}")
        except Exception as e:
            with self._lock:
                task.error = f"{type(e).__name__}: {e}"
                task.status = "failed"
            logger.error(f"Sub-agent échoué: {task.id[:8]} → {e}")
        finally:
            with self._lock:
                task.completed_at = time.time()
            self._results.put(task)

    def dispatch(self, goals: list[str], parent_id: Optional[str] = None,
                 on_progress: Optional[Callable] = None) -> list[AgentTask]:
        tasks = [self.submit(g, parent_id) for g in goals]
        if on_progress:
            threading.Thread(target=self._watch, args=(tasks, on_progress), daemon=True).start()
        return tasks

    def _watch(self, tasks: list[AgentTask], cb: Callable) -> None:
        remaining = {t.id for t in tasks}
        while remaining:
            try:
                t = self._results.get(timeout=0.5)
                if t.id in remaining:
                    remaining.remove(t.id)
                    cb(t)
            except Exception:
                continue

    def status(self, task_id: str) -> Optional[AgentTask]:
        with self._lock:
            return self._tasks.get(task_id)

    def cancel(self, task_id: str) -> bool:
        with self._lock:
            if task_id in self._futures:
                self._futures[task_id].cancel()
                if task_id in self._tasks:
                    self._tasks[task_id].status = "cancelled"
                return True
        return False

    def list(self, status_filter: Optional[str] = None) -> list[dict]:
        with self._lock:
            tasks = list(self._tasks.values())
        if status_filter:
            tasks = [t for t in tasks if t.status == status_filter]
        return [t.to_dict() for t in sorted(tasks, key=lambda t: t.created_at, reverse=True)]

    def active_count(self) -> int:
        with self._lock:
            return sum(1 for t in self._tasks.values() if t.status == "running")


_runtime: Optional[AgentRuntime] = None
_runtime_lock = threading.Lock()


def get_runtime(model_manager=None) -> AgentRuntime:
    global _runtime
    if _runtime is None:
        with _runtime_lock:
            if _runtime is None:
                _runtime = AgentRuntime(model_manager)
    return _runtime
