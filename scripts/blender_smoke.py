"""Run inside Blender: import Blender utility scripts without invoking builders."""
from __future__ import annotations

import runpy
from pathlib import Path

import bpy

ROOT = Path(__file__).resolve().parents[1]
BLENDER_SCRIPTS = sorted((ROOT / "scripts").glob("blender_*.py"))

if not BLENDER_SCRIPTS:
    raise RuntimeError("No Blender scripts found for smoke test")

print(f"[BLENDER SMOKE] Blender {bpy.app.version_string}")
for script_path in BLENDER_SCRIPTS:
    # A custom __name__ prevents if __name__ == "__main__" builder/export blocks from running.
    namespace = runpy.run_path(str(script_path), run_name=f"ci_import_{script_path.stem}")
    if not isinstance(namespace, dict):
        raise RuntimeError(f"Could not import {script_path.name}")
    print(f"[BLENDER SMOKE] Imported {script_path.name}")

print(f"[BLENDER SMOKE] Imported {len(BLENDER_SCRIPTS)} Blender scripts without running scene mutations.")
