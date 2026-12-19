#!/usr/bin/env python3
"""Static syntax and import-scope checks for Blender helper scripts.

This runs outside Blender: it validates Python syntax and detects expected bpy imports.
It deliberately does not execute Blender operators or Hunyuan3D inference.
"""
from __future__ import annotations

import ast
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PYTHON_ROOTS = (
    ROOT / "scripts",
    ROOT / "roblox-blender-creature" / "scripts",
    ROOT / "roblox-detailed-modeling" / "scripts",
    ROOT / "roblox-detailed-modeling" / "assets",
)
SOURCES = sorted({path for folder in PYTHON_ROOTS for path in folder.glob("*.py") if folder.exists()})
REQUIRED_BPY = {
    ROOT / "scripts" / "blender_chest_rig_anim.py",
    ROOT / "scripts" / "blender_export_fbx.py",
    ROOT / "scripts" / "blender_katana_generator.py",
    ROOT / "scripts" / "blender_rig_export.py",
    ROOT / "roblox-blender-creature" / "scripts" / "blender_cleanup.py",
    ROOT / "roblox-blender-creature" / "scripts" / "export_roblox_fbx.py",
    ROOT / "roblox-detailed-modeling" / "scripts" / "blender_katana_generator.py",
    ROOT / "roblox-detailed-modeling" / "scripts" / "blender_export_fbx.py",
    ROOT / "roblox-detailed-modeling" / "assets" / "blender_katana_generator.py",
    ROOT / "roblox-detailed-modeling" / "assets" / "blender_export_fbx.py",
}


def imports_bpy(tree: ast.AST) -> bool:
    return any(
        (isinstance(node, ast.Import) and any(alias.name == "bpy" for alias in node.names))
        or (isinstance(node, ast.ImportFrom) and node.module == "bpy")
        for node in ast.walk(tree)
    )


def main() -> int:
    errors: list[str] = []
    if not SOURCES:
        errors.append("no Blender helper scripts found")

    for path in SOURCES:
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
        f"Blender static checks passed for {len(SOURCES)} Python files. "
        "These checks do not execute Blender or model inference."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
