from dataclasses import asdict, dataclass
from threading import Lock


@dataclass
class MetricsSnapshot:
    requests: int = 0
    processed_items: int = 0
    duplicate_items: int = 0
    failures: int = 0
    total_latency_ms: float = 0.0

    @property
    def average_latency_ms(self) -> float:
        return round(self.total_latency_ms / self.requests, 2) if self.requests else 0.0

    def public_dict(self) -> dict[str, int | float]:
        values = asdict(self)
        values["average_latency_ms"] = self.average_latency_ms
        return values


class InMemoryMetrics:
    """Privacy-aware process metrics that never retain submitted feedback."""

    def __init__(self) -> None:
        self._snapshot = MetricsSnapshot()
        self._lock = Lock()

    def record_success(self, processed: int, duplicates: int, latency_ms: float) -> None:
        with self._lock:
            self._snapshot.requests += 1
            self._snapshot.processed_items += processed
            self._snapshot.duplicate_items += duplicates
            self._snapshot.total_latency_ms += latency_ms

    def record_failure(self) -> None:
        with self._lock:
            self._snapshot.requests += 1
            self._snapshot.failures += 1

    def snapshot(self) -> dict[str, int | float]:
        with self._lock:
            return self._snapshot.public_dict()


metrics = InMemoryMetrics()

