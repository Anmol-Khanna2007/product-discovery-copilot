# User Stories and Acceptance Criteria

## Epic: analyze feedback

**As a product manager,** I want to submit several feedback statements so that
I can see the issues that deserve attention first.

Acceptance criteria:

1. The form accepts one statement per line.
2. Empty lines and duplicate lines are removed.
3. The result shows sentiment, theme, urgency, confidence, and priority.
4. A failure explains what happened and how to retry.

## Epic: understand the model

**As a data scientist,** I want every priority score to include its inputs so
that I can challenge the result.

Acceptance criteria:

1. The response includes the score components.
2. Model and prompt versions are returned by the API.
3. Monitoring counters do not store the original feedback text.

## Epic: collaborate on an MVP

**As an engineer or designer,** I want a compact summary of repeated pain
points so that my team can discuss an MVP in a planning meeting.

Acceptance criteria:

1. The dashboard ranks themes by total priority.
2. Each theme includes a plain-language recommendation.
3. Results can be downloaded as JSON for later discussion.

