from pydantic import BaseModel, EmailStr
from datetime import datetime


class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str
    is_vip: bool = False


class UserResponse(BaseModel):
    id: str
    name: str
    email: EmailStr
    is_vip: bool
    createdAt: datetime

    class Config:
        from_attributes = True
