# Blender and Roblox Studio Modeling Pipeline

## Scope and source of truth
This workflow covers Blender mesh creation, FBX export/import, Roblox Studio scale, tool/skin parity, collision, and final in-game inspection. Do not rely on a universal Blender-to-stud conversion, triangle budget, or axis convention without a test import in the target place. Export/import settings and allowed mesh complexity can change; verify current Creator Hub documentation and compare a simple reference block first.

## Blueprint
Before modeling record:
- Target type: Tool, Accessory, prop, vehicle, building, or environment mesh.
- Observed target dimensions and reference rig from the actual place.
- Pivot, grip, attachment names/frames, collision and physics intent.
- Silhouette, material zones, color/roughness intent, and variants.
- Performance target and current Roblox import limits, checked date/source.

## Blender steps
1. Create a new Collection for the asset; never clear the user's scene.
2. Build a blockout and compare against a reference object.
3. Use bevels, curves, controlled topology, and weighted normals only where they improve the silhouette.
4. Apply transforms only after confirming that current pivots and animation relationships are preserved.
5. Validate mesh normals, UVs, materials, object names, collection membership, and selected export set.
6. Export only selected objects to an explicit path. Keep the source .blend file.

## Studio import and parity
- Import to a staging folder/model first.
- Confirm scale, orientation, pivot, collision, materials, LOD behavior, and performance.
- For a Tool, inspect Handle, Grip, attachments, and existing joints before changing anything.
- Compare skin extents and named attachment frames to the original.
- Never weld, anchor, unanchor, or alter collision for an entire model by default.

## Read-only verifier
Run scripts/verify_model.luau after setting a unique, observed TARGET_NAME. The script prints parts, attachments, joints, extents and Tool grip. It does not change any properties.

## Acceptance
A model is not complete until it imports correctly, looks correct from representative angles, has expected collision and pivot, and works in the actual gameplay context. Store the .blend, export file, version and rights/provenance notes.
