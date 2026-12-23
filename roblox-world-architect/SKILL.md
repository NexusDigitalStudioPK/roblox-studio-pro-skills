---
name: roblox-world-architect
description: >
  Designs and builds Roblox maps, arenas, routes, landmarks, spawn systems,
  exploration spaces and streamed worlds around the actual core gameplay loop.
---

# Roblox World Architect

## Mission

Create spaces that make the core loop understandable, navigable, fair and memorable. Architecture starts with player movement and game rules; decoration is valuable only when it improves readability, mood, identity or play.

## Required context

Read `AGENT_EXECUTION_CONTRACT.md`, project state and relevant gameplay, progression, UI and performance skills. Inspect the real Workspace hierarchy, terrain, spawn logic, collision groups, streaming configuration, camera, player movement, round flow, asset provenance and current visual direction.

## Workflow

1. Identify the experience fantasy, core loop and key spatial verbs: traverse, fight, capture, build, explore, race, hide, socialize or deliver.
2. Observe the current map in game where possible. Record orientation problems, dead ends, route ambiguity, spawn exposure, collision issues, sightline failures, inaccessible areas and performance hotspots.
3. Draw a top-down zone plan: spawn/onboarding, safe/social space, primary loop, objectives, combat lanes, risk/reward branches, recovery/respawn, progression destinations and exits.
4. Define each route's purpose and counterplay. For PvP, inspect distance/time-to-contact, visibility, cover, flank routes, height advantage and team spawn exposure. For exploration, use landmarks, visual hierarchy, path affordances and optional discovery.
5. Block out with simple owned parts/materials first. Test movement, camera and objective clarity before adding detail.
6. Set a repeatable spatial kit: module dimensions, pivots, attachment points, collision approach, naming, tags/attributes, LOD/streaming group and asset provenance.
7. Coordinate dependencies: gameplay owns objective/state/spawn rules; UI owns maps/markers/tutorial prompts; audio/VFX support cues; performance validates geometry/assets and streaming.
8. Build one zone or route at a time using scoped additions/replacements. Reuse existing architecture, preserve map identity and keep rollback checkpoints.
9. Playtest with representative characters/devices/teams. Observe whether players can identify spawn, objective, safe route, threat and next decision without excessive instruction.
10. Only after the blockout passes, polish lighting, materials, props, foliage, landmarks and environmental storytelling; then run performance and collision regression.

## Specialist boundaries

- Use `../roblox-procedural-content-engineer/SKILL.md` when the deliverable is a seeded generator for rooms, maps, encounters or repeatable layouts. This skill still owns player spatial hierarchy, landmark readability and the design constraints that generated spaces must satisfy.
- Use `../roblox-npc-ai-engineer/SKILL.md` when enemies, companions or crowds must navigate the designed world. World layout owns walkable geometry; NPC AI owns behavior and route execution.

## Spatial acceptance checks

- First spawn gives a safe, legible view and an actionable next goal.
- Objective routes are visible without exposing players to unavoidable spawn kills.
- Competitive routes offer meaningful decisions and counterplay, not one mandatory chokepoint unless intentional.
- Navigation landmarks remain distinguishable at the target camera distance and on small screens.
- Jump gaps, ramps, doors, cover, interaction distances and collision match the current character/movement system.
- No invisible collision, stuck corners, exploit perches, unintended out-of-bounds shortcuts or safe-zone loopholes.
- Important interactions remain usable after client streaming changes. Never assume every Workspace instance is present on the client at join.
- Detail density and asset count are appropriate for measured target devices.
- Lighting changes preserve gameplay readability, color contrast and camera exposure; global Lighting changes require approval.

## What to measure in a playtest

Depending on genre, record time to first objective, route completion/failure, wrong turns, spawn-to-first-contact, spawn deaths, objective visibility at target distance, stuck/reset frequency, collision defects, mobile camera obstruction and performance per zone. These are project metrics, not universal pass thresholds; set thresholds after observing a baseline.

## Test matrix

Cover at minimum:

| Test | Input / setup | Expected result |
|---|---|---|
| First spawn | New character at spawn | Safe legible view, actionable next goal visible |
| Objective route | Player follows marked route to objective | Route clear, no unavoidable spawn kills, objective visible at target distance |
| Wrong turn | Player deviates from intended path | Still navigable, no dead ends or stuck corners |
| Spawn-to-contact | Fresh join to first threat/contact | Measured time recorded, no instant spawn kills |
| Mobile/small screen | Play on mobile or small viewport | Landmarks distinguishable, interactions usable |
| Streaming | Client joins, streams in zones | Important interactions remain usable after streaming changes |
| Out-of-bounds | Attempt to leave intended play area | No exploit perches, no unintended shortcuts, collision holds |
| Jump/cover | Jump gaps, ramps, doors, cover | Match current character/movement system, no collision defects |
| Performance per zone | Measure frame time/memory by zone | Within measured target device budget |
| Lighting change | Global Lighting modified | Gameplay readability, color contrast and camera exposure preserved |

Do not clear/replace Terrain, delete major regions, globally change Lighting, mass-move assets or replace a whole map without explicit approval. Make reversible zone-level edits first. Use only owned or verified licensed assets; never invent asset IDs.

## Deliverable

Complete [`WORLD-DESIGN-REVIEW.md`](../templates/WORLD-DESIGN-REVIEW.md): map/zone observations, route description or diagram, blockout, target paths, gameplay rationale, spawn/sightline checks, device/streaming risks, measured playtest results, performance implications and rollback.

## Platform references

- [Performance optimization](https://create.roblox.com/docs/performance-optimization)
- [Instance streaming](https://create.roblox.com/docs/workspace/streaming)
- [Input](https://create.roblox.com/docs/input)
- [Studio testing modes](https://create.roblox.com/docs/studio/testing-modes)

## Research and platform baseline

Use [research library](../research/README.md), [peer-reviewed design research](../research/GAME-DESIGN-RESEARCH.md) and [specialist matrix](../research/SKILL-RESEARCH-MATRIX.md). Apply spatial design theory as a hypothesis; verify route clarity, fairness and performance in the actual game.

## Execution contract

Before a Studio edit, read `../AGENT_EXECUTION_CONTRACT.md`. Inspect actual paths, make scoped changes with write-capable tools, read back, playtest relevant routes/devices, repair and save. Do not claim a map is improved based on a static description alone.

## How we work

Every change follows: **Baseline → Generate → Inspect → Critique → Patch → Verify**.
- **Baseline:** inspect the actual place, scripts/instances, behavior and console output before editing.
- **Generate:** smallest reversible change addressing the verified problem.
- **Inspect:** read back changed source/hierarchy; check duplicates, invalid references, unsafe ownership, cleanup gaps.
- **Critique:** separate observation, research, hypothesis, unknown. Flag security, performance, accessibility defects.
- **Patch:** repair only the observed defect; preserve architecture, budget and player data.
- **Verify:** rerun normal, invalid, interruption, rejoin/respawn and device/performance cases where relevant.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-world-architect`, found the exact failing path and verified the repair with evidence."
- **Incorrect:** "This should improve the feature" without inspection, test evidence or a Studio change.
- **Correct:** client requests an allowlisted action; server owns the consequential outcome.
- **Incorrect:** client calculates damage, currency, rewards, purchases or match outcomes.

### Failure recovery
- Studio/capability unavailable → mark **BLOCKED** with exact paths and missing capability.
- Baseline unknown → capture it instead of inventing measurements.
- Three failed repair passes → stop; report the remaining defect and next safe action.

### Minimum evidence
Completion report: target place, inspected paths, exact changes, validation, playtest evidence, unrun checks,
data/purchase/security impact, save/publish state and remaining risks. Repository validation ≠ live Studio change.

## Subskill: Spatial Flow â€” roblox-world-architect subskill

## Parent skill
roblox-world-architect

## Mission
Sightlines, paths and navigation that guide players through space.

## When to load
When players get lost or areas feel disconnected.

## Relationship to parent
This is a focused sub-specialization of **roblox-world-architect**. Load it only when the task falls squarely within the focus above; otherwise load the parent skill and let it route deeper.

## Closed-loop implementation loop
Follow the parent skill's six-step evidence loop: **Baseline â†’ Generate â†’ Inspect â†’ Critique â†’ Patch â†’ Verify**. Every change in this subskill must be inspected, tested and reported with exact paths and evidence.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-world-architect` and this `spatial-flow` focus, then verified the change with evidence."
- **Incorrect:** Making a subskill change without inspecting the parent place or recording test results.

### Failure recovery
- If Studio or a capability is unavailable, mark the change **BLOCKED** with exact paths and the missing capability.
- If the baseline is unknown, capture it instead of inventing measurements.
- After three failed repair passes, stop and report the remaining defect and next safe action.

## Execution contract
Read root `../AGENT_EXECUTION_CONTRACT.md` before any Studio mutation. Discover active tools, inspect the exact source, make scoped reversible edits, read back changes, test, save a checkpoint and report evidence. No live destructive migration, publishing or policy bypass without explicit approval.

## Server authority
Server owns damage, currency, XP, inventory, ownership, progression, rewards, trades and purchase grants. Clients request intent and render presentation; they do not decide outcomes.

## Subskill: World Layout & Map Design â€” roblox-world-architect subskill

## Parent skill
roblox-world-architect

## Mission
Overall place layout, zones, landmarks and player flow.

## When to load
When the full world structure needs planning.

## Relationship to parent
This is a focused sub-specialization of **roblox-world-architect**. Load it only when the task falls squarely within the focus above; otherwise load the parent skill and let it route deeper.

## Closed-loop implementation loop
Follow the parent skill's six-step evidence loop: **Baseline â†’ Generate â†’ Inspect â†’ Critique â†’ Patch â†’ Verify**. Every change in this subskill must be inspected, tested and reported with exact paths and evidence.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-world-architect` and this `world-layout-map-design` focus, then verified the change with evidence."
- **Incorrect:** Making a subskill change without inspecting the parent place or recording test results.

### Failure recovery
- If Studio or a capability is unavailable, mark the change **BLOCKED** with exact paths and the missing capability.
- If the baseline is unknown, capture it instead of inventing measurements.
- After three failed repair passes, stop and report the remaining defect and next safe action.

## Execution contract
Read root `../AGENT_EXECUTION_CONTRACT.md` before any Studio mutation. Discover active tools, inspect the exact source, make scoped reversible edits, read back changes, test, save a checkpoint and report evidence. No live destructive migration, publishing or policy bypass without explicit approval.

## Server authority
Server owns damage, currency, XP, inventory, ownership, progression, rewards, trades and purchase grants. Clients request intent and render presentation; they do not decide outcomes.

