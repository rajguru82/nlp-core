"""
api/routes/classify.py — Zero-Shot Classification
Endpoint: POST /api/v1/classify
Protected by API key header: x-api-key
"""

from typing import Dict, List
from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel, Field
from api.security import verify_api_key

router = APIRouter()


class ClassifyRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=2000,
                      example="Fix the login button on the homepage")
    labels: List[str] = Field(..., min_items=1, max_items=20,
                               example=["backend", "frontend", "devops"])


class ClassifyResponse(BaseModel):
    scores: Dict[str, float] = Field(...,
        example={"backend": 0.81, "frontend": 0.12, "devops": 0.07})


@router.post("/classify", response_model=ClassifyResponse, tags=["NLP"])
async def zero_shot_classify(body: ClassifyRequest, _=Depends(verify_api_key)):
    try:
        from nlp_core import classify
        return {"scores": classify(body.text, body.labels)}
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Model error: {str(e)}")
