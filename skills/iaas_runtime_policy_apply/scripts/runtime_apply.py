from __future__ import annotations

from typing import Any, Dict


def run(payload: Dict[str, Any]) -> Dict[str, Any]:
    return {"status": "applied", "policy_version": payload["policy_state"]["current_policy_version"]}
