from __future__ import annotations

from typing import Any, Dict

from agent.policy import build_session_policy


def run(payload: Dict[str, Any]) -> Dict[str, Any]:
    policy = build_session_policy(payload["session_id"], payload["user_id"], payload["sla"])
    return policy.as_dict()
