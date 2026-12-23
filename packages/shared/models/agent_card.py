from pydantic import BaseModel, Field


class AgentCard(BaseModel):
    name: str
    description: str = ""
    skills: list[str] = Field(default_factory=list)
    url: str
    auth_required: bool = True
