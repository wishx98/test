from __future__ import annotations

from typing import Any, Dict

from agent.pcf import get_sla


def run(payload: Dict[str, Any]) -> Dict[str, Any]:
    return get_sla(payload["user_id"])
