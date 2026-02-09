"""Router selects skills based on L1 metadata only."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List


class SkillRouter:
    def __init__(self, skills_root: Path) -> None:
        self.skills_root = skills_root
        self._skills = self._load_skills()

    def _load_skills(self) -> List[Dict[str, Any]]:
        skills = []
        for skill_dir in self.skills_root.iterdir():
            if not skill_dir.is_dir():
                continue
            meta_file = skill_dir / "skill.json"
            if meta_file.exists():
                skills.append(json.loads(meta_file.read_text()))
        return skills

    def select(self, query: str) -> List[Dict[str, Any]]:
        matches = []
        for skill in self._skills:
            triggers = skill.get("triggers", [])
            if any(trigger in query for trigger in triggers):
                matches.append(skill)
        return matches
