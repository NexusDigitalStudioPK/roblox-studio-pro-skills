#!/usr/bin/env python3
"""Static syntax/import-scope checks for Blender scripts outside Blender.

This intentionally does not execute bpy. Runtime import smoke tests run in Blender
through scripts/blender_smoke.py.
"""
from __future__ import annotations

import ast
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = sorted((ROOT / "scripts").glob("blender_*.py"))


def main() -> int:
    errors: list[str] = []
    if not SCRIPTS:
        errors.append("no Blender scripts found")
    for path in SCRIPTS:
        try:
            source = path.read_text(encoding="utf-8")
            tree = ast.parse(source, filename=str(path))
            compile(tree, str(path), "exec")
        except (OSError, SyntaxError) as exc:
            errors.append(f"{path.relative_to(ROOT)}: {exc}")
            continue
        imports_bpy = any(
            (isinstance(node, ast.Import) and any(alias.name == "bpy" for alias in node.names))
            or (isinstance(node, ast.ImportFrom) and node.module == "bpy")
            for node in ast.walk(tree)
        )
        if not imports_bpy:
            errors.append(f"{path.relative_to(ROOT)}: expected a bpy import")
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print(f"Blender static checks passed for {len(SCRIPTS)} scripts. Runtime requires Blender.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
