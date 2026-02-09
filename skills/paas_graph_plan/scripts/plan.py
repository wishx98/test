from __future__ import annotations

from typing import Any, Dict


def run(payload: Dict[str, Any]) -> Dict[str, Any]:
    return {
        "nodes": ["denoise", "extract_person", "change_background", "beautify_person"],
        "edges": [
            ["denoise", "extract_person"],
            ["extract_person", "change_background"],
            ["change_background", "beautify_person"],
        ],
    }
