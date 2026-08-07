import csv
from collections import Counter
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class LabeledFeedback:
    text: str
    label: str
    source: str


def load_labeled_csv(path: str | Path) -> list[LabeledFeedback]:
    """Load and validate the labeled CSV contract."""
    records: list[LabeledFeedback] = []
    with Path(path).open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        required = {"text", "label", "source"}
        if not reader.fieldnames or not required.issubset(reader.fieldnames):
            raise ValueError(f"CSV must contain columns: {sorted(required)}")

        for row_number, row in enumerate(reader, start=2):
            text = (row["text"] or "").strip()
            label = (row["label"] or "").strip().lower()
            source = (row["source"] or "").strip().lower()
            if len(text) < 3 or not label or not source:
                raise ValueError(f"Invalid record on row {row_number}")
            records.append(LabeledFeedback(text=text, label=label, source=source))

    if not records:
        raise ValueError("Dataset is empty")
    return records


def split_records(
    records: list[LabeledFeedback], validation_every: int = 4
) -> tuple[list[LabeledFeedback], list[LabeledFeedback]]:
    """Create a deterministic label-stratified split for small datasets."""
    if validation_every < 2:
        raise ValueError("validation_every must be at least 2")
    positions: Counter[str] = Counter()
    train: list[LabeledFeedback] = []
    validation: list[LabeledFeedback] = []
    for item in records:
        positions[item.label] += 1
        target = validation if positions[item.label] % validation_every == 0 else train
        target.append(item)
    if not train or not validation:
        raise ValueError("Dataset is too small for the requested split")
    return train, validation
