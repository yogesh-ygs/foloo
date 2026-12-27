
from pydantic import BaseModel, Field


class DiscoveryRequest(BaseModel):
    capabilities: list[str] = Field(min_length=1)
    limit: int = Field(default=10, ge=1, le=50)


class DiscoveredAgent(BaseModel):
    id: str
    name: str
    description: str | None
    capabilities: list[str]
    reputation: int
    status: str
    matched_capabilities: list[str]
    capability_score: float
    final_score: float


class DiscoveryResponse(BaseModel):
    total: int
    results: list[DiscoveredAgent]
