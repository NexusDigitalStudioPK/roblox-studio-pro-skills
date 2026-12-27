# Roblox Studio Pro — 12-skill router

Read `AGENT_EXECUTION_CONTRACT.md` for shared execution, approval, server-authority, data-safety and evidence rules. Load only the smallest relevant skill set. Each manifest is under 150 lines; technical detail is in its linked references and should be loaded only when needed.

## Default path

For a broad implementation, load `roblox-game-builder/SKILL.md`. Add `roblox-automated-qa/SKILL.md` for nontrivial code, persistence, performance or release work.

## Task routing

| Work requested | Load first | Add when relevant |
|---|---|---|
| New game, multi-system implementation, place audit | `roblox-game-builder` | Domain skill(s), QA |
| Combat, abilities, NPCs, vehicles, rounds, objectives | `roblox-gameplay-systems` | Networking, Security, QA |
| Remotes, replication, matchmaking, parties, cross-server | `roblox-networking-engineer` | Gameplay, Security, QA |
| Terrain, maps, procedural levels, lighting, foliage | `roblox-world-architect` | 3D Assets, QA |
| Characters, creatures, props, meshes, Blender imports | `roblox-3d-modeling` | World, Animation, QA |
| Rigs, animation, camera, cutscenes, spatial audio | `roblox-animation-rig` | Gameplay, VFX, UI |
| Particles, beams, trails, flipbooks, VFX/SFX polish | `roblox-custom-vfx` | Gameplay, Animation, QA |
| HUD, menus, shops, inventory, input, onboarding, localization | `roblox-ui` | Progression, Security, QA |
| Quests, upgrades, currencies, purchases, events | `roblox-progression-builder` | Security, Analytics, QA |
| Metrics, funnels, retention, discovery creative tests | `roblox-player-analytics` | UI, Progression |
| Luau, DataStores, debugging, profiling, tests, release | `roblox-automated-qa` | Domain skill, Security |
| Exploits, chat/text, privacy, policy, incidents | `roblox-security-engineer` | Networking, Progression, QA |

## Load discipline

- Do not preload all 12 skills. Start with one task owner and add dependencies only when the implementation crosses that boundary.
- Read the shared execution contract once; do not repeat its rules in each skill.
- Load a reference only when the task needs that specific implementation detail.
- Treat archived 41-skill manifests as historical source material, not active routing targets.
- CI and repository validators prove repository structure only. A working game claim requires Studio evidence.

## Active manifests

- [roblox-game-builder](roblox-game-builder/SKILL.md)
- [roblox-gameplay-systems](roblox-gameplay-systems/SKILL.md)
- [roblox-networking-engineer](roblox-networking-engineer/SKILL.md)
- [roblox-world-architect](roblox-world-architect/SKILL.md)
- [roblox-3d-modeling](roblox-3d-modeling/SKILL.md)
- [roblox-animation-rig](roblox-animation-rig/SKILL.md)
- [roblox-custom-vfx](roblox-custom-vfx/SKILL.md)
- [roblox-ui](roblox-ui/SKILL.md)
- [roblox-progression-builder](roblox-progression-builder/SKILL.md)
- [roblox-player-analytics](roblox-player-analytics/SKILL.md)
- [roblox-automated-qa](roblox-automated-qa/SKILL.md)
- [roblox-security-engineer](roblox-security-engineer/SKILL.md)

Shared research index: [research/README.md](research/README.md).
