from __future__ import annotations

from typing import Any, Dict

from agent.catalog import resource_catalog


def run(payload: Dict[str, Any]) -> Dict[str, Any]:
    return resource_catalog()
