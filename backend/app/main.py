from fastapi import FastAPI

from app.api.v1.routes import complaints, human_review, agent
from app.core.db import engine, Base
from app.core.config import settings
from app.models import Base

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.PROJECT_NAME,
)

app.include_router(complaints.router, prefix="/api/v1/complaints", tags=["Complaints"])
app.include_router(human_review.router, prefix="/api/v1/review", tags=["Human Review"])
app.include_router(agent.router, prefix="/api/v1/agent", tags=["AI Agent"])


@app.get("/")
def root():
    return {"message": "Welcome to the Smart Complaint Resolver Agent", "status": "Running"}
