# Local Development

## Quick start with containers

```bash
docker compose up --build
```

Open the dashboard at `http://localhost:5173` and API documentation at
`http://localhost:8000/docs`.

## Run services separately

Backend:

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
uvicorn app.main:app --reload
```

Frontend, in a second terminal:

```bash
cd frontend
npm install
npm run dev
```

The default local provider does not require credentials or network access.

## Train and evaluate the pipeline

```bash
cd pipeline
pip install -e ".[dev]"
python -m copilot_pipeline.run \
  --data ../data/labeled_feedback.csv \
  --artifacts artifacts
```

## Use an OpenAI-compatible endpoint

Copy `backend/.env.example` to `backend/.env`, choose the
`openai-compatible` provider, and supply the endpoint, model, and API key as
environment variables. Never commit the resulting `.env` file.

## Quality checks

```bash
make test
```

The continuous-integration workflow repeats the Python linting and tests,
React linting and tests, and production front-end build.

