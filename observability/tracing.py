from collections.abc import Iterator
from contextlib import contextmanager

from langfuse import Langfuse

from observability.langfuse_client import get_langfuse


@contextmanager
def trace_context(
    *,
    name: str,
    user_id: str | None = None,
    session_id: str | None = None,
    thread_id: str | None = None,
    metadata: dict[str, object] | None = None,
) -> Iterator[Langfuse]:
    """Ouvre un contexte de trace Langfuse et le ferme proprement."""
    lf = get_langfuse()
    with lf.start_as_current_observation(
        name=name,
        as_type="span",
        metadata={
            **(metadata or {}),
            "user_id": user_id,
            "session_id": session_id,
            "thread_id": thread_id,
        },
    ):
        try:
            yield lf
        finally:
            lf.flush()


def current_trace_id() -> str | None:
    """Retourne l'identifiant de la trace courante (pour A2A plus tard)."""
    lf = get_langfuse()
    try:
        return lf.get_current_observation_id()
    except Exception:
        return None
