from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class DriftReport:
    total_variation_distance: float
    alert: bool
    threshold: float

    def to_dict(self) -> dict[str, float | bool]:
        return asdict(self)


def compare_distributions(
    baseline: dict[str, float],
    current: dict[str, float],
    threshold: float = 0.2,
) -> DriftReport:
    """Compare label mixes using total variation distance."""
    labels = set(baseline) | set(current)
    distance = 0.5 * sum(
        abs(baseline.get(label, 0.0) - current.get(label, 0.0)) for label in labels
    )
    distance = round(distance, 4)
    return DriftReport(
        total_variation_distance=distance,
        alert=distance >= threshold,
        threshold=threshold,
    )

