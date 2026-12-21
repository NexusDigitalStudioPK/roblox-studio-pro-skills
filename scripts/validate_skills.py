#!/usr/bin/env python3
"""Validate skill manifests, the configured catalog, packs, routing and templates."""
from __future__ import annotations
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))

def parse_frontmatter(text):
    if not text.startswith("---\n"):
        raise ValueError("missing frontmatter opener")
    parts = text.split("---", 2)
    if len(parts) != 3:
        raise ValueError("frontmatter is not closed")
    values = {}
    lines = parts[1].splitlines()
    for line in lines:
        if line.startswith("name:"):
            values["name"] = line.split(":", 1)[1].strip()
        if line.startswith("description:"):
            values["description"] = True
        if line.startswith("parent:"):
            values["parent"] = line.split(":", 1)[1].strip()
    if not values.get("name") or not values.get("description"):
        raise ValueError("missing name/description frontmatter")
    return values

def validate():
    errors = []
    try:
        standards = load_json(ROOT / "configs/quality-standards.json")
        catalog = load_json(ROOT / "configs/skill-catalog.json")
        packs = load_json(ROOT / "configs/skill-packs.json")
    except (OSError, json.JSONDecodeError) as exc:
        return ["cannot load registry/config: " + str(exc)]

    discovered = {path.parent.name: path for path in ROOT.glob("roblox-*/SKILL.md")}
    expected = int(standards.get("target_skill_count", 50))
    if len(discovered) != expected:
        errors.append("expected " + str(expected) + " skill folders; found " + str(len(discovered)))

    records = catalog.get("skills", [])
    slugs = [item.get("slug") for item in records]
    if len(slugs) != len(set(slugs)) or len(slugs) != expected:
        errors.append("catalog must contain exactly " + str(expected) + " unique entries")
    if set(slugs) != set(discovered):
        errors.append("catalog and filesystem skill sets differ")
    record_map = {item.get("slug"): item for item in records}
    micro = set(standards.get("required_micro_skills", []))
    required_v2 = set(standards.get("required_new_v2_skills", []))
    specialist_sections = standards.get("required_specialist_skill_sections", {})

    for slug, path in discovered.items():
        try:
            source = path.read_text(encoding="utf-8")
            frontmatter = parse_frontmatter(source)
        except (OSError, ValueError) as exc:
            errors.append(slug + ": " + str(exc))
            continue
        if frontmatter["name"] != slug:
            errors.append(slug + ": frontmatter name does not match folder")
        if "AGENT_EXECUTION_CONTRACT.md" not in source:
            errors.append(slug + ": missing execution contract")
        if slug in required_v2:
            for section_name in standards.get("required_v2_skill_sections", []):
                if section_name not in source:
                    errors.append(slug + ": missing " + section_name)
        for section_name in specialist_sections.get(slug, []):
            if section_name not in source:
                errors.append(slug + ": missing specialist quality section " + section_name)
        if slug in micro and len(source.split()) < int(standards.get("minimum_micro_skill_words", 300)):
            errors.append(slug + ": focused skill is too short")
        for template in record_map.get(slug, {}).get("template_paths", []):
            if not (ROOT / template).is_file():
                errors.append(slug + ": missing template " + template)
            elif Path(template).name not in source:
                errors.append(slug + ": template not referenced " + template)

    slug_set = set(slugs)
    for record in records:
        slug = record.get("slug", "?")
        for dependency in record.get("depends_on", []):
            if dependency not in slug_set:
                errors.append(slug + ": unknown dependency " + dependency)
        for template in record.get("template_paths", []):
            if not (ROOT / template).is_file():
                errors.append(slug + ": missing catalog template " + template)

    if set(packs.get("baseline_skills", [])) != set(catalog.get("core_skills", [])):
        errors.append("pack baseline differs from catalog core skills")
    pack_list = packs.get("packs", [])
    pack_ids = [item.get("id") for item in pack_list]
    if len(pack_ids) != len(set(pack_ids)):
        errors.append("duplicate pack IDs")
    if packs.get("default_pack") not in set(pack_ids):
        errors.append("default pack does not exist")
    for pack in pack_list:
        for slug in pack.get("skills", []):
            if slug not in slug_set:
                errors.append(str(pack.get("id")) + ": unknown skill " + slug)

    router = (ROOT / "SKILL_ROUTER.md").read_text(encoding="utf-8")
    for slug in discovered:
        if slug + "/SKILL.md" not in router:
            errors.append("router missing " + slug)
    if "research/README.md" not in router:
        errors.append("router missing shared research pointer")
    if "nontrivial" not in router.lower() or "automated qa" not in router.lower():
        errors.append("router must route nontrivial implementations through Automated QA")

    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    section = readme.split("## Skills included", 1)[-1].split("## One integrated", 1)[0]
    rows = re.findall(
        r"^\| \x60((?:roblox-)[a-z0-9-]+)\x60 \| \[Open skill\]\(([^)]+)\) \|",
        section,
        re.MULTILINE,
    )
    row_slugs = [slug for slug, _ in rows]
    if len(row_slugs) != expected or len(row_slugs) != len(set(row_slugs)) or set(row_slugs) != set(discovered):
        errors.append("README skill table must list every skill exactly once")
    for slug, target in rows:
        if target != slug + "/SKILL.md":
            errors.append("README link target mismatch for " + slug)

    template_index = (ROOT / "templates/README.md").read_text(encoding="utf-8")
    for path in (ROOT / "templates").iterdir():
        if path.is_file() and path.name != "README.md" and path.name not in template_index:
            errors.append("template index missing " + path.name)

    for path in (ROOT / "configs").glob("*.json"):
        try:
            load_json(path)
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(str(path.relative_to(ROOT)) + ": invalid JSON: " + str(exc))

    # ---- Subskill validation ----
    try:
        sub_catalog = load_json(ROOT / "configs" / "subskills.json")
    except (OSError, json.JSONDecodeError) as exc:
        errors.append("configs/subskills.json: cannot load: " + str(exc))
        sub_catalog = {"subskills": []}

    discovered_subskills = {}
    for path in ROOT.glob("roblox-*/subskills/*/SKILL.md"):
        parent = path.parts[-4]
        sub_slug = path.parts[-2]
        discovered_subskills[parent + "." + sub_slug] = path

    catalog_subskills = sub_catalog.get("subskills", [])
    catalog_ids = [item.get("id") for item in catalog_subskills]
    if len(catalog_ids) != len(set(catalog_ids)):
        errors.append("subskill catalog contains duplicate IDs")
    if set(catalog_ids) != set(discovered_subskills):
        errors.append("subskill catalog and filesystem differ")

    for item in catalog_subskills:
        sub_id = item.get("id", "?")
        parent = item.get("parent", "")
        slug = item.get("slug", "")
        path = ROOT / item.get("path", "")
        try:
            source = path.read_text(encoding="utf-8")
            frontmatter = parse_frontmatter(source)
        except (OSError, ValueError) as exc:
            errors.append(sub_id + ": " + str(exc))
            continue
        if frontmatter["name"] != sub_id:
            errors.append(sub_id + ": frontmatter name does not match id")
        if frontmatter.get("parent") != parent:
            errors.append(sub_id + ": frontmatter parent does not match catalog")
        if parent not in discovered:
            errors.append(sub_id + ": parent skill " + parent + " does not exist")
        if "## Closed-loop implementation loop" not in source:
            errors.append(sub_id + ": missing closed-loop implementation loop")
        if "## Parent skill" not in source:
            errors.append(sub_id + ": missing parent skill reference")

    return errors

def main():
    errors = validate()
    if errors:
        for error in errors:
            print("ERROR: " + error)
        return 1
    print("Skill validation passed: exactly " + str(len(list(ROOT.glob("roblox-*/SKILL.md")))) + " unique skill folders, catalog, packs and templates.")
    return 0

if __name__ == "__main__":
    sys.exit(main())