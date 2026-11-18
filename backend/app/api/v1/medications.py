import uuid
from typing import Optional, List
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.security import get_current_user_id
from app.models.models import Medication, Inventory

router = APIRouter()

class MedicationCreate(BaseModel):
    name: str
    generic_name: Optional[str] = None
    form: str = "tablet"
    strength: str
    unit: str = "mg"
    color_hex: str = "#E8F5E9"
    shape: Optional[str] = None
    photo_url: Optional[str] = None
    reason: Optional[str] = None
    prescriber: Optional[str] = None
    pharmacy: Optional[str] = None
    notes: Optional[str] = None
    initial_stock: Optional[float] = 30.0

@router.get("/")
async def list_medications(user_id: str = Depends(get_current_user_id), db: Session = Depends(get_db)):
    meds = db.query(Medication).filter(Medication.user_id == user_id, Medication.is_active == True).all()
    return [{
        "id": str(m.id),
        "name": m.name,
        "generic_name": m.generic_name,
        "form": m.form,
        "strength": m.strength,
        "unit": m.unit,
        "color_hex": m.color_hex,
        "shape": m.shape,
        "photo_url": m.photo_url,
        "reason": m.reason,
        "prescriber": m.prescriber,
        "pharmacy": m.pharmacy,
        "notes": m.notes,
        "is_active": m.is_active,
        "created_at": m.created_at.isoformat()
    } for m in meds]

@router.post("/")
async def create_medication(req: MedicationCreate, user_id: str = Depends(get_current_user_id), db: Session = Depends(get_db)):
    med = Medication(
        id=uuid.uuid4(),
        user_id=user_id,
        name=req.name,
        generic_name=req.generic_name,
        form=req.form,
        strength=req.strength,
        unit=req.unit,
        color_hex=req.color_hex,
        shape=req.shape,
        photo_url=req.photo_url,
        reason=req.reason,
        prescriber=req.prescriber,
        pharmacy=req.pharmacy,
        notes=req.notes
    )
    db.add(med)
    db.commit()
    db.refresh(med)

    if req.initial_stock is not None:
        inv = Inventory(
            id=uuid.uuid4(),
            medication_id=med.id,
            current_count=req.initial_stock,
            low_threshold=7.0
        )
        db.add(inv)
        db.commit()

    return {"status": "created", "id": str(med.id), "name": med.name}

@router.get("/{med_id}")
async def get_medication(med_id: str, user_id: str = Depends(get_current_user_id), db: Session = Depends(get_db)):
    med = db.query(Medication).filter(Medication.id == med_id, Medication.user_id == user_id).first()
    if not med:
        raise HTTPException(status_code=404, detail="Medication not found")
    return {
        "id": str(med.id),
        "name": med.name,
        "form": med.form,
        "strength": med.strength,
        "unit": med.unit,
        "color_hex": med.color_hex,
        "reason": med.reason,
        "notes": med.notes
    }

