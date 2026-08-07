from collections import defaultdict

from app.schemas import Insight, ThemeSummary

RECOMMENDATIONS = {
    "reliability": "Stabilize the failing flow before expanding its feature set.",
    "performance": "Measure the slow path and set a user-visible latency target.",
    "onboarding": "Prototype a shorter guided first-run experience with new users.",
    "integrations": (
        "Validate the highest-frequency integration before building connectors."
    ),
    "accessibility": "Run a keyboard and screen-reader review with affected users.",
    "collaboration": "Map roles and sharing permissions before changing the team workflow.",
    "notifications": "Test timing and control preferences before adding more alerts.",
    "general": "Interview users to turn the broad signal into a testable pain point.",
}


def summarize_themes(insights: list[Insight]) -> list[ThemeSummary]:
    grouped: dict[str, list[Insight]] = defaultdict(list)
    for insight in insights:
        grouped[insight.theme].append(insight)

    summaries = [
        ThemeSummary(
            theme=theme,
            item_count=len(items),
            average_priority=round(
                sum(item.priority_score for item in items) / len(items), 1
            ),
            recommendation=RECOMMENDATIONS[theme],
        )
        for theme, items in grouped.items()
    ]
    return sorted(summaries, key=lambda item: item.average_priority, reverse=True)
