from fastapi import APIRouter
from app.schemas.ner import NERRequest, NERResponse
from app.core.ner import extract_entities

router = APIRouter()   # ✅ THIS LINE IS CRITICAL

@router.post("/extract", response_model=NERResponse)
def extract_ner(request: NERRequest):
    entities = extract_entities(request.text)
    return {"entities": entities}