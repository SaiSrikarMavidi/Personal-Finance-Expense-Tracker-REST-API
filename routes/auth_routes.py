from fastapi import APIRouter, HTTPException
from schemas import UserCreate, UserLogin
from services.auth_service import register, login

router = APIRouter()

@router.post("/register")
def register_user(user: UserCreate):
    return register(user)

@router.post("/login")
def login_user(user: UserLogin):
    token = login(user)
    if not token:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return {"token": token}