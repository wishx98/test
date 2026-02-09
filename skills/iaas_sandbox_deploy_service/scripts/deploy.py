from __future__ import annotations

from typing import Any, Dict


def run(payload: Dict[str, Any]) -> Dict[str, Any]:
    service = payload["service"]
    return {
        "service_id": service["service_id"],
        "service_endpoints": service["endpoints"],
        "status": "deployed",
    }
