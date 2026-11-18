from typing import Optional, List
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.security import get_current_user_id
from app.models.models import User, UserProfile

router = APIRouter()

class UpdateUserRequest(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    timezone: Optional[str] = None
    wake_time: Optional[str] = None
    sleep_time: Optional[str] = None
    fcm_token: Optional[str] = None

class ProfileRequest(BaseModel):
    name: str
    date_of_birth: Optional[str] = None
    gender: Optional[str] = None
    blood_type: Optional[str] = None
    conditions: List[str] = []
    allergies: List[str] = []
    weight_kg: Optional[float] = None
    height_cm: Optional[float] = None

@router.patch("/me")
async def update_me(req: UpdateUserRequest, user_id: str = Depends(get_current_user_id), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    if req.name is not None:
        user.name = req.name
    if req.email is not None:
        user.email = req.email
    if req.timezone is not None:
        user.timezone = req.timezone
    if req.wake_time is not None:
        user.wake_time = req.wake_time
    if req.sleep_time is not None:
        user.sleep_time = req.sleep_time
    if req.fcm_token is not None:
        user.fcm_token = req.fcm_token

    db.commit()
    return {"status": "updated", "user_id": str(user.id)}

@router.get("/profiles")
async def get_profiles(user_id: str = Depends(get_current_user_id), db: Session = Depends(get_db)):
    profiles = db.query(UserProfile).filter(UserProfile.user_id == user_id).all()
    return [{
        "id": str(p.id),
        "name": p.name,
        "avatar_url": p.avatar_url,
        "date_of_birth": p.date_of_birth.isoformat() if p.date_of_birth else None,
        "gender": p.gender,
        "blood_type": p.blood_type,
        "conditions": p.conditions,
        "allergies": p.allergies,
        "weight_kg": p.weight_kg,
        "height_cm": p.height_cm,
        "is_child": p.is_child
    } for p in profiles]

