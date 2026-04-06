# nlp-core v2.0.0

A reusable NLP engine that works as both an **importable Python module** and a **FastAPI REST API**.
All models load lazily — downloaded only on first use, then cached in memory.

---

## Features

| Feature | Model | Endpoint |
|---|---|---|
| Sentiment Analysis | `distilbert-base-uncased-finetuned-sst-2-english` | `POST /api/v1/sentiment` |
| Zero-Shot Classification | `facebook/bart-large-mnli` | `POST /api/v1/classify` |
| Named Entity Recognition | `spaCy en_core_web_md` | `POST /api/v1/ner` |
| Semantic Match | `all-MiniLM-L6-v2` | `POST /api/v1/semantic/match` |
| Semantic Rank | `all-MiniLM-L6-v2` | `POST /api/v1/semantic/rank` |
| **Masked Language Model** | `bert-base-uncased` | `POST /api/v1/mlm/fill` |
| **Next Sentence Prediction** | `bert-base-uncased` | `POST /api/v1/nsp/predict` |

---

## Project Structure

```
nlp-core/
├── nlp_core/
│   ├── __init__.py       ← clean top-level imports
│   ├── sentiment.py
│   ├── classifier.py
│   ├── ner.py
│   ├── semantic.py
│   ├── mlm.py            ← NEW: Masked Language Modeling
│   └── nsp.py            ← NEW: Next Sentence Prediction
├── api/
│   ├── main.py
│   └── routes/
│       ├── sentiment.py
│       ├── classify.py
│       ├── ner.py
│       ├── semantic.py
│       ├── mlm.py        ← NEW
│       └── nsp.py        ← NEW
├── requirements.txt
├── Dockerfile
└── README.md
```

---

## Setup

```bash
pip install -r requirements.txt
python -m spacy download en_core_web_md
uvicorn api.main:app --reload --port 8000
```

Docs at: **http://localhost:8000/docs**

---

## Python Module Usage

```python
from nlp_core import sentiment, classify, ner, match, rank
from nlp_core import fill_mask, next_sentence

# ── Sentiment ──────────────────────────────────────────────
sentiment("This is amazing!")
# → {"label": "POSITIVE", "score": 0.9998}

# ── Zero-Shot Classification ───────────────────────────────
classify("Fix login bug", ["backend", "frontend", "devops"])
# → {"backend": 0.81, "frontend": 0.12, "devops": 0.07}

# ── Named Entity Recognition ───────────────────────────────
ner("Rahul from Mumbai knows Python and React")
# → [{"text": "Rahul", "label": "PERSON"}, {"text": "Mumbai", "label": "GPE"}]

# ── Semantic Match ─────────────────────────────────────────
match("ML engineer", "machine learning developer")
# → 0.87

# ── Semantic Rank ──────────────────────────────────────────
rank("Python developer", ["React dev", "Django engineer", "Java programmer"])
# → [{"text": "Django engineer", "score": 0.91}, ...]

# ── MLM: Fill Mask (NEW) ───────────────────────────────────
fill_mask("The patient has [MASK] pain in the chest")
# → [
#     {"word": "severe",  "score": 0.43, "sequence": "..."},
#     {"word": "chronic", "score": 0.21, "sequence": "..."},
#   ]

# ── NSP: Next Sentence Prediction (NEW) ───────────────────
next_sentence(
    "Patient has chest pain.",
    "He needs a cardiologist."
)
# → {"follows": True, "confidence": 0.97, "label": "FOLLOWS"}

next_sentence(
    "Patient has chest pain.",
    "Cricket is popular in India."
)
# → {"follows": False, "confidence": 0.91, "label": "UNRELATED"}
```

---

## REST API Usage (curl)

### MLM — Fill Mask
```bash
curl -X POST http://localhost:8000/api/v1/mlm/fill \
  -H "Content-Type: application/json" \
  -d '{"text": "The patient has [MASK] pain in the chest", "top_k": 5}'

# Response:
# {"predictions": [{"word": "severe", "score": 0.43, "sequence": "..."}, ...]}
```

### NSP — Next Sentence Prediction
```bash
curl -X POST http://localhost:8000/api/v1/nsp/predict \
  -H "Content-Type: application/json" \
  -d '{
    "sentence_a": "Patient has severe chest pain.",
    "sentence_b": "An ECG and cardiology consult is recommended."
  }'

# Response:
# {"follows": true, "confidence": 0.97, "label": "FOLLOWS"}
```

---

## Model sizes & load times

| Model | Size | First-call latency |
|---|---|---|
| distilbert (sentiment) | ~268 MB | ~5s |
| bart-large-mnli (classify) | ~1.6 GB | ~15s |
| en_core_web_md (NER) | ~43 MB | ~2s |
| all-MiniLM-L6-v2 (semantic) | ~90 MB | ~3s |
| bert-base-uncased (MLM + NSP) | ~440 MB | ~6s |

> MLM and NSP share the same BERT model — downloaded only once.

---

## Docker Deployment (Render.com)

```bash
docker build -t nlp-core .
docker run -p 8000:8000 nlp-core
```

---

## License
MIT

---

## API Key Authentication (v2.1.0)

All `/api/v1/*` endpoints are protected. You must pass your key in every request:

```bash
curl -X POST https://your-url.onrender.com/api/v1/sentiment \
  -H "Content-Type: application/json" \
  -H "x-api-key: your-secret-key" \
  -d '{"text": "This is great!"}'
```

### Setting your key

**Local development** — create `.env`:
```
NLP_API_KEY=your-secret-key-here
```

**Render.com** — go to your service → Environment → Add:
```
NLP_API_KEY = your-secret-key-here
```

### Using the Python client in other projects

Copy `client/nlp_client.py` into your project, then:

```python
from nlp_client import NLPClient

nlp = NLPClient(
    base_url="https://nlp-core-xxxx.onrender.com",
    api_key="your-secret-key"
)

nlp.sentiment("I love this!")
nlp.classify("Fix login", ["backend", "frontend"])
nlp.ner("Rahul from Mumbai")
nlp.match("ML engineer", "machine learning developer")
nlp.rank("Python dev", ["React dev", "Django engineer"])
nlp.fill_mask("Patient has [MASK] pain")
nlp.next_sentence("Patient has chest pain.", "See a cardiologist.")
```

### Using from JavaScript

```javascript
const NLP_BASE = "https://nlp-core-xxxx.onrender.com/api/v1";
const NLP_KEY  = "your-secret-key";

async function nlpSentiment(text) {
  const res = await fetch(`${NLP_BASE}/sentiment`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "x-api-key": NLP_KEY
    },
    body: JSON.stringify({ text })
  });
  return res.json();
}
```
