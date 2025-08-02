from sqlalchemy import Column, String, DateTime, Boolean, Enum
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime
import enum
import uuid

from app.models.base import Base

class SourceEnum(str, enum.Enum):
    email = "email"
    web = "web"

class StatusEnum(str, enum.Enum):
    pending = "pending"
    processing = "processing"
    awaiting_review = "awaiting_review"
    resolved = "resolved"

class UrgencyEnum(str, enum.Enum):
    low = "low"
    medium = "medium"
    high = "high"

class Complaint(Base):
    __tablename__ = "complaints"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(String, nullable=False)
    messsage = Column(String, nullable=False)
    source = Column(Enum(SourceEnum), default=SourceEnum.web)
    submitted_at = Column(DateTime, default=datetime.now)
    status = Column(Enum(StatusEnum), default=StatusEnum.pending)
    urgency = Column(Enum(UrgencyEnum), nullable=True)
    type = Column(String, nullable=True)
    summary = Column(String, nullable=True)
    is_vip = Column(Boolean, default=False)
    needs_hitl = Column(Boolean, default=False)
    resolution = Column(String, nullable=True)
    last_updated = Column(DateTime, default=datetime.now, onupdate=datetime.now)
