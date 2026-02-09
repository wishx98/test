"""Simulated monitor for metrics and trigger detection."""
from __future__ import annotations

from datetime import datetime
from typing import Any, Dict


def collect_metrics(seed: int = 0) -> Dict[str, Any]:
    base = 100 + seed * 5
    return {
        "latency_ms": base + 50,
        "fps": max(5, 30 - seed * 2),
        "error_rate": 0.02 + seed * 0.01,
        "queue_delay_ms": 20 + seed * 5,
        "cost_rate": 1.2 + seed * 0.1,
        "node_load": 0.7 + seed * 0.05,
        "timestamp": datetime.utcnow().isoformat(),
    }


def detect_violations(metrics: Dict[str, Any], budgets: Dict[str, float]) -> Dict[str, Any]:
    violations = []
    if metrics["latency_ms"] > budgets["latency_ms"]:
        violations.append("latency")
    if metrics["cost_rate"] > budgets["cost_rate"]:
        violations.append("cost_rate")
    return {"violations": violations, "has_violation": bool(violations)}
