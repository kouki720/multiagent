from types import SimpleNamespace

from config.llm import _extract_usage, get_llm
from config.settings import Settings


def test_get_llm_uses_settings(fake_settings: Settings, monkeypatch) -> None:
    # On injecte les settings factices dans le module llm
    import config.llm as llm_module

    monkeypatch.setattr(llm_module, "settings", fake_settings)
    llm = get_llm()
    assert llm.model_name == "nvidia/nemotron-3.5-lightning-30b-a3b"


def test_extract_usage_from_metadata() -> None:
    response = SimpleNamespace(
        usage_metadata={"input_tokens": 10, "output_tokens": 5, "total_tokens": 15}
    )
    usage = _extract_usage(response)
    assert usage == {"input_tokens": 10, "output_tokens": 5, "total_tokens": 15}


def test_extract_usage_missing_metadata() -> None:
    response = SimpleNamespace()
    usage = _extract_usage(response)
    assert usage == {"input_tokens": 0, "output_tokens": 0, "total_tokens": 0}
