import uuid
from datetime import datetime
from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, EmailStr
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.security import hash_password, verify_password, create_access_token, get_current_user_id
from app.models.models import User, UserProfile, UserRole

router = APIRouter()

class SendOtpRequest(BaseModel):
    phone: str

class VerifyOtpRequest(BaseModel):
    phone: str
    code: str

class RegisterRequest(BaseModel):
    phone: Optional[str] = None
    email: Optional[EmailStr] = None
    name: str
    role: UserRole = UserRole.patient

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user_id: str
    name: str
    role: str

@router.post("/otp/send")
async def send_otp(req: SendOtpRequest):
    # In production, sends via SMS/Call. In dev/sandbox, code is 123456
    return {
        "status": "success",
        "message": f"OTP sent to {req.phone}",
        "dev_code": "123456"
    }

@router.post("/otp/verify", response_model=TokenResponse)
async def verify_otp(req: VerifyOtpRequest, db: Session = Depends(get_db)):
    if req.code != "123456":
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid OTP code")
    
    user = db.query(User).filter(User.phone == req.phone).first()
    if not user:
        user = User(
            id=uuid.uuid4(),
            phone=req.phone,
            name="New User",
            role=UserRole.patient
        )
        db.add(user)
        db.commit()
        db.refresh(user)

        profile = UserProfile(
            id=uuid.uuid4(),
            user_id=user.id,
            name=user.name,
        )
        db.add(profile)
        db.commit()

    token = create_access_token(str(user.id))
    return TokenResponse(
        access_token=token,
        user_id=str(user.id),
        name=user.name,
        role=user.role.value
    )

@router.get("/me")
async def get_me(user_id: str = Depends(get_current_user_id), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return {
        "id": str(user.id),
        "phone": user.phone,
        "email": user.email,
        "name": user.name,
        "role": user.role.value,
        "timezone": user.timezone,
        "wake_time": user.wake_time,
        "sleep_time": user.sleep_time,
        "is_premium": user.is_premium
    }

