---
name: roblox-detailed-modeling
description: >
  Creates detailed Roblox 3D models, skins, props, weapons, architecture, pets, and vehicles using
  Blender bpy/bmesh or Roblox Studio procedural tools. Includes blueprint-first scale, pivots,
  UV/PBR, export/import, parity, collision, and in-Studio verification.
---

# Roblox Detailed Modeling

Read `../AGENT_EXECUTION_CONTRACT.md` before edits. For a user request to build a model, perform the work in Blender/Studio when those tools are actually available; do not return only a modeling recipe.

## Workflow

1. Inspect the place and find existing assets/skins that the new model must match. Confirm whether the asset is a Tool, character accessory, environment prop, vehicle, or structural piece.
2. Create a blueprint: target dimensions in studs, intended silhouette, component list, pivot/grip, material zones, collisions, attachment names, and performance tier.
3. Choose Blender `bpy/bmesh` for detailed custom geometry or Studio's available procedural model/mesh tools for simpler models. Check tool availability and cost before using generated assets.
4. Build a low-detail blockout and validate scale against the actual R15/target object before adding detail.
5. Add bevels/curves/secondary forms only when they improve silhouette and readability. Avoid decorative trim that floats, intersects, or harms collision.
6. UV unwrap and create PBR maps only when supported by the target pipeline. Apply transforms, recalculate normals, validate orientation, pivots, material maps, and collision.
7. Import into Studio, compare scale/attachments/grip/pivot to the original, and use a copy or backup before replacing anything.
8. Playtest equipping/holding/interaction if relevant. Capture at least three useful views and inspect output/errors.

## Hard constraints

- Treat Blender export scale and orientation as project-specific; verify the first test import against a Studio reference block before detailing.
- Never assume R15 dimensions apply to every rig or game.
- Do not auto-anchor, unanchor, weld, or rewrite collision settings on an entire model without inspecting its hierarchy and constraints.
- Preserve skin parity when replacing a variant: bounding dimensions, pivot, attachments, grip, and animation compatibility.
- Split meshes to comply with current Roblox limits; check the latest official asset/import docs instead of relying on stale triangle budgets.
- Do not upload copyrighted designs or unlicensed reference assets.

## Included templates

- `scripts/blender_katana_generator.py`
- `scripts/blender_export_fbx.py`
- `scripts/verify_model.luau`
- `references/blender-and-studio-pipeline.md`

The scripts are reference templates. Replace target names and paths from observed project data; use read-only verification first.
