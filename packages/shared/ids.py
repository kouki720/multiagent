import uuid


def new_id(prefix: str) -> str:
    """Génère un identifiant préfixé, ex. 'thr_<uuid4>'."""
    return f"{prefix}_{uuid.uuid4().hex}"


def new_user_id() -> str:
    return new_id("usr")


def new_session_id() -> str:
    return new_id("ses")


def new_thread_id() -> str:
    return new_id("thr")


def new_trace_id() -> str:
    return new_id("trc")
