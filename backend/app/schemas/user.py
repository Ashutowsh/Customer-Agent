from pydantic import BaseModel, EmailStr, ConfigDict
from datetime import datetime
from typing import Optional


class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str
    is_vip: bool = False
    role: str = "customer"

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"

class UserResponse(BaseModel):
    id: str
    name: str
    email: EmailStr
    is_vip: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)

class UserResponseWithToken(BaseModel):
    token: TokenResponse
    user: UserResponse
