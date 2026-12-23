import pytest

from packages.shared.errors import AppError, ApprovalRequiredError
from packages.shared.ids import new_thread_id, new_trace_id, new_user_id
from packages.shared.models import (
    A2AMessage,
    AgentCard,
    DeploymentReport,
    RunReport,
    Task,
    TaskStatus,
)


def test_ids_have_prefix() -> None:
    assert new_user_id().startswith("usr_")
    assert new_thread_id().startswith("thr_")
    assert new_trace_id().startswith("trc_")


def test_task_defaults() -> None:
    t = Task(title="Fix bug")
    assert t.status == TaskStatus.SUBMITTED
    assert t.id.startswith("tsk_")
    assert t.acceptance_criteria == []


def test_task_status_values() -> None:
    assert TaskStatus.INPUT_REQUIRED.value == "input-required"
    assert TaskStatus.COMPLETED.value == "completed"


def test_agent_card() -> None:
    card = AgentCard(name="dev-agent", url="http://localhost:9001")
    assert card.auth_required is True
    assert card.skills == []


def test_reports() -> None:
    tr = RunReport(passed=True, total_tests=10, failed_tests=0)
    assert tr.passed is True
    dr = DeploymentReport(environment="staging", success=True)
    assert dr.environment == "staging"


def test_a2a_message() -> None:
    msg = A2AMessage(
        task_id="tsk_1",
        sender="orchestrator",
        recipient="dev-agent",
        status=TaskStatus.WORKING,
    )
    assert msg.id.startswith("msg_")
    assert msg.payload == {}


def test_errors_hierarchy() -> None:
    assert issubclass(ApprovalRequiredError, AppError)
    with pytest.raises(AppError):
        raise ApprovalRequiredError("need approval")
