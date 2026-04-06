"""
client/nlp_client.py — Ready-to-use Python client for nlp-core API
Drop this file into ANY project to use your deployed nlp-core.

Usage:
    from client.nlp_client import NLPClient

    nlp = NLPClient(
        base_url="https://nlp-core-xxxx.onrender.com",
        api_key="your-secret-key"
    )

    nlp.sentiment("This is amazing!")
    nlp.classify("Fix login bug", ["backend", "frontend"])
    nlp.ner("Rahul from Mumbai")
    nlp.match("ML engineer", "machine learning developer")
    nlp.rank("Python dev", ["React dev", "Django engineer"])
    nlp.fill_mask("The patient has [MASK] pain")
    nlp.next_sentence("Patient has chest pain.", "See a cardiologist.")
"""

import requests
from typing import List, Dict, Any


class NLPClient:
    """
    Client for the nlp-core REST API.
    Works with both local (localhost:8000) and deployed (Render.com) instances.
    """

    def __init__(self, base_url: str, api_key: str):
        """
        Args:
            base_url: API base URL, e.g. "https://nlp-core-xxxx.onrender.com"
                      or "http://localhost:8000" for local dev
            api_key:  Your NLP_API_KEY value
        """
        self.base_url = base_url.rstrip("/") + "/api/v1"
        self.headers = {
            "Content-Type": "application/json",
            "x-api-key": api_key          # authentication header
        }

    def _post(self, endpoint: str, payload: dict) -> dict:
        """Internal helper — makes POST request and raises on error."""
        url = f"{self.base_url}/{endpoint}"
        res = requests.post(url, json=payload, headers=self.headers, timeout=60)
        if res.status_code == 401:
            raise PermissionError("Invalid API key. Check your NLP_API_KEY.")
        res.raise_for_status()
        return res.json()

    # ── 7 NLP functions ────────────────────────────────────────────────────

    def sentiment(self, text: str) -> Dict[str, Any]:
        """
        Analyze sentiment of text.
        Returns: {"label": "POSITIVE"/"NEGATIVE", "score": float}
        """
        return self._post("sentiment", {"text": text})

    def classify(self, text: str, labels: List[str]) -> Dict[str, float]:
        """
        Zero-shot classify text into custom labels.
        Returns: {"scores": {"label1": 0.81, "label2": 0.19}}
        """
        return self._post("classify", {"text": text, "labels": labels})

    def ner(self, text: str) -> List[Dict[str, str]]:
        """
        Extract named entities from text.
        Returns: {"entities": [{"text": "Rahul", "label": "PERSON"}, ...]}
        """
        return self._post("ner", {"text": text})

    def match(self, text1: str, text2: str) -> float:
        """
        Semantic similarity between two texts.
        Returns: {"score": 0.87}
        """
        return self._post("semantic/match", {"text1": text1, "text2": text2})

    def rank(self, query: str, candidates: List[str]) -> List[Dict[str, Any]]:
        """
        Rank candidates by similarity to query.
        Returns: {"results": [{"text": "...", "score": 0.91}, ...]}
        """
        return self._post("semantic/rank", {"query": query, "candidates": candidates})

    def fill_mask(self, text: str, top_k: int = 5) -> List[Dict[str, Any]]:
        """
        Predict masked word in sentence. Use [MASK] token.
        Returns: {"predictions": [{"word": "severe", "score": 0.43}, ...]}
        """
        return self._post("mlm/fill", {"text": text, "top_k": top_k})

    def next_sentence(self, sentence_a: str, sentence_b: str) -> Dict[str, Any]:
        """
        Predict if sentence B follows sentence A.
        Returns: {"follows": True, "confidence": 0.97, "label": "FOLLOWS"}
        """
        return self._post("nsp/predict", {
            "sentence_a": sentence_a,
            "sentence_b": sentence_b
        })
