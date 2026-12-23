from typing import Any

from pydantic import BaseModel, Field

from packages.shared.ids import new_id
from packages.shared.models.task import TaskStatus


class A2AMessage(BaseModel):
    id: str = Field(default_factory=lambda: new_id("msg"))
    task_id: str
    sender: str
    recipient: str
    status: TaskStatus
    payload: dict[str, Any] = Field(default_factory=dict)
    trace_id: str | None = None
