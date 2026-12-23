from typing import Any

from langchain_openai import ChatOpenAI
from pydantic import SecretStr

from config.settings import get_settings


def get_llm() -> ChatOpenAI:
    """Crée le client LLM à partir des settings."""
    settings = get_settings()
    return ChatOpenAI(
        model=settings.llm_model,
        api_key=SecretStr(settings.llm_api_key),
        base_url=settings.llm_base_url,
        temperature=0,
    )


def _extract_usage(response: Any) -> dict[str, int]:
    """Extrait les tokens consommés depuis une réponse LangChain."""
    usage = getattr(response, "usage_metadata", None) or {}
    return {
        "input_tokens": int(usage.get("input_tokens", 0)),
        "output_tokens": int(usage.get("output_tokens", 0)),
        "total_tokens": int(usage.get("total_tokens", 0)),
    }


def call_llm(prompt: str) -> tuple[str, dict[str, int]]:
    """Invoque le LLM et retourne (contenu, usage des tokens)."""
    llm = get_llm()
    response = llm.invoke(prompt)
    content = response.content if isinstance(response.content, str) else str(response.content)
    return content, _extract_usage(response)
