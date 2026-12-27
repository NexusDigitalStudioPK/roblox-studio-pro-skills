#!/usr/bin/env python3
"""Build a focused, self-contained Roblox Studio Pro skill subset or ZIP."""
from __future__ import annotations
import argparse
import json
import shutil
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG_PATH = ROOT / "configs" / "skill-catalog.json"
PACKS_PATH = ROOT / "configs" / "skill-packs.json"
SHARED_DIRS = ("configs", "core", "examples", "research", "scripts", "templates")
ROOT_FILES = ("AGENTS.md", "AGENT_EXECUTION_CONTRACT.md", "CHANGELOG.md", "PROJECT_STATE.md", "SECURITY.md", "TASK_QUEUE.md")


def load_registry():
    return (
        json.loads(CATALOG_PATH.read_text(encoding="utf-8")),
        json.loads(PACKS_PATH.read_text(encoding="utf-8")),
    )


def resolve_skill_set(catalog, packs, pack_id=None, requested=None):
    records = {item["slug"]: item for item in catalog["skills"]}
    if pack_id:
        pack = next((item for item in packs["packs"] if item["id"] == pack_id), None)
        if pack is None:
            raise ValueError("Unknown pack: " + pack_id)
        selected = set(pack["skills"])
    elif requested:
        selected = set(requested)
    else:
        raise ValueError("Choose exactly one of --pack or --skills.")

    unknown = selected - set(records)
    if unknown:
        raise ValueError("Unknown skill(s): " + ", ".join(sorted(unknown)))
    baseline = set(packs.get("baseline_skills", catalog.get("core_skills", [])))
    unknown_baseline = baseline - set(records)
    if unknown_baseline:
        raise ValueError("Unknown baseline skill(s): " + ", ".join(sorted(unknown_baseline)))
    selected.update(baseline)

    pending = list(selected)
    while pending:
        slug = pending.pop()
        for dependency in records[slug].get("depends_on", []):
            if dependency not in records:
                raise ValueError(slug + " declares missing dependency " + dependency)
            if dependency not in selected:
                selected.add(dependency)
                pending.append(dependency)
    return sorted(selected)


def render_router(catalog, selected):
    records = {item["slug"]: item for item in catalog["skills"]}
    lines = [
        "# Roblox Studio Pro — Focused Skill Subset",
        "",
        "This bundle contains selected specialist manifests and shared control-plane resources.",
        "Read research/README.md for the shared research foundation.",
        "",
        "## Core baseline",
        "",
        "- roblox-game-builder/SKILL.md — orchestration.",
        "- roblox-game-builder/SKILL.md — actual Studio inspection and edits.",
        "- roblox-automated-qa/SKILL.md — verification for nontrivial implementation.",
        "",
        "## Included specialists",
        "",
        "| Skill | Trigger |",
        "|---|---|",
    ]
    for slug in selected:
        lines.append("| [" + slug + "](" + slug + "/SKILL.md) | " + records[slug]["trigger"] + " |")
    lines.extend([
        "",
        "## Mandatory boundaries",
        "",
        "- Follow AGENT_EXECUTION_CONTRACT.md for every mutation.",
        "- Default budget is $0 and 0 Robux.",
        "- Security, persistence, purchase and multiplayer boundaries require tests.",
        "- Preserve existing project architecture and player data.",
        "- Do not publish, reset live data or perform destructive changes without approval.",
        "- Repository tests do not prove a live Studio playtest.",
        "",
    ])
    return "\n".join(lines)


def build_subset(root, selected, destination, catalog, packs, pack_id=None, make_zip=False, force=False):
    root = root.resolve()
    destination = destination.resolve()
    try:
        relative = destination.relative_to(root)
        inside_repository = True
    except ValueError:
        relative = None
        inside_repository = False

    if destination == root:
        raise ValueError("Output cannot replace the source repository.")
    if inside_repository and (not relative.parts or relative.parts[0] != "dist"):
        raise ValueError("Output inside the repository must be under dist/ to protect source files.")
    if destination.exists() and not force:
        raise FileExistsError("Output already exists: " + str(destination) + ". Use --force.")
    archive = destination.with_suffix(".zip")
    if make_zip and archive.exists() and not force:
        raise FileExistsError("ZIP already exists: " + str(archive) + ". Use --force.")

    if destination.exists():
        shutil.rmtree(destination)
    destination.mkdir(parents=True)

    for slug in selected:
        source = root / slug
        manifest = source / "SKILL.md"
        if not manifest.is_file():
            raise FileNotFoundError("Missing skill manifest: " + str(manifest))
        skill_destination = destination / slug
        skill_destination.mkdir(parents=True)
        content = manifest.read_text(encoding="utf-8")
        shutil.copy2(manifest, skill_destination / "SKILL.md")
        reference_paths = sorted(set(__import__("re").findall(
            r"`((?:references|playbooks)/[A-Za-z0-9_./-]+)`", content
        )))
        for relative in reference_paths:
            reference = (source / relative).resolve()
            if not reference.is_relative_to(source.resolve()):
                raise ValueError("Unsafe skill reference: " + slug + "/" + relative)
            if not reference.is_file():
                raise FileNotFoundError("Broken skill reference: " + slug + "/" + relative)
            target = skill_destination / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(reference, target)

    for folder in SHARED_DIRS:
        source = root / folder
        if source.is_dir():
            shutil.copytree(source, destination / folder)
    for filename in ROOT_FILES:
        source = root / filename
        if source.is_file():
            shutil.copy2(source, destination / filename)

    selected_set = set(selected)
    filtered_catalog = dict(catalog)
    filtered_catalog["target_skill_count"] = len(selected)
    filtered_catalog["skills"] = [item for item in catalog["skills"] if item["slug"] in selected_set]
    filtered_catalog["core_skills"] = [slug for slug in catalog.get("core_skills", []) if slug in selected_set]
    (destination / "configs" / "skill-catalog.json").write_text(
        json.dumps(filtered_catalog, indent=2) + "\n", encoding="utf-8"
    )

    baseline = [slug for slug in packs.get("baseline_skills", []) if slug in selected_set]
    bundle_id = pack_id or "custom-subset"
    filtered_packs = {
        "schema_version": packs.get("schema_version", 1),
        "default_pack": bundle_id,
        "baseline_skills": baseline,
        "packs": [{
            "id": bundle_id,
            "name": "Generated subset",
            "description": "Generated from the Roblox Studio Pro skill catalog.",
            "skills": selected,
        }],
    }
    (destination / "configs" / "skill-packs.json").write_text(
        json.dumps(filtered_packs, indent=2) + "\n", encoding="utf-8"
    )

    standards_path = destination / "configs" / "quality-standards.json"
    if standards_path.is_file():
        standards = json.loads(standards_path.read_text(encoding="utf-8"))
        standards["target_skill_count"] = len(selected)
        for field in ("required_micro_skills", "required_new_v2_skills"):
            standards[field] = [slug for slug in standards.get(field, []) if slug in selected_set]
        standards_path.write_text(json.dumps(standards, indent=2) + "\n", encoding="utf-8")

    (destination / "SKILL_ROUTER.md").write_text(
        render_router(catalog, selected), encoding="utf-8"
    )
    by_slug = {item["slug"]: item for item in catalog["skills"]}
    tick = chr(96)
    lines = [
        "# Roblox Studio Pro — Generated Skill Subset",
        "",
        "- Pack: " + str(pack_id or "custom"),
        "- Skills included: " + str(len(selected)),
        "- Core baseline: Pro Developer, Game Builder, Automated QA",
        "",
        "Shared research, templates, scripts and filtered configs are included; per-skill references are copied only when explicitly linked.",
        "",
        "## Skills",
        "",
        "| Skill ID | Manifest | Focus |",
        "|---|---|---|",
    ]
    for slug in selected:
        lines.append("| " + tick + slug + tick + " | [Open skill](" + slug + "/SKILL.md) | " + by_slug[slug]["description"] + " |")
    (destination / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    manifest = {
        "pack": pack_id or "custom",
        "skill_count": len(selected),
        "skills": selected,
        "zero_budget_default": True,
        "shared_resources": list(SHARED_DIRS),
    }
    (destination / "skill-subset-manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n", encoding="utf-8"
    )

    if make_zip:
        with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED) as bundle:
            for path in sorted(destination.rglob("*")):
                if path.is_file():
                    bundle.write(path, path.relative_to(destination.parent))
    return destination


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--list-packs", action="store_true")
    parser.add_argument("--pack")
    parser.add_argument("--skills", help="comma-separated skill slugs")
    parser.add_argument("--output", default="dist/roblox-skill-subset")
    parser.add_argument("--zip", action="store_true")
    parser.add_argument("--force", action="store_true", help="replace existing output")
    args = parser.parse_args()
    try:
        catalog, packs = load_registry()
        if args.list_packs:
            for pack in packs["packs"]:
                print(pack["id"] + ": " + pack["name"] + " — " + pack["description"])
            return 0
        requested = [part.strip() for part in args.skills.split(",") if part.strip()] if args.skills else None
        if bool(args.pack) == bool(requested):
            parser.error("Choose exactly one of --pack or --skills.")
        selected = resolve_skill_set(catalog, packs, args.pack, requested)
        destination = Path(args.output)
        if not destination.is_absolute():
            destination = ROOT / destination
        result = build_subset(ROOT, selected, destination, catalog, packs, args.pack, args.zip, args.force)
    except (ValueError, OSError, json.JSONDecodeError) as exc:
        print("ERROR: " + str(exc), file=sys.stderr)
        return 1
    print("Built " + str(len(selected)) + " skills at " + str(result))
    if args.zip:
        print("ZIP: " + str(result.with_suffix(".zip")))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
