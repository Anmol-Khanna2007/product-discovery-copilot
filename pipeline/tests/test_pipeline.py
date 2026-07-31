from copilot_pipeline.evaluation import evaluate
from copilot_pipeline.ingestion import LabeledFeedback, split_records
from copilot_pipeline.model import MultinomialNaiveBayes
from copilot_pipeline.monitoring import compare_distributions
from copilot_pipeline.preprocessing import features, redact_personal_data


def records() -> list[LabeledFeedback]:
    return [
        LabeledFeedback("The app crashes with an error", "reliability", "support"),
        LabeledFeedback("The report freezes", "reliability", "survey"),
        LabeledFeedback("Calendar integration is needed", "integrations", "survey"),
        LabeledFeedback("Please add an export API", "integrations", "interview"),
    ]


def test_redacts_personal_data_before_feature_creation() -> None:
    safe = redact_personal_data("Email person@example.com or visit https://example.com")
    assert "person@example.com" not in safe
    assert "https://" not in safe
    assert features(safe)


def test_model_can_save_and_load(tmp_path) -> None:
    model = MultinomialNaiveBayes().fit(records())
    path = tmp_path / "model.json"
    model.save(path)
    loaded = MultinomialNaiveBayes.load(path)
    assert loaded.predict("The app has a crash error").label == "reliability"


def test_evaluation_and_drift_reports_are_bounded() -> None:
    train, validation = split_records(records(), validation_every=2)
    report = evaluate(MultinomialNaiveBayes().fit(train), validation)
    drift = compare_distributions({"a": 0.5, "b": 0.5}, {"a": 0.9, "b": 0.1})
    assert 0 <= report.accuracy <= 1
    assert drift.alert
    assert drift.total_variation_distance == 0.4

