
import uuid
from datetime import datetime, timezone

from sqlalchemy import Column, String, DateTime, JSON
from app.database import Base


class Task(Base):
    __tablename__ = "tasks"

    id = Column(
        String,
        primary_key=True,
        default=lambda: str(uuid.uuid4())
    )

    title = Column(String(200), nullable=False)
    description = Column(String(2000), nullable=False)

    required_capabilities = Column(
        JSON,
        nullable=False,
        default=list
    )

    assigned_agents = Column(
        JSON,
        nullable=False,
        default=list
    )

    status = Column(
        String(30),
        nullable=False,
        default="created"
    )

    result = Column(JSON, nullable=True)

    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )
