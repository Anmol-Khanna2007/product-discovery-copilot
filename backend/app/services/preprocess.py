import re
from collections.abc import Iterable

from app.schemas import FeedbackInput

TOKEN_PATTERN = re.compile(r"[a-z0-9']+")


def tokenize(text: str) -> list[str]:
    """Return lowercase word-like tokens without retaining punctuation."""
    return TOKEN_PATTERN.findall(text.lower())


def deduplicate(items: Iterable[FeedbackInput]) -> tuple[list[FeedbackInput], int]:
    """Deduplicate normalized feedback while preserving the original order."""
    unique: list[FeedbackInput] = []
    seen: set[str] = set()
    duplicates = 0

    for item in items:
        key = " ".join(tokenize(item.text))
        if key in seen:
            duplicates += 1
            continue
        seen.add(key)
        unique.append(item)

    return unique, duplicates

