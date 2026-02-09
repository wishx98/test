from __future__ import annotations

from typing import Any, Dict


def run(payload: Dict[str, Any]) -> Dict[str, Any]:
    mode = payload.get("mode")
    query = payload.get("query", "")
    intent = {
        "mode": mode,
        "use_case": query,
        "modalities": ["vision"] if "图" in query or "视觉" in query or "VLM" in query else ["text"],
        "constraints": {},
        "ttl_minutes": 60,
        "budget_usd": 5.0,
        "privacy_level": "standard",
        "latency_target_ms": 120,
        "region_preference": "cn-beijing" if "beijing" in query or "北京" in query else None,
        "near_node_preference": "near" if "近端" in query else None,
        "pipeline_description": query,
    }
    return {k: v for k, v in intent.items() if v is not None}
