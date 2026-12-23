from enum import StrEnum

from pydantic import BaseModel, Field

from packages.shared.ids import new_id


class TaskStatus(StrEnum):
    SUBMITTED = "submitted"
    WORKING = "working"
    INPUT_REQUIRED = "input-required"
    COMPLETED = "completed"
    FAILED = "failed"


class Task(BaseModel):
    id: str = Field(default_factory=lambda: new_id("tsk"))
    title: str
    description: str = ""
    acceptance_criteria: list[str] = Field(default_factory=list)
    status: TaskStatus = TaskStatus.SUBMITTED
    issue_number: int | None = None
