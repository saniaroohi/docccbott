from fastapi import APIRouter

from pydantic import BaseModel

from app.services.grok_service import analyze_symptoms

router = APIRouter(
    prefix="/ai",
    tags=["AI"]
)

class SymptomRequest(BaseModel):

    symptoms: str


@router.post("/analyze-symptoms")

def analyze(data: SymptomRequest):

    result = analyze_symptoms(
        data.symptoms
    )

    return {
        "response": result
    }