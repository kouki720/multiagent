import json
import logging
import sys
from contextvars import ContextVar
from typing import Any

from config.settings import get_settings

_user_id: ContextVar[str | None] = ContextVar("user_id", default=None)
_session_id: ContextVar[str | None] = ContextVar("session_id", default=None)
_thread_id: ContextVar[str | None] = ContextVar("thread_id", default=None)
_trace_id: ContextVar[str | None] = ContextVar("trace_id", default=None)

_CONTEXT_VARS = {
    "user_id": _user_id,
    "session_id": _session_id,
    "thread_id": _thread_id,
    "trace_id": _trace_id,
}


def set_log_context(
    *,
    user_id: str | None = None,
    session_id: str | None = None,
    thread_id: str | None = None,
    trace_id: str | None = None,
) -> None:
    """Définit les identifiants propagés dans les logs du contexte courant."""
    if user_id is not None:
        _user_id.set(user_id)
    if session_id is not None:
        _session_id.set(session_id)
    if thread_id is not None:
        _thread_id.set(thread_id)
    if trace_id is not None:
        _trace_id.set(trace_id)


def clear_log_context() -> None:
    """Réinitialise les identifiants du contexte courant."""
    for var in _CONTEXT_VARS.values():
        var.set(None)


class JsonFormatter(logging.Formatter):
    """Formate chaque log en une ligne JSON."""

    def format(self, record: logging.LogRecord) -> str:
        payload: dict[str, Any] = {
            "time": self.formatTime(record, "%Y-%m-%dT%H:%M:%S"),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
        }
        for name, var in _CONTEXT_VARS.items():
            value = var.get()
            if value is not None:
                payload[name] = value
        if record.exc_info:
            payload["exc_info"] = self.formatException(record.exc_info)
        return json.dumps(payload, ensure_ascii=False)


def setup_logging() -> None:
    """Configure le logger racine en JSON, niveau depuis settings."""
    level = get_settings().log_level
    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(JsonFormatter())
    root = logging.getLogger()
    root.handlers.clear()
    root.addHandler(handler)
    root.setLevel(level)
