# Security and Model Limitations

## Data handling

The local provider keeps feedback on the machine running the API. The optional
hosted provider sends submitted text to the configured endpoint, so a production
deployment should require an approved provider and a documented retention
policy. Operational metrics store counts, latency, versions, and error classes
without storing the original feedback text.

The pipeline redacts common email addresses and URLs before feature extraction.
This is a useful baseline, not a complete personal-data detection system.

## Model limitations

The included dataset is small and curated for reproducible development tests.
Its evaluation results should not be interpreted as production performance.
The deterministic provider relies on visible keywords and can miss unfamiliar
wording, sarcasm, multilingual feedback, and feedback containing several issues.

Before production use, the team should expand the labeled dataset, measure
performance separately for important user groups, review incorrect predictions,
and compare the local baseline with a hosted model under the same evaluation
contract.

## Product safeguards

- Recommendations are presented as decision support rather than automatic
  product decisions.
- Confidence and scoring components remain visible to reviewers.
- Request size and text length are limited at the API boundary.
- Credentials are loaded from environment variables and excluded from Git.
- Provider failures return a safe recovery message rather than internal details.

