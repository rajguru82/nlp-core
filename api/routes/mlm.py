"""
api/routes/mlm.py — Masked Language Modeling
Endpoint: POST /api/v1/mlm/fill
Protected by API key header: x-api-key
"""

from typing import List
from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel, Field
from api.security import verify_api_key

router = APIRouter()


class MLMRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=2000,
                      example="The patient has [MASK] pain in the chest")
    top_k: int = Field(default=5, ge=1, le=20)


class MLMPrediction(BaseModel):
    word: str
    score: float
    sequence: str


class MLMResponse(BaseModel):
    predictions: List[MLMPrediction]


@router.post("/mlm/fill", response_model=MLMResponse, tags=["NLP"])
async def masked_language_model(body: MLMRequest, _=Depends(verify_api_key)):
    try:
        from nlp_core import fill_mask
        return {"predictions": fill_mask(body.text, top_k=body.top_k)}
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Model error: {str(e)}")
