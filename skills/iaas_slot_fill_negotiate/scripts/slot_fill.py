from __future__ import annotations

from typing import Any, Dict


def run(payload: Dict[str, Any]) -> Dict[str, Any]:
    missing = payload.get("missing", [])
    return {"questions": [f"请提供{slot}" for slot in missing]}
