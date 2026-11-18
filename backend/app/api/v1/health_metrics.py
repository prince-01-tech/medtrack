import uuid
from datetime import datetime
from typing import Optional, List
from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.security import get_current_user_id
from app.models.models import HealthMetric

router = APIRouter()

class MetricCreate(BaseModel):
    metric_type: str # bp, glucose, weight, temperature, mood
    value: float
    value2: Optional[float] = None
    unit: Optional[str] = None
    context: Optional[str] = None
    notes: Optional[str] = None

@router.get("/")
async def get_metrics(metric_type: Optional[str] = None, user_id: str = Depends(get_current_user_id), db: Session = Depends(get_db)):
    query = db.query(HealthMetric).filter(HealthMetric.user_id == user_id)
    if metric_type:
        query = query.filter(HealthMetric.metric_type == metric_type)
    metrics = query.order_by(HealthMetric.logged_at.desc()).limit(100).all()
    return [{
        "id": str(m.id),
        "metric_type": m.metric_type,
        "value": m.value,
        "value2": m.value2,
        "unit": m.unit,
        "context": m.context,
        "notes": m.notes,
        "logged_at": m.logged_at.isoformat()
    } for m in metrics]

@router.post("/")
async def log_metric(req: MetricCreate, user_id: str = Depends(get_current_user_id), db: Session = Depends(get_db)):
    metric = HealthMetric(
        id=uuid.uuid4(),
        user_id=user_id,
        metric_type=req.metric_type,
        value=req.value,
        value2=req.value2,
        unit=req.unit,
        context=req.context,
        notes=req.notes
    )
    db.add(metric)
    db.commit()
    return {"status": "created", "id": str(metric.id)}

