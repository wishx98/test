from __future__ import annotations

from typing import Any, Dict


def run(payload: Dict[str, Any]) -> Dict[str, Any]:
    intent = payload["intent"]
    services = payload["services"]["services"]
    target = "vlm" if "图" in intent.get("use_case", "") or "图片" in intent.get("use_case", "") else "llm"
    chosen = next(s for s in services if s["service_type"] == target)
    return {"service": chosen}
