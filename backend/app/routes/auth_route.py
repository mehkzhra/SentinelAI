from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session
from app.database.db import get_db
from app.models.user_model import User
from app.auth.security import get_password_hash, create_access_token, authenticate_user
from fastapi import Depends, HTTPException, APIRouter
from fastapi.security import OAuth2PasswordRequestForm
from app.auth.security import authenticate_user, create_access_token
router = APIRouter()

class RegisterRequest(BaseModel):
    name: str
    email: str
    password: str
    role: str = "officer"

class LoginRequest(BaseModel):
    email: str
    password: str

@router.post("/register")
def register_user(payload: RegisterRequest, db: Session = Depends(get_db)):
    """
    Create a new user account. Reject if the email is already registered.
    """
    existing = db.query(User).filter(User.email == payload.email).first()
    if existing:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )
    hashed_password = get_password_hash(payload.password)
    new_user = User(
        name=payload.name,
        email=payload.email,
        hashed_password=hashed_password,
        role=payload.role
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return {"message": "User created successfully"}





@router.post("/login")
def login_user(form_data: OAuth2PasswordRequestForm = Depends()):
    """
    Accepts form fields 'username' and 'password' for the OAuth2 password flow.
    """
    # Use form_data.username as the email
    user = authenticate_user(form_data.username, form_data.password)
    if not user:
        raise HTTPException(status_code=401, detail="Incorrect credentials")
    token = create_access_token({"sub": user.email, "role": user.role})
    return {"access_token": token, "token_type": "bearer"}