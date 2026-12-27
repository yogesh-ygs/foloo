
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.agent import Agent
from app.schemas.agent import AgentCreate, AgentResponse
from app.schemas.agent import AgentCreate, AgentResponse

router = APIRouter(prefix="/api/agents", tags=["Agents"])


@router.post("/register", response_model=AgentResponse, status_code=201)
def register_agent(
    agent_data: AgentCreate,
    db: Session = Depends(get_db)
):
    agent = Agent(**agent_data.model_dump())

    db.add(agent)
    db.commit()
    db.refresh(agent)

    return agent


@router.get("/", response_model=list[AgentResponse])
def list_agents(db: Session = Depends(get_db)):
    return db.query(Agent).all()


@router.get("/{agent_id}", response_model=AgentResponse)
def get_agent(agent_id: str, db: Session = Depends(get_db)):
    agent = db.query(Agent).filter(
        Agent.id == agent_id
    ).first()

    if not agent:
        raise HTTPException(
            status_code=404,
            detail="Agent not found"
        )

    return agent
