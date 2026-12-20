#!/usr/bin/env python3
"""Validate 50 skill manifests, catalog entries, packs and templates."""
from __future__ import annotations
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]

def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))

def parse_frontmatter(text):
    if not text.startswith("---\n"): raise ValueError("missing frontmatter opener")
    parts = text.split("---", 2)
    if len(parts) != 3: raise ValueError("frontmatter is not closed")
    values = {}
    lines = parts[1].splitlines()
    for line in lines:
        if line.startswith("name:"): values["name"] = line.split(":", 1)[1].strip()
        if line.startswith("description:"): values["description"] = True
    if not values.get("name") or not values.get("description"): raise ValueError("missing name/description frontmatter")
    return values

def validate():
    errors = []
    try:
        standards = load_json(ROOT / "configs/quality-standards.json")
        catalog = load_json(ROOT / "configs/skill-catalog.json")
        packs = load_json(ROOT / "configs/skill-packs.json")
    except (OSError, json.JSONDecodeError) as exc:
        return ["cannot load registry/config: " + str(exc)]
    files = {p.parent.name:p for p in ROOT.glob("roblox-*/SKILL.md")}
    expected = int(standards.get("target_skill_count", 50))
    if len(files) != expected: errors.append("expected " + str(expected) + " folders but found " + str(len(files)))
    records = catalog.get("skills", [])
    names = [x.get("slug") for x in records]
    if len(names) != len(set(names)) or len(names) != expected: errors.append("catalog must have exactly " + str(expected) + " unique skill entries")
    if set(names) != set(files): errors.append("catalog and filesystem skill folders differ")
    recmap = {x.get("slug"):x for x in records}
    for slug, path in files.items():
        try:
            source = path.read_text(encoding="utf-8")
            front = parse_frontmatter(source)
        except (OSError, ValueError) as exc:
            errors.append(slug + ": " + str(exc))
            continue
        if front["name"] != slug: errors.append(slug + ": frontmatter name does not match folder")
        if "../AGENT_EXECUTION_CONTRACT.md" not in source and "AGENT_EXECUTION_CONTRACT.md" not in source: errors.append(slug + ": missing execution contract")
        if slug in standards.get("required_micro_skills", []):
            if len(source.split()) < int(standards.get("minimum_micro_skill_words", 300)): errors.append(slug + ": focused skill too short")
            for template in recmap.get(slug, {}).get("template_paths", []):
                if not (ROOT / template).is_file(): errors.append(slug + ": missing template " + template)
                elif Path(template).name not in source: errors.append(slug + ": template not referenced " + template)
        if slug in standards.get("required_new_v2_skills", []):
            for section in standards.get("required_v2_skill_sections", []):
                if section not in source: errors.append(slug + ": missing " + section)
    name_set = set(names)
    for item in records:
        for dep in item.get("depends_on", []):
            if dep not in name_set: errors.append(item.get("slug", "?") + ": unknown dependency " + dep)
        for template in item.get("template_paths", []):
            if not (ROOT / template).is_file(): errors.append(item.get("slug", "?") + ": missing template " + template)
    if set(packs.get("baseline_skills", [])) != set(catalog.get("core_skills", [])): errors.append("pack baseline differs from catalog core skills")
    pack_ids = [x.get("id") for x in packs.get("packs", [])]
    if len(pack_ids) != len(set(pack_ids)) or packs.get("default_pack") not in set(pack_ids): errors.append("invalid pack IDs or default pack")
    for pack in packs.get("packs", []):
        for slug in pack.get("skills", []):
            if slug not in name_set: errors.append(str(pack.get("id")) + ": unknown skill " + slug)
    router = (ROOT / "SKILL_ROUTER.md").read_text(encoding="utf-8")
    for slug in files:
        if slug + "/SKILL.md" not in router: errors.append("router missing " + slug)
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    section = readme.split("## Skills included", 1)[-1].split("## One integrated", 1)[0]
    rows = re.findall(r"^\\| `((?:roblox-)[a-z0-9-]+)` \\| \\[Open skill\\]\\(([^)]+)\\) \\|", section, re.MULTILINE)
    row_slugs = [slug for slug, _ in rows]
    if len(row_slugs) != expected or set(row_slugs) != set(files):
        errors.append("README skill table must list every skill exactly once")
    for slug, target in rows:
        if target != slug + "/SKILL.md": errors.append("README link target mismatch for " + slug)
    index = (ROOT / "templates/README.md").read_text(encoding="utf-8")
    for path in (ROOT / "templates").iterdir():
        if path.is_file() and path.name != "README.md" and path.name not in index: errors.append("template index missing " + path.name)
    for path in (ROOT / "configs").glob("*.json"):
        try: load_json(path)
        except (OSError, json.JSONDecodeError) as exc: errors.append(str(path) + ": invalid JSON: " + str(exc))
    return errors

def main():
    errors = validate()
    if errors:
        for error in errors: print("ERROR: " + error)
        return 1
    print("Skill validation passed: exactly 50 unique folders, catalog, packs and templates.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
