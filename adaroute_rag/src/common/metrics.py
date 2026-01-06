"""Simple in-memory metrics collection."""
import time
from collections import defaultdict
from dataclasses import dataclass, field
from typing import Any, Dict

from threading import Lock


@dataclass
class ComponentMetrics:
    """Metrics for a single component."""

    count: int = 0
    total_latency_ms: float = 0.0
    errors: int = 0

    @property
    def avg_latency_ms(self) -> float:
        """Calculate average latency in milliseconds."""
        if self.count == 0:
            return 0.0
        return self.total_latency_ms / self.count


class MetricsCollector:
    """Thread-safe in-memory metrics collector."""

    def __init__(self):
        self._metrics: Dict[str, ComponentMetrics] = defaultdict(ComponentMetrics)
        self._lock = Lock()

    def record(self, component: str, latency_ms: float, error: bool = False) -> None:
        """Record a metric for a component."""
        with self._lock:
            metrics = self._metrics[component]
            metrics.count += 1
            metrics.total_latency_ms += latency_ms
            if error:
                metrics.errors += 1

    def get_metrics(self) -> Dict[str, Any]:
        """Get all metrics as a dictionary."""
        with self._lock:
            return {
                component: {
                    "count": m.count,
                    "avg_latency_ms": round(m.avg_latency_ms, 2),
                    "errors": m.errors,
                }
                for component, m in self._metrics.items()
            }

    def reset(self) -> None:
        """Reset all metrics."""
        with self._lock:
            self._metrics.clear()


# Global metrics collector instance
metrics_collector = MetricsCollector()


def record_metric(component: str, latency_ms: float, error: bool = False) -> None:
    """Record a metric (convenience function)."""
    metrics_collector.record(component, latency_ms, error)



