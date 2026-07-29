import asyncio
import json
from pathlib import Path

from app.providers.local import LocalProvider
from app.providers.prompt import PROMPT_VERSION

CASES_PATH = Path(__file__).with_name("cases.json")


async def evaluate() -> dict[str, object]:
    cases = json.loads(CASES_PATH.read_text(encoding="utf-8"))
    provider = LocalProvider()
    results = []

    for case in cases:
        prediction = await provider.analyze(case["input"])
        actual = {
            "theme": prediction.theme,
            "sentiment": prediction.sentiment,
            "urgency": prediction.urgency,
        }
        checks = {
            key: actual[key] == expected
            for key, expected in case["expected"].items()
        }
        results.append(
            {
                "name": case["name"],
                "passed": all(checks.values()),
                "checks": checks,
                "actual": actual,
                "expected": case["expected"],
            }
        )

    passed = sum(result["passed"] for result in results)
    return {
        "prompt_version": PROMPT_VERSION,
        "passed": passed,
        "total": len(results),
        "pass_rate": round(passed / max(1, len(results)), 3),
        "results": results,
    }


if __name__ == "__main__":
    print(json.dumps(asyncio.run(evaluate()), indent=2))

