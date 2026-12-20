#!/usr/bin/env python3
"""Build a self-contained Roblox Studio Pro skill subset or ZIP bundle."""
from __future__ import annotations
import argparse, json, shutil, sys, zipfile
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
CATALOG_PATH = ROOT / "configs" / "skill-catalog.json"
PACKS_PATH = ROOT / "configs" / "skill-packs.json"
SHARED_DIRS = ("configs", "core", "examples", "references", "research", "scripts", "templates")
ROOT_FILES = ("AGENTS.md", "AGENT_EXECUTION_CONTRACT.md", "CHANGELOG.md", "PROJECT_STATE.md", "SECURITY.md", "TASK_QUEUE.md")

def load_registry():
    return (json.loads(CATALOG_PATH.read_text(encoding="utf-8")), json.loads(PACKS_PATH.read_text(encoding="utf-8")))

def resolve_skill_set(catalog, packs, pack_id=None, requested=None):
    records = {item["slug"]: item for item in catalog["skills"]}
    if pack_id:
        pack = next((item for item in packs["packs"] if item["id"] == pack_id), None)
        if pack is None: raise ValueError("unknown pack: " + pack_id)
        selected = set(pack["skills"] )
    elif requested:
        selected = set(requested)
    else:
        raise ValueError("choose --pack or --skills")
    unknown = selected - set(records)
    if unknown: raise ValueError("unknown skill(s): " + ", ".join(sorted(unknown)))
    selected.update(packs.get("baseline_skills", catalog.get("core_skills", [])))
    pending = list(selected)
    while pending:
        slug = pending.pop()
        for dependency in records[slug].get("depends_on", []):
            if dependency not in selected:
                selected.add(dependency)
                pending.append(dependency)
    return sorted(selected)

def render_router(catalog, selected):
    records = {item["slug"]: item for item in catalog["skills"]}
    lines = ["# Roblox Studio Pro — Focused Skill Subset", "", "Generated bundle containing selected skills and shared control-plane resources.", "", "## Core baseline", "", "- roblox-pro-developer/SKILL.md — orchestration.", "- roblox-game-builder/SKILL.md — actual Studio edits.", "- roblox-automated-qa/SKILL.md — verification.", "", "## Included specialists", "", "| Skill | Trigger |", "|---|---|"]
    for slug in selected:
        lines.append("| [" + slug + "](" + slug + "/SKILL.md) | " + records[slug]["trigger"] + " |")
    lines += ["", "## Boundaries", "", "- Follow AGENT_EXECUTION_CONTRACT.md for every mutation.", "- Default budget is $0 / 0 Robux.", "- Preserve project architecture and player data.", "- Do not publish or reset live data without approval.", "- Repository tests do not prove a Studio playtest.", ""]
    return "\n".join(lines)

def build_subset(root, selected, destination, catalog, pack_id=None, make_zip=False):
    root = root.resolve()
    destination = destination.resolve()
    if destination == root or destination in root.parents: raise ValueError("output cannot replace or contain the source repository")
    if destination.exists(): shutil.rmtree(destination)
    destination.mkdir(parents=True)
    for slug in selected:
        source = root / slug
        if not (source / "SKILL.md").is_file(): raise FileNotFoundError("missing skill manifest: " + slug)
        shutil.copytree(source, destination / slug)
    for folder in SHARED_DIRS:
        source = root / folder
        if source.is_dir(): shutil.copytree(source, destination / folder)
    for filename in ROOT_FILES:
        source = root / filename
        if source.is_file(): shutil.copy2(source, destination / filename)
    (destination / "SKILL_ROUTER.md").write_text(render_router(catalog, selected), encoding="utf-8")
    by_name = {item["slug"]: item for item in catalog["skills"]}
    lines = ["# Roblox Studio Pro — Generated Skill Subset", "", "- Pack: " + str(pack_id or "custom"), "- Skills included: " + str(len(selected)), "- Core baseline: Pro Developer, Game Builder, Automated QA", "", "Shared research, references, templates, scripts and configs are included.", "", "## Skills", ""]
    for slug in selected:
        lines.append("- [" + slug + "](" + slug + "/SKILL.md) — " + by_name[slug]["description"])
    (destination / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    manifest = {"pack": pack_id or "custom", "skill_count": len(selected), "skills": selected, "zero_budget_default": True}
    (destination / "skill-subset-manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    if make_zip:
        archive = destination.with_suffix(".zip")
        if archive.exists(): archive.unlink()
        with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED) as bundle:
            for path in sorted(destination.rglob('*')):
                if path.is_file(): bundle.write(path, path.relative_to(destination.parent))
    return destination

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--list-packs", action="store_true")
    parser.add_argument("--pack")
    parser.add_argument("--skills", help="comma-separated skill slugs")
    parser.add_argument("--output", default="dist/roblox-skill-subset")
    parser.add_argument("--zip", action="store_true")
    args = parser.parse_args()
    catalog, packs = load_registry()
    if args.list_packs:
        for pack in packs["packs"]: print(pack["id"] + ": " + pack["name"] + " — " + pack["description"])
        return 0
    requested = [x.strip() for x in args.skills.split(",") if x.strip()] if args.skills else None
    if bool(args.pack) == bool(requested): parser.error("choose exactly one of --pack or --skills")
    try:
        chosen = resolve_skill_set(catalog, packs, args.pack, requested)
        result = build_subset(ROOT, chosen, ROOT / args.output, catalog, args.pack, args.zip)
    except (ValueError, OSError, json.JSONDecodeError) as exc:
        print("ERROR: " + str(exc), file=sys.stderr)
        return 1
    print("Built " + str(len(chosen)) + " skills at " + str(result))
    if args.zip: print("ZIP: " + str(result.with_suffix(".zip")))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
