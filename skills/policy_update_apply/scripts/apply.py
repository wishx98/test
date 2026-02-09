from __future__ import annotations

from typing import Any, Dict


def run(payload: Dict[str, Any]) -> Dict[str, Any]:
    proposal = payload["proposal"]
    policy_state = payload["policy_state"]
    policy_state["current_policy_version"] = proposal["new_policy_version"]
    policy_state["last_negotiation_result"] = "accepted"
    return policy_state
