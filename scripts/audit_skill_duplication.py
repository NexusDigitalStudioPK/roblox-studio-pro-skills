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
HEADING = re.compile(r"^(#{2,4})\\s+(.+?)\\s*#*\\s*$")


def sections(path: Path):
    """Yield (heading, body) for level-2 through level-4 Markdown sections."""
    lines = path.read_text(encoding="utf-8").splitlines()
    current, body, fence = None, [], None
    for line in lines:
        fence_match = re.match(r"^\\s* (`{3,}|~{3,})".replace(" ", ""), line)
        if fence_match:
            marker = fence_match.group(1)
            if fence is None:
                fence = marker[0]
            elif marker[0] == fence:
                fence = None
            if current is not None:
                body.append(line)
            continue
        match = HEADING.match(line) if fence is None else None
        if match:
            if current is not None:
                yield current, "\\n".join(body).strip()
            current, body = match.group(2).strip().lower(), []
        elif current is not None:
            body.append(line)
    if current is not None:
        yield current, "\\n".join(body).strip()


def normalize(value: str) -> str:
    """Normalize whitespace and URLs without erasing meaningful code or wording."""
    value = re.sub(r"https?://\\S+", "URL", value)
    return re.sub(r"\\s+", " ", value).strip().lower()


def build_report(root: Path = ROOT) -> dict:
    heading_occurrences, fingerprints = defaultdict(lambda: defaultdict(int)), defaultdict(list)
    files = sorted(root.glob("roblox-*/SKILL.md"))
    for path in files:
        rel = str(path.relative_to(root))
        for heading, body in sections(path):
            heading_occurrences[heading][rel] += 1
            normalized = normalize(body)
            if len(normalized) >= 160:
                digest = hashlib.sha256(normalized.encode("utf-8")).hexdigest()
                fingerprints[digest].append(
                    {"path": rel, "heading": heading, "chars": len(normalized)}
                )

    repeated = {
        key: sorted(paths)
        for key, paths in sorted(heading_occurrences.items())
        if len(paths) > 1
    }
    repeated_occurrences = {
        key: [
            {"path": path, "count": count}
            for path, count in sorted(paths.items())
            if count > 1
        ]
        for key, paths in sorted(heading_occurrences.items())
        if any(count > 1 for count in paths.values())
    }
    duplicates = {
        key: values for key, values in sorted(fingerprints.items()) if len(values) > 1
    }
    same_file = {
        key: values for key, values in duplicates.items()
        if len({item["path"] for item in values}) < len(values)
    }
    cross_file = {
        key: values for key, values in duplicates.items()
        if len({item["path"] for item in values}) > 1
    }
    return {
        "skill_files_scanned": len(files),
        "repeated_heading_groups": repeated,
        "repeated_heading_occurrences_within_file": repeated_occurrences,
        "exact_duplicate_section_groups": duplicates,
        "same_file_duplicate_section_groups": same_file,
        "cross_file_duplicate_section_groups": cross_file,
        "interpretation": (
            "Diagnostic only: repeated headings may be legitimate; "
            "review section bodies before consolidation. Same-file exact duplicates "
            "are likely accidental; cross-file duplicates require semantic review."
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
        print(f"Repeated heading groups across files: {len(report['repeated_heading_groups'])}")
        print(f"Repeated heading occurrences within files: {len(report['repeated_heading_occurrences_within_file'])}")
        print(f"Exact duplicate section groups: {len(report['exact_duplicate_section_groups'])}")
        print(f"  same-file groups: {len(report['same_file_duplicate_section_groups'])}")
        print(f"  cross-file groups: {len(report['cross_file_duplicate_section_groups'])}")
        for heading, paths in report["repeated_heading_groups"].items():
            print(f"  {heading} ({len(paths)} skills)")
            for path in paths:
                print(f"    - {path}")
        print(report["interpretation"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
