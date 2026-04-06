"""
api/security.py — API Key Authentication
Protects all NLP endpoints from unauthorized access.

Set your key via environment variable:
    NLP_API_KEY=your-secret-key uvicorn api.main:app

Or create a .env file:
    NLP_API_KEY=your-secret-key
"""

import os
from fastapi import Header, HTTPException, status
from dotenv import load_dotenv

load_dotenv()

# Read key from environment — fallback for local dev only
# ALWAYS set NLP_API_KEY in production (Render.com env vars)
API_KEY = os.getenv("NLP_API_KEY", "nlp-dev-key-CHANGE-IN-PRODUCTION")


async def verify_api_key(x_api_key: str = Header(..., description="Your NLP-Core API key")):
    """
    Dependency injected into every protected route.
    Clients must pass the key in the request header:
        x-api-key: your-secret-key
    """
    if x_api_key != API_KEY:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or missing API key. Pass it as header: x-api-key: <your-key>"
        )
