#!/usr/bin/env python3
"""Report repeated headings and exact duplicate sections; never edits files."""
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
    lines = path.read_text(encoding="utf-8").splitlines()
    current, body = None, []
    for line in lines:
        match = HEADING.match(line)
        if match:
            if current:
                yield current, "\n".join(body).strip()
            current, body = match.group(2).strip().lower(), []
        elif current:
            body.append(line)
    if current:
        yield current, "\n".join(body).strip()

def normalize(value: str) -> str:
    value = re.sub(r"https?://\S+", "URL", value)
    return re.sub(r"\s+", " ", value).strip().lower()

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", action="store_true", help="emit machine-readable report")
    args = parser.parse_args()
    headings, fingerprints = defaultdict(list), defaultdict(list)
    files = sorted(ROOT.glob("roblox-*/SKILL.md"))
    for path in files:
        for heading, body in sections(path):
            rel = str(path.relative_to(ROOT))
            headings[heading].append(rel)
            normalized = normalize(body)
            if len(normalized) >= 160:
                digest = hashlib.sha256(normalized.encode("utf-8")).hexdigest()[:16]
                fingerprints[digest].append({"path": rel, "heading": heading, "chars": len(normalized)})
    repeated = {k: sorted(set(v)) for k, v in sorted(headings.items()) if len(set(v)) > 1}
    duplicates = {k: v for k, v in sorted(fingerprints.items()) if len(v) > 1}
    report = {"skill_files_scanned": len(files), "repeated_heading_groups": repeated,
              "exact_duplicate_section_groups": duplicates,
              "interpretation": "Diagnostic only: repeated headings may be legitimate; review content before edits."}
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(f"Skill files scanned: {len(files)}")
        print(f"Repeated heading groups: {len(repeated)}")
        for heading, paths in repeated.items():
            print(f"  {heading} ({len(paths)} files)")
            for path in paths:
                print(f"    - {path}")
        print(f"Exact duplicate section groups: {len(duplicates)}")
        for digest, values in duplicates.items():
            print(f"  {digest}")
            for item in values:
                print(f"    - {item['path']} :: {item['heading']} ({item['chars']} chars)")
        print(report["interpretation"])
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
