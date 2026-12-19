#!/usr/bin/env python3
"""Inventory skill repository and shared project-state template.

This utility does not connect to Roblox Studio or inspect a live experience.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--state", default="PROJECT_STATE.md", help="State file relative to repository root")
    args = parser.parse_args()
    state_path = (ROOT / args.state).resolve()
    try:
        state_path.relative_to(ROOT.resolve())
    except ValueError:
        parser.error("--state must remain inside the repository")

    skills = sorted(path.parent.name for path in ROOT.glob("*/SKILL.md"))
    config = json.loads((ROOT / "configs/default-game-config.json").read_text(encoding="utf-8"))
    state_text = state_path.read_text(encoding="utf-8") if state_path.is_file() else ""

    print("Roblox Studio Pro repository audit")
    print(f"Top-level skills: {len(skills)}")
    for skill in skills:
        print(f"  - {skill}")
    print(f"Project state file: {'present' if state_path.is_file() else 'missing'} ({args.state})")
    print(f"Default budget profile: {config['defaults']['budget_profile']}")
    print("Live Roblox Studio inspection: NOT PERFORMED by this utility.")
    if "NOT YET INSPECTED" in state_text or "UNKNOWN" in state_text:
        print("Project state: contains template fields; inspect the intended place before relying on them.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
