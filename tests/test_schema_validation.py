from pathlib import Path
import json

import pytest

jsonschema = pytest.importorskip("jsonschema")
validate = jsonschema.validate


def test_compute_intent_schema():
    schema = json.loads(Path("agent/schemas/compute_intent.json").read_text())
    sample = {
        "mode": "iaas",
        "use_case": "demo",
        "ttl_minutes": 30,
        "budget_usd": 1.0,
        "privacy_level": "standard",
        "latency_target_ms": 100,
        "region_preference": "cn-beijing",
    }
    validate(instance=sample, schema=schema)
