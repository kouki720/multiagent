from typing import Any

from fastapi import APIRouter, Response, status

from apps.api.deps import (
    get_langfuse_client,
    get_postgres_conn,
    get_redis_client,
)

router = APIRouter()


def _check_postgres() -> bool:
    try:
        with get_postgres_conn() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT 1")
                cur.fetchone()
        return True
    except Exception:
        return False


def _check_redis() -> bool:
    try:
        client = get_redis_client()
        return bool(client.ping())
    except Exception:
        return False


def _check_langfuse() -> bool:
    try:
        client = get_langfuse_client()
        return bool(client.auth_check())
    except Exception:
        return False


@router.get("/health")
def health(response: Response) -> dict[str, Any]:
    checks = {
        "postgres": _check_postgres(),
        "redis": _check_redis(),
        "langfuse": _check_langfuse(),
    }
    all_ok = all(checks.values())
    if not all_ok:
        response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
    return {
        "status": "ok" if all_ok else "degraded",
        "checks": {name: ("ok" if ok else "fail") for name, ok in checks.items()},
    }
