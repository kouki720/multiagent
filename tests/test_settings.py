import pytest
from pydantic import ValidationError

from config.settings import Settings


def test_settings_loads_llm_fields(fake_settings: Settings) -> None:
    assert fake_settings.llm_provider == "nvidia"
    assert fake_settings.llm_model == "nvidia/nemotron-3.5-lightning-30b-a3b"
    assert fake_settings.llm_api_key == "nvapi-test-fake"


def test_settings_fails_without_api_key(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("LLM_API_KEY", raising=False)
    with pytest.raises(ValidationError) as exc:
        Settings(_env_file=None)  # type: ignore[call-arg]
    assert "llm_api_key" in str(exc.value)


def test_log_level_is_validated(fake_settings: Settings) -> None:
    assert fake_settings.log_level in {"DEBUG", "INFO", "WARNING", "ERROR"}
