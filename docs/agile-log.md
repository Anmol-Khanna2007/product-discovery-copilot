# Agile Collaboration Log

This log models how an AI engineer would communicate with product managers,
designers, and data scientists during MVP development.

## Sprint goal

Allow a product manager to turn a small batch of raw feedback into a ranked and
explainable opportunity map without configuring an external AI account.

## Decisions by discipline

| Discipline | Question | Decision |
| --- | --- | --- |
| Product | What is the smallest useful output? | Ranked themes plus a recommended next action |
| Design | How should uncertainty appear? | Show confidence and rationale beside each result |
| Engineering | How can the demo stay reliable? | Default to a deterministic local provider |
| Data science | How is model quality checked? | Version datasets and report accuracy plus macro F1 |
| Security | What should monitoring retain? | Operational counts only, never raw feedback |

## Risks and mitigations

| Risk | Mitigation |
| --- | --- |
| Users treat AI output as a decision | Use decision-support language and show components |
| Hosted model is unavailable | Keep the local provider as a fallback |
| Feedback contains personal data | Redact common identifiers during pipeline preparation |
| Model behavior changes silently | Version prompts, models, datasets, and regression cases |
| Small dataset exaggerates evaluation | Label metrics as demonstration results, not production claims |

## Retrospective

The provider boundary made it possible to develop the interface and API before
choosing a hosted model. The largest remaining product risk is theme quality on
language that does not contain known keywords. A next sprint should include
user-reviewed labels, more varied examples, and a comparison between the local
baseline and a hosted model.

