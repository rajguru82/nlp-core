# ─────────────────────────────────────────────────────────────────────────────
# nlp-core Dockerfile
# Builds a container for deployment on Render.com (or any Docker host).
# Exposes port 8000.
# ─────────────────────────────────────────────────────────────────────────────

# Use a slim Python 3.11 base image
FROM python:3.11-slim

# Set working directory inside container
WORKDIR /app

# ── System Dependencies ───────────────────────────────────────────────────────
# Required by torch and spaCy
RUN apt-get update && apt-get install -y \
    build-essential \
    gcc \
    libglib2.0-0 \
    libsm6 \
    libxext6 \
    && rm -rf /var/lib/apt/lists/*

# ── Python Dependencies ───────────────────────────────────────────────────────
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# ── Download spaCy model ──────────────────────────────────────────────────────
# Downloaded at build time so the container is ready to serve immediately
RUN python -m spacy download en_core_web_md

# ── Copy Application Code ─────────────────────────────────────────────────────
COPY nlp_core/ ./nlp_core/
COPY api/ ./api/

# ── Expose Port ───────────────────────────────────────────────────────────────
EXPOSE 8000

# ── Start Server ──────────────────────────────────────────────────────────────
# Use 1 worker for memory efficiency on free-tier Render instances.
# Increase workers for production (e.g., --workers 2).
CMD ["uvicorn", "api.main:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "1"]
