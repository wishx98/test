from __future__ import annotations

from typing import Any, Dict


def run(payload: Dict[str, Any]) -> Dict[str, Any]:
    sandbox = payload["sandbox"]
    return {"mcp_control_endpoint": f"http://localhost:9000/mcp/{sandbox['sandbox_id']}"}
