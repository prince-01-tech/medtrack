from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.security import get_current_user_id
from app.models.models import Inventory, Medication

router = APIRouter()

class UpdateStockRequest(BaseModel):
    current_count: float
    low_threshold: float = 7.0

@router.get("/")
async def get_inventory_status(user_id: str = Depends(get_current_user_id), db: Session = Depends(get_db)):
    meds = db.query(Medication).filter(Medication.user_id == user_id, Medication.is_active == True).all()
    results = []
    for med in meds:
        inv = db.query(Inventory).filter(Inventory.medication_id == med.id).first()
        results.append({
            "medication_id": str(med.id),
            "medication_name": med.name,
            "current_count": inv.current_count if inv else 0.0,
            "low_threshold": inv.low_threshold if inv else 7.0,
            "is_low": (inv.current_count <= inv.low_threshold) if inv else False
        })
    return results

@router.patch("/{med_id}")
async def update_stock(med_id: str, req: UpdateStockRequest, user_id: str = Depends(get_current_user_id), db: Session = Depends(get_db)):
    inv = db.query(Inventory).filter(Inventory.medication_id == med_id).first()
    if not inv:
        raise HTTPException(status_code=404, detail="Inventory record not found")
    inv.current_count = req.current_count
    inv.low_threshold = req.low_threshold
    db.commit()
    return {"status": "updated", "current_count": inv.current_count}

