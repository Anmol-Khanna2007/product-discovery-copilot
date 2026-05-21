# Architecture

```text
React dashboard
      |
      | asynchronous JSON over REST
      v
FastAPI application
      |
      +-- preprocessing and validation
      +-- local insight model / optional LLM provider
      +-- explainable priority engine
      +-- privacy-aware metrics
      |
      v
Batch pipeline and versioned artifacts
```

## Design decisions

### Local-first analysis

The default provider is deterministic and does not send feedback to an external
service. This keeps the demo reproducible and makes tests reliable. A provider
protocol allows a hosted LLM adapter to be added without changing the API.

### REST boundary

The front end communicates with a versioned REST API. REST is appropriate for
the MVP because the operations are request-response based and the response
shape is stable. A GraphQL layer would add flexibility but also more deployment
and caching complexity than this product currently needs.

### Explainable ranking

Priority is calculated from urgency, negative sentiment, frequency, and model
confidence. Returning the components prevents a single unexplained number from
appearing authoritative.

### Privacy-aware monitoring

Operational metrics retain counts, timings, model versions, and error classes.
They do not retain raw feedback.

