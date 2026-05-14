# Product Brief

## Problem

Early product teams receive feedback through surveys, support tickets,
interviews, and chat logs. The information is valuable but difficult to compare.
Manual review is slow, repeated issues are missed, and the loudest request can
be mistaken for the most important one.

## Users

- Product managers deciding what belongs in an MVP
- Designers looking for repeated usability problems
- Engineers estimating the impact and urgency of technical work
- Data scientists evaluating whether an automated insight is trustworthy

## Proposed MVP

Product Discovery Copilot accepts feedback as pasted text or a CSV upload. It
returns a theme, sentiment, urgency level, confidence score, and an explainable
priority score. A dashboard summarizes the results and recommends the next
product action.

## Success measures

| Measure | MVP target |
| --- | ---: |
| API response time for 100 items | Under 2 seconds locally |
| Items assigned a theme | 95% or more |
| Priority score with explanation | 100% |
| Keyboard-completable analysis flow | Yes |
| Failed requests with useful recovery guidance | 100% |

## Non-goals

- Replacing product judgment
- Making decisions about individual users
- Training on private customer data
- Claiming that rule-based predictions are equivalent to a production LLM

