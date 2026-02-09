"""Structured logging and audit trail utilities."""
from __future__ import annotations

import json
import logging
from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, Dict, List


LOGGER = logging.getLogger("agent")


def configure_logging(level: int = logging.INFO) -> None:
    logging.basicConfig(level=level, format="%(asctime)s %(levelname)s %(message)s")


@dataclass
class AuditEvent:
    timestamp: str
    event: str
    details: Dict[str, Any] = field(default_factory=dict)


class AuditTrail:
    def __init__(self) -> None:
        self.events: List[AuditEvent] = []

    def add(self, event: str, **details: Any) -> None:
        self.events.append(
            AuditEvent(timestamp=datetime.utcnow().isoformat(), event=event, details=details)
        )
        LOGGER.info("AUDIT %s %s", event, json.dumps(details, ensure_ascii=False))

    def dump(self) -> List[Dict[str, Any]]:
        return [
            {"timestamp": e.timestamp, "event": e.event, "details": e.details}
            for e in self.events
        ]
