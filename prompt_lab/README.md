# Prompt Evaluation Lab

This small companion project evaluates the product-insight contract against a
versioned set of examples. It demonstrates that prompt engineering includes
testing and measurement, not only writing instructions.

The local provider is used as the reproducible baseline. A hosted provider can
implement the same contract and be compared against the same cases.

Run from the repository root:

```bash
PYTHONPATH=backend python prompt_lab/evaluate_prompts.py
```

The command checks theme, sentiment, and urgency expectations, then prints a
JSON report suitable for CI or a product review.

