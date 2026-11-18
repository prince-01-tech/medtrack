from fastapi import APIRouter
from typing import List
import httpx

router = APIRouter()

@router.get("/search")
async def search_drugs(q: str):
    # Free NIH RxNorm open search API
    async with httpx.AsyncClient() as client:
        try:
            res = await client.get(
                "https://rxnav.nlm.nih.gov/REST/drugs.json",
                params={"name": q},
                timeout=5.0
            )
            if res.status_code == 200:
                data = res.json()
                drug_group = data.get("drugGroup", {})
                concepts = drug_group.get("conceptGroup", [])
                results = []
                for group in concepts:
                    for prop in group.get("conceptProperties", [])[:10]:
                        results.append({
                            "rxcui": prop.get("rxcui"),
                            "name": prop.get("name"),
                            "synonym": prop.get("synonym")
                        })
                if results:
                    return {"results": results}
        except Exception:
            pass

    # Fallback common medications mock
    common = [
        {"name": "Metformin 500mg", "form": "tablet", "unit": "mg"},
        {"name": "Lisinopril 10mg", "form": "tablet", "unit": "mg"},
        {"name": "Amlodipine 5mg", "form": "tablet", "unit": "mg"},
        {"name": "Atorvastatin 20mg", "form": "tablet", "unit": "mg"},
        {"name": "Omeprazole 20mg", "form": "capsule", "unit": "mg"},
        {"name": "Amoxicillin 500mg", "form": "capsule", "unit": "mg"},
        {"name": "Paracetamol 500mg", "form": "tablet", "unit": "mg"},
        {"name": "Vitamin D3 1000IU", "form": "capsule", "unit": "IU"},
    ]
    filtered = [m for m in common if q.lower() in m["name"].lower()]
    return {"results": filtered if filtered else common}

@router.post("/check-interactions")
async def check_interactions(medication_names: List[str]):
    # Sample rule-based safety interaction logic
    interactions = []
    meds_lower = [m.lower() for m in medication_names]

    if any("lisinopril" in m for m in meds_lower) and any("spironolactone" in m for m in meds_lower):
        interactions.append({
            "severity": "high",
            "title": "Risk of High Potassium (Hyperkalemia)",
            "description": "Lisinopril and Spironolactone together can cause dangerously high potassium levels.",
            "recommendation": "Consult doctor for periodic potassium monitoring."
        })

    if any("warfarin" in m for m in meds_lower) and any("aspirin" in m for m in meds_lower):
        interactions.append({
            "severity": "high",
            "title": "Increased Bleeding Risk",
            "description": "Combining anticoagulants with NSAIDs/Aspirin increases stomach bleeding risk.",
            "recommendation": "Consult doctor before combining."
        })

    return {
        "has_interactions": len(interactions) > 0,
        "count": len(interactions),
        "interactions": interactions
    }

