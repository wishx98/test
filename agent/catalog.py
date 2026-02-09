"""Service and resource catalog with capability matching and ranking."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, List, Tuple


@dataclass
class MatchResult:
    candidates: List[Dict[str, Any]]
    chosen: Dict[str, Any]


def resource_catalog() -> Dict[str, Any]:
    return {
        "regions": [
            {
                "region": "cn-beijing",
                "specs": [
                    {
                        "cpu": 4,
                        "gpu": 0,
                        "memory_gb": 8.0,
                        "network_mbps": 500.0,
                        "price_per_hour": 0.2,
                        "latency_ms": 8.0,
                        "available": True,
                        "capability_tags": ["cpu", "low_latency"],
                    },
                    {
                        "cpu": 8,
                        "gpu": 1,
                        "memory_gb": 16.0,
                        "network_mbps": 1000.0,
                        "price_per_hour": 0.7,
                        "latency_ms": 6.0,
                        "available": True,
                        "capability_tags": ["gpu", "low_latency"],
                    },
                ],
            },
            {
                "region": "cn-shanghai",
                "specs": [
                    {
                        "cpu": 4,
                        "gpu": 0,
                        "memory_gb": 8.0,
                        "network_mbps": 300.0,
                        "price_per_hour": 0.18,
                        "latency_ms": 10.0,
                        "available": True,
                        "capability_tags": ["cpu"],
                    }
                ],
            },
        ]
    }


def service_catalog() -> Dict[str, Any]:
    return {
        "services": [
            {
                "service_id": "svc-obj-det-v1",
                "name": "目标检测服务（YOLOv8）",
                "service_type": "object_detection",
                "version": "1.0.0",
                "docker_image": "registry.example.com/object-detection-yolo:v1.0",
                "sla": {"latency_ms": 100, "availability": 0.99, "throughput_fps": 30},
                "policies": {"gpu_required": True, "max_concurrency": 10},
                "dependencies": ["opencv", "torch", "numpy", "ultralytics"],
                "capability_tags": ["vision", "object_detection", "gpu"],
                "hard_constraints": {"requires_gpu": True},
                "soft_preferences": {"prefer_region": "cn-beijing"},
                "required_inputs": ["image"],
                "outputs": ["bboxes"],
                "endpoints": ["http://localhost:8001/object-detect"],
            },
            {
                "service_id": "svc-denoise-v1",
                "name": "去噪服务",
                "service_type": "denoise",
                "version": "1.0.0",
                "docker_image": "registry.example.com/denoise:v1.0",
                "sla": {"latency_ms": 80, "availability": 0.99, "throughput_fps": 24},
                "policies": {},
                "dependencies": [],
                "capability_tags": ["vision", "denoise"],
                "hard_constraints": {},
                "soft_preferences": {"prefer_near_node": True},
                "required_inputs": ["image"],
                "outputs": ["image"],
                "endpoints": ["http://localhost:8002/denoise"],
            },
            {
                "service_id": "svc-extract-person-v1",
                "name": "人像提取服务",
                "service_type": "extract_person",
                "version": "1.0.0",
                "docker_image": "registry.example.com/extract-person:v1.0",
                "sla": {"latency_ms": 90, "availability": 0.99, "throughput_fps": 20},
                "policies": {},
                "dependencies": [],
                "capability_tags": ["vision", "segmentation"],
                "hard_constraints": {},
                "soft_preferences": {"prefer_near_node": True},
                "required_inputs": ["image"],
                "outputs": ["mask"],
                "endpoints": ["http://localhost:8003/extract"],
            },
            {
                "service_id": "svc-change-bg-v1",
                "name": "背景替换服务",
                "service_type": "change_background",
                "version": "1.0.0",
                "docker_image": "registry.example.com/change-bg:v1.0",
                "sla": {"latency_ms": 110, "availability": 0.99, "throughput_fps": 20},
                "policies": {},
                "dependencies": [],
                "capability_tags": ["vision", "background"],
                "hard_constraints": {},
                "soft_preferences": {"prefer_near_node": True},
                "required_inputs": ["image", "mask"],
                "outputs": ["image"],
                "endpoints": ["http://localhost:8004/change-bg"],
            },
            {
                "service_id": "svc-beautify-v1",
                "name": "人像美颜服务",
                "service_type": "beautify_person",
                "version": "1.0.0",
                "docker_image": "registry.example.com/beautify:v1.0",
                "sla": {"latency_ms": 70, "availability": 0.99, "throughput_fps": 25},
                "policies": {},
                "dependencies": [],
                "capability_tags": ["vision", "beautify"],
                "hard_constraints": {},
                "soft_preferences": {"prefer_near_node": True},
                "required_inputs": ["image"],
                "outputs": ["image"],
                "endpoints": ["http://localhost:8005/beautify"],
            },
            {
                "service_id": "svc-llm-v1",
                "name": "通用LLM服务",
                "service_type": "llm",
                "version": "1.0.0",
                "docker_image": "registry.example.com/llm:v1.0",
                "sla": {"latency_ms": 200, "availability": 0.99, "throughput_fps": 5},
                "policies": {},
                "dependencies": [],
                "capability_tags": ["language", "llm"],
                "hard_constraints": {},
                "soft_preferences": {"prefer_region": "cn-beijing"},
                "required_inputs": ["text"],
                "outputs": ["text"],
                "endpoints": ["http://localhost:8006/llm"],
            },
            {
                "service_id": "svc-vlm-v1",
                "name": "视觉问答VLM",
                "service_type": "vlm",
                "version": "1.0.0",
                "docker_image": "registry.example.com/vlm:v1.0",
                "sla": {"latency_ms": 250, "availability": 0.99, "throughput_fps": 4},
                "policies": {},
                "dependencies": [],
                "capability_tags": ["vision", "vlm"],
                "hard_constraints": {},
                "soft_preferences": {"prefer_region": "cn-beijing"},
                "required_inputs": ["image", "text"],
                "outputs": ["text"],
                "endpoints": ["http://localhost:8007/vlm"],
            },
        ]
    }


def _score_candidate(candidate: Dict[str, Any], preferences: Dict[str, Any]) -> float:
    score = 0.0
    prefer_region = preferences.get("prefer_region")
    if prefer_region and candidate.get("region") == prefer_region:
        score += 2.0
    if preferences.get("prefer_near_node"):
        score += 1.0
    return score


def match_rank_resources(
    catalog: Dict[str, Any],
    region_preference: str | None,
    min_gpu: int | None,
) -> MatchResult:
    candidates: List[Dict[str, Any]] = []
    for region in catalog["regions"]:
        if region_preference and region["region"] != region_preference:
            continue
        for spec in region["specs"]:
            if not spec["available"]:
                continue
            if min_gpu is not None and spec["gpu"] < min_gpu:
                continue
            candidates.append({"region": region["region"], **spec})
    candidates.sort(key=lambda c: (c["price_per_hour"], c["latency_ms"]))
    chosen = candidates[0] if candidates else {}
    return MatchResult(candidates=candidates, chosen=chosen)


def match_rank_services(
    catalog: Dict[str, Any],
    capability_tags: List[str],
    constraints: Dict[str, Any],
    preferences: Dict[str, Any],
) -> MatchResult:
    candidates: List[Tuple[Dict[str, Any], float]] = []
    for service in catalog["services"]:
        if any(tag not in service["capability_tags"] for tag in capability_tags):
            continue
        if constraints.get("requires_gpu") and not service["policies"].get("gpu_required"):
            continue
        score = _score_candidate({"region": preferences.get("region")}, preferences)
        candidates.append((service, score))
    ranked = sorted(candidates, key=lambda item: (-item[1], item[0]["service_id"]))
    chosen = ranked[0][0] if ranked else {}
    return MatchResult(candidates=[c for c, _ in ranked], chosen=chosen)
