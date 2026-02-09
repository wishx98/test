from __future__ import annotations

from typing import Any, Dict


def run(payload: Dict[str, Any]) -> Dict[str, Any]:
    services = payload["services"]["services"]
    mapping = {}
    for service in services:
        mapping[service["service_type"]] = service
    step_endpoints = {
        "denoise": mapping["denoise"]["endpoints"][0],
        "extract_person": mapping["extract_person"]["endpoints"][0],
        "change_background": mapping["change_background"]["endpoints"][0],
        "beautify_person": mapping["beautify_person"]["endpoints"][0],
    }
    return {
        "dag": payload["graph"],
        "placements": payload["placements"]["placements"],
        "step_endpoints": step_endpoints,
        "tracking_id": "trk-paas-001",
        "budgets": {"latency_ms": 120, "cost_rate": 1.0},
        "policy_version": "v1",
    }
