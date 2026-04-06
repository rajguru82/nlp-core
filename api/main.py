"""
api/main.py — FastAPI Application Entry Point
nlp-core REST API v2.1.0 — with API key protection

Run locally:
    uvicorn api.main:app --reload --port 8000

Set your API key:
    Create a .env file → NLP_API_KEY=your-secret-key
    Or export NLP_API_KEY=your-secret-key

Interactive docs:
    http://localhost:8000/docs
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from api.routes import sentiment, classify, ner, semantic, mlm, nsp

app = FastAPI(
    title="nlp-core API",
    description=(
        "A reusable NLP engine — Sentiment, Classification, NER, "
        "Semantic Matching, MLM, and NSP via REST API.\n\n"
        "**Authentication:** All endpoints require an `x-api-key` header.\n"
        "Set your key in the `.env` file as `NLP_API_KEY=your-key`."
    ),
    version="2.1.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register all routes (all protected by x-api-key)
app.include_router(sentiment.router, prefix="/api/v1")
app.include_router(classify.router,  prefix="/api/v1")
app.include_router(ner.router,       prefix="/api/v1")
app.include_router(semantic.router,  prefix="/api/v1")
app.include_router(mlm.router,       prefix="/api/v1")
app.include_router(nsp.router,       prefix="/api/v1")


@app.get("/", tags=["Health"])
async def root():
    """Public health check — no API key needed."""
    return {
        "status": "ok",
        "service": "nlp-core",
        "version": "2.1.0",
        "auth": "All /api/v1/* endpoints require header: x-api-key",
        "endpoints": [
            "POST /api/v1/sentiment",
            "POST /api/v1/classify",
            "POST /api/v1/ner",
            "POST /api/v1/semantic/match",
            "POST /api/v1/semantic/rank",
            "POST /api/v1/mlm/fill",
            "POST /api/v1/nsp/predict",
        ],
        "docs": "/docs"
    }


@app.get("/health", tags=["Health"])
async def health():
    """Public health check for uptime monitors."""
    return {"status": "healthy"}
