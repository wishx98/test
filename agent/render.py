"""Pretty render functions for discovery and bindings."""
from __future__ import annotations

from typing import Any, Dict, List


def render_resources(view: Dict[str, Any]) -> str:
    lines: List[str] = []
    regions = view["regions"]
    lines.append(f"📊 【可用资源列表】共 {sum(len(r['specs']) for r in regions)} 个资源选项")
    for region in regions:
        lines.append(f"┌─ 区域: {region['region']} ({len(region['specs'])} 个规格)")
        for idx, spec in enumerate(region["specs"], start=1):
            prefix = "│  ├─" if idx < len(region["specs"]) else "│  └─"
            lines.append(f"{prefix} 规格 {idx}:")
            lines.append(f"│  │  CPU: {spec['cpu']} 核")
            lines.append(f"│  │  GPU: {spec['gpu']} 核")
            lines.append(f"│  │  内存: {spec['memory_gb']} GB")
            lines.append(f"│  │  网络: {spec['network_mbps']} Mbps")
            lines.append(f"│  │  价格: ${spec['price_per_hour']}/小时")
            lines.append(f"│  │  延迟: {spec['latency_ms']} ms")
            lines.append(f"│  └─ 可用: {'是' if spec['available'] else '否'}")
    return "\n".join(lines)


def render_services(view: Dict[str, Any]) -> str:
    services = view["services"]
    lines = [f"📋 【可用服务列表】共 {len(services)} 个服务"]
    for idx, svc in enumerate(services, start=1):
        prefix = "┌─" if idx < len(services) else "└─"
        lines.append(f"{prefix} 服务 {idx}: {svc['name']}")
        lines.append(f"│  服务ID: {svc['service_id']}")
        lines.append(f"│  服务类型: {svc['service_type']}")
        lines.append(f"│  版本: {svc['version']}")
        lines.append(f"│  镜像: {svc['docker_image']}")
        lines.append(
            "│  SLA: 延迟={latency_ms}ms, 可用性={availability}, 吞吐量={throughput_fps}fps".format(
                **svc["sla"]
            )
        )
        lines.append(
            "│  策略: GPU必需={gpu_required}, 最大并发={max_concurrency}".format(
                gpu_required="是" if svc["policies"].get("gpu_required") else "否",
                max_concurrency=svc["policies"].get("max_concurrency", "N/A"),
            )
        )
        lines.append("└─ 依赖: " + ", ".join(svc["dependencies"]))
    return "\n".join(lines)


def render_binding(title: str, binding: Dict[str, Any]) -> str:
    lines = [f"✅ {title}"]
    for key, value in binding.items():
        lines.append(f"- {key}: {value}")
    return "\n".join(lines)
