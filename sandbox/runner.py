import time
from dataclasses import dataclass

import docker
from docker.errors import ImageNotFound

from sandbox.limits import get_limits


@dataclass
class SandboxResult:
    exit_code: int
    stdout: str
    stderr: str
    timed_out: bool
    duration_seconds: float


def run_in_sandbox(
    command: list[str],
    image: str = "cdc-sandbox:latest",
    workdir: str = "/workspace",
) -> SandboxResult:
    """Exécute une commande dans un conteneur isolé avec limites."""
    limits = get_limits()
    client = docker.from_env()

    start = time.monotonic()
    timed_out = False

    try:
        container = client.containers.run(
            image=image,
            command=command,
            detach=True,
            network_mode="none",
            mem_limit=f"{limits.memory_mb}m",
            nano_cpus=int(limits.cpu * 1_000_000_000),
            working_dir=workdir,
            read_only=True,
            tmpfs={workdir: "rw,size=256m,uid=1000,gid=1000"},
            user="sandbox",
        )
    except ImageNotFound as exc:
        return SandboxResult(
            exit_code=-1,
            stdout="",
            stderr=f"Image not found: {image} ({exc})",
            timed_out=False,
            duration_seconds=0.0,
        )

    try:
        exit_code = container.wait(timeout=limits.timeout_seconds)["StatusCode"]
    except Exception:
        timed_out = True
        container.kill()
        exit_code = -1

    stdout = container.logs(stdout=True, stderr=False).decode("utf-8", errors="replace")
    stderr = container.logs(stdout=False, stderr=True).decode("utf-8", errors="replace")

    container.remove(force=True)

    return SandboxResult(
        exit_code=exit_code,
        stdout=stdout,
        stderr=stderr,
        timed_out=timed_out,
        duration_seconds=time.monotonic() - start,
    )
