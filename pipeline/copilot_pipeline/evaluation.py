from collections import Counter
from dataclasses import asdict, dataclass

from copilot_pipeline.ingestion import LabeledFeedback
from copilot_pipeline.model import MultinomialNaiveBayes


@dataclass(frozen=True)
class EvaluationReport:
    accuracy: float
    macro_f1: float
    evaluated_records: int
    confusion: dict[str, dict[str, int]]

    def to_dict(self) -> dict[str, object]:
        return asdict(self)


def evaluate(
    model: MultinomialNaiveBayes,
    records: list[LabeledFeedback],
) -> EvaluationReport:
    if not records:
        raise ValueError("evaluation records cannot be empty")

    labels = sorted(model.class_counts)
    confusion = {actual: {predicted: 0 for predicted in labels} for actual in labels}
    correct = 0

    for record in records:
        prediction = model.predict(record.text).label
        confusion.setdefault(record.label, {label: 0 for label in labels})
        confusion[record.label][prediction] += 1
        correct += int(prediction == record.label)

    f1_scores = []
    for label in labels:
        true_positive = confusion[label][label]
        false_positive = sum(
            confusion[actual][label] for actual in confusion if actual != label
        )
        false_negative = sum(
            count for predicted, count in confusion[label].items() if predicted != label
        )
        precision = true_positive / max(1, true_positive + false_positive)
        recall = true_positive / max(1, true_positive + false_negative)
        f1 = 2 * precision * recall / max(1e-9, precision + recall)
        f1_scores.append(f1)

    return EvaluationReport(
        accuracy=round(correct / len(records), 4),
        macro_f1=round(sum(f1_scores) / len(f1_scores), 4),
        evaluated_records=len(records),
        confusion=confusion,
    )


def label_distribution(records: list[LabeledFeedback]) -> dict[str, float]:
    counts = Counter(record.label for record in records)
    total = max(1, len(records))
    return {label: round(count / total, 4) for label, count in sorted(counts.items())}
