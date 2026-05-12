# Product Discovery Copilot

Product Discovery Copilot is an early AI product prototype for turning raw user
feedback into structured product insights. The project is being developed for
small product teams that need to identify repeated pain points before deciding
what belongs in an MVP.

## Planned capabilities

- Accept feedback from interviews, surveys, and support records
- Group feedback into product themes
- Estimate sentiment and urgency
- Produce an explainable priority score
- Present results through a React dashboard
- Support a Python API and reproducible model pipeline

## Initial architecture

```text
React interface -> Python API -> analysis service -> ranked insights
```

The first milestone focuses on product requirements, API boundaries, and a
deterministic local baseline that can be tested without an external account.

