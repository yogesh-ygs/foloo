
from pydantic import BaseModel, Field
from typing import Literal


class AgentCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    description: str = Field(default="", max_length=500)

    owner_id: str = Field(min_length=1, max_length=100)
    owner_name: str = Field(min_length=1, max_length=100)

    capabilities: list[str] = Field(default_factory=list)
    permissions: list[str] = Field(default_factory=list)


class AgentResponse(BaseModel):
    id: str
    name: str
    description: str | None
    owner_id: str
    owner_name: str
    capabilities: list[str]
    permissions: list[str]
    status: str
    reputation: str

    model_config = {"from_attributes": True}


class AgentStatusUpdate(BaseModel):
    status: Literal["active", "inactive", "suspended"]
