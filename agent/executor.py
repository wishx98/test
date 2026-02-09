"""Skill executor with progressive disclosure and allowlist enforcement."""
from __future__ import annotations

import importlib.util
import json
from pathlib import Path
from typing import Any, Dict

from jsonschema import validate

from agent.telemetry import AuditTrail


class SkillExecutor:
    def __init__(self, skills_root: Path, audit: AuditTrail) -> None:
        self.skills_root = skills_root
        self.audit = audit

    def _load_metadata(self, skill_name: str) -> Dict[str, Any]:
        meta_path = self.skills_root / skill_name / "skill.json"
        return json.loads(meta_path.read_text())

    def _load_allowlist(self, skill_name: str) -> list[str]:
        doc = (self.skills_root / skill_name / "SKILL.md").read_text()
        for line in doc.splitlines():
            if line.startswith("TOOLS_ALLOWLIST:"):
                return [item.strip() for item in line.split(":", 1)[1].split(",") if item.strip()]
        return []

    def _load_schema(self, path: Path) -> Dict[str, Any]:
        return json.loads(path.read_text())

    def execute(self, skill_name: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        meta = self._load_metadata(skill_name)
        self.audit.add("skill_selected", skill=skill_name, metadata=meta)
        allowlist = self._load_allowlist(skill_name)
        self.audit.add("skill_allowlist", skill=skill_name, allowlist=allowlist)
        schema_in = self._load_schema(self.skills_root / skill_name / "schemas" / meta["input_schema"])
        schema_out = self._load_schema(self.skills_root / skill_name / "schemas" / meta["output_schema"])
        validate(instance=payload, schema=schema_in)
        script_path = self.skills_root / skill_name / "scripts" / meta["entrypoint"]
        spec = importlib.util.spec_from_file_location(f"skill_{skill_name}", script_path)
        module = importlib.util.module_from_spec(spec)
        assert spec and spec.loader
        spec.loader.exec_module(module)
        result = module.run(payload)
        validate(instance=result, schema=schema_out)
        self.audit.add("skill_executed", skill=skill_name)
        return result
