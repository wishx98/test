from __future__ import annotations

from typing import Any, Dict

from agent.catalog import service_catalog


def run(payload: Dict[str, Any]) -> Dict[str, Any]:
    return service_catalog()
