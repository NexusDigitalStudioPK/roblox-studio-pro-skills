#!/usr/bin/env python3
"""Validate top-level skill manifests and v2 configuration without dependencies."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---\n"):
        raise ValueError("missing YAML frontmatter opener")
    parts = text.split("---", 2)
    if len(parts) != 3:
        raise ValueError("frontmatter is not closed")
    metadata: dict[str, str] = {}
    for line in parts[1].splitlines():
        match = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if match:
            metadata[match.group(1)] = match.group(2).strip().strip('"')
    return metadata, parts[2]


def validate() -> list[str]:
    errors: list[str] = []
    standards = json.loads((ROOT / "configs/quality-standards.json").read_text(encoding="utf-8"))
    required = set(standards["required_new_v2_skills"])
    discovered: dict[str, Path] = {}

    for skill_file in sorted(ROOT.glob("*/SKILL.md")):
        folder = skill_file.parent.name
        try:
            text = skill_file.read_text(encoding="utf-8")
            metadata, body = parse_frontmatter(text)
        except (OSError, ValueError) as exc:
            errors.append(f"{skill_file.relative_to(ROOT)}: {exc}")
            continue
        if not metadata.get("name"):
            errors.append(f"{skill_file.relative_to(ROOT)}: missing name")
        if not metadata.get("description"):
            errors.append(f"{skill_file.relative_to(ROOT)}: missing description")
        discovered[folder] = skill_file

        if folder in required:
            for section in standards["required_v2_skill_sections"]:
                if section not in body:
                    errors.append(f"{skill_file.relative_to(ROOT)}: missing section {section}")
            if len(text.split()) < standards["minimum_v2_skill_words"]:
                errors.append(f"{skill_file.relative_to(ROOT)}: skill manifest is too short")

    missing = sorted(required - discovered.keys())
    if missing:
        errors.append("missing required v2 skills: " + ", ".join(missing))

    router = (ROOT / "SKILL_ROUTER.md").read_text(encoding="utf-8")
    for folder in sorted(required):
        if f"{folder}/SKILL.md" not in router:
            errors.append(f"SKILL_ROUTER.md does not reference {folder}/SKILL.md")

    for config in sorted((ROOT / "configs").glob("*.json")):
        try:
            json.loads(config.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"{config.relative_to(ROOT)}: invalid JSON: {exc}")
    return errors


def main() -> int:
    errors = validate()
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    count = len(list(ROOT.glob("*/SKILL.md")))
    print(f"Skill validation passed: {count} top-level skills and all JSON configs are valid.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
