"""
api/routes/ner.py — Named Entity Recognition
Endpoint: POST /api/v1/ner
Protected by API key header: x-api-key
"""

from typing import List
from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel, Field
from api.security import verify_api_key

router = APIRouter()


class NERRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=5000,
                      example="Rahul from Mumbai works at Google and knows Python")


class Entity(BaseModel):
    text: str
    label: str


class NERResponse(BaseModel):
    entities: List[Entity]


@router.post("/ner", response_model=NERResponse, tags=["NLP"])
async def named_entity_recognition(body: NERRequest, _=Depends(verify_api_key)):
    try:
        from nlp_core import ner
        return {"entities": ner(body.text)}
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Model error: {str(e)}")
