from pathlib import Path

import pytest

pytest.importorskip("yaml")
pytest.importorskip("jsonschema")

from agent.orchestrator import Orchestrator


def test_iaas_golden_path():
    orchestrator = Orchestrator(Path("skills"))
    result = orchestrator.run_iaas(
        "创建一个目标检测沙箱用于AR眼镜推理，并返回MCP控制端点。地域优先cn-beijing。",
        interactive=False,
        simulate_monitor=False,
    )
    assert "sandbox_id" in result["structured"]


def test_paas_golden_path():
    orchestrator = Orchestrator(Path("skills"))
    result = orchestrator.run_paas(
        "先去噪，再分别提取人像并替换背景，最后对人像美颜；决定哪些放在UE，哪些放在网内近端节点。",
        interactive=False,
        simulate_monitor=False,
    )
    assert "dag" in result["structured"]


def test_maas_golden_path():
    orchestrator = Orchestrator(Path("skills"))
    result = orchestrator.run_maas("使用VLM对图片进行问答。")
    assert result["structured"]["service_id"].startswith("svc-")
