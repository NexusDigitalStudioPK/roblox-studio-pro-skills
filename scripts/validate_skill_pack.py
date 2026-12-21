from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
IGNORED = {".git", ".uv-cache", "__pycache__"}


def skill_files() -> list[Path]:
    return sorted(ROOT.glob("roblox-*/SKILL.md"))


def markdown_files() -> list[Path]:
    return [
        p for p in ROOT.rglob("*.md")
        if not (IGNORED & set(p.parts))
    ]


def frontmatter(path: Path) -> tuple[str, str] | None:
    text = path.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not match:
        return None
    block = match.group(1)
    name = re.search(r"^name:\s*([a-z0-9-]+)\s*$", block, re.MULTILINE)
    desc = re.search(r"^description:\s*>\s*\n((?:\s{2,}.*\n?)+)", block, re.MULTILINE)
    if not name or not desc:
        return None
    description = " ".join(line.strip() for line in desc.group(1).splitlines()).strip()
    return name.group(1), description


def validate() -> list[str]:
    errors: list[str] = []

    # Manifest and skill parity.
    manifest_path = ROOT / "manifest.json"
    if not manifest_path.is_file():
        errors.append("missing manifest.json")
    else:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        entries = manifest.get("skills", [])
        manifest_by_id = {e.get("id"): e for e in entries}
        if len(manifest_by_id) != len(entries):
            errors.append("manifest has duplicate skill IDs")

        actual_folders = {p.parent.name for p in skill_files()}
        if len(actual_folders) != 55:
            errors.append(f"expected 55 skills, found {len(actual_folders)}")
        if set(manifest_by_id) != actual_folders:
            missing = sorted(actual_folders - set(manifest_by_id))
            extra = sorted(set(manifest_by_id) - actual_folders)
            if missing:
                errors.append("manifest missing skill folders: " + ", ".join(missing))
            if extra:
                errors.append("manifest has stale skill IDs: " + ", ".join(extra))

    # Every skill is complete and linked correctly.
    for path in skill_files():
        text = path.read_text(encoding="utf-8")
        parsed = frontmatter(path)
        if not parsed:
            errors.append(f"{path.relative_to(ROOT)} has invalid frontmatter")
        else:
            name, _ = parsed
            if name != path.parent.name:
                errors.append(f"{path.relative_to(ROOT)} frontmatter name does not match folder")

        required = (
            "AGENT_EXECUTION_CONTRACT.md",
            "## Peer skills",
            "## Starter templates",
            "## Acceptance",
            "## Sources",
        )
        for section in required:
            if section not in text:
                errors.append(f"{path.relative_to(ROOT)} missing {section}")

        for peer in re.findall(r"\.\./(roblox-[\w-]+)/SKILL\.md", text):
            if not (ROOT / peer / "SKILL.md").is_file():
                errors.append(f"{path.relative_to(ROOT)} has broken peer link ../{peer}/SKILL.md")

    # Resolve Markdown links and backticked repository paths.
    link_re = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
    path_re = re.compile(r"`((?:\.\./)*[\w-]+(?:/[\w.-]+)+\.(?:md|luau|py|json|toml|csv))`")
    for path in markdown_files():
        text = path.read_text(encoding="utf-8")
        for target in link_re.findall(text):
            target = target.strip().split("#", 1)[0]
            if not target or target.startswith(("http://", "https://", "mailto:")):
                continue
            if not (path.parent / target).resolve().exists():
                errors.append(f"{path.relative_to(ROOT)} has broken link {target}")

        for token in path_re.findall(text):
            candidates = [(path.parent / token).resolve()] if token.startswith("../") else [(path.parent / token).resolve(), (ROOT / token).resolve()] if token.split("/")[0].startswith("roblox-") or token.split("/")[0] in {"scripts", "references", "docs", "templates", "tests"} else []
            if candidates and not any(p.exists() for p in candidates):
                errors.append(f"{path.relative_to(ROOT)} has broken path {token}")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate the Roblox Studio Pro Skills repository")
    parser.add_argument("--json", action="store_true", help="write machine-readable JSON")
    args = parser.parse_args()

    errors = validate()
    if args.json:
        print(json.dumps({"ok": not errors, "errors": errors}, indent=2))
    elif errors:
        print("Skill pack validation failed:")
        for error in errors:
            print(f"- {error}")
    else:
        print(f"Skill pack validation passed: {len(skill_files())} skills.")

    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
