import json
import math
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path

from copilot_pipeline.ingestion import LabeledFeedback
from copilot_pipeline.preprocessing import features


@dataclass(frozen=True)
class Prediction:
    label: str
    confidence: float


class MultinomialNaiveBayes:
    """Small inspectable classifier with JSON artifact serialization."""

    artifact_version = "theme-nb-v1"

    def __init__(self, smoothing: float = 1.0) -> None:
        self.smoothing = smoothing
        self.class_counts: Counter[str] = Counter()
        self.feature_counts: dict[str, Counter[str]] = defaultdict(Counter)
        self.feature_totals: Counter[str] = Counter()
        self.vocabulary: set[str] = set()

    def fit(self, records: list[LabeledFeedback]) -> "MultinomialNaiveBayes":
        if not records:
            raise ValueError("training records cannot be empty")
        for record in records:
            vector = features(record.text)
            self.class_counts[record.label] += 1
            self.feature_counts[record.label].update(vector)
            self.feature_totals[record.label] += sum(vector.values())
            self.vocabulary.update(vector)
        return self

    def predict(self, text: str) -> Prediction:
        if not self.class_counts:
            raise RuntimeError("model must be fitted before prediction")
        vector = features(text)
        total_documents = sum(self.class_counts.values())
        vocabulary_size = max(1, len(self.vocabulary))
        scores: dict[str, float] = {}

        for label, document_count in self.class_counts.items():
            score = math.log(document_count / total_documents)
            denominator = self.feature_totals[label] + self.smoothing * vocabulary_size
            for feature, count in vector.items():
                numerator = self.feature_counts[label][feature] + self.smoothing
                score += count * math.log(numerator / denominator)
            scores[label] = score

        best = max(scores, key=scores.get)
        shifted = {
            label: math.exp(score - max(scores.values()))
            for label, score in scores.items()
        }
        confidence = shifted[best] / sum(shifted.values())
        return Prediction(label=best, confidence=round(confidence, 4))

    def save(self, path: str | Path) -> None:
        artifact = {
            "artifact_version": self.artifact_version,
            "smoothing": self.smoothing,
            "class_counts": dict(self.class_counts),
            "feature_counts": {
                label: dict(counts) for label, counts in self.feature_counts.items()
            },
            "feature_totals": dict(self.feature_totals),
            "vocabulary": sorted(self.vocabulary),
        }
        destination = Path(path)
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(json.dumps(artifact, indent=2), encoding="utf-8")

    @classmethod
    def load(cls, path: str | Path) -> "MultinomialNaiveBayes":
        artifact = json.loads(Path(path).read_text(encoding="utf-8"))
        if artifact["artifact_version"] != cls.artifact_version:
            raise ValueError("unsupported model artifact version")
        model = cls(smoothing=float(artifact["smoothing"]))
        model.class_counts.update(artifact["class_counts"])
        for label, counts in artifact["feature_counts"].items():
            model.feature_counts[label].update(counts)
        model.feature_totals.update(artifact["feature_totals"])
        model.vocabulary.update(artifact["vocabulary"])
        return model
