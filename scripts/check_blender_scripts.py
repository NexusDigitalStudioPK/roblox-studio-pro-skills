#!/usr/bin/env python3
"""Static syntax/import-scope checks for Blender Python scripts.

This intentionally does not execute scene-building scripts outside Blender.
Hunyuan3D is syntax-checked here only; its model runtime is optional and not loaded in CI.
"""
from __future__ import annotations

import ast
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCES = sorted((ROOT / "scripts").glob("blender_*.py"))
CREATURE_SOURCES = sorted((ROOT / "roblox-blender-creature" / "scripts").glob("*.py"))
REQUIRED_BPY = {
    ROOT / "scripts" / "blender_chest_rig_anim.py",
    ROOT / "scripts" / "blender_export_fbx.py",
    ROOT / "scripts" / "blender_katana_generator.py",
    ROOT / "scripts" / "blender_rig_export.py",
    ROOT / "roblox-blender-creature" / "scripts" / "blender_cleanup.py",
    ROOT / "roblox-blender-creature" / "scripts" / "export_roblox_fbx.py",
}


def imports_bpy(tree: ast.AST) -> bool:
    return any(
        (isinstance(node, ast.Import) and any(alias.name == "bpy" for alias in node.names))
        or (isinstance(node, ast.ImportFrom) and node.module == "bpy")
        for node in ast.walk(tree)
    )


def main() -> int:
    errors: list[str] = []
    sources = SOURCES + CREATURE_SOURCES
    if not sources:
        errors.append("no Blender helper scripts found")

    for path in sources:
        try:
            source = path.read_text(encoding="utf-8")
            tree = ast.parse(source, filename=str(path))
            compile(tree, str(path), "exec")
        except (OSError, SyntaxError) as exc:
            errors.append(f"{path.relative_to(ROOT)}: {exc}")
            continue
        if path in REQUIRED_BPY and not imports_bpy(tree):
            errors.append(f"{path.relative_to(ROOT)}: expected a bpy import")

    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1

    print(
        f"Blender static checks passed for {len(sources)} scripts. "
        "Runtime smoke is restricted to non-mutating import-safe helpers."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
