"""
api/routes/semantic.py — Semantic Match & Rank
Endpoints: POST /api/v1/semantic/match  |  POST /api/v1/semantic/rank
Protected by API key header: x-api-key
"""

from typing import List, Union
from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel, Field
from api.security import verify_api_key

router = APIRouter()


class MatchRequest(BaseModel):
    text1: str = Field(..., min_length=1, max_length=2000, example="ML engineer")
    text2: str = Field(..., min_length=1, max_length=2000, example="machine learning developer")


class MatchResponse(BaseModel):
    score: float = Field(..., example=0.87)


class RankRequest(BaseModel):
    query: str = Field(..., min_length=1, max_length=2000, example="Python developer")
    candidates: List[str] = Field(..., min_items=1, max_items=100,
                                   example=["React dev", "Django engineer", "Java programmer"])


class RankedItem(BaseModel):
    text: str
    score: float


class RankResponse(BaseModel):
    results: List[RankedItem]


@router.post("/semantic/match", response_model=MatchResponse, tags=["NLP"])
async def semantic_match(body: MatchRequest, _=Depends(verify_api_key)):
    try:
        from nlp_core import match
        return {"score": match(body.text1, body.text2)}
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Model error: {str(e)}")


@router.post("/semantic/rank", response_model=RankResponse, tags=["NLP"])
async def semantic_rank(body: RankRequest, _=Depends(verify_api_key)):
    try:
        from nlp_core import rank
        return {"results": rank(body.query, body.candidates)}
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Model error: {str(e)}")
