"""Rolling metrics aggregator for telemetry dashboards."""
from collections import deque
from typing import Deque, Dict


class MetricsAggregator:
    """Tracks historical query latencies and citation confidence distributions in a bounded window."""

    def __init__(self, max_samples: int = 1000):
        self.max_samples = max_samples
        self.latencies_ms: Deque[float] = deque(maxlen=max_samples)
        self.confidences: Deque[float] = deque(maxlen=max_samples)

    def record(self, latency_ms: float, confidence: float):
        self.latencies_ms.append(latency_ms)
        self.confidences.append(confidence)

    def percentile_latency(self, p: float) -> float:
        if not self.latencies_ms:
            return 0.0
        s = sorted(self.latencies_ms)
        idx = min(len(s) - 1, max(0, int(round((p / 100.0) * (len(s) - 1)))))
        return round(s[idx], 2)

    def summary(self) -> Dict[str, float]:
        n = len(self.latencies_ms)
        avg_conf = round(sum(self.confidences) / n, 4) if n else 0.0
        return {"count": n, "p50_ms": self.percentile_latency(50), "p95_ms": self.percentile_latency(95), "avg_confidence": avg_conf}
