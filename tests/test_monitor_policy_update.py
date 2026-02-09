from pathlib import Path

import pytest

pytest.importorskip("yaml")
pytest.importorskip("jsonschema")

from agent.orchestrator import Orchestrator


def test_monitor_trigger_policy_update():
    orchestrator = Orchestrator(Path("skills"))
    result = orchestrator.run_iaas(
        "创建一个目标检测沙箱用于AR眼镜推理，并返回MCP控制端点。",
        interactive=False,
        simulate_monitor=True,
    )
    assert result["structured"]["policy_version"].startswith("v1")
