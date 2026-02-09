"""Conversation state and slot filling utilities."""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List


@dataclass
class SessionState:
    session_id: str
    user_id: str
    intent: Dict[str, Any]
    slots: Dict[str, Any] = field(default_factory=dict)
    answers: Dict[str, Any] = field(default_factory=dict)
    history: List[str] = field(default_factory=list)

    def missing_slots(self, required: List[str]) -> List[str]:
        return [slot for slot in required if slot not in self.slots]

    def update_slot(self, slot: str, value: Any) -> None:
        self.slots[slot] = value
        self.history.append(f"slot:{slot}={value}")


def interactive_fill(state: SessionState, slot: str, prompt: str) -> None:
    answer = input(f"{prompt}: ")
    state.update_slot(slot, answer)
