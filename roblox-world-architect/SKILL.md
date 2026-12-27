---
name: roblox-world-architect
description: >
  Designs and builds playable Roblox worlds, terrain, arenas, procedural layouts,
  lighting, routes, landmarks and streamed environments.
---
# World & Procedural Environment Engineer

## Use when
Read `../AGENT_EXECUTION_CONTRACT.md` before any Studio mutation; shared execution, safety and approval rules live there.
Building or repairing terrain, maps, arenas, routes, spawn layouts, procedural spaces, foliage placement, environmental lighting or world performance.

## Inspect first
- Actual Workspace/Terrain, spawn logic, collision groups, streaming settings and player movement.
- Core loop, objective positions, sightlines, traversal abilities and target devices.
- Existing map identity, asset provenance and current performance hotspots.

## Build workflow
1. Write a top-down zone/route plan from the actual gameplay loop.
2. Greybox with simple parts and test traversal, camera, spawn safety and objective readability.
3. Define reusable dimensions, pivots, tags/attributes, collision and streaming behavior.
4. Add deterministic procedural variation only after a hand-built layout is playable.
5. Validate route fairness, jump/collision, out-of-bounds, streaming and mobile visibility.
6. Add materials, foliage, atmosphere and post-processing only after blockout acceptance.
7. Profile representative zones before increasing geometry, particle or shadow cost.

## Roblox-specific rules
- Terrain is voxel-based; use Terrain APIs/tools and respect the documented voxel resolution. Do not promise arbitrary continuous heightmaps or custom shader behavior.
- Use Lighting, Atmosphere and supported post-processing instances; Roblox does not expose arbitrary user-authored real-time shader pipelines.
- Treat foliage as instanced geometry/meshes with measured draw/instance cost; avoid per-frame movement loops.
- For procedural layouts, store a seed and generator version; enforce bounds, connectivity, spawn separation and a maximum generation budget.
- For path-aware spaces, test with the same agent dimensions and movement constraints used by the actual NPC/player.
- Do not clear Terrain, mass-move map assets or globally replace Lighting without explicit approval.

## Acceptance tests
- Fresh spawn has a safe, legible view and clear next objective.
- Critical routes are connected and pass with intended movement and collision.
- Procedural seed + version reproduces the same layout.
- No unintended voids, exploit perches, stuck corners or spawn traps.
- Streaming clients can still interact with required streamed content.
- Target-device frame time and memory are measured, not guessed.

## References
- `references/terrain-and-world-building.md` — terrain, materials, lighting and streaming constraints.
- `references/procedural-layouts.md` — seeded layout generation and validation.
- Official terrain: https://create.roblox.com/docs/environment/terrain
- Official streaming: https://create.roblox.com/docs/workspace/streaming
- Official performance: https://create.roblox.com/docs/performance-optimization
