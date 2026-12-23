"""Run inside Blender after setting NAME and OUT globals.

Optional globals:
  GLOBAL_SCALE=1.0, ALLOW_OVERWRITE=False
Do a reference-block import into the target Studio place before choosing GLOBAL_SCALE.
"""
from __future__ import annotations

from pathlib import Path

import bpy


g = globals()
NAME = str(g["NAME"])
OUT = Path(g["OUT"]).expanduser()
GLOBAL_SCALE = float(g.get("GLOBAL_SCALE", 1.0))
ALLOW_OVERWRITE = bool(g.get("ALLOW_OVERWRITE", False))

if not NAME.strip():
    raise ValueError("NAME must identify the intended Blender object")
if GLOBAL_SCALE <= 0:
    raise ValueError("GLOBAL_SCALE must be greater than zero")

obj = bpy.data.objects.get(NAME)
if obj is None:
    raise KeyError(f"No Blender object named {NAME!r}")
if obj.type != "MESH":
    raise TypeError(f"{NAME!r} must be a mesh object, not {obj.type}")

OUT.mkdir(parents=True, exist_ok=True)
export_path = OUT / f"{NAME}.fbx"
if export_path.exists() and not ALLOW_OVERWRITE:
    raise FileExistsError(
        f"{export_path} already exists. Set ALLOW_OVERWRITE=True only after confirming."
    )

previous_selected = list(bpy.context.selected_objects)
previous_active = bpy.context.view_layer.objects.active
try:
    bpy.ops.object.select_all(action="DESELECT")
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj
    bpy.ops.export_scene.fbx(
        filepath=str(export_path),
        use_selection=True,
        global_scale=GLOBAL_SCALE,
        apply_unit_scale=True,
        apply_scale_options="FBX_SCALE_ALL",
        object_types={"MESH"},
        mesh_smooth_type="FACE",
        use_mesh_modifiers=True,
        add_leaf_bones=False,
        path_mode="COPY",
        embed_textures=True,
    )
finally:
    bpy.ops.object.select_all(action="DESELECT")
    for selected in previous_selected:
        if selected.name in bpy.context.view_layer.objects:
            selected.select_set(True)
    if previous_active and previous_active.name in bpy.context.view_layer.objects:
        bpy.context.view_layer.objects.active = previous_active

if not export_path.is_file() or export_path.stat().st_size == 0:
    raise RuntimeError(f"FBX export did not produce a valid file: {export_path}")

print(f"Exported {export_path} with GLOBAL_SCALE={GLOBAL_SCALE}.")
print("Verify dimensions and orientation by importing a copy into the target Roblox Studio place.")
