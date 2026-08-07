from dataclasses import dataclass

from app.schemas import Sentiment, Urgency
from app.services.preprocess import tokenize

MODEL_VERSION = "local-keyword-v1.2"
PROMPT_VERSION = "product-insight-v1"

THEME_KEYWORDS: dict[str, set[str]] = {
    "reliability": {
        "bug",
        "broken",
        "crash",
        "error",
        "freeze",
        "failed",
        "failure",
        "offline",
    },
    "performance": {"slow", "latency", "loading", "lag", "faster", "speed", "timeout"},
    "onboarding": {"onboarding", "tutorial", "setup", "start", "confusing", "instructions"},
    "integrations": {
        "integrate",
        "integration",
        "calendar",
        "slack",
        "canvas",
        "api",
        "export",
    },
    "accessibility": {"keyboard", "screen", "reader", "contrast", "captions", "accessible"},
    "collaboration": {"share", "team", "comment", "assign", "collaborate", "permission"},
    "notifications": {"notification", "alert", "reminder", "email", "push"},
}

POSITIVE_WORDS = {
    "easy",
    "excellent",
    "fast",
    "good",
    "helpful",
    "intuitive",
    "love",
    "smooth",
    "useful",
}
NEGATIVE_WORDS = {
    "annoying",
    "bad",
    "blocked",
    "broken",
    "confusing",
    "crash",
    "crashing",
    "critical",
    "difficult",
    "error",
    "hate",
    "slow",
    "unusable",
}
HIGH_URGENCY = {"blocked", "blocking", "critical", "immediately", "urgent", "unusable"}
MEDIUM_URGENCY = {"often", "regularly", "soon", "repeatedly", "keeps", "need"}


@dataclass(frozen=True)
class ModelPrediction:
    theme: str
    sentiment: Sentiment
    urgency: Urgency
    confidence: float
    rationale: str


class LocalInsightModel:
    """Small deterministic baseline that keeps the full demo runnable offline."""

    supported_themes = list(THEME_KEYWORDS) + ["general"]

    def predict(self, text: str) -> ModelPrediction:
        tokens = set(tokenize(text))
        theme, theme_hits = self._theme(tokens)
        sentiment, sentiment_margin = self._sentiment(tokens)
        urgency = self._urgency(tokens, sentiment)

        evidence = len(theme_hits) + abs(sentiment_margin)
        confidence = round(min(0.96, 0.56 + (0.07 * evidence)), 2)
        rationale = self._rationale(theme, theme_hits, sentiment, urgency)
        return ModelPrediction(theme, sentiment, urgency, confidence, rationale)

    @staticmethod
    def _theme(tokens: set[str]) -> tuple[str, set[str]]:
        scores = {
            theme: tokens.intersection(keywords)
            for theme, keywords in THEME_KEYWORDS.items()
        }
        theme = max(scores, key=lambda name: len(scores[name]))
        if not scores[theme]:
            return "general", set()
        return theme, scores[theme]

    @staticmethod
    def _sentiment(tokens: set[str]) -> tuple[Sentiment, int]:
        positive = len(tokens.intersection(POSITIVE_WORDS))
        negative = len(tokens.intersection(NEGATIVE_WORDS))
        margin = positive - negative
        if margin > 0:
            return "positive", margin
        if margin < 0:
            return "negative", margin
        return "neutral", 0

    @staticmethod
    def _urgency(tokens: set[str], sentiment: Sentiment) -> Urgency:
        if tokens.intersection(HIGH_URGENCY):
            return "high"
        if tokens.intersection(MEDIUM_URGENCY) or sentiment == "negative":
            return "medium"
        return "low"

    @staticmethod
    def _rationale(
        theme: str,
        theme_hits: set[str],
        sentiment: Sentiment,
        urgency: Urgency,
    ) -> str:
        evidence = (
            ", ".join(sorted(theme_hits)) if theme_hits else "no specific theme terms"
        )
        return (
            f"Classified as {theme} from {evidence}; the language appears "
            f"{sentiment} with {urgency} urgency."
        )
