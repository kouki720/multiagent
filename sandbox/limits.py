from dataclasses import dataclass

from config.settings import get_settings


@dataclass(frozen=True)
class SandboxLimits:
    cpu: float
    memory_mb: int
    timeout_seconds: int


def get_limits() -> SandboxLimits:
    """Limites par défaut, dérivées des settings."""
    s = get_settings()
    return SandboxLimits(
        cpu=1.0,
        memory_mb=512,
        timeout_seconds=s.max_time_per_task_seconds,
    )
