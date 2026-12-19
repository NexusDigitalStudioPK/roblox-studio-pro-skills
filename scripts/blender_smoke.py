"""Run inside Blender: import safe helper modules without running builders or exporters."""
from __future__ import annotations

import runpy
from pathlib import Path

import bpy

ROOT = Path(__file__).resolve().parents[1]
SAFE_SCRIPTS = sorted((ROOT / "scripts").glob("blender_*.py"))
SAFE_SCRIPTS.append(ROOT / "roblox-blender-creature" / "scripts" / "export_roblox_fbx.py")
SAFE_SCRIPTS.extend(sorted((ROOT / "roblox-detailed-modeling" / "scripts").glob("blender_*.py")))
SAFE_SCRIPTS.append(ROOT / "roblox-detailed-modeling" / "assets" / "blender_katana_generator.py")

for script_path in SAFE_SCRIPTS:
    if not script_path.is_file():
        raise RuntimeError(f"Expected Blender helper missing: {script_path}")
if not SAFE_SCRIPTS:
    raise RuntimeError("No safe Blender scripts found for smoke test")

print(f"[BLENDER SMOKE] Blender {bpy.app.version_string}")
for script_path in SAFE_SCRIPTS:
    namespace = runpy.run_path(str(script_path), run_name=f"ci_import_{script_path.stem}")
    if not isinstance(namespace, dict):
        raise RuntimeError(f"Could not import {script_path.name}")
    print(f"[BLENDER SMOKE] Imported {script_path.relative_to(ROOT)}")

print(
    f"[BLENDER SMOKE] Imported {len(SAFE_SCRIPTS)} helper modules "
    "without executing scene-building/export entry points."
)
