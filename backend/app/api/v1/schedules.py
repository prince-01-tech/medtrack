import uuid
from datetime import datetime
from typing import Optional, List
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.security import get_current_user_id
from app.models.models import MedSchedule, ScheduleFrequency, ReminderConfig

router = APIRouter()

class ScheduleCreate(BaseModel):
    medication_id: str
    frequency: ScheduleFrequency = ScheduleFrequency.daily
    times: List[str]  # e.g. ["08:00", "20:00"]
    weekdays: Optional[List[int]] = None
    amount_per_dose: float = 1.0
    start_date: Optional[str] = None
    end_date: Optional[str] = None
    push_enabled: bool = True
    call_enabled: bool = False
    sms_enabled: bool = False
    tts_enabled: bool = True

@router.post("/")
async def create_schedule(req: ScheduleCreate, user_id: str = Depends(get_current_user_id), db: Session = Depends(get_db)):
    sched = MedSchedule(
        id=uuid.uuid4(),
        medication_id=req.medication_id,
        frequency=req.frequency,
        times=req.times,
        weekdays=req.weekdays,
        amount_per_dose=req.amount_per_dose,
        start_date=datetime.fromisoformat(req.start_date) if req.start_date else datetime.utcnow(),
        end_date=datetime.fromisoformat(req.end_date) if req.end_date else None,
        is_active=True
    )
    db.add(sched)
    db.commit()
    db.refresh(sched)

    reminder = ReminderConfig(
        id=uuid.uuid4(),
        schedule_id=sched.id,
        push_enabled=req.push_enabled,
        call_enabled=req.call_enabled,
        sms_enabled=req.sms_enabled,
        tts_enabled=req.tts_enabled
    )
    db.add(reminder)
    db.commit()

    return {"status": "created", "id": str(sched.id)}

@router.get("/medication/{med_id}")
async def get_medication_schedules(med_id: str, db: Session = Depends(get_db)):
    schedules = db.query(MedSchedule).filter(MedSchedule.medication_id == med_id, MedSchedule.is_active == True).all()
    return [{
        "id": str(s.id),
        "frequency": s.frequency.value,
        "times": s.times,
        "weekdays": s.weekdays,
        "amount_per_dose": s.amount_per_dose
    } for s in schedules]

