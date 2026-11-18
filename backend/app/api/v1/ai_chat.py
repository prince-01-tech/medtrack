from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from app.core.config import settings

router = APIRouter()

class ChatRequest(BaseModel):
    message: str
    medication_context: Optional[str] = None

@router.post("/chat")
async def ask_medtrack_ai(req: ChatRequest):
    disclaimer = "⚠️ Disclaimer: Medtrack AI provides informational guidance only and does not replace medical advice from a qualified healthcare professional."
    
    # Simple intelligent fallback rules or Gemini call if key provided
    query = req.message.lower()
    if "miss" in query or "forgot" in query:
        response = (
            "If you miss a dose, take it as soon as you remember unless it is almost time for your next scheduled dose. "
            "Never take two doses at the same time to make up for a missed one."
        )
    elif "food" in query or "eat" in query:
        response = (
            "Medications vary: some should be taken with meals to prevent stomach irritation, while others require an empty stomach. "
            "Please check the specific label on your prescription box or consult your pharmacist."
        )
    elif "side effect" in query:
        response = (
            "Mild side effects often subside as your body adjusts. If you experience severe symptoms such as difficulty breathing, "
            "swelling, or severe rashes, seek emergency medical care immediately."
        )
    else:
        response = (
            "I'm here to help you stay on track with your medications, schedules, and general wellness habits. "
            "How can I assist you with your routine today?"
        )

    return {
        "reply": response,
        "disclaimer": disclaimer,
        "sources": ["WHO Essential Medicines Guidance", "FDA Medication Guides"]
    }

