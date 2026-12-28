
from pydantic import BaseModel, Field


class TaskCreate(BaseModel):
    title: str = Field(min_length=3, max_length=200)
    description: str = Field(min_length=5, max_length=2000)

    required_capabilities: list[str] = Field(min_length=1)

    max_agents: int = Field(default=3, ge=1, le=3)


class TaskResponse(BaseModel):
    id: str
    title: str
    description: str
    required_capabilities: list[str]
    assigned_agents: list[dict]
    status: str
    result: dict | None

    model_config = {"from_attributes": True}
