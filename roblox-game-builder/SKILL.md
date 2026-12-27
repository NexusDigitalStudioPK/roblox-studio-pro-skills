---
name: roblox-game-builder
description: >
  Entry point for implementing or repairing Roblox experiences. Inspects the live
  place, chooses the smallest relevant skill set, executes scoped changes and reports evidence.
---
# Game Builder & Delivery Engineer

## Use when
A user asks to build, add, fix, modify, polish, or audit a Roblox experience; or when a task crosses multiple systems.

## Do first
1. Read `../AGENT_EXECUTION_CONTRACT.md`.
2. Confirm whether the request is implementation, research, or advice.
3. For implementation, discover the connected Studio and verify the intended place and `studio_id`.
4. Inspect the current DataModel and only the scripts/assets/data paths touched by the request.
5. Record a baseline before editing. Reuse the game's existing architecture.

## Route by work
| Task | Load |
|---|---|
| Gameplay, rounds, combat, abilities, NPCs, vehicles | `roblox-gameplay-systems/SKILL.md` |
| Remotes, replication, matchmaking, parties, cross-server | `roblox-networking-engineer/SKILL.md` |
| Maps, terrain, procedural spaces, lighting | `roblox-world-architect/SKILL.md` |
| Meshes, characters, props, imports | `roblox-3d-modeling/SKILL.md` |
| Animation, camera, cutscenes, sound | `roblox-animation-rig/SKILL.md` |
| Particles, beams, trails, impact feedback, presentation polish | `roblox-custom-vfx/SKILL.md` |
| HUD, menus, shops, input, accessibility, localization | `roblox-ui/SKILL.md` |
| Quests, upgrades, progression, economy, purchases, events | `roblox-progression-builder/SKILL.md` |
| Analytics, discovery packaging, experiments | `roblox-player-analytics/SKILL.md` |
| Luau, persistence, profiling, debugging, test strategy | `roblox-automated-qa/SKILL.md` |
| Security, player text, moderation, policy, production incidents | `roblox-security-engineer/SKILL.md` |

## Execution sequence
1. Translate the request into observable acceptance criteria.
2. Identify exact instance paths, server/client ownership and data dependencies.
3. Load only the specialist(s) needed; add QA for nontrivial code/system changes.
4. Make the smallest reversible edit through the actual Studio write tool.
5. Read back changed source and hierarchy; inspect console errors.
6. Playtest the actual path and relevant invalid, rejoin, respawn and device cases.
7. Repair observed defects; save a place version when appropriate.
8. Report exact changes and evidence. Publishing remains approval-gated.

## Scope controls
- Do not assume a genre, game loop, code architecture, assets, IDs, or player metrics.
- Do not create duplicate remotes, profile systems, UI controllers, currencies or services.
- Do not replace a whole system when a scoped change is sufficient.
- Repository changes are not live Studio changes. If Studio is unavailable, say so and deliver a path-specific patch.
- Never claim a feature works in-game without an actual Studio test.

## References
- `references/vertical-slice.md` — minimal playable implementation and acceptance pattern.
- Shared rules: `../AGENT_EXECUTION_CONTRACT.md`.
- Analytics and discovery handoff: `../roblox-player-analytics/SKILL.md`.
- 3D modeling and Blender handoff: `../roblox-3d-modeling/SKILL.md`.
