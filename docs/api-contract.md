# REST API Contract

Interactive OpenAPI documentation is available at `/docs` while the service is
running.

## `POST /api/v1/analyze`

Request:

```json
{
  "items": [
    {
      "text": "The dashboard crashes when I upload a report.",
      "source": "survey"
    }
  ]
}
```

Response fields:

| Field | Meaning |
| --- | --- |
| `insights` | Ranked item-level predictions and explanations |
| `themes` | Aggregated MVP recommendations |
| `processed_count` | Unique statements analyzed |
| `duplicate_count` | Normalized duplicates removed |
| `model_version` | Reproducible analysis version |
| `prompt_version` | Version of the hosted-provider contract |
| `latency_ms` | Server-side batch duration |

Validation rejects empty batches, batches larger than 200 items, statements
shorter than three characters, and statements longer than 2,000 characters.

## Other endpoints

- `GET /health` provides a deployment health check.
- `GET /api/v1/model` identifies the active provider and supported themes.
- `GET /api/v1/metrics` provides counts and latency without raw feedback.

## Failure behavior

Validation failures return HTTP 422. Provider failures return HTTP 502 with a
safe recovery message. The UI distinguishes network failure, API failure, and
user cancellation.

