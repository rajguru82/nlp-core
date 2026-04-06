"""
nlp_core — Reusable NLP Engine
================================
Exposes clean top-level imports for all NLP functions.

Usage:
    from nlp_core import sentiment, classify, ner, match, rank
    from nlp_core import fill_mask, next_sentence

All models use lazy loading — downloaded and cached only on first call.
"""

from nlp_core.sentiment import sentiment
from nlp_core.classifier import classify
from nlp_core.ner import ner
from nlp_core.semantic import match, rank
from nlp_core.mlm import fill_mask          # Masked Language Modeling
from nlp_core.nsp import next_sentence      # Next Sentence Prediction

__all__ = [
    "sentiment",
    "classify",
    "ner",
    "match",
    "rank",
    "fill_mask",
    "next_sentence",
]
__version__ = "2.0.0"
