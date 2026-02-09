"""Policy engine and governance window logic."""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta
from typing import Any, Dict


@dataclass
class GovernanceWindow:
    start: datetime
    end: datetime

    def as_dict(self) -> Dict[str, str]:
        return {"start": self.start.isoformat(), "end": self.end.isoformat()}


@dataclass
class SessionPolicy:
    session_id: str
    user_id: str
    governance_window: GovernanceWindow
    budgets: Dict[str, float]
    current_policy_version: str
    current_qos_profile: str
    allowed_actions: list[str]
    last_negotiation_result: str

    def as_dict(self) -> Dict[str, Any]:
        return {
            "session_id": self.session_id,
            "user_id": self.user_id,
            "governance_window": self.governance_window.as_dict(),
            "budgets": self.budgets,
            "current_policy_version": self.current_policy_version,
            "current_qos_profile": self.current_qos_profile,
            "allowed_actions": self.allowed_actions,
            "last_negotiation_result": self.last_negotiation_result,
        }


def build_session_policy(session_id: str, user_id: str, sla: Dict[str, Any]) -> SessionPolicy:
    window = GovernanceWindow(
        start=datetime.utcnow(),
        end=datetime.utcnow() + timedelta(seconds=sla["governance_window_seconds"]),
    )
    return SessionPolicy(
        session_id=session_id,
        user_id=user_id,
        governance_window=window,
        budgets={"latency_ms": sla["latency_target_ms"], "cost_rate": sla["max_cost_rate"]},
        current_policy_version=sla["policy_version"],
        current_qos_profile=sla["qos_profile_id"],
        allowed_actions=["provision", "deploy", "update"],
        last_negotiation_result="none",
    )
