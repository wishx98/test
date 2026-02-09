from __future__ import annotations

from typing import Any, Dict


def run(payload: Dict[str, Any]) -> Dict[str, Any]:
    placements = payload["placement"]["placements"]
    return {"placements": placements, "strategy": "heuristic"}
