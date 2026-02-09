from __future__ import annotations

from typing import Any, Dict


def run(payload: Dict[str, Any]) -> Dict[str, Any]:
    violations = payload["violations"]["violations"]
    policy_state = payload["policy_state"]
    return {
        "reason": "SLA violations detected",
        "detected_violations": violations,
        "proposed_changes": {"scale": "up", "qos": "relaxed"},
        "expected_impact": {"latency": "improve", "cost": "increase", "privacy": "unchanged"},
        "requires_ue_ack": True,
        "new_policy_version": f"{policy_state['current_policy_version']}-u1",
    }
