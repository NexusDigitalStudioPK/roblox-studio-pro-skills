#!/usr/bin/env python3
"""Report repeated headings and exact duplicate sections; never edits skill files."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HEADING = re.compile(r"^(#{2,4})\s+(.+?)\s*#*\s*$")


def sections(path: Path):
    """Yield (heading, body) for level-2 through level-4 Markdown sections."""
    lines = path.read_text(encoding="utf-8").splitlines()
    current, body = None, []
    for line in lines:
        match = HEADING.match(line)
        if match:
            if current is not None:
                yield current, "\n".join(body).strip()
            current, body = match.group(2).strip().lower(), []
        elif current is not None:
            body.append(line)
    if current is not None:
        yield current, "\n".join(body).strip()


def normalize(value: str) -> str:
    """Normalize whitespace and URLs without erasing meaningful code or wording."""
    value = re.sub(r"https?://\S+", "URL", value)
    return re.sub(r"\s+", " ", value).strip().lower()


def build_report(root: Path = ROOT) -> dict:
    headings, fingerprints = defaultdict(list), defaultdict(list)
    files = sorted(root.glob("roblox-*/SKILL.md"))
    for path in files:
        for heading, body in sections(path):
            rel = str(path.relative_to(root))
            headings[heading].append(rel)
            normalized = normalize(body)
            if len(normalized) >= 160:
                digest = hashlib.sha256(normalized.encode("utf-8")).hexdigest()
                fingerprints[digest].append(
                    {"path": rel, "heading": heading, "chars": len(normalized)}
                )
    repeated = {
        key: sorted(set(paths))
        for key, paths in sorted(headings.items())
        if len(set(paths)) > 1
    }
    duplicates = {
        key: values for key, values in sorted(fingerprints.items()) if len(values) > 1
    }
    return {
        "skill_files_scanned": len(files),
        "repeated_heading_groups": repeated,
        "exact_duplicate_section_groups": duplicates,
        "interpretation": (
            "Diagnostic only: repeated headings may be legitimate; "
            "review section bodies before consolidation."
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", action="store_true", help="emit machine-readable report")
    args = parser.parse_args()
    report = build_report()
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(f"Skill files scanned: {report['skill_files_scanned']}")
        print(f"Repeated heading groups: {len(report['repeated_heading_groups'])}")
        for heading, paths in report["repeated_heading_groups"].items():
            print(f"  {heading} ({len(paths)} skills)")
            for path in paths:
                print(f"    - {path}")
        print(f"Exact duplicate section groups: {len(report['exact_duplicate_section_groups'])}")
        for digest, values in report["exact_duplicate_section_groups"].items():
            print(f"  {digest[:16]}")
            for item in values:
                print(f"    - {item['path']} :: {item['heading']} ({item['chars']} chars)")
        print(report["interpretation"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
