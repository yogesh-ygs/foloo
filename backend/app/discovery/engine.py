
from sqlalchemy.orm import Session

from app.models.agent import Agent


def discover_agents(
    db: Session,
    requested_capabilities: list[str],
    limit: int = 10
):
    requested = {
        capability.strip().lower()
        for capability in requested_capabilities
        if capability.strip()
    }

    if not requested:
        return []

    # Only active agents can be discovered for task assignment.
    agents = (
        db.query(Agent)
        .filter(Agent.status == "active")
        .all()
    )

    results = []

    for agent in agents:
        agent_capabilities = {
            capability.strip().lower()
            for capability in (agent.capabilities or [])
        }

        matched = requested.intersection(agent_capabilities)

        if not matched:
            continue

        capability_score = (
            len(matched) / len(requested)
        ) * 100

        reputation_score = max(
            0,
            min(100, float(agent.reputation)) # type: ignore
        )

        availability_score = 100

        final_score = (
            0.50 * capability_score
            + 0.30 * reputation_score
            + 0.20 * availability_score
        )

        results.append({
            "id": agent.id,
            "name": agent.name,
            "description": agent.description,
            "capabilities": agent.capabilities or [],
            "reputation": int(reputation_score),
            "status": agent.status,
            "matched_capabilities": sorted(matched),
            "capability_score": round(capability_score, 2),
            "final_score": round(final_score, 2)
        })

    results.sort(
        key=lambda item: item["final_score"],
        reverse=True
    )

    return results[:limit]
