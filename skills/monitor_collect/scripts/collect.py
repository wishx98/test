from __future__ import annotations

from typing import Any, Dict

from agent.monitor import collect_metrics


def run(payload: Dict[str, Any]) -> Dict[str, Any]:
    return collect_metrics(payload.get("seed", 0))
