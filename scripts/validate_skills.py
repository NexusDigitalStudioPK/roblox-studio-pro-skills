#!/usr/bin/env python3
"""Validate skill frontmatter, folder/name alignment, routing, and v2 JSON config."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---\n"):
        raise ValueError("missing YAML frontmatter opener")
    parts = text.split("---", 2)
    if len(parts) != 3:
        raise ValueError("frontmatter is not closed")
    raw = parts[1]
    metadata: dict[str, str] = {}
    for line in raw.splitlines():
        match = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if match:
            key, value = match.groups()
            metadata[key] = value.strip().strip('"').strip("'")
    lines = raw.splitlines()
    description_index = next((i for i, line in enumerate(lines) if line.startswith("description:")), None)
    if description_index is None:
        raise ValueError("missing YAML description field")
    description_value = lines[description_index].split(":", 1)[1].strip()
    has_block_value = any(line.startswith(("  ", "\t")) and line.strip() for line in lines[description_index + 1:])
    if not description_value and not has_block_value:
        raise ValueError("description has no content")
    return metadata, parts[2]


def validate() -> list[str]:
    errors: list[str] = []
    standards = json.loads((ROOT / "configs/quality-standards.json").read_text(encoding="utf-8"))
    required = set(standards["required_new_v2_skills"])
    discovered: dict[str, Path] = {}
    names: dict[str, Path] = {}

    skill_files = sorted(ROOT.glob("roblox-*/SKILL.md"))
    if not skill_files:
        errors.append("no top-level roblox-*/SKILL.md files found")

    for skill_file in skill_files:
        folder = skill_file.parent.name
        try:
            text = skill_file.read_text(encoding="utf-8")
            metadata, body = parse_frontmatter(text)
        except (OSError, ValueError, StopIteration) as exc:
            errors.append(f"{skill_file.relative_to(ROOT)}: {exc}")
            continue

        name = metadata.get("name", "")
        if not name:
            errors.append(f"{skill_file.relative_to(ROOT)}: missing name")
        elif not SLUG.fullmatch(name):
            errors.append(f"{skill_file.relative_to(ROOT)}: name is not lowercase kebab-case: {name}")
        elif name != folder:
            errors.append(f"{skill_file.relative_to(ROOT)}: folder '{folder}' must match frontmatter name '{name}'")

        if name in names:
            errors.append(f"duplicate skill name '{name}' in {names[name]} and {skill_file}")
        else:
            names[name] = skill_file

        if "AGENT_EXECUTION_CONTRACT.md" not in text:
            errors.append(f"{skill_file.relative_to(ROOT)}: missing shared execution contract reference")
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
    for folder in sorted(discovered):
        if f"{folder}/SKILL.md" not in router:
            errors.append(f"SKILL_ROUTER.md does not reference {folder}/SKILL.md")

    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    section_match = re.search(r"^## Skills included\s*(.*?)(?=^## |\Z)", readme, re.MULTILINE | re.DOTALL)
    if not section_match:
        errors.append("README.md is missing the Skills included section")
    else:
        table_names = re.findall(r"^\|\s*`(roblox-[a-z0-9-]+)`\s*\|", section_match.group(1), re.MULTILINE)
        duplicates = sorted({name for name in table_names if table_names.count(name) > 1})
        if duplicates:
            errors.append("duplicate skill table rows in README.md: " + ", ".join(duplicates))
        if table_names.count("roblox-gameplay-systems") != 1:
            errors.append("README Skills included table must list roblox-gameplay-systems exactly once")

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
    print(f"Skill validation passed: {len(list(ROOT.glob('roblox-*/SKILL.md')))} skill folders, unique names, folder alignment and JSON configs.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
