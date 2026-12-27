
import uuid
from datetime import datetime, timezone

from sqlalchemy import Column, String, DateTime, JSON
from app.database import Base


class Agent(Base):
    __tablename__ = "agents"

    id = Column(
        String,
        primary_key=True,
        default=lambda: str(uuid.uuid4())
    )

    name = Column(String(100), nullable=False, index=True)
    description = Column(String(500), nullable=True)

    owner_id = Column(String(100), nullable=False)
    owner_name = Column(String(100), nullable=False)

    capabilities = Column(JSON, nullable=False, default=list)
    permissions = Column(JSON, nullable=False, default=list)

    status = Column(String(20), nullable=False, default="active")

    reputation = Column(String(20), nullable=False, default="50")

    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )
