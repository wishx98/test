# Core Network Compute Agent (DeepAgents Demo)

A local runnable demo that simulates a core-network compute control-plane agent supporting IaaS, PaaS, and MaaS with progressive-disclosure skills, orchestration, SLA-driven policy, and monitoring-driven updates.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run Demo CLI

```bash
python -m agent.run --scenario iaas --query "创建一个目标检测沙箱用于AR眼镜推理，并返回MCP控制端点。地域优先cn-beijing。"
python -m agent.run --scenario paas --query "先去噪，再分别提取人像并替换背景，最后对人像美颜；决定哪些放在UE，哪些放在网内近端节点。"
python -m agent.run --scenario maas --query "使用VLM对图片进行问答。"
```

Interactive negotiation mode:

```bash
python -m agent.run --scenario iaas --interactive true --query "创建一个目标检测沙箱用于AR眼镜推理，并返回MCP控制端点。"
```

Monitoring simulation:

```bash
python -m agent.run --scenario iaas --simulate_monitor true --query "创建一个目标检测沙箱用于AR眼镜推理，并返回MCP控制端点。"
```

## Optional Demo Services

Start local FastAPI stubs (single app provides all endpoints):

```bash
uvicorn services.app:app --host 0.0.0.0 --port 8001
```

Catalog endpoints reference localhost ports in demo mode.

## Repository Layout

- `agent/` core orchestration, catalogs, policy, telemetry, schemas
- `skills/` Claude-Skills-like folders with progressive disclosure
- `workflows/` YAML workflow definitions
- `services/` optional FastAPI demo endpoints
- `tests/` unit tests

## Demos Included

1. **IaaS**: resource/service discovery, SLA retrieval, slot-filling, match+rank, sandbox provisioning, MCP endpoint, monitor-driven policy update.
2. **PaaS**: DAG planning, placement negotiation, capability match+rank binding, policy updates.
3. **MaaS**: model endpoint selection, SLA binding, service binding output.

## Notes

- No external network calls.
- Endpoints are sourced from catalog entries or runtime tool results.
- Outputs include structured JSON and readable summaries.
