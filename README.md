# Product Discovery Copilot

Product Discovery Copilot turns raw surveys, interviews, and support feedback
into an explainable MVP opportunity map. It detects themes, estimates sentiment
and urgency, ranks problems with visible score components, and recommends the
next product action.

The application is designed around a realistic AI product team. Product
managers receive prioritized opportunities, designers see repeated usability
signals, engineers get a versioned REST contract, and data scientists can train,
evaluate, save, serve, and monitor the model workflow.

## Engineering overview

| Area | Implementation |
| --- | --- |
| Front end | React, asynchronous `fetch`, cancellation, recovery states, responsive UI, accessibility |
| Back end | Python, FastAPI, Pydantic validation, concurrent analysis, REST and OpenAPI |
| AI and GenAI | Explainable local model, prompt contract, pluggable OpenAI-compatible adapter |
| Data science | CSV ingestion, privacy cleaning, feature engineering, training, evaluation, artifacts |
| MLOps | Model and prompt versions, regression cases, drift detection, privacy-aware metrics |
| Delivery | Docker Compose, automated tests, linting, production build, continuous integration |
| Collaboration | Product brief, user stories, architecture decisions, risks, and sprint retrospective |

## Architecture

```text
React workspace
      | asynchronous REST request
      v
FastAPI validation and deduplication
      |
      +-- deterministic local analysis
      +-- optional hosted LLM provider
      |
      v
Explainable priority engine
      |
      +-- ranked feedback
      +-- theme summaries
      +-- privacy-aware metrics
```

## Project areas

### React product dashboard

The dashboard guides users from feedback collection to ranked MVP decisions. It
handles empty input, in-flight cancellation, network failure, API failure,
loading announcements, keyboard navigation, and JSON export.

### FastAPI AI service

The API validates batches of up to 200 statements, removes normalized
duplicates, analyzes items concurrently, and returns a score breakdown with
every recommendation. The local model works without credentials. An
OpenAI-compatible provider demonstrates hosted LLM integration through a clean
adapter boundary.

### Model and data pipeline

The pipeline validates CSV data, redacts common identifiers, builds unigram and
bigram features, trains an inspectable multinomial Naive Bayes classifier,
reports accuracy and macro F1, serializes a versioned artifact, and compares
label distributions for drift.

### Prompt evaluation lab

Versioned cases test theme, sentiment, and urgency behavior. The same contract
can compare the local baseline with a hosted model so prompt changes can be
reviewed like code changes.

## Run the application

```bash
docker compose up --build
```

Then open:

- Dashboard: `http://localhost:5173`
- Interactive API documentation: `http://localhost:8000/docs`
- Health endpoint: `http://localhost:8000/health`

The default configuration is local and requires no API key. Detailed manual
setup is available in [docs/development.md](docs/development.md).

## Run the quality suite

```bash
make test
```

Quality coverage includes backend and pipeline tests, React interaction tests,
prompt regression cases, Python and JavaScript linting, and a production React
build.

## Documentation

- [Product brief](docs/product-brief.md)
- [User stories](docs/user-stories.md)
- [Architecture](docs/architecture.md)
- [REST API contract](docs/api-contract.md)
- [Local development](docs/development.md)
- [Agile collaboration log](docs/agile-log.md)
- [Accessibility review](docs/accessibility.md)
- [Security and model limitations](docs/security-and-limitations.md)

