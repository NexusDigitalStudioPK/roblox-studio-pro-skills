---
name: roblox-3d-modeling
description: >
  Produces Roblox-ready characters, creatures, props, hard-surface assets and
  environments through a measured Blender-to-Studio pipeline.
---
# 3D Asset & Pipeline Engineer

## Use when
Read `../AGENT_EXECUTION_CONTRACT.md` before any Studio mutation; shared execution, safety and approval rules live there.
Creating or importing characters, creatures, weapons, props, buildings, vehicles, foliage, meshes, UVs, materials or rig-ready assets.

## Inspect and define
- Target use, camera distance, scale, silhouette, animation needs and device budget.
- Existing rig type, attachment points, collision behavior and asset naming.
- Reference provenance, licensing and whether the source is user-owned.
- Required texture maps and the target Roblox rendering path.

## Production workflow
1. Define silhouette and proportions at target camera distance before detail.
2. Block out major forms; validate scale and gameplay readability in Studio.
3. Sculpt/model, retopologize where needed, UV unwrap and bake only required maps.
4. Keep deformation loops around joints; separate rigid armor/props from deforming body parts when appropriate.
5. Apply consistent pivots, naming, transforms, collision proxies and LOD strategy.
6. Export through a current supported format and import into Studio; verify orientation, scale, normals, materials and rig.
7. Compare the imported asset against the source and test on target devices.

## Roblox-specific constraints
- Use supported MeshPart/SurfaceAppearance workflows; do not assume custom shader nodes or every Blender material feature will transfer.
- Verify texture resolution, channel packing and map compatibility against current Creator Hub texture specifications.
- Use simplified collision where visual mesh collision is unnecessary; do not use detailed triangle collision by default for every prop.
- Rigged characters need compatible skeleton/bone naming and verified animation deformation after import.
- Do not invent asset IDs or claim an upload/publish occurred unless the platform confirms it.
- Use owned assets or assets with verified licenses; retain editable source files.

## Acceptance tests
- Scale, pivot, silhouette and orientation match the brief in Studio.
- No missing textures, inverted normals, broken tangents or unexpected material changes.
- Character deformation passes joint poses and animation stress checks.
- Collision behaves correctly without unnecessary complexity.
- Asset memory, triangles, texture dimensions and instance count are recorded.
- Source project, export settings and provenance are retained.

## References
- `references/character-and-creature-production.md` — sculpt, topology, rig and deformation workflow.
- `references/mesh-import-and-materials.md` — export, MeshPart, SurfaceAppearance and collision.
- `references/blender-toolchain.md` — optional local Blender tools, low-resource constraints and overwrite safety.
- https://create.roblox.com/docs/art/modeling
- https://create.roblox.com/docs/art/modeling/texture-specifications
