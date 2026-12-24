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


# Inline-code file paths: `some/path.ext` written in prose.
PATH_EXTENSIONS = (
    ".md", ".py", ".json", ".luau", ".csv", ".toml", ".yml", ".yaml", ".sh", ".txt",
)
PLACEHOLDER_CHARS = ("<", ">", "{", "}", "*", "$", "|", "...", "://", "%")


def check_inline_paths(md: Path, text: str, errors: list[str]) -> int:
    checked = 0
    for span in re.findall(r"`([^`\n]+)`", text):
        candidate_str = span.strip()
        if not candidate_str.endswith(PATH_EXTENSIONS):
            continue
        if " " in candidate_str:  # shell commands like `python scripts/x.py`
            continue
        if any(ch in candidate_str for ch in PLACEHOLDER_CHARS):
            continue
        if candidate_str.startswith(("http", "#")):
            continue
        # Only treat spans that look repo-relative (contain a separator or known prefix).
        if "/" not in candidate_str and "\\" not in candidate_str:
            continue
        normalized = candidate_str.replace("\\", "/")
        while normalized.startswith("./"):
            normalized = normalized[2:]
        options = [(md.parent / normalized), (ROOT / normalized)]
        checked += 1
        if not any(opt.exists() for opt in options):
            errors.append(f"{md.relative_to(ROOT)}: broken inline path: {candidate_str}")
    return checked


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
        checked += check_inline_paths(md, text, errors)
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print(f"All local Markdown links passed ({checked} links checked).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
