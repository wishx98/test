"""Workflow runner with multi-turn negotiation and monitor loop."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict

import yaml

from agent.catalog import match_rank_resources, match_rank_services, resource_catalog, service_catalog
from agent.executor import SkillExecutor
from agent.monitor import collect_metrics, detect_violations
from agent.pcf import get_sla
from agent.policy import build_session_policy
from agent.render import render_binding, render_resources, render_services
from agent.session import SessionState, interactive_fill
from agent.telemetry import AuditTrail


class Orchestrator:
    def __init__(self, skills_root: Path) -> None:
        self.audit = AuditTrail()
        self.executor = SkillExecutor(skills_root, self.audit)

    def _load_workflow(self, path: Path) -> Dict[str, Any]:
        return yaml.safe_load(path.read_text())

    def run_iaas(self, query: str, interactive: bool, simulate_monitor: bool) -> Dict[str, Any]:
        workflow = self._load_workflow(Path("workflows/iaas_apply_sandbox.yaml"))
        self.audit.add("workflow_loaded", workflow=workflow["name"])
        sla = self.executor.execute("pcf_get_sla", {"user_id": "user-default"})
        resources = self.executor.execute("catalog_query_resources", {})
        services = self.executor.execute("catalog_query_services", {})
        intent = self.executor.execute("intent_parse", {"mode": "iaas", "query": query})
        policy_state = self.executor.execute(
            "policy_apply_session",
            {"session_id": "sess-iaas", "user_id": "user-default", "sla": sla},
        )
        self.executor.execute("iaas_intent_decompose_text", {"intent": intent})
        state = SessionState(session_id="sess-iaas", user_id="user-default", intent=intent)
        required = ["region", "gpu", "ttl_minutes", "budget_usd", "ports", "egress"]
        while missing := state.missing_slots(required):
            slot = missing[0]
            if interactive:
                interactive_fill(state, slot, f"请输入{slot}")
            else:
                defaults = {
                    "region": intent.get("region_preference", "cn-beijing"),
                    "gpu": 1,
                    "ttl_minutes": intent.get("ttl_minutes", 60),
                    "budget_usd": intent.get("budget_usd", 5),
                    "ports": [8080],
                    "egress": "restricted",
                }
                state.update_slot(slot, defaults[slot])
        match_resources = match_rank_resources(resources, state.slots["region"], state.slots["gpu"])
        match_services = match_rank_services(
            services,
            ["object_detection", "vision"],
            {"requires_gpu": True},
            {"region": state.slots["region"]},
        )
        sandbox = self.executor.execute(
            "iaas_sandbox_provision", {"resource": match_resources.chosen, "policy": policy_state}
        )
        deployment = self.executor.execute(
            "iaas_sandbox_deploy_service",
            {"sandbox": sandbox, "service": match_services.chosen},
        )
        mcp = self.executor.execute("iaas_sandbox_configure_mcp", {"sandbox": sandbox})
        binding = {
            "sandbox_id": sandbox["sandbox_id"],
            "chosen_resource": match_resources.chosen,
            "chosen_service": match_services.chosen,
            "service_endpoints": deployment["service_endpoints"],
            "mcp_control_endpoint": mcp["mcp_control_endpoint"],
            "credential_ref": "cred-iaas-001",
            "ttl_expiry": sandbox["ttl_expiry"],
            "budget_guardrails": policy_state["budgets"],
            "policy_version": policy_state["current_policy_version"],
        }
        if simulate_monitor:
            metrics = self.executor.execute("monitor_collect", {"seed": 1})
            violations = detect_violations(metrics, policy_state["budgets"])
            if violations["has_violation"]:
                proposal = self.executor.execute(
                    "policy_update_generate",
                    {"metrics": metrics, "violations": violations, "policy_state": policy_state},
                )
                negotiation = self.executor.execute(
                    "ue_negotiate", {"proposal": proposal, "interactive": interactive}
                )
                if negotiation["accepted"]:
                    policy_state = self.executor.execute(
                        "policy_update_apply",
                        {"proposal": proposal, "policy_state": policy_state},
                    )
                    self.executor.execute(
                        "iaas_runtime_policy_apply",
                        {"sandbox": sandbox, "policy_state": policy_state},
                    )
        return {
            "structured": binding,
            "summary": "\n".join([
                render_resources(resources),
                render_services(services),
                render_binding("Sandbox Binding", binding),
            ]),
            "audit": self.audit.dump(),
        }

    def run_paas(self, query: str, interactive: bool, simulate_monitor: bool) -> Dict[str, Any]:
        workflow = self._load_workflow(Path("workflows/paas_pipeline.yaml"))
        self.audit.add("workflow_loaded", workflow=workflow["name"])
        sla = self.executor.execute("pcf_get_sla", {"user_id": "user-default"})
        services = self.executor.execute("catalog_query_services", {})
        intent = self.executor.execute("intent_parse", {"mode": "paas", "query": query})
        policy_state = self.executor.execute(
            "policy_apply_session",
            {"session_id": "sess-paas", "user_id": "user-default", "sla": sla},
        )
        graph = self.executor.execute("paas_graph_plan", {"intent": intent})
        placement = self.executor.execute(
            "paas_slot_fill_negotiate",
            {"graph": graph, "interactive": interactive},
        )
        decision = self.executor.execute(
            "paas_placement_decide",
            {"placement": placement, "policy_state": policy_state},
        )
        bindings = self.executor.execute(
            "paas_graph_bind",
            {"graph": graph, "services": services, "placements": decision},
        )
        if simulate_monitor:
            metrics = self.executor.execute("monitor_collect", {"seed": 2})
            violations = detect_violations(metrics, policy_state["budgets"])
            if violations["has_violation"]:
                proposal = self.executor.execute(
                    "policy_update_generate",
                    {"metrics": metrics, "violations": violations, "policy_state": policy_state},
                )
                negotiation = self.executor.execute(
                    "ue_negotiate", {"proposal": proposal, "interactive": interactive}
                )
                if negotiation["accepted"]:
                    policy_state = self.executor.execute(
                        "policy_update_apply",
                        {"proposal": proposal, "policy_state": policy_state},
                    )
                    self.executor.execute(
                        "paas_placement_update",
                        {"placements": decision, "policy_state": policy_state},
                    )
        return {
            "structured": bindings,
            "summary": render_binding("Workflow Binding", bindings),
            "audit": self.audit.dump(),
        }

    def run_maas(self, query: str) -> Dict[str, Any]:
        workflow = self._load_workflow(Path("workflows/maas_bind.yaml"))
        self.audit.add("workflow_loaded", workflow=workflow["name"])
        sla = self.executor.execute("pcf_get_sla", {"user_id": "user-default"})
        services = self.executor.execute("catalog_query_services", {})
        intent = self.executor.execute("intent_parse", {"mode": "maas", "query": query})
        policy_state = self.executor.execute(
            "policy_apply_session",
            {"session_id": "sess-maas", "user_id": "user-default", "sla": sla},
        )
        selection = self.executor.execute(
            "maas_service_select",
            {"intent": intent, "services": services},
        )
        binding = self.executor.execute(
            "maas_service_bind",
            {"selection": selection, "policy_state": policy_state},
        )
        return {
            "structured": binding,
            "summary": render_binding("Service Binding", binding),
            "audit": self.audit.dump(),
        }
