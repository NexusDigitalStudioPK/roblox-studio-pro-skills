#!/usr/bin/env python3
"""Validate the active lean skill pack, lazy references, packs and local links."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def parse_frontmatter(source: str) -> dict[str, object]:
    if not source.startswith("---\n"):
        raise ValueError("missing frontmatter opener")
    parts = source.split("---", 2)
    if len(parts) != 3:
        raise ValueError("frontmatter is not closed")
    values: dict[str, object] = {}
    for line in parts[1].splitlines():
        if line.startswith("name:"):
            values["name"] = line.split(":", 1)[1].strip()
        elif line.startswith("description:"):
            values["description"] = True
    if not values.get("name") or not values.get("description"):
        raise ValueError("missing name/description frontmatter")
    return values


def local_code_paths(source: str) -> list[str]:
    return re.findall(r"`((?:\.\./)?[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)*\.md)`", source)


def validate() -> list[str]:
    errors: list[str] = []
    try:
        standards = load_json(ROOT / "configs/quality-standards.json")
        catalog = load_json(ROOT / "configs/skill-catalog.json")
        packs = load_json(ROOT / "configs/skill-packs.json")
    except (OSError, json.JSONDecodeError) as exc:
        return ["cannot load registry/config: " + str(exc)]

    records = catalog.get("skills", [])
    slugs = [item.get("slug") for item in records]
    expected = int(standards.get("target_skill_count", -1))
    if catalog.get("target_skill_count") != expected or len(slugs) != expected:
        errors.append(f"active catalog must contain exactly {expected} skills")
    if len(slugs) != len(set(slugs)):
        errors.append("active catalog contains duplicate skill slugs")

    active_paths: dict[str, Path] = {}
    for slug in slugs:
        if not isinstance(slug, str):
            errors.append("catalog contains a non-string slug")
            continue
        path = ROOT / slug / "SKILL.md"
        if not path.is_file():
            errors.append(f"{slug}: active manifest missing")
            continue
        active_paths[slug] = path
        try:
            source = path.read_text(encoding="utf-8")
            frontmatter = parse_frontmatter(source)
        except (OSError, ValueError) as exc:
            errors.append(f"{slug}: {exc}")
            continue

        if frontmatter["name"] != slug:
            errors.append(f"{slug}: frontmatter name does not match catalog slug")
        if len(source.splitlines()) > int(standards.get("max_skill_lines", 149)):
            errors.append(f"{slug}: SKILL.md exceeds 149-line limit")
        if "../AGENT_EXECUTION_CONTRACT.md" not in source:
            errors.append(f"{slug}: missing shared execution contract")
        for relative in re.findall(r"`((?:references|playbooks)/[A-Za-z0-9_./-]+)`", source):
            target = (path.parent / relative).resolve()
            if not target.is_relative_to(path.parent.resolve()):
                errors.append(f"{slug}: unsafe reference path {relative}")
            elif not target.is_file():
                errors.append(f"{slug}: broken reference {relative}")
        for relative in local_code_paths(source):
            target = (path.parent / relative).resolve()
            if not target.is_relative_to(ROOT.resolve()):
                errors.append(f"{slug}: local link escapes repository: {relative}")
            elif not target.is_file():
                errors.append(f"{slug}: broken local link {relative}")
        lowered = source.lower()
        if "instagram.com/reel" in lowered or "source reel" in lowered:
            errors.append(f"{slug}: Reel-specific framing remains in active manifest")

    known = set(slugs)

    # Every root SKILL.md is either one of the 12 active manifests or a short legacy alias.
    for path in ROOT.glob("roblox-*/SKILL.md"):
        source = path.read_text(encoding="utf-8")
        slug = path.parent.name
        if len(source.splitlines()) > int(standards.get("max_skill_lines", 149)):
            errors.append(f"{slug}: root SKILL.md exceeds 149-line limit")
        if slug not in known:
            archive = ROOT / "references" / "legacy-skill-manifests" / f"{slug}.md"
            if "Legacy skill alias" not in source or not archive.is_file():
                errors.append(f"{slug}: inactive manifest must be a short alias with an archived source")
    if set(packs.get("baseline_skills", [])) != set(catalog.get("core_skills", [])):
        errors.append("pack baseline differs from catalog core skills")
    pack_list = packs.get("packs", [])
    pack_ids = [item.get("id") for item in pack_list]
    if len(pack_ids) != len(set(pack_ids)):
        errors.append("duplicate pack IDs")
    if packs.get("default_pack") not in set(pack_ids):
        errors.append("default pack does not exist")
    for pack in pack_list:
        if not set(pack.get("skills", [])).issubset(known):
            errors.append(f"{pack.get('id')}: contains an unknown active skill")

    router = (ROOT / "SKILL_ROUTER.md").read_text(encoding="utf-8")
    for slug in known:
        if f"{slug}/SKILL.md" not in router:
            errors.append(f"router missing active skill {slug}")
    if "AGENT_EXECUTION_CONTRACT.md" not in router or "roblox-automated-qa" not in router:
        errors.append("router missing shared contract or QA route")

    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    section = readme.split("## Skills included", 1)[-1].split("## One integrated", 1)[0]
    rows = re.findall(
        r"^\| \x60((?:roblox-)[a-z0-9-]+)\x60 \| \[Open skill\]\(([^)]+)\)",
        section,
        re.MULTILINE,
    )
    row_slugs = [slug for slug, _ in rows]
    if len(row_slugs) != expected or len(row_slugs) != len(set(row_slugs)) or set(row_slugs) != known:
        errors.append("README skill table must list every active skill exactly once")
    for slug, target in rows:
        if target != slug + "/SKILL.md":
            errors.append(f"README link target mismatch for {slug}")

    for path in (ROOT / "configs").glob("*.json"):
        try:
            load_json(path)
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"{path.relative_to(ROOT)}: invalid JSON: {exc}")

    subskills = load_json(ROOT / "configs/subskills.json")
    if subskills.get("subskills") or subskills.get("target_subskill_count") != 0:
        errors.append("legacy micro-subskill registry must remain retired; use lazy references")

    return errors


def main() -> int:
    errors = validate()
    if errors:
        for error in errors:
            print("ERROR: " + error)
        return 1
    catalog = load_json(ROOT / "configs/skill-catalog.json")
    print(f"Lean skill validation passed: {len(catalog['skills'])} active manifests, lazy references, packs and local links.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
