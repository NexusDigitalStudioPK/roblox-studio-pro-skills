#!/usr/bin/env python3
"""Check repository-local Markdown links in the root README."""
from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlparse

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"


def main() -> int:
    text = README.read_text(encoding="utf-8")
    errors: list[str] = []
    pattern = re.compile(r"(?<!!)\[[^\]]*\]\(([^)]+)\)")
    for raw_target in pattern.findall(text):
        target = raw_target.strip().split()[0].strip("<>")
        parsed = urlparse(target)
        if parsed.scheme or target.startswith("#"):
            continue
        path = unquote(parsed.path).split("#", 1)[0]
        if not path:
            continue
        candidate = (README.parent / path).resolve()
        try:
            candidate.relative_to(ROOT.resolve())
        except ValueError:
            errors.append(f"link escapes repository: {target}")
            continue
        if not candidate.exists():
            errors.append(f"broken local README link: {target}")
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print("README local links passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
