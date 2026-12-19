# Roblox Blender Creature Pipeline

This folder adapts the Blender creature workflow from [VynoxGames/claude-roblox-blender-skill-uiverse](https://github.com/VynoxGames/claude-roblox-blender-skill-uiverse).

Start with SKILL.md. The skill is integrated with this repository's AGENT_EXECUTION_CONTRACT.md, roblox-game-builder, and roblox-detailed-modeling specialist.

## Included

- scripts/hy3d_shape.py — optional local Hunyuan3D-2 image-to-mesh generation.
- scripts/blender_cleanup.py — collection-scoped Blender import, orientation, cleanup, and decimation.
- scripts/export_roblox_fbx.py — guarded selected-object FBX export.
- scripts/roblox_studs.luau — dry-run-first Roblox Studio stud overlay helper.
- assets/studs_overlay.png — original optional overlay texture.

## Important requirements

Hunyuan3D is optional and hardware-intensive. The upstream project states an NVIDIA GPU with 8 GB or more VRAM as its baseline. Check the actual machine before running it. The skill does not download model weights automatically; any large model download requires user approval. The Hunyuan3D model and dependencies retain their own licenses.

FBX scale is project-specific. Calibrate using a simple reference block imported into the target Studio place; do not treat any fixed export scale as universal.

## Source and license

Upstream: https://github.com/VynoxGames/claude-roblox-blender-skill-uiverse

The adapted helper files in this folder are provided under the accompanying MIT License, with upstream attribution to UIverse. The MIT license does not apply to Hunyuan3D weights or third-party dependencies.
