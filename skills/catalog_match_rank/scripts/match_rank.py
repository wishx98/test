from __future__ import annotations

from typing import Any, Dict

from agent.catalog import match_rank_resources, match_rank_services


def run(payload: Dict[str, Any]) -> Dict[str, Any]:
    mode = payload.get("mode")
    if mode == "resource":
        result = match_rank_resources(payload["catalog"], payload.get("region"), payload.get("min_gpu"))
    else:
        result = match_rank_services(
            payload["catalog"],
            payload.get("capability_tags", []),
            payload.get("constraints", {}),
            payload.get("preferences", {}),
        )
    return {"candidates": result.candidates, "chosen": result.chosen}
