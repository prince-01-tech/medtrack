import uuid
from datetime import datetime, date
from typing import Optional, List
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.core.database import get_db
from app.core.security import get_current_user_id
from app.models.models import DoseLog, DoseStatus, Medication, Inventory

router = APIRouter()

class DoseLogAction(BaseModel):
    dose_id: Optional[str] = None
    medication_id: str
    status: DoseStatus
    scheduled_at: str
    skip_reason: Optional[str] = None
    amount_taken: Optional[float] = 1.0

@router.get("/today")
async def get_today_doses(user_id: str = Depends(get_current_user_id), db: Session = Depends(get_db)):
    # Query user medications and today's dose logs
    today = date.today()
    meds = db.query(Medication).filter(Medication.user_id == user_id, Medication.is_active == True).all()
    med_ids = [m.id for m in meds]

    logs = db.query(DoseLog).filter(
        DoseLog.medication_id.in_(med_ids),
        func.date(DoseLog.scheduled_at) == today
    ).all()

    med_map = {m.id: m for m in meds}
    return [{
        "id": str(log.id),
        "medication_id": str(log.medication_id),
        "medication_name": med_map[log.medication_id].name if log.medication_id in med_map else "Unknown",
        "color_hex": med_map[log.medication_id].color_hex if log.medication_id in med_map else "#E8F5E9",
        "scheduled_at": log.scheduled_at.isoformat(),
        "logged_at": log.logged_at.isoformat() if log.logged_at else None,
        "status": log.status.value,
        "skip_reason": log.skip_reason
    } for log in logs]

@router.post("/log")
async def log_dose(req: DoseLogAction, user_id: str = Depends(get_current_user_id), db: Session = Depends(get_db)):
    if req.dose_id:
        log = db.query(DoseLog).filter(DoseLog.id == req.dose_id).first()
        if log:
            log.status = req.status
            log.logged_at = datetime.utcnow()
            log.skip_reason = req.skip_reason
            log.amount_taken = req.amount_taken
            db.commit()
            return {"status": "updated", "id": str(log.id)}
    
    # Create new dose entry
    new_log = DoseLog(
        id=uuid.uuid4(),
        medication_id=req.medication_id,
        scheduled_at=datetime.fromisoformat(req.scheduled_at),
        logged_at=datetime.utcnow() if req.status == DoseStatus.taken else None,
        status=req.status,
        skip_reason=req.skip_reason,
        amount_taken=req.amount_taken
    )
    db.add(new_log)

    # If taken, decrement inventory count
    if req.status == DoseStatus.taken:
        inv = db.query(Inventory).filter(Inventory.medication_id == req.medication_id).first()
        if inv and inv.current_count > 0:
            inv.current_count = max(0.0, inv.current_count - (req.amount_taken or 1.0))
            db.commit()

    db.commit()
    return {"status": "logged", "id": str(new_log.id)}

