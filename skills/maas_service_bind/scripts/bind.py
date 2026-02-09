from __future__ import annotations

from typing import Any, Dict


def run(payload: Dict[str, Any]) -> Dict[str, Any]:
    service = payload["selection"]["service"]
    return {
        "service_id": service["service_id"],
        "capability": service["service_type"],
        "endpoint": service["endpoints"][0],
        "auth_handle_ref": "auth-maas-001",
        "qos_profile": payload["policy_state"]["current_qos_profile"],
        "budgets": payload["policy_state"]["budgets"],
        "policy_version": payload["policy_state"]["current_policy_version"],
    }
