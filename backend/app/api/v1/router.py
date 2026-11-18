from fastapi import APIRouter
from app.api.v1 import auth, users, medications, schedules, doses, reminders, caregivers, inventory, health_metrics, drug_db, ai_chat

api_router = APIRouter()

api_router.include_router(auth.router, prefix="/auth", tags=["Auth"])
api_router.include_router(users.router, prefix="/users", tags=["Users"])
api_router.include_router(medications.router, prefix="/medications", tags=["Medications"])
api_router.include_router(schedules.router, prefix="/schedules", tags=["Schedules"])
api_router.include_router(doses.router, prefix="/doses", tags=["Doses"])
api_router.include_router(reminders.router, prefix="/reminders", tags=["Reminders"])
api_router.include_router(caregivers.router, prefix="/caregivers", tags=["Caregivers"])
api_router.include_router(inventory.router, prefix="/inventory", tags=["Inventory"])
api_router.include_router(health_metrics.router, prefix="/metrics", tags=["Health Metrics"])
api_router.include_router(drug_db.router, prefix="/drugs", tags=["Drug Database"])
api_router.include_router(ai_chat.router, prefix="/ai", tags=["AI Assistant"])

