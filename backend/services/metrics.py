from dataclasses import dataclass, asdict
from threading import Lock


@dataclass
class MetricsState:
    generation_requests: int = 0
    generation_latency_ms_total: float = 0.0
    review_submissions: int = 0
    due_backlog_last: int = 0

    def to_dict(self) -> dict[str, float]:
        payload = asdict(self)
        if self.generation_requests:
            payload["generation_latency_ms_avg"] = round(
                self.generation_latency_ms_total / self.generation_requests, 2
            )
        else:
            payload["generation_latency_ms_avg"] = 0.0
        return payload


_metrics = MetricsState()
_lock = Lock()


def record_generation_latency(ms: float) -> None:
    with _lock:
        _metrics.generation_requests += 1
        _metrics.generation_latency_ms_total += ms


def record_review_submission() -> None:
    with _lock:
        _metrics.review_submissions += 1


def set_due_backlog(count: int) -> None:
    with _lock:
        _metrics.due_backlog_last = count


def get_metrics_snapshot() -> dict[str, float]:
    with _lock:
        return _metrics.to_dict()
