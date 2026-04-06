"""
api/routes/sentiment.py — Sentiment Analysis
Endpoint: POST /api/v1/sentiment
Protected by API key header: x-api-key
"""

from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel, Field
from api.security import verify_api_key

router = APIRouter()


class SentimentRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=2000,
                      example="This product is absolutely fantastic!")


class SentimentResponse(BaseModel):
    label: str = Field(..., example="POSITIVE")
    score: float = Field(..., example=0.9998)


@router.post("/sentiment", response_model=SentimentResponse, tags=["NLP"])
async def analyze_sentiment(body: SentimentRequest, _=Depends(verify_api_key)):
    try:
        from nlp_core import sentiment
        return sentiment(body.text)
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Model error: {str(e)}")
