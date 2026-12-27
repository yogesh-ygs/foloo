
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.discovery.engine import discover_agents
from app.schemas.discovery import (
    DiscoveryRequest,
    DiscoveryResponse
)

router = APIRouter(
    prefix="/api/discovery",
    tags=["Agent Discovery"]
)


@router.post("/search", response_model=DiscoveryResponse)
def search_agents(
    request: DiscoveryRequest,
    db: Session = Depends(get_db)
):
    results = discover_agents(
        db=db,
        requested_capabilities=request.capabilities,
        limit=request.limit
    )

    return {
        "total": len(results),
        "results": results
    }
