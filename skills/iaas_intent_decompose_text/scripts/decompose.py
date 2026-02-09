from __future__ import annotations

from typing import Any, Dict


def run(payload: Dict[str, Any]) -> Dict[str, Any]:
    intent = payload["intent"]
    use_case = intent.get("use_case", "")
    sub_intents = [
        f"解析需求: {use_case}",
        "发现可用IaaS资源与服务",
        "进行SLA与预算匹配",
        "协商沙箱参数并部署服务",
    ]
    return {"sub_intents": sub_intents, "mapping_hints": {"mode": intent.get("mode")}}
