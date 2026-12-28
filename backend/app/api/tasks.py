
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.task import Task
from app.schemas.task import TaskCreate, TaskResponse
from app.discovery.engine import discover_agents
from app.orchestrator.engine import execute_task

router = APIRouter(
    prefix="/api/tasks",
    tags=["Task Orchestration"]
)


@router.post("/", response_model=TaskResponse, status_code=201)
def create_task(
    request: TaskCreate,
    db: Session = Depends(get_db)
):
    # Discover suitable agents
    discovered = discover_agents(
        db=db,
        requested_capabilities=request.required_capabilities,
        limit=request.max_agents
    )

    # Store selected agent information
    assignments = [
        {
            "agent_id": agent["id"],
            "agent_name": agent["name"],
            "score": agent["final_score"],
            "role": "collaborator"
        }
        for agent in discovered
    ]

    task = Task(
        title=request.title,
        description=request.description,
        required_capabilities=request.required_capabilities,
        assigned_agents=assignments,
        status="assigned" if assignments else "unassigned"
    )

    db.add(task)
    db.commit()
    db.refresh(task)

    return task


@router.get("/", response_model=list[TaskResponse])
def list_tasks(db: Session = Depends(get_db)):
    return db.query(Task).order_by(Task.created_at.desc()).all()


@router.get("/{task_id}", response_model=TaskResponse)
def get_task(task_id: str, db: Session = Depends(get_db)):
    task = db.query(Task).filter(Task.id == task_id).first()

    if not task:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return task

@router.post("/{task_id}/execute", response_model=TaskResponse)
def run_task(task_id: str, db: Session = Depends(get_db)):
    try:
        task = execute_task(task_id, db)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    return task
