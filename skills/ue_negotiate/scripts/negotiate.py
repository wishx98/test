from __future__ import annotations

from typing import Any, Dict


def run(payload: Dict[str, Any]) -> Dict[str, Any]:
    proposal = payload["proposal"]
    interactive = payload.get("interactive", False)
    accepted = True
    rationale = "auto-accepted"
    if interactive:
        answer = input("是否接受策略更新? (y/n): ")
        accepted = answer.lower().startswith("y")
        rationale = "user-accepted" if accepted else "user-rejected"
    return {
        "accepted": accepted,
        "rationale": rationale,
        "final_policy_version": proposal["new_policy_version"] if accepted else "unchanged",
    }
