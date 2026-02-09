from __future__ import annotations

from typing import Any, Dict


def run(payload: Dict[str, Any]) -> Dict[str, Any]:
    return {"status": "terminated", "sandbox_id": payload.get("sandbox_id")}
