#!/usr/bin/env python3
"""Install only active skill manifests and their explicitly linked lazy references."""
from __future__ import annotations

import argparse
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "configs" / "skill-catalog.json"
SHARED = (
    "AGENT_EXECUTION_CONTRACT.md",
    "SKILL_ROUTER.md",
    "CREATOR_PREFERENCES.md",
    "configs/skill-catalog.json",
    "configs/skill-packs.json",
    "configs/zero-budget.json",
    "docs/QUICKSTART.md",
)


def referenced_files(skill_root: Path, source: str) -> list[Path]:
    paths = sorted(set(re.findall(r"`((?:references|playbooks)/[A-Za-z0-9_./-]+)`", source)))
    result = []
    for relative in paths:
        candidate = (skill_root / relative).resolve()
        if not candidate.is_relative_to(skill_root.resolve()):
            raise ValueError(f"unsafe reference path: {relative}")
        if not candidate.is_file():
            raise FileNotFoundError(f"broken skill reference: {skill_root.name}/{relative}")
        result.append(candidate)
    return result


def copy_file(source: Path, destination: Path, force: bool) -> bool:
    if destination.exists() and not force:
        return False
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, destination)
    return True


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", required=True, type=Path)
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()

    catalog = json.loads(CATALOG.read_text(encoding="utf-8"))
    skills = catalog.get("skills", [])
    slugs = [item["slug"] for item in skills]
    if len(slugs) != len(set(slugs)) or len(slugs) != int(catalog.get("target_skill_count", -1)):
        raise ValueError("catalog skill count or uniqueness check failed")

    target = args.target.expanduser().resolve()
    target.mkdir(parents=True, exist_ok=True)
    installed = skipped = reference_count = 0

    for slug in slugs:
        source_root = ROOT / slug
        manifest = source_root / "SKILL.md"
        if not manifest.is_file():
            raise FileNotFoundError(f"active skill manifest missing: {manifest}")
        destination_root = target / slug
        if destination_root.exists() and not args.force:
            skipped += 1
            continue
        if destination_root.exists():
            shutil.rmtree(destination_root)
        destination_root.mkdir(parents=True)
        content = manifest.read_text(encoding="utf-8")
        copy_file(manifest, destination_root / "SKILL.md", True)
        for reference in referenced_files(source_root, content):
            relative = reference.relative_to(source_root.resolve())
            copy_file(reference, destination_root / relative, True)
            reference_count += 1
        installed += 1

    shared_count = 0
    for relative in SHARED:
        source = ROOT / relative
        if source.is_file():
            shared_count += int(copy_file(source, target / relative, args.force))

    stale = sorted(
        path.name for path in target.glob("roblox-*")
        if path.is_dir() and path.name not in set(slugs) and (path / "SKILL.md").is_file()
    )
    print(
        f"Installed {installed} active skill(s), {reference_count} lazy reference(s); "
        f"skipped {skipped}; copied {shared_count} shared file(s) to {target}"
    )
    if stale:
        print("WARNING: pre-existing non-catalog skill folders were left untouched: " + ", ".join(stale))
        print("Remove those folders manually only after reviewing their contents.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
