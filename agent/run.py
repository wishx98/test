"""CLI entry for Core Network Compute Agent demo."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from agent.orchestrator import Orchestrator
from agent.telemetry import configure_logging


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--scenario", required=True, choices=["iaas", "paas", "maas"])
    parser.add_argument("--query", required=True)
    parser.add_argument("--interactive", default="false")
    parser.add_argument("--simulate_monitor", default="false")
    args = parser.parse_args()

    configure_logging()
    orchestrator = Orchestrator(Path("skills"))
    interactive = args.interactive.lower() == "true"
    simulate_monitor = args.simulate_monitor.lower() == "true"

    if args.scenario == "iaas":
        result = orchestrator.run_iaas(args.query, interactive, simulate_monitor)
    elif args.scenario == "paas":
        result = orchestrator.run_paas(args.query, interactive, simulate_monitor)
    else:
        result = orchestrator.run_maas(args.query)

    print("\n=== Structured Output ===")
    print(json.dumps(result["structured"], indent=2, ensure_ascii=False))
    print("\n=== Summary ===")
    print(result["summary"])
    print("\n=== Audit ===")
    print(json.dumps(result["audit"], indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
