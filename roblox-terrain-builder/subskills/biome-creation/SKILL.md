---
name: roblox-terrain-builder.biome-creation
parent: roblox-terrain-builder
description: >-
  Distinct terrain biomes with matched materials, foliage, lighting and
  streaming groups; each biome has a defined material palette, height range and
  transition rules.
---

# Biome Creation — roblox-terrain-builder subskill

## Parent skill
[roblox-terrain-builder](../SKILL.md)

## Mission
Create distinct, readable terrain biomes (forest, desert, tundra, swamp, etc.)
using the Terrain tools, where each biome has a defined material palette, height
range, foliage density and smooth transitions at biome boundaries.

## When to load
The map needs varied climate zones or regions with different visual and movement
characteristics, and terrain must be sculpted natively rather than built from parts.

## Relationship to parent
This is a focused sub-specialization of **roblox-terrain-builder**. Load it only
for biome material/foliage/lighting design; otherwise load the parent skill and
let it route deeper.

## Architecture

### Biome definition
Each biome is defined by:
- **Material palette:** 2–3 terrain materials (e.g., Grass, Sand, Snow) with
  consistent `Material` and `Color` values
- **Height range:** min/max elevation in studs
- **Foliage density:** trees, rocks, bushes per stud squared, with placement
  rules (slope limits, water exclusion)
- **Lighting override:** optional local ColorCorrection or atmosphere hints
- **Transition width:** studs over which materials blend at biome edges

### Terrain sculpting workflow
1. Use `Terrain:FillBlock()` / `FillWedge()` / `FillBall()` to carve the base
   shape for each biome region.
2. Set `Material` per region using the palette; avoid mixing more than 3
   materials in one biome to keep readibility and draw cost down.
3. Add foliage as `MeshPart` models placed via `Instance.new()` with random
   offset within density rules; tag with a `Biome` attribute for cleanup.
4. Apply `Slope` limits so foliage doesn't float on vertical cliffs.
5. Define transition zones where two biomes blend using intermediate materials.

### Streaming and performance
- Assign `StreamingMode` and appropriate `StreamOutRadius` per biome region.
- Keep part count low: use Terrain for ground, not parts; use instanced
  foliage with a cleanup owner.
- Mark far/background biomes with lower LOD expectations.

## Test matrix

| Test | Setup | Expected |
|---|---|---|
| Material palette | Biome region painted | Only palette materials present, no more than 3 |
| Height range | Terrain sampled across region | All points within min/max elevation |
| Foliage density | Count trees per 100x100 stud cell | Within defined density +/- tolerance |
| Slope rule | Foliage placed on 60-degree cliff | No foliage on slopes above limit |
| Transition | Walk from biome A to B | Material blend over transition width, no hard seams |
| Streaming | Client joins, streams biome in | Terrain loads, foliage appears, no floating instances |
| Cleanup | Remove biome definition | Tagged foliage instances cleaned up, no orphans |

## Closed-loop implementation loop

Follow the parent skill's six-step evidence loop: **Baseline → Generate → Inspect → Critique → Patch → Verify**.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-terrain-builder`, sculpted the biome with the
  material palette and verified transitions and streaming with evidence."
- **Incorrect:** Painting random materials across the map without a biome plan or
  streaming check.

### Failure recovery
- If Studio or Terrain tools are unavailable, mark the change **BLOCKED** with exact paths.
- If the baseline height/material is unknown, capture it instead of inventing values.
- After three failed repair passes, stop and report the remaining defect.

## Execution contract
Read root `../../AGENT_EXECUTION_CONTRACT.md` before any Studio mutation. Discover active
tools, inspect the exact source, make scoped reversible edits, read back changes, test,
save a checkpoint and report evidence. No live destructive migration, publishing or policy
bypass without explicit approval.

## Server authority
Terrain is server-authoritative; clients render what the server streams. Clients do not
modify terrain or biome state.

## Platform references
- [Terrain tools](https://create.roblox.com/docs/terrain-tools)
- [Instance streaming](https://create.roblox.com/docs/workspace/streaming)
- [Materials](https://create.roblox.com/docs/materials)
