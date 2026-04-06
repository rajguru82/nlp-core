"""
api/routes/nsp.py — Next Sentence Prediction
Endpoint: POST /api/v1/nsp/predict
Protected by API key header: x-api-key
"""

from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel, Field
from api.security import verify_api_key

router = APIRouter()


class NSPRequest(BaseModel):
    sentence_a: str = Field(..., min_length=1, max_length=1000,
                             example="Patient has severe chest pain radiating to the left arm.")
    sentence_b: str = Field(..., min_length=1, max_length=1000,
                             example="An ECG and cardiology consult is recommended immediately.")


class NSPResponse(BaseModel):
    follows: bool
    confidence: float
    label: str


@router.post("/nsp/predict", response_model=NSPResponse, tags=["NLP"])
async def next_sentence_prediction(body: NSPRequest, _=Depends(verify_api_key)):
    try:
        from nlp_core import next_sentence
        return next_sentence(body.sentence_a, body.sentence_b)
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Model error: {str(e)}")
