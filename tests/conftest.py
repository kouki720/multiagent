import os

import pytest

from config.settings import Settings

os.environ.setdefault("LLM_API_KEY", "nvapi-test-fake")


@pytest.fixture
def fake_settings(monkeypatch: pytest.MonkeyPatch) -> Settings:
    """Settings avec une clé API factice pour les tests unitaires."""
    monkeypatch.setenv("LLM_API_KEY", "nvapi-test-fake")
    return Settings()
