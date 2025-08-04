from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.db import get_db
from app.models import User
from app.schemas.user import UserCreate, UserLogin, UserResponse, TokenResponse, UserResponseWithToken
from app.core.security import hash_password, verify_password, create_access_token
from app.core.auth import get_current_user
from datetime import timedelta

router = APIRouter()

@router.post("/sign-up", response_model=UserResponseWithToken)
def signup(user_data: UserCreate, db:Session = Depends(get_db)):
    existing_user = db.query(User).filter(User.email == user_data.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    new_user = User(email=user_data.email, password=hash_password(user_data.password),
    name = user_data.name, is_vip=user_data.is_vip,
    role = user_data.role)

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    access_token = create_access_token(data = {"id": str(new_user.id), "is_vip": new_user.is_vip, "role": new_user.role})

    return {
        "token": TokenResponse(access_token=access_token),
        "user": UserResponse.model_validate(new_user)
    }

@router.post("/sign-in", response_model=UserResponseWithToken)
def signin(credentials: UserLogin, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == credentials.email).first()

    if not user or not verify_password(credentials.password, user.password):
        raise HTTPException(status_code=401, detail="Invalid email or password")

    access_token = create_access_token(data = {"id": str(user.id), "is_vip": user.is_vip, "role": user.role})
    
    return {
        "token": TokenResponse(access_token=access_token),
        "user": UserResponse.model_validate(user)
    }

@router.post("/logout")
def logout():
    # Frontend should delete the token — stateless JWT logout
    return {"message": "Successfully logged out"}

@router.get("/me")
def get_user(user_data: dict = Depends(get_current_user), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_data["id"]).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    return UserResponse.model_validate(user)


@router.get("/all-users")
def get_users(user_data: dict = Depends(get_current_user), db: Session = Depends(get_db)):
    if user_data["role"] != "admin":
        raise HTTPException(status_code=403, detail="Access denied")
    
    users = db.query(User).all()
    return [UserResponse.model_validate(user) for user in users]