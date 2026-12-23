import os

from fastapi.testclient import TestClient

from apps.api.main import app
from apps.api.routes import health as health_module

os.environ.setdefault("LLM_API_KEY", "nvapi-test-fake")

client = TestClient(app)


def test_health_all_ok(monkeypatch) -> None:
    monkeypatch.setattr(health_module, "_check_postgres", lambda: True)
    monkeypatch.setattr(health_module, "_check_redis", lambda: True)
    monkeypatch.setattr(health_module, "_check_langfuse", lambda: True)
    resp = client.get("/health")
    assert resp.status_code == 200
    body = resp.json()
    assert body["status"] == "ok"
    assert body["checks"] == {"postgres": "ok", "redis": "ok", "langfuse": "ok"}


def test_health_degraded(monkeypatch) -> None:
    monkeypatch.setattr(health_module, "_check_postgres", lambda: False)
    monkeypatch.setattr(health_module, "_check_redis", lambda: True)
    monkeypatch.setattr(health_module, "_check_langfuse", lambda: True)
    resp = client.get("/health")
    assert resp.status_code == 503
    body = resp.json()
    assert body["status"] == "degraded"
    assert body["checks"]["postgres"] == "fail"
