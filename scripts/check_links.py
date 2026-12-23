#!/usr/bin/env python3
"""Check repository-local Markdown links in every Markdown file."""
from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlparse

ROOT = Path(__file__).resolve().parents[1]

SKIP_DIRS = {".git", "dist", "__pycache__"}


def iter_markdown():
    for path in ROOT.rglob("*.md"):
        if any(part in SKIP_DIRS for part in path.relative_to(ROOT).parts):
            continue
        yield path


def strip_code_blocks(text: str) -> str:
    # Remove fenced code blocks so example links inside them are not checked.
    return re.sub(r"```.*?```", "", text, flags=re.S)


def main() -> int:
    errors: list[str] = []
    pattern = re.compile(r"(?<!!)\[[^\]]*\]\(([^)]+)\)")
    checked = 0
    for md in iter_markdown():
        text = strip_code_blocks(md.read_text(encoding="utf-8", errors="replace"))
        for raw_target in pattern.findall(text):
            target = raw_target.strip().split()[0].strip("<>")
            parsed = urlparse(target)
            if parsed.scheme or target.startswith("#"):
                continue
            path = unquote(parsed.path).split("#", 1)[0]
            if not path:
                continue
            if "{" in path or "$" in path:  # template placeholders
                continue
            candidate = (md.parent / path).resolve()
            try:
                candidate.relative_to(ROOT.resolve())
            except ValueError:
                errors.append(f"{md.relative_to(ROOT)}: link escapes repository: {target}")
                continue
            checked += 1
            if not candidate.exists():
                errors.append(f"{md.relative_to(ROOT)}: broken local link: {target}")
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print(f"All local Markdown links passed ({checked} links checked).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
