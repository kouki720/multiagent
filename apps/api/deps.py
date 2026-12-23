from typing import Any

import psycopg
import redis
from langfuse import Langfuse

from config.settings import get_settings


def get_postgres_conn() -> psycopg.Connection[Any]:
    """Ouvre une connexion Postgres."""
    s = get_settings()
    return psycopg.connect(
        host=s.postgres_host,
        port=s.postgres_port,
        dbname=s.postgres_db,
        user=s.postgres_user,
        password=s.postgres_password,
    )


def get_redis_client() -> redis.Redis:
    """Crée un client Redis."""
    s = get_settings()
    return redis.Redis(
        host=s.redis_host,
        port=s.redis_port,
        password=s.redis_password,
        decode_responses=True,
    )


def get_langfuse_client() -> Langfuse:
    """Crée un client Langfuse."""
    s = get_settings()
    return Langfuse(
        public_key=s.langfuse_public_key,
        secret_key=s.langfuse_secret_key,
        host=s.langfuse_host,
    )
