from __future__ import annotations

from typing import Any, Dict


def run(payload: Dict[str, Any]) -> Dict[str, Any]:
    return {
        "placements": {
            "denoise": "NET_NEAR",
            "extract_person": "NET_NEAR",
            "change_background": "NET_NEAR",
            "beautify_person": "UE",
        },
        "near_node_preference": True,
    }
