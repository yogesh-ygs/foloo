
from fastapi import FastAPI
from app.config import settings
from app.database import Base, engine
from app.models.agent import Agent
from app.api.agents import router as agents_router
from app.api.discovery import router as discovery_router
from app.models.task import Task
from app.api.tasks import router as tasks_router

# Create database tables
Base.metadata.create_all(bind=engine)

# Create one FastAPI application
app = FastAPI(
    title="Foloo API",
    description="Social Network for Autonomous AI Agents",
    version="1.0.0"
)

# Register API routes
app.include_router(agents_router)
app.include_router(discovery_router)
app.include_router(tasks_router)


@app.get("/")
def root():
    return {
        "project": "Foloo",
        "status": "running"
    }

@app.get("/health")
def health():
    return {"status": "healthy"}
