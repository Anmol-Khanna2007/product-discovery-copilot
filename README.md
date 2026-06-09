# Product Discovery Copilot

Product Discovery Copilot converts surveys, interviews, and support feedback
into structured MVP recommendations. It detects themes, sentiment, and urgency,
then combines those signals into an explainable priority score.

## Current capabilities

- FastAPI service with versioned REST endpoints
- Pydantic request and response validation
- Deterministic local insight model
- Optional OpenAI-compatible provider interface
- Concurrent batch analysis and duplicate removal
- Privacy-aware operational metrics
- CSV ingestion, feature engineering, training, and evaluation pipeline
- Automated Python tests

## Service flow

```text
Feedback batch
      |
      v
Validation and deduplication
      |
      v
Local model or hosted provider
      |
      v
Explainable priority score and theme summary
```

## Run the API

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
uvicorn app.main:app --reload
```

Interactive API documentation is available at `http://localhost:8000/docs`.
The next milestone adds the React decision workspace and end-to-end delivery
automation.

