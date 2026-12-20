#!/usr/bin/env python3
"""Safely scaffold a Roblox specialist skill from the canonical template."""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SLUG_RE = re.compile(r"^roblox-[a-z0-9]+(?:-[a-z0-9]+)*$")


def scaffold(root: Path, name: str, title: str, description: str) -> Path:
    """Create a new skill folder without overwriting files or changing registries."""
    if not SLUG_RE.fullmatch(name):
        raise ValueError("name must start with roblox- and use lowercase kebab-case")
    if not title.strip() or not description.strip():
        raise ValueError("title and description must not be empty")

    destination = root / name
    manifest = destination / "SKILL.md"
    if destination.exists():
        raise FileExistsError("skill folder already exists: " + str(destination))

    template_path = root / "templates/new-skill/SKILL.template.md"
    template = template_path.read_text(encoding="utf-8")
    template = template.replace("replace-with-kebab-case-skill-name", name)
    template = template.replace(
        "Explain when an agent should activate this skill and what task it performs.",
        description.strip(),
    )
    template = template.replace("# Skill Title", "# " + title.strip())
    if "replace-with-kebab-case-skill-name" in template or "## Skill Title" in template:
        raise ValueError("template placeholders were not fully replaced")

    destination.mkdir(parents=True)
    manifest.write_text(template, encoding="utf-8")
    return manifest


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Create a safe starter folder for a new Roblox Pro specialist."
    )
    parser.add_argument("--name", required=True, help="roblox-kebab-case slug")
    parser.add_argument("--title", required=True, help="Human-readable skill title")
    parser.add_argument("--description", required=True, help="Activation-focused description")
    args = parser.parse_args(argv)
    try:
        path = scaffold(ROOT, args.name, args.title, args.description)
    except (OSError, ValueError) as exc:
        print("ERROR: " + str(exc), file=sys.stderr)
        return 1

    print("Created " + str(path.relative_to(ROOT)))
    print("Next: complete the workflow, safety, research and acceptance criteria.")
    print("Then register it in configs/skill-catalog.json, skill-packs.json,")
    print("SKILL_ROUTER.md, README.md, research matrix and tests; run repository validation.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
