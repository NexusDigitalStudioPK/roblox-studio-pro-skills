#!/usr/bin/env python3
"""Find duplicated substantial sections and broken lazy references in active skills."""
from __future__ import annotations

import json
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MIN_SECTION_CHARS = 240


def active_documents():
    catalog = json.loads((ROOT / "configs/skill-catalog.json").read_text(encoding="utf-8"))
    documents: dict[Path, str] = {}
    for record in catalog["skills"]:
        slug = record["slug"]
        manifest = ROOT / slug / "SKILL.md"
        source = manifest.read_text(encoding="utf-8")
        documents[manifest] = source
        for relative in re.findall(r"`((?:references|playbooks)/[A-Za-z0-9_./-]+)`", source):
            path = (manifest.parent / relative).resolve()
            if not path.is_relative_to(manifest.parent.resolve()) or not path.is_file():
                raise FileNotFoundError(f"{slug}: broken or unsafe reference {relative}")
            documents[path] = path.read_text(encoding="utf-8")

    # Resolve every local Markdown path in active manifests and their loaded references.
    for source_path, source in documents.items():
        for relative in re.findall(r"`((?:\.\./)*[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)*\.md)`", source):
            target = (source_path.parent / relative).resolve()
            if not target.is_relative_to(ROOT.resolve()) or not target.is_file():
                raise FileNotFoundError(
                    f"{source_path.relative_to(ROOT)}: broken local Markdown link {relative}"
                )
    return documents


def normalized(text: str) -> str:
    text = re.sub(r"\s+", " ", text).strip().lower()
    return text


def sections(source: str):
    matches = list(re.finditer(r"^#{1,4} .+$", source, re.MULTILINE))
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(source)
        body = source[match.end():end].strip()
        if len(body) >= MIN_SECTION_CHARS:
            yield "section " + match.group(0).strip(), body

    # Also catch repeated long paragraphs/list/code blocks inside otherwise different sections.
    for index, block in enumerate(re.split(r"\n\s*\n", source), start=1):
        block = block.strip()
        if len(block.splitlines()) >= 3 and len(normalized(block)) >= MIN_SECTION_CHARS:
            yield f"block {index}", block


def main() -> int:
    try:
        documents = active_documents()
    except (OSError, json.JSONDecodeError, KeyError, ValueError) as exc:
        print(f"ERROR: {exc}")
        return 1

    seen: dict[tuple[str, str], list[str]] = defaultdict(list)
    for path, source in documents.items():
        for heading, body in sections(source):
            key = (heading.split(" ", 1)[0], normalized(body))
            if len(key[1]) >= MIN_SECTION_CHARS:
                seen[key].append(f"{path.relative_to(ROOT)} :: {heading}")

    duplicates = [locations for locations in seen.values() if len(locations) > 1]
    if duplicates:
        for locations in duplicates:
            print("DUPLICATE SECTION:")
            for location in locations:
                print("  " + location)
        return 1

    print(f"Content audit passed: {len(documents)} active manifests/references; no identical substantial sections.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
