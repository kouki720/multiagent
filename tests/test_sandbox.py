from unittest.mock import MagicMock, patch

from sandbox.limits import SandboxLimits, get_limits
from sandbox.runner import SandboxResult, run_in_sandbox


def test_limits_defaults() -> None:
    limits = get_limits()
    assert isinstance(limits, SandboxLimits)
    assert limits.cpu == 1.0
    assert limits.memory_mb == 512
    assert limits.timeout_seconds > 0


def test_run_in_sandbox_image_not_found() -> None:
    from docker.errors import ImageNotFound

    fake_client = MagicMock()
    fake_client.containers.run.side_effect = ImageNotFound("no image")

    with patch("sandbox.runner.docker.from_env", return_value=fake_client):
        result = run_in_sandbox(["echo", "hi"], image="does-not-exist")

    assert isinstance(result, SandboxResult)
    assert result.exit_code == -1
    assert "Image not found" in result.stderr


def test_run_in_sandbox_timeout() -> None:
    fake_container = MagicMock()
    fake_container.wait.side_effect = Exception("timeout")
    fake_container.logs.return_value = b""

    fake_client = MagicMock()
    fake_client.containers.run.return_value = fake_container

    with patch("sandbox.runner.docker.from_env", return_value=fake_client):
        result = run_in_sandbox(["sleep", "999"])

    assert result.timed_out is True
    assert result.exit_code == -1
    fake_container.kill.assert_called_once()
