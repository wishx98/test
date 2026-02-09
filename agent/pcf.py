"""Simulated PCF storing SLA policies."""
from __future__ import annotations

from typing import Dict, Any


PCF_STORE: Dict[str, Dict[str, Any]] = {
    "user-default": {
        "qos_profile_id": "qos-standard",
        "latency_target_ms": 120,
        "availability": 0.99,
        "throughput_fps": 30,
        "max_cost_rate": 1.0,
        "privacy_level": "standard",
        "governance_window_seconds": 600,
        "policy_version": "v1",
    }
}


def get_sla(user_id: str) -> Dict[str, Any]:
    return PCF_STORE.get(user_id, PCF_STORE["user-default"])
