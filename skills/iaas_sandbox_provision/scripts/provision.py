from __future__ import annotations

from datetime import datetime, timedelta
from typing import Any, Dict


def run(payload: Dict[str, Any]) -> Dict[str, Any]:
    resource = payload["resource"]
    ttl_minutes = payload.get("policy", {}).get("budgets", {}).get("ttl_minutes", 60)
    expiry = datetime.utcnow() + timedelta(minutes=ttl_minutes)
    return {
        "sandbox_id": "sbx-001",
        "resource": resource,
        "ttl_expiry": expiry.isoformat(),
        "runtime": "mock-docker",
    }
