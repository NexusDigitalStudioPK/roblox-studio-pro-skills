# Skill Router — Roblox Studio Pro (41-skill edition)

Use roblox-game-builder as the entry point for broad tasks. For focused work, load the core baseline plus the smallest sufficient specialist set. Read research/README.md for the shared research foundation. The canonical registry and packs are in configs/skill-catalog.json and configs/skill-packs.json.

## Quick start — default path

| If the task is… | Load first | Then add when relevant |
|---|---|---|
| New game or big feature, before building | `roblox-game-design-scoping` | `roblox-game-builder`, `roblox-progression-builder` |
| Broad or multi-domain; unsure which skill | `roblox-game-builder` | The specialist(s) it routes to |
| Actual Studio edit / place change | `roblox-game-builder` | `roblox-automated-qa` + domain specialist |
| Nontrivial implementation (any code/system) | `roblox-automated-qa` | Core baseline + domain specialist |
| Reviewing or refactoring existing code | `roblox-code-review-refactoring` | `roblox-automated-qa`, `roblox-security-engineer` |
| Remotes, damage, currency, purchases, data | `roblox-security-engineer` | `roblox-networking-engineer`, `roblox-data-persistence-engineer` |
| Multiplayer / replication / lag | `roblox-networking-engineer` | `roblox-security-engineer`, `roblox-performance-engineer` |
| Terrain / map / world layout | `roblox-world-architect` | `roblox-performance-engineer` |
| UI / menus / HUD | `roblox-ui` | `roblox-input-accessibility-engineer`, `roblox-localization-specialist` |
| VFX / particles / beams | `roblox-custom-vfx` | `roblox-performance-engineer` |
| Audio / cinematics | `roblox-audio-cinematic-director` | `roblox-camera-systems-engineer` |
| Combat / abilities | `roblox-combat-systems-engineer` | `roblox-character-abilities`, `roblox-security-engineer`, `roblox-networking-engineer` |
| NPC / AI | `roblox-npc-ai-engineer` | `roblox-security-engineer`, `roblox-performance-engineer` |
| Vehicles | `roblox-vehicle-systems-engineer` | `roblox-networking-engineer`, `roblox-security-engineer` |
| Bug / defect / stack trace / regression | `roblox-debugging-engineer` | Relevant domain skill + `roblox-automated-qa` |
| Maturity questionnaire / paid items / asset rights / PolicyService | `roblox-policy-compliance-engineer` | `roblox-monetization-engineer`, `roblox-security-engineer` |
| Growth / analytics / retention | `roblox-player-analytics` | `roblox-discovery-packaging-specialist` |
| LiveOps / events / release | `roblox-liveops-manager` | `roblox-build-release-engineer`, `roblox-live-incident-responder` |

When in doubt, start with `roblox-game-builder` and let it route to the smallest
sufficient specialist set. Do not load all 41 skills at once.

## Core baseline

- roblox-game-builder/SKILL.md — the single entry point: orchestration plus actual Studio inspection and edits.
- roblox-automated-qa/SKILL.md — substantive implementation verification.

## Specialist boundaries — avoid competing agents

- `roblox-game-builder` owns project orchestration, target inspection, Studio writes, read-back, save/checkpoint and final evidence report. It does not replace domain implementation specialists.
- `roblox-game-design-scoping` owns pre-build scope, core-loop definition, cut decisions and playtest questions. It should hand off once the scope is approved; it does not implement the game.
- `roblox-gameplay-systems` owns runtime game rules and state transitions (rounds, territory, rewards and feature coordination). It does not own every specialized subsystem such as combat hit detection, matchmaking queues, persistence, vehicles or NPC navigation.
- `roblox-game-polish` owns cross-game feel and presentation review. It identifies and prioritizes polish issues, then delegates concrete UI, lighting, VFX, audio, animation and performance edits to the corresponding specialist. It should not duplicate their implementation instructions.
- `roblox-automated-qa` owns verification strategy and regression evidence, not feature implementation. The domain specialist defines domain-specific acceptance criteria; QA verifies them.
- `roblox-luau-engineer` owns code structure, types and shared module design; `roblox-code-review-refactoring` owns review and minimal safe refactors. Do not load both unless the task needs both architecture work and a review.

Load only the owner for the changed responsibility plus required baseline and dependencies. Add a second specialist only when its distinct responsibility is actually touched. Do not load a skill merely because its description sounds adjacent.

## All available skills

### World layout, terrain, lighting, characters and asset pipelines

| Skill | When to load |
|---|---|
| [roblox-3d-modeling](roblox-3d-modeling/SKILL.md) | 3D asset creation. |
| [roblox-asset-pipeline-engineer](roblox-asset-pipeline-engineer/SKILL.md) | Large asset imports and repeatable asset QA. |
| [roblox-environment-lighting-artist](roblox-environment-lighting-artist/SKILL.md) | Lighting cleanup, day/night mood and environment polish. |
| [roblox-procedural-content-engineer](roblox-procedural-content-engineer/SKILL.md) | Procedural dungeons, modular maps, replayable encounters or parameterized models. |
| [roblox-world-architect](roblox-world-architect/SKILL.md) | World layout and maps. |

### Animation, VFX, sprites, audio and cinematics

| Skill | When to load |
|---|---|
| [roblox-animation-rig](roblox-animation-rig/SKILL.md) | Rigging and animation. |
| [roblox-audio-cinematic-director](roblox-audio-cinematic-director/SKILL.md) | Audio and cinematics. |
| [roblox-camera-systems-engineer](roblox-camera-systems-engineer/SKILL.md) | Intros, dialogue, scripted camera sequences and cutscenes. |
| [roblox-custom-vfx](roblox-custom-vfx/SKILL.md) | Gameplay effects. |

### Security, QA and performance

| Skill | When to load |
|---|---|
| [roblox-automated-qa](roblox-automated-qa/SKILL.md) | Substantive changes and releases. |
| [roblox-debugging-engineer](roblox-debugging-engineer/SKILL.md) | A bug is reported or observed, a stack trace needs interpretation, or client/server behavior diverges. |
| [roblox-performance-engineer](roblox-performance-engineer/SKILL.md) | Lag, mobile and scale work. |
| [roblox-security-engineer](roblox-security-engineer/SKILL.md) | Remotes, rewards, purchases and data. |

### LiveOps, release and incident operations

| Skill | When to load |
|---|---|
| [roblox-build-release-engineer](roblox-build-release-engineer/SKILL.md) | Rojo, source control, CI and release work. |
| [roblox-live-incident-responder](roblox-live-incident-responder/SKILL.md) | Crashes, data issues, exploit abuse or broken purchases after release. |
| [roblox-liveops-manager](roblox-liveops-manager/SKILL.md) | Events and seasons. |

### Server-authoritative gameplay, progression, economy and social systems

| Skill | When to load |
|---|---|
| [roblox-character-abilities](roblox-character-abilities/SKILL.md) | Ability implementation. |
| [roblox-combat-systems-engineer](roblox-combat-systems-engineer/SKILL.md) | Melee, ranged combat, hitboxes, NPC damage and PvP. |
| [roblox-economy-balancer](roblox-economy-balancer/SKILL.md) | Currencies, upgrades, rewards, rebirths and economy inflation. |
| [roblox-gameplay-systems](roblox-gameplay-systems/SKILL.md) | Core rules and game state. |
| [roblox-matchmaking-engineer](roblox-matchmaking-engineer/SKILL.md) | Queues, parties, reserved servers and team balancing. |
| [roblox-npc-ai-engineer](roblox-npc-ai-engineer/SKILL.md) | NPC patrols, chase/flee, companions, pathfinding or crowd behavior. |
| [roblox-progression-builder](roblox-progression-builder/SKILL.md) | Progression and economy pacing. |
| [roblox-social-systems-engineer](roblox-social-systems-engineer/SKILL.md) | Parties, groups, invitations and cooperative play. |
| [roblox-vehicle-systems-engineer](roblox-vehicle-systems-engineer/SKILL.md) | Vehicle chassis, steering, suspension, propulsion, VehicleSeat, driver lifecycle, replication or physics exploits. |

### Luau, networking, persistence and build systems

| Skill | When to load |
|---|---|
| [roblox-code-review-refactoring](roblox-code-review-refactoring/SKILL.md) | Reads existing code, finds risks, makes small safe changes, and verifies nothing broke. Code hygiene and safe evolution, not feature design. |
| [roblox-data-persistence-engineer](roblox-data-persistence-engineer/SKILL.md) | Profiles, saves, schemas, purchases and data migrations. |
| [roblox-game-design-scoping](roblox-game-design-scoping/SKILL.md) | Core loop design, smallest playable version, scope cuts, and playtest questions. Used before building starts to define what to build and what to leave out. |
| [roblox-luau-engineer](roblox-luau-engineer/SKILL.md) | Shared modules, refactors, types and concurrency. |
| [roblox-networking-engineer](roblox-networking-engineer/SKILL.md) | Remote, replication, movement and networking changes. |

### Discovery, analytics, experimentation and packaging

| Skill | When to load |
|---|---|
| [roblox-discovery-packaging-specialist](roblox-discovery-packaging-specialist/SKILL.md) | Launch packaging, store art and actual click-through diagnosis. |
| [roblox-player-analytics](roblox-player-analytics/SKILL.md) | Growth strategy and player research. |

### Orchestration and actual Studio execution

| Skill | When to load |
|---|---|
| [roblox-game-builder](roblox-game-builder/SKILL.md) | Broad or multi-domain tasks. |

### Onboarding, UI, accessibility and localization

| Skill | When to load |
|---|---|
| [roblox-game-polish](roblox-game-polish/SKILL.md) | Game-wide polish. |
| [roblox-input-accessibility-engineer](roblox-input-accessibility-engineer/SKILL.md) | Input, camera, accessibility and cross-device work. |
| [roblox-localization-specialist](roblox-localization-specialist/SKILL.md) | Multiple languages, localization and text overflow. |
| [roblox-onboarding-designer](roblox-onboarding-designer/SKILL.md) | New players struggle to understand or start the core loop. |
| [roblox-ui](roblox-ui/SKILL.md) | Player-facing interface. |

### Purchases, entitlements and fair monetization

| Skill | When to load |
|---|---|
| [roblox-monetization-engineer](roblox-monetization-engineer/SKILL.md) | Passes, products and purchases. |
| [roblox-policy-compliance-engineer](roblox-policy-compliance-engineer/SKILL.md) | Configuring maturity questionnaire, adding paid random items, using third-party assets, or preparing for moderation review. |

### social

| Skill | When to load |
|---|---|
| [roblox-player-communication-safety-engineer](roblox-player-communication-safety-engineer/SKILL.md) | Custom chat, direct/team messages, radios, phones, admin messaging, player-authored public text or chat-policy safety. |
## Subskills

Most specialist skills expose two focused subskills under `<skill>/SKILL.md` (## Subskill: sections). `roblox-3d-modeling` exposes six. Load a subskill only when the task falls squarely within its narrow focus; otherwise load the parent skill and let it route deeper. Subskills are thin pointers into the parent — their full content lives in the parent's **"Subskill: <name>"** section.

The full subskill registry is in `configs/subskills.json` (82 subskills, two per skill except roblox-3d-modeling, which carries six). Example subskills:

| Parent skill | Subskills |
|---|---|
| roblox-game-builder | playtest-and-save, studio-place-inspection |
| roblox-security-engineer | remote-validation, server-authority-&-data-protection |
| roblox-world-architect | spatial-flow, world-layout-&-map-design |
| roblox-combat-systems-engineer | melee-combat, ranged-combat-&-pvp |

(See `configs/subskills.json` for the complete list.)

## Ready-made subsets

Run python scripts/build_skill_subset.py --list-packs. Packs cover core implementation, new games, gameplay features, combat, multiplayer, data/inventory/quests, progression, onboarding/retention, world design, UI/accessibility, assets, VFX/audio, cinematics, monetization/LiveOps, performance, security, release/incident and discovery/growth.

## Routing rules

- For every nontrivial implementation, load `roblox-automated-qa` alongside the core baseline and relevant specialist. Builder inspects, writes, reads back, tests, repairs and reports.
- Remotes, combat, rewards, purchase flows, inventory, persistence or player data: add `roblox-security-engineer`; add `roblox-networking-engineer` / `roblox-data-persistence-engineer` when those boundaries change. Multiplayer changes require explicit network and disconnect testing.
- Many instances, meshes, particles, audio sources, loops or network calls: add `roblox-performance-engineer` and compare before/after measures.
- UI/input: add `roblox-input-accessibility-engineer`, `roblox-localization-specialist` and `roblox-ui` only where relevant.
- Map/art changes: prototype first; add world, terrain, lighting, asset pipeline and QA skills by touched domain.
- Releases/incidents: add build/release or incident response skills; publishing and production data operations still need owner approval.
- Growth: use real analytics; never invent private metrics, algorithm weights or guaranteed reach.

## Zero-budget and evidence rules

Default budget is $0 / 0 Robux. Do not use paid assets, plugins, services or credits. Re-check dynamic Creator Hub APIs and policy. Distinguish repository validation from Studio playtests. Mark unavailable checks NOT RUN or BLOCKED.

## Physics, terrain, 3D assets and UI windows

| User task | Load first | Add when relevant |
|---|---|---|
| Rigid-body physics, vehicles, mechanisms, ragdolls, projectiles, collision or network ownership | `roblox-networking-engineer/SKILL.md` | `roblox-gameplay-systems`, `roblox-security-engineer`, `roblox-performance-engineer`, `roblox-automated-qa` |
| Procedural terrain, biomes, heightmaps, caves, water or traversal | `roblox-world-architect/SKILL.md` | `roblox-performance-engineer` |
| Blender-to-Studio 3D props, characters, vehicles, weapons or environment meshes | `roblox-3d-modeling/SKILL.md` | `roblox-3d-modeling`, `roblox-asset-pipeline-engineer`, `roblox-animation-rig` |
| UI windows, overlays, modal stacks, focus, responsive panels or multi-window state | `roblox-ui/SKILL.md` | `roblox-ui`, `roblox-input-accessibility-engineer`, `roblox-localization-specialist` |
| Generate/inspect/revise VFX and SFX | `roblox-custom-vfx/SKILL.md` | `roblox-custom-vfx`, `roblox-audio-cinematic-director`, `roblox-performance-engineer` |

For physics and 3D-world work, consult `research/PHYSICS-TERRAIN-3D-WORLD.md` and use the matching templates. Roblox uses its own rigid-body physics engine. Jolt is a separate C++ library and is not a supported drop-in Luau runtime replacement; do not invent a Jolt Roblox service or API.


## NPC AI, procedural content and camera routing

| User task | Load first | Add when relevant |
|---|---|---|
| NPC patrol/chase/flee, companions, perception, route failure or crowded AI | `roblox-npc-ai-engineer/SKILL.md` | `roblox-gameplay-systems`, `roblox-combat-systems-engineer`, `roblox-networking-engineer`, `roblox-security-engineer`, `roblox-performance-engineer`, `roblox-automated-qa` |
| Procedural rooms, dungeons, arenas, encounters, seeded prop placement or parameterized models | `roblox-procedural-content-engineer/SKILL.md` | `roblox-world-architect`, `roblox-asset-pipeline-engineer`, `roblox-performance-engineer`, `roblox-automated-qa` |
| Gameplay camera modes, follow/shoulder/lock-on, occlusion, camera-relative movement or shake | `roblox-camera-systems-engineer/SKILL.md` | `roblox-input-accessibility-engineer`, `roblox-ui`, `roblox-performance-engineer`; `roblox-camera-systems-engineer` for authored cinematic sequences |

The responsibilities are deliberately separated: `roblox-npc-ai-engineer` owns decision/navigation, not damage resolution; `roblox-procedural-content-engineer` owns reproducible generation, not terrain sculpting or all level design; `roblox-camera-systems-engineer` owns gameplay camera behavior, not remapping or cinematic choreography.

| Custom chat, direct/team messages, radios/phones, admin messaging, player-authored signs/names or communication safety | `roblox-player-communication-safety-engineer/SKILL.md` | `roblox-social-systems-engineer`, `roblox-security-engineer`, `roblox-ui`, `roblox-localization-specialist`, `roblox-automated-qa` |
| Player-operated vehicle, chassis, suspension, steering, propulsion, VehicleSeat or vehicle physics exploit | `roblox-vehicle-systems-engineer/SKILL.md` | `roblox-gameplay-systems`, `roblox-networking-engineer`, `roblox-security-engineer`, `roblox-input-accessibility-engineer`, `roblox-camera-systems-engineer`, `roblox-performance-engineer`, `roblox-automated-qa` |


## Communication safety routing

| User task | Load first | Add when relevant |
|---|---|---|
| Any player-to-player messaging surface, including chat windows, bubbles, radios, phones, custom direct/team messages or admin messaging | `roblox-player-communication-safety-engineer/SKILL.md` | `roblox-social-systems-engineer`, `roblox-security-engineer`, `roblox-ui`, `roblox-localization-specialist`, `roblox-automated-qa` |
| Player-authored public text (signs, pet names, labels, bulletin boards) | `roblox-player-communication-safety-engineer/SKILL.md` | `roblox-security-engineer`, `roblox-localization-specialist`, `roblox-ui`, `roblox-automated-qa` |

Do not route a rapid back-and-forth messaging feature to `roblox-social-systems-engineer` alone. `roblox-social-systems-engineer` owns membership; `roblox-player-communication-safety-engineer` owns platform chat classification and filtering boundaries.
