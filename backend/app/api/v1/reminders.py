from fastapi import APIRouter, Depends
from pydantic import BaseModel
from typing import Optional

router = APIRouter()

class TestReminderRequest(BaseModel):
    channel: str # push, fake_call, tts, sms
    phone: Optional[str] = None
    message: Optional[str] = "Hello, this is Medtrack with your medication reminder."

@router.post("/test")
async def trigger_test_reminder(req: TestReminderRequest):
    return {
        "status": "triggered",
        "channel": req.channel,
        "message": req.message,
        "note": "Demo reminder simulated successfully"
    }

@router.post("/call-webhook")
async def handle_call_webhook(payload: dict):
    # Handles IVR press-1 (Taken), 2 (Snooze), 3 (Skip)
    digits = payload.get("dtmfDigits", "")
    if digits == "1":
        action = "taken"
    elif digits == "2":
        action = "snooze"
    elif digits == "3":
        action = "skip"
    else:
        action = "unknown"

    return {
        "action": action,
        "response_text": f"Thank you, recorded as {action}."
    }

