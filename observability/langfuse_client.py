from functools import lru_cache

from langfuse import Langfuse

from config.settings import get_settings


@lru_cache
def get_langfuse() -> Langfuse:
    """Retourne une instance unique du client Langfuse."""
    s = get_settings()
    return Langfuse(
        public_key=s.langfuse_public_key,
        secret_key=s.langfuse_secret_key,
        host=s.langfuse_host,
    )
