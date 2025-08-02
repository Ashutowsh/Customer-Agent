from pydantic import BaseModel
from datetime import datetime
from typing import Optional, Literal


class ComplaintCreate(BaseModel):
    user_id: str
    message: str
    source: Literal["email", "web"] = "web"


class ComplaintResponse(BaseModel):
    id: str
    user_id: str
    message: str
    source: str
    submittedAt: datetime
    status: Literal["pending", "processing", "awaiting_review", "resolved"]
    urgency: Optional[Literal["low", "medium", "high"]] = None
    type: Optional[str] = None
    summary: Optional[str] = None
    needs_hitl: bool
    resolution: Optional[str] = None
    lastUpdated: datetime

    class Config:
        from_attributes = True
