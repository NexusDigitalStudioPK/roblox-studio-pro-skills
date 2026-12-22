# Skill Router — Roblox Studio Pro (55-skill edition)

Use roblox-pro-developer as the entry point for broad tasks. For focused work, load the core baseline plus the smallest sufficient specialist set. Read research/README.md for the shared research foundation. The canonical registry and packs are in configs/skill-catalog.json and configs/skill-packs.json.

## Quick start — default path

| If the task is… | Load first | Then add when relevant |
|---|---|---|
| Broad or multi-domain; unsure which skill | `roblox-pro-developer` | The specialist(s) it routes to |
| Actual Studio edit / place change | `roblox-game-builder` | `roblox-automated-qa` + domain specialist |
| Nontrivial implementation (any code/system) | `roblox-automated-qa` | Core baseline + domain specialist |
| Remotes, damage, currency, purchases, data | `roblox-security-engineer` | `roblox-networking-engineer`, `roblox-data-persistence-engineer` |
| Multiplayer / replication / lag | `roblox-networking-engineer` | `roblox-security-engineer`, `roblox-performance-engineer` |
| Terrain / map / world layout | `roblox-world-architect` | `roblox-terrain-builder`, `roblox-level-design-specialist`, `roblox-performance-engineer` |
| UI / menus / HUD | `roblox-cartoon-ui` | `roblox-ui-motion-designer`, `roblox-input-accessibility-engineer`, `roblox-localization-specialist` |
| VFX / particles / beams | `roblox-custom-vfx` | `roblox-vfx-qa-engineer`, `roblox-performance-engineer` |
| Audio / cinematics | `roblox-audio-cinematic-director` | `roblox-sfx-designer`, `roblox-cutscene-director` |
| Combat / abilities | `roblox-combat-systems-engineer` | `roblox-character-abilities`, `roblox-security-engineer`, `roblox-networking-engineer` |
| NPC / AI | `roblox-npc-ai-engineer` | `roblox-pathfinding-crowd` (subskill), `roblox-security-engineer` |
| Vehicles | `roblox-vehicle-systems-engineer` | `roblox-networking-engineer`, `roblox-security-engineer` |
| Growth / analytics / retention | `roblox-growth-intelligence-agent` | `roblox-player-analytics`, `roblox-retention-experiment-designer` |
| LiveOps / events / release | `roblox-liveops-manager` | `roblox-build-release-engineer`, `roblox-live-incident-responder` |

When in doubt, start with `roblox-pro-developer` and let it route to the smallest
sufficient specialist set. Do not load all 55 skills at once.

## Core baseline

- roblox-pro-developer/SKILL.md — whole-project orchestration.
- roblox-game-builder/SKILL.md — actual Studio inspection and edits.
- roblox-automated-qa/SKILL.md — substantive implementation verification.

## All available skills

### Orchestration and actual Studio execution

| Skill | When to load |
|---|---|
| [roblox-pro-developer](roblox-pro-developer/SKILL.md) | Broad or multi-domain tasks. |
| [roblox-game-builder](roblox-game-builder/SKILL.md) | Any actual Studio implementation. |
| [roblox-ai-game-development](roblox-ai-game-development/SKILL.md) | New game or vertical slice. |

### Discovery, analytics, experimentation and packaging

| Skill | When to load |
|---|---|
| [roblox-growth-intelligence-agent](roblox-growth-intelligence-agent/SKILL.md) | Growth strategy and player research. |
| [roblox-player-analytics](roblox-player-analytics/SKILL.md) | Real player data analysis. |
| [roblox-reel-playbooks](roblox-reel-playbooks/SKILL.md) | Creator reference analysis. |
| [roblox-retention-experiment-designer](roblox-retention-experiment-designer/SKILL.md) | Testing retention, progression, reward cadence or feature changes. |
| [roblox-discovery-packaging-specialist](roblox-discovery-packaging-specialist/SKILL.md) | Launch packaging, store art and actual click-through diagnosis. |

### Server-authoritative gameplay, progression, economy and social systems

| Skill | When to load |
|---|---|
| [roblox-progression-builder](roblox-progression-builder/SKILL.md) | Progression and economy pacing. |
| [roblox-gameplay-systems](roblox-gameplay-systems/SKILL.md) | Core rules and game state. |
| [roblox-character-abilities](roblox-character-abilities/SKILL.md) | Ability implementation. |
| [roblox-combat-systems-engineer](roblox-combat-systems-engineer/SKILL.md) | Melee, ranged combat, hitboxes, NPC damage and PvP. |
| [roblox-matchmaking-engineer](roblox-matchmaking-engineer/SKILL.md) | Queues, parties, reserved servers and team balancing. |
| [roblox-inventory-systems-engineer](roblox-inventory-systems-engineer/SKILL.md) | Inventories, equipment, crafting and trades. |
| [roblox-quest-systems-designer](roblox-quest-systems-designer/SKILL.md) | Tutorial tasks, daily quests, achievements and event objectives. |
| [roblox-economy-balancer](roblox-economy-balancer/SKILL.md) | Currencies, upgrades, rewards, rebirths and economy inflation. |
| [roblox-social-systems-engineer](roblox-social-systems-engineer/SKILL.md) | Parties, groups, invitations and cooperative play. |
| [roblox-npc-ai-engineer](roblox-npc-ai-engineer/SKILL.md) | NPC state machines, perception, patrol/chase/flee, pathfinding and crowd movement. |
| [roblox-vehicle-systems-engineer](roblox-vehicle-systems-engineer/SKILL.md) | Cars, boats, aircraft, chassis/constraints, steering, suspension and network ownership. |

### Security, QA and performance

| Skill | When to load |
|---|---|
| [roblox-security-engineer](roblox-security-engineer/SKILL.md) | Remotes, rewards, purchases and data. |
| [roblox-automated-qa](roblox-automated-qa/SKILL.md) | Substantive changes and releases. |
| [roblox-performance-engineer](roblox-performance-engineer/SKILL.md) | Lag, mobile and scale work. |

### Purchases, entitlements and fair monetization

| Skill | When to load |
|---|---|
| [roblox-monetization-engineer](roblox-monetization-engineer/SKILL.md) | Passes, products and purchases. |

### LiveOps, release and incident operations

| Skill | When to load |
|---|---|
| [roblox-liveops-manager](roblox-liveops-manager/SKILL.md) | Events and seasons. |
| [roblox-build-release-engineer](roblox-build-release-engineer/SKILL.md) | Rojo, source control, CI and release work. |
| [roblox-live-incident-responder](roblox-live-incident-responder/SKILL.md) | Crashes, data issues, exploit abuse or broken purchases after release. |

### World layout, terrain, lighting, characters and asset pipelines

| Skill | When to load |
|---|---|
| [roblox-world-architect](roblox-world-architect/SKILL.md) | World layout and maps. |
| [roblox-quality-fiver](roblox-quality-fiver/SKILL.md) | Environment quality. |
| [roblox-detailed-modeling](roblox-detailed-modeling/SKILL.md) | 3D asset creation. |
| [roblox-blender-creature](roblox-blender-creature/SKILL.md) | Blender asset work. |
| [roblox-level-design-specialist](roblox-level-design-specialist/SKILL.md) | New arenas, obstacle courses, map flow and spawn layouts. |
| [roblox-terrain-builder](roblox-terrain-builder/SKILL.md) | Terrain sculpting, landscape repair and biome creation. |
| [roblox-environment-lighting-artist](roblox-environment-lighting-artist/SKILL.md) | Lighting cleanup, day/night mood and environment polish. |
| [roblox-character-artist](roblox-character-artist/SKILL.md) | Character, pet, enemy and NPC asset creation. |
| [roblox-asset-pipeline-engineer](roblox-asset-pipeline-engineer/SKILL.md) | Large asset imports and repeatable asset QA. |
| [roblox-procedural-content-engineer](roblox-procedural-content-engineer/SKILL.md) | Deterministic rooms, dungeons, arenas, encounter/prop placement and parameterized models. |

### Onboarding, UI, accessibility and localization

| Skill | When to load |
|---|---|
| [roblox-cartoon-ui](roblox-cartoon-ui/SKILL.md) | Player-facing interface. |
| [roblox-game-polish](roblox-game-polish/SKILL.md) | Game-wide polish. |
| [roblox-onboarding-designer](roblox-onboarding-designer/SKILL.md) | New players struggle to understand or start the core loop. |
| [roblox-input-accessibility-engineer](roblox-input-accessibility-engineer/SKILL.md) | Action bindings, input accessibility and device adaptation. |
| [roblox-camera-systems-engineer](roblox-camera-systems-engineer/SKILL.md) | Follow/shoulder/lock-on/top-down/vehicle camera modes, occlusion and camera comfort. |
| [roblox-ui-motion-designer](roblox-ui-motion-designer/SKILL.md) | UI transitions, tweens, menus and interaction feedback. |
| [roblox-localization-specialist](roblox-localization-specialist/SKILL.md) | Multiple languages, localization and text overflow. |

### Animation, VFX, sprites, audio and cinematics

| Skill | When to load |
|---|---|
| [roblox-animation-rig](roblox-animation-rig/SKILL.md) | Rigging and animation. |
| [roblox-custom-vfx](roblox-custom-vfx/SKILL.md) | Gameplay effects. |
| [roblox-ai-anime-vfx](roblox-ai-anime-vfx/SKILL.md) | 2D/2.5D effects. |
| [roblox-audio-cinematic-director](roblox-audio-cinematic-director/SKILL.md) | Audio and cinematics. |
| [roblox-sprite-art-director](roblox-sprite-art-director/SKILL.md) | Sprite sheets, flipbooks, animated UI and 2D effects. |
| [roblox-vfx-qa-engineer](roblox-vfx-qa-engineer/SKILL.md) | VFX looks weak, cluttered, inconsistent or expensive. |
| [roblox-sfx-designer](roblox-sfx-designer/SKILL.md) | Original SFX, combat cues, ambience and audio mix. |
| [roblox-cutscene-director](roblox-cutscene-director/SKILL.md) | Intros, dialogue, scripted camera sequences and cutscenes. |

### Luau, networking, persistence and build systems

| Skill | When to load |
|---|---|
| [roblox-luau-engineer](roblox-luau-engineer/SKILL.md) | Shared modules, refactors, types and concurrency. |
| [roblox-networking-engineer](roblox-networking-engineer/SKILL.md) | Remote, replication, movement and networking changes. |
| [roblox-data-persistence-engineer](roblox-data-persistence-engineer/SKILL.md) | Profiles, saves, schemas, purchases and data migrations. |

## Subskills

Each specialist skill exposes two focused subskills under `<skill>/subskills/<subslug>/SKILL.md`. Load a subskill only when the task falls squarely within its narrow focus; otherwise load the parent skill and let it route deeper. Subskills are thin pointers into the parent — their full content lives in the parent's **"Subskill: <name>"** section.

The full subskill registry is in `configs/subskills.json` (110 subskills, two per skill). Example subskills:

| Parent skill | Subskills |
|---|---|
| roblox-pro-developer | project-orchestration, specialist-routing |
| roblox-game-builder | playtest-and-save, studio-place-inspection |
| roblox-security-engineer | remote-validation, server-authority-data-protection |
| roblox-terrain-builder | biome-creation, terrain-sculpting |
| roblox-combat-systems-engineer | melee-combat, ranged-combat-pvp |

(See `configs/subskills.json` for the complete list.)

## Ready-made subsets

Run python scripts/build_skill_subset.py --list-packs. Packs cover core implementation, new games, gameplay features, combat, multiplayer, data/inventory/quests, progression, onboarding/retention, world design, UI/accessibility, assets, VFX/audio, cinematics, monetization/LiveOps, performance, security, release/incident and discovery/growth.

## Routing rules

- For every nontrivial implementation, load Automated QA alongside the core baseline and relevant specialist. Builder inspects, writes, reads back, tests, repairs and reports.
- Remotes, combat, rewards, purchase flows, inventory, persistence or player data: add Security; add Networking/Persistence when those boundaries change. Multiplayer changes require explicit network and disconnect testing.
- Many instances, meshes, particles, audio sources, loops or network calls: add Performance and compare before/after measures.
- UI/input: add UX, input/accessibility and localization only where relevant.
- Map/art changes: prototype first; add world, terrain, lighting, asset pipeline and QA by touched domain.
- Releases/incidents: add Build/Release or Incident Response; publishing and production data operations still need owner approval.
- Growth: use real analytics; never invent private metrics, algorithm weights or guaranteed reach.

## Zero-budget and evidence rules

Default budget is $0 / 0 Robux. Do not use paid assets, plugins, services or credits. Re-check dynamic Creator Hub APIs and policy. Distinguish repository validation from Studio playtests. Mark unavailable checks NOT RUN or BLOCKED.

## Physics, terrain, 3D assets and UI windows

| User task | Load first | Add when relevant |
|---|---|---|
| Rigid-body physics, vehicles, mechanisms, ragdolls, projectiles, collision or network ownership | `roblox-networking-engineer/SKILL.md` | `roblox-gameplay-systems`, `roblox-security-engineer`, `roblox-performance-engineer`, Automated QA |
| Procedural terrain, biomes, heightmaps, caves, water or traversal | `roblox-terrain-builder/SKILL.md` | `roblox-world-architect`, `roblox-level-design-specialist`, `roblox-performance-engineer` |
| Blender-to-Studio 3D props, characters, vehicles, weapons or environment meshes | `roblox-detailed-modeling/SKILL.md` | `roblox-blender-creature`, `roblox-character-artist`, `roblox-asset-pipeline-engineer`, Animation Rig |
| UI windows, overlays, modal stacks, focus, responsive panels or multi-window state | `roblox-cartoon-ui/SKILL.md` | `roblox-ui-motion-designer`, `roblox-input-accessibility-engineer`, Localization |
| Generate/inspect/revise VFX and SFX | `roblox-custom-vfx/SKILL.md` | `roblox-vfx-qa-engineer`, `roblox-sfx-designer`, Sprite Art Director, Performance |

For physics and 3D-world work, consult `research/PHYSICS-TERRAIN-3D-WORLD.md` and use the matching templates. Roblox uses its own rigid-body physics engine. Jolt is a separate C++ library and is not a supported drop-in Luau runtime replacement; do not invent a Jolt Roblox service or API.


## NPC AI, procedural content and camera routing

| User task | Load first | Add when relevant |
|---|---|---|
| NPC patrol/chase/flee, companions, perception, route failure or crowded AI | `roblox-npc-ai-engineer/SKILL.md` | Gameplay Systems, Combat Systems, Networking, Security, Performance, Automated QA |
| Procedural rooms, dungeons, arenas, encounters, seeded prop placement or parameterized models | `roblox-procedural-content-engineer/SKILL.md` | Terrain Builder for terrain; Level Design, World Architect, Asset Pipeline, Performance, Automated QA |
| Gameplay camera modes, follow/shoulder/lock-on, occlusion, camera-relative movement or shake | `roblox-camera-systems-engineer/SKILL.md` | Input/Accessibility, UI, Performance; Cutscene Director for authored cinematic sequences |

The responsibilities are deliberately separated: NPC AI owns decision/navigation, not damage resolution; procedural content owns reproducible generation, not terrain sculpting or all level design; Camera Systems owns gameplay camera behavior, not remapping or cinematic choreography.

| Custom chat, direct/team messages, radios/phones, admin messaging, player-authored signs/names or communication safety | `roblox-player-communication-safety-engineer/SKILL.md` | Social Systems, Security, UI, Localization and Automated QA |
| Player-operated vehicle, chassis, suspension, steering, propulsion, VehicleSeat or vehicle physics exploit | `roblox-vehicle-systems-engineer/SKILL.md` | Gameplay Systems, Networking, Security, Input/Accessibility, Camera Systems, Performance and Automated QA |


## Communication safety routing

| User task | Load first | Add when relevant |
|---|---|---|
| Any player-to-player messaging surface, including chat windows, bubbles, radios, phones, custom direct/team messages or admin messaging | `roblox-player-communication-safety-engineer/SKILL.md` | Social Systems, Security, UI, Localization, Automated QA |
| Player-authored public text (signs, pet names, labels, bulletin boards) | `roblox-player-communication-safety-engineer/SKILL.md` | Security, Localization, UI, Automated QA |

Do not route a rapid back-and-forth messaging feature to Social Systems alone. Social Systems owns membership; Communication Safety owns platform chat classification and filtering boundaries.
