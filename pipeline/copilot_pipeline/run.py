import argparse
import json
from pathlib import Path

from copilot_pipeline.evaluation import evaluate, label_distribution
from copilot_pipeline.ingestion import load_labeled_csv, split_records
from copilot_pipeline.model import MultinomialNaiveBayes


def run_pipeline(data_path: Path, artifact_dir: Path) -> dict[str, object]:
    records = load_labeled_csv(data_path)
    train, validation = split_records(records)
    model = MultinomialNaiveBayes().fit(train)
    report = evaluate(model, validation)

    artifact_dir.mkdir(parents=True, exist_ok=True)
    model.save(artifact_dir / "theme_model.json")
    metadata: dict[str, object] = {
        "model_version": model.artifact_version,
        "train_records": len(train),
        "validation_records": len(validation),
        "training_distribution": label_distribution(train),
        "evaluation": report.to_dict(),
    }
    (artifact_dir / "metadata.json").write_text(
        json.dumps(metadata, indent=2), encoding="utf-8"
    )
    return metadata


def main() -> None:
    parser = argparse.ArgumentParser(description="Train and evaluate the theme model")
    parser.add_argument("--data", type=Path, required=True)
    parser.add_argument("--artifacts", type=Path, default=Path("artifacts"))
    args = parser.parse_args()
    print(json.dumps(run_pipeline(args.data, args.artifacts), indent=2))


if __name__ == "__main__":
    main()

