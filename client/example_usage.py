"""
client/example_usage.py — Example: using nlp-core from another project
Replace base_url and api_key with your actual deployed values.
"""

from nlp_client import NLPClient

# ── Setup ──────────────────────────────────────────────────────────────────
nlp = NLPClient(
    base_url="https://nlp-core-xxxx.onrender.com",  # your Render.com URL
    api_key="your-secret-key"                        # your NLP_API_KEY
)

# ── Sentiment ──────────────────────────────────────────────────────────────
print(nlp.sentiment("This is absolutely amazing!"))
# → {"label": "POSITIVE", "score": 0.9998}

# ── Classify ───────────────────────────────────────────────────────────────
print(nlp.classify("Fix login bug", ["backend", "frontend", "devops"]))
# → {"scores": {"backend": 0.81, "frontend": 0.12, "devops": 0.07}}

# ── NER ────────────────────────────────────────────────────────────────────
print(nlp.ner("Rahul from Mumbai works at Google"))
# → {"entities": [{"text": "Rahul", "label": "PERSON"}, ...]}

# ── Semantic Match ─────────────────────────────────────────────────────────
print(nlp.match("ML engineer", "machine learning developer"))
# → {"score": 0.87}

# ── Semantic Rank ──────────────────────────────────────────────────────────
print(nlp.rank("Python developer", ["React dev", "Django engineer", "Java programmer"]))
# → {"results": [{"text": "Django engineer", "score": 0.91}, ...]}

# ── Fill Mask (MLM) ────────────────────────────────────────────────────────
print(nlp.fill_mask("The patient has [MASK] pain in the chest"))
# → {"predictions": [{"word": "severe", "score": 0.43, "sequence": "..."}, ...]}

# ── Next Sentence Prediction ───────────────────────────────────────────────
print(nlp.next_sentence(
    "Patient has chest pain.",
    "Refer to a cardiologist immediately."
))
# → {"follows": True, "confidence": 0.97, "label": "FOLLOWS"}
