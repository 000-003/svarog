"""Système de hooks : events déclenchés avant/après chaque action."""
from __future__ import annotations
import logging
from typing import Callable, Optional

logger = logging.getLogger("svarog.hooks")

HOOK_EVENTS = [
    "pre_bash", "post_bash", "pre_web", "post_web",
    "pre_model", "post_model", "pre_edit", "post_edit",
    "on_error", "on_retry", "on_session_start", "on_session_end",
]


class HookRegistry:
    def __init__(self):
        self._hooks: dict[str, list[Callable]] = {ev: [] for ev in HOOK_EVENTS}

    def register(self, event: str, fn: Callable) -> None:
        if event not in self._hooks:
            raise ValueError(f"Event inconnu: {event}. Disponibles: {HOOK_EVENTS}")
        self._hooks[event].append(fn)
        logger.debug(f"Hook enregistré: {event}")

    def unregister(self, event: str, fn: Callable) -> None:
        if event in self._hooks and fn in self._hooks[event]:
            self._hooks[event].remove(fn)

    def trigger(self, event: str, context: dict) -> dict:
        result = {"continue": True, "modify": None, "context": context}
        if event not in self._hooks:
            return result
        for fn in self._hooks[event]:
            try:
                r = fn(context)
                if r is not None:
                    if isinstance(r, dict):
                        result.update(r)
                    else:
                        result["continue"] = bool(r)
            except Exception as e:
                logger.error(f"Hook {event} failed: {e}")
        return result

    def list(self) -> list[dict]:
        return [{"event": ev, "hooks": len(fns)} for ev, fns in self._hooks.items() if fns]


hooks = HookRegistry()
