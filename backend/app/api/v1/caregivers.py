import uuid
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.security import get_current_user_id
from app.models.models import CaregiverLink, User

router = APIRouter()

class InviteCaregiverRequest(BaseModel):
    caregiver_email: str
    can_view: bool = True
    can_edit: bool = False
    can_receive_alerts: bool = True
    alert_delay_minutes: int = 30

@router.post("/invite")
async def invite_caregiver(req: InviteCaregiverRequest, user_id: str = Depends(get_current_user_id), db: Session = Depends(get_db)):
    return {
        "status": "invited",
        "email": req.caregiver_email,
        "invite_link": f"https://medtrack.app/invite/{uuid.uuid4().hex[:8]}"
    }

@router.get("/")
async def list_caregivers(user_id: str = Depends(get_current_user_id), db: Session = Depends(get_db)):
    links = db.query(CaregiverLink).filter(CaregiverLink.patient_user_id == user_id).all()
    return [{
        "id": str(link.id),
        "caregiver_user_id": str(link.caregiver_user_id),
        "can_view": link.can_view,
        "can_edit": link.can_edit,
        "can_receive_alerts": link.can_receive_alerts,
        "alert_delay_minutes": link.alert_delay_minutes
    } for link in links]

