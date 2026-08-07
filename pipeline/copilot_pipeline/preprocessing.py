import re
from collections import Counter

EMAIL_PATTERN = re.compile(r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", re.IGNORECASE)
URL_PATTERN = re.compile(r"https?://\S+", re.IGNORECASE)
TOKEN_PATTERN = re.compile(r"[a-z0-9']+")

STOP_WORDS = {
    "a",
    "an",
    "and",
    "are",
    "for",
    "i",
    "in",
    "is",
    "it",
    "my",
    "of",
    "on",
    "our",
    "the",
    "to",
    "we",
}


def redact_personal_data(text: str) -> str:
    text = EMAIL_PATTERN.sub("[email]", text)
    return URL_PATTERN.sub("[url]", text)


def features(text: str) -> Counter[str]:
    """Create unigram and adjacent-bigram count features."""
    safe_text = redact_personal_data(text).lower()
    tokens = [
        token for token in TOKEN_PATTERN.findall(safe_text) if token not in STOP_WORDS
    ]
    values = Counter(f"word:{token}" for token in tokens)
    values.update(
        f"bigram:{left}_{right}"
        for left, right in zip(tokens, tokens[1:], strict=False)
    )
    values[f"meta:length_bucket_{min(len(tokens) // 5, 4)}"] += 1
    return values
