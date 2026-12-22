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

Each specialist skill exposes focused subskills under `<skill>/subskills/<subslug>/SKILL.md`. Load a subskill only when the task falls squarely within its narrow focus; otherwise load the parent skill and let it route deeper. Subskills share the parent's closed-loop evidence loop and execution contract.

The full subskill registry is in `configs/subskills.json` (110 subskills across all 55 skills, two per skill):

| Parent skill | Subskill | Focus |
|---|---|---|
| [roblox-pro-developer](roblox-pro-developer/SKILL.md) | [project-orchestration](roblox-pro-developer/subskills/project-orchestration/SKILL.md) | Cross-skill coordination, milestone tracking and integration accountability. |
|  | [specialist-routing](roblox-pro-developer/subskills/specialist-routing/SKILL.md) | Route tasks to the right specialist and load the minimum sufficient set. |
| [roblox-game-builder](roblox-game-builder/SKILL.md) | [playtest-and-save](roblox-game-builder/subskills/playtest-and-save/SKILL.md) | Play through changes, verify behavior and save a Studio checkpoint. |
|  | [studio-place-inspection](roblox-game-builder/subskills/studio-place-inspection/SKILL.md) | Read the live DataModel, scripts, hierarchy and console before editing. |
| [roblox-ai-game-development](roblox-ai-game-development/SKILL.md) | [milestone-planning](roblox-ai-game-development/subskills/milestone-planning/SKILL.md) | Break a game idea into tested, shippable milestones with clear acceptance gates. |
|  | [vertical-slice-execution](roblox-ai-game-development/subskills/vertical-slice-execution/SKILL.md) | Build one playable, polished slice end-to-end with core loop verified. |
| [roblox-growth-intelligence-agent](roblox-growth-intelligence-agent/SKILL.md) | [competitor-research](roblox-growth-intelligence-agent/subskills/competitor-research/SKILL.md) | Study similar experiences to identify gaps and differentiation opportunities. |
|  | [retention-diagnosis](roblox-growth-intelligence-agent/subskills/retention-diagnosis/SKILL.md) | Analyze drop-off points and recommend measured onboarding fixes. |
| [roblox-player-analytics](roblox-player-analytics/SKILL.md) | [funnel-cohort](roblox-player-analytics/subskills/funnel-cohort/SKILL.md) | Onboarding funnels and player cohorts segmented by behavior. |
|  | [metric-experiment-tracking](roblox-player-analytics/subskills/metric-experiment-tracking/SKILL.md) | Event definitions, experiment design and result interpretation. |
| [roblox-progression-builder](roblox-progression-builder/SKILL.md) | [core-loops](roblox-progression-builder/subskills/core-loops/SKILL.md) | The repeatable play loop that drives the core fun and retention. |
|  | [onboarding-quests-mastery](roblox-progression-builder/subskills/onboarding-quests-mastery/SKILL.md) | First quests, achievement milestones and skill-mastery tracking. |
| [roblox-gameplay-systems](roblox-gameplay-systems/SKILL.md) | [game-state-machine](roblox-gameplay-systems/subskills/game-state-machine/SKILL.md) | Round, lobby, intermission and match-end state with clean transitions. |
|  | [round-and-reward-logic](roblox-gameplay-systems/subskills/round-and-reward-logic/SKILL.md) | Round timers, win conditions and reward grants tied to outcomes. |
| [roblox-character-abilities](roblox-character-abilities/SKILL.md) | [ability-combo-systems](roblox-character-abilities/subskills/ability-combo-systems/SKILL.md) | Chained attacks, cooldowns and combo timers with responsive input. |
|  | [hitbox-projectile-logic](roblox-character-abilities/subskills/hitbox-projectile-logic/SKILL.md) | Server-validated hitboxes, projectiles and damage application. |
| [roblox-security-engineer](roblox-security-engineer/SKILL.md) | [remote-validation](roblox-security-engineer/subskills/remote-validation/SKILL.md) | Server-side validation of every client request before state changes. |
|  | [server-authority-data-protection](roblox-security-engineer/subskills/server-authority-data-protection/SKILL.md) | Server-owned outcomes and protected player data with session locking. |
| [roblox-automated-qa](roblox-automated-qa/SKILL.md) | [multiplayer-test-harness](roblox-automated-qa/subskills/multiplayer-test-harness/SKILL.md) | Tests that spawn multiple clients and verify server authority under latency. |
|  | [regression-test-suite](roblox-automated-qa/subskills/regression-test-suite/SKILL.md) | Automated tests that catch breakages across releases and refactors. |
| [roblox-performance-engineer](roblox-performance-engineer/SKILL.md) | [profiling-memory](roblox-performance-engineer/subskills/profiling-memory/SKILL.md) | MicroProfiler, memory leaks and asset budget tracking. |
|  | [streaming-mobile-performance](roblox-performance-engineer/subskills/streaming-mobile-performance/SKILL.md) | StreamingEnabled tuning, LOD and mobile frame-rate targets. |
| [roblox-monetization-engineer](roblox-monetization-engineer/SKILL.md) | [developer-products](roblox-monetization-engineer/subskills/developer-products/SKILL.md) | Repeatable consumable purchases with idempotent grants. |
|  | [game-passes](roblox-monetization-engineer/subskills/game-passes/SKILL.md) | Permanent perks and access passes with clear value and fair pricing. |
| [roblox-liveops-manager](roblox-liveops-manager/SKILL.md) | [live-events](roblox-liveops-manager/subskills/live-events/SKILL.md) | Timed events, rewards and seasonal themes with server-owned state. |
|  | [season-management](roblox-liveops-manager/subskills/season-management/SKILL.md) | Season passes, rotations and expiry with fair player communication. |
| [roblox-world-architect](roblox-world-architect/SKILL.md) | [spatial-flow](roblox-world-architect/subskills/spatial-flow/SKILL.md) | Sightlines, paths and navigation that guide players through space. |
|  | [world-layout-map-design](roblox-world-architect/subskills/world-layout-map-design/SKILL.md) | Overall place layout, zones, landmarks and player flow. |
| [roblox-cartoon-ui](roblox-cartoon-ui/SKILL.md) | [shop-and-inventory-ui](roblox-cartoon-ui/subskills/shop-and-inventory-ui/SKILL.md) | Store, backpack and equipment screens with clear affordances. |
|  | [stylized-hud-design](roblox-cartoon-ui/subskills/stylized-hud-design/SKILL.md) | Readable, colorful HUDs matched to a cartoon art palette with original icons. |
| [roblox-game-polish](roblox-game-polish/SKILL.md) | [environment-polish](roblox-game-polish/subskills/environment-polish/SKILL.md) | Trim, decals, lighting fixes and small details that raise perceived quality. |
|  | [quality-fiver-audit](roblox-game-polish/subskills/quality-fiver-audit/SKILL.md) | Structured polish pass removing z-fighting, default plastic and flat lighting. |
| [roblox-quality-fiver](roblox-quality-fiver/SKILL.md) | [environment-quality-audit](roblox-quality-fiver/subskills/environment-quality-audit/SKILL.md) | Full-place polish audit: lighting, trim, LOD and visual consistency. |
|  | [map-elevation](roblox-quality-fiver/subskills/map-elevation/SKILL.md) | Architectural trim, accent lighting and depth layers for finished maps. |
| [roblox-detailed-modeling](roblox-detailed-modeling/SKILL.md) | [hard-surface-modeling](roblox-detailed-modeling/subskills/hard-surface-modeling/SKILL.md) | Weapons, props and architecture with beveled edges and clean UVs. |
|  | [pbr-texturing-uvs](roblox-detailed-modeling/subskills/pbr-texturing-uvs/SKILL.md) | Physically based textures, UV layout and studio-ready material setup. |
| [roblox-blender-creature](roblox-blender-creature/SKILL.md) | [creature-sculpting](roblox-blender-creature/subskills/creature-sculpting/SKILL.md) | High-detail creature sculpts with clean topology for animation. |
|  | [rigging-and-export](roblox-blender-creature/subskills/rigging-and-export/SKILL.md) | Blender armature setup and FBX/glTF export tuned for Roblox Studio. |
| [roblox-animation-rig](roblox-animation-rig/SKILL.md) | [animation-retargeting](roblox-animation-rig/subskills/animation-retargeting/SKILL.md) | Retarget Mixamo and custom animations across rigs without foot sliding or joint breaks. |
|  | [character-rigging](roblox-animation-rig/subskills/character-rigging/SKILL.md) | Build R6/R15 and custom rigs with clean weight paint and animation-ready skeletons. |
| [roblox-custom-vfx](roblox-custom-vfx/SKILL.md) | [beam-and-trail-effects](roblox-custom-vfx/subskills/beam-and-trail-effects/SKILL.md) | Lasers, grapples, slashes and trails that connect moving points. |
|  | [particle-systems](roblox-custom-vfx/subskills/particle-systems/SKILL.md) | Emitter-based VFX with burst, rate, size-over-life and color sequencing. |
| [roblox-ai-anime-vfx](roblox-ai-anime-vfx/SKILL.md) | [anime-vfx-styling](roblox-ai-anime-vfx/subskills/anime-vfx-styling/SKILL.md) | Stylized anime/comic VFX with bold timing, impact frames and clean readability. |
|  | [vfx-timing-cleanup](roblox-ai-anime-vfx/subskills/vfx-timing-cleanup/SKILL.md) | Precise VFX lifespan, fade-out, garbage collection and performance budget. |
| [roblox-audio-cinematic-director](roblox-audio-cinematic-director/SKILL.md) | [cinematic-audio-direction](roblox-audio-cinematic-director/subskills/cinematic-audio-direction/SKILL.md) | Score and mix cinematic moments with intentional dynamics and silence. |
|  | [spatial-audio-cues](roblox-audio-cinematic-director/subskills/spatial-audio-cues/SKILL.md) | Positional audio that communicates gameplay state and player location. |
| [roblox-reel-playbooks](roblox-reel-playbooks/SKILL.md) | [creator-reference-analysis](roblox-reel-playbooks/subskills/creator-reference-analysis/SKILL.md) | Study successful experiences to extract reusable design patterns. |
|  | [trend-study](roblox-reel-playbooks/subskills/trend-study/SKILL.md) | Track emerging Roblox trends and assess fit for the experience. |
| [roblox-luau-engineer](roblox-luau-engineer/SKILL.md) | [luau-performance-patterns](roblox-luau-engineer/subskills/luau-performance-patterns/SKILL.md) | Bounded loops, event-driven work and memory-conscious module design. |
|  | [typed-modules](roblox-luau-engineer/subskills/typed-modules/SKILL.md) | Type-annotated Luau modules with explicit contracts and pure functions. |
| [roblox-networking-engineer](roblox-networking-engineer/SKILL.md) | [remote-events](roblox-networking-engineer/subskills/remote-events/SKILL.md) | Client-to-server requests with server validation and rate limits. |
|  | [replication-latency](roblox-networking-engineer/subskills/replication-latency/SKILL.md) | Ownership, interpolation and lag compensation for smooth multiplayer. |
| [roblox-data-persistence-engineer](roblox-data-persistence-engineer/SKILL.md) | [profile-schema](roblox-data-persistence-engineer/subskills/profile-schema/SKILL.md) | Versioned player data schema with safe migration and defaults. |
|  | [session-locking-saves](roblox-data-persistence-engineer/subskills/session-locking-saves/SKILL.md) | UpdateAsync transforms, retry/backoff and session-lock-safe writes. |
| [roblox-build-release-engineer](roblox-build-release-engineer/SKILL.md) | [ci-release-pipeline](roblox-build-release-engineer/subskills/ci-release-pipeline/SKILL.md) | Automated builds, validation checks and release tagging workflows. |
|  | [rojo-source-control](roblox-build-release-engineer/subskills/rojo-source-control/SKILL.md) | Rojo project layout, Git integration and source-controlled place files. |
| [roblox-combat-systems-engineer](roblox-combat-systems-engineer/SKILL.md) | [melee-combat](roblox-combat-systems-engineer/subskills/melee-combat/SKILL.md) | Sword, fist and melee hitboxes with swing timing and hurt states. |
|  | [ranged-combat-pvp](roblox-combat-systems-engineer/subskills/ranged-combat-pvp/SKILL.md) | Projectiles, hitscan, aim assist and player-versus-player balance. |
| [roblox-matchmaking-engineer](roblox-matchmaking-engineer/SKILL.md) | [queue-parties](roblox-matchmaking-engineer/subskills/queue-parties/SKILL.md) | Party formation, queue matchmaking and reserved-server assignment. |
|  | [team-balancing-reserved-servers](roblox-matchmaking-engineer/subskills/team-balancing-reserved-servers/SKILL.md) | Fair team splits and private server hosting for custom matches. |
| [roblox-inventory-systems-engineer](roblox-inventory-systems-engineer/SKILL.md) | [crafting-and-trades](roblox-inventory-systems-engineer/subskills/crafting-and-trades/SKILL.md) | Recipes, material costs and player-to-player trade flows. |
|  | [inventory-equipment](roblox-inventory-systems-engineer/subskills/inventory-equipment/SKILL.md) | Backpack, equipped items and quick-swap with persistent ownership. |
| [roblox-quest-systems-designer](roblox-quest-systems-designer/SKILL.md) | [achievements-event-objectives](roblox-quest-systems-designer/subskills/achievements-event-objectives/SKILL.md) | Badge-like goals, event progress and limited-time objectives. |
|  | [daily-quests](roblox-quest-systems-designer/subskills/daily-quests/SKILL.md) | Repeatable daily objectives with reward schedules and streaks. |
| [roblox-economy-balancer](roblox-economy-balancer/SKILL.md) | [currency-systems](roblox-economy-balancer/subskills/currency-systems/SKILL.md) | Soft/hard currency flows, sinks and faucets with inflation controls. |
|  | [reward-pacing-inflation](roblox-economy-balancer/subskills/reward-pacing-inflation/SKILL.md) | Reward cadence that keeps players engaged without devaluing progress. |
| [roblox-social-systems-engineer](roblox-social-systems-engineer/SKILL.md) | [cooperative-play-invitations](roblox-social-systems-engineer/subskills/cooperative-play-invitations/SKILL.md) | Friend invites, co-op matchmaking and shared progression. |
|  | [parties-groups](roblox-social-systems-engineer/subskills/parties-groups/SKILL.md) | Player groups, clan-style organization and group activities. |
| [roblox-onboarding-designer](roblox-onboarding-designer/SKILL.md) | [first-time-user-experience](roblox-onboarding-designer/subskills/first-time-user-experience/SKILL.md) | The first five minutes: tutorial, first win and clear next step. |
|  | [tutorial-flow](roblox-onboarding-designer/subskills/tutorial-flow/SKILL.md) | Progressive teaching that introduces mechanics just-in-time. |
| [roblox-retention-experiment-designer](roblox-retention-experiment-designer/SKILL.md) | [ab-testing](roblox-retention-experiment-designer/subskills/ab-testing/SKILL.md) | Controlled experiments with clear hypotheses and success metrics. |
|  | [retention-metrics](roblox-retention-experiment-designer/subskills/retention-metrics/SKILL.md) | Day-1/7/30 retention tracking and cohort trend analysis. |
| [roblox-input-accessibility-engineer](roblox-input-accessibility-engineer/SKILL.md) | [accessible-controls](roblox-input-accessibility-engineer/subskills/accessible-controls/SKILL.md) | Toggle holds, input assists and options for players with different needs. |
|  | [input-deadzones-rebinding](roblox-input-accessibility-engineer/subskills/input-deadzones-rebinding/SKILL.md) | Configurable stick deadzones, key rebinding and conflict checks. |
| [roblox-ui-motion-designer](roblox-ui-motion-designer/SKILL.md) | [motion-transitions](roblox-ui-motion-designer/subskills/motion-transitions/SKILL.md) | Screen transitions, page slides and state-based motion design. |
|  | [ui-animation](roblox-ui-motion-designer/subskills/ui-animation/SKILL.md) | Eased transitions, modal enters and micro-interactions. |
| [roblox-localization-specialist](roblox-localization-specialist/SKILL.md) | [locale-adaptation](roblox-localization-specialist/subskills/locale-adaptation/SKILL.md) | Date, number and format adaptation plus right-to-left layout checks. |
|  | [text-translation](roblox-localization-specialist/subskills/text-translation/SKILL.md) | Localize UI, dialogue and store text with context-aware phrasing. |
| [roblox-discovery-packaging-specialist](roblox-discovery-packaging-specialist/SKILL.md) | [launch-packaging](roblox-discovery-packaging-specialist/subskills/launch-packaging/SKILL.md) | Build metadata, place setup and store-ready assets for release. |
|  | [store-page-optimization](roblox-discovery-packaging-specialist/subskills/store-page-optimization/SKILL.md) | Icon, thumbnail, description and tag choices that improve click-through. |
| [roblox-level-design-specialist](roblox-level-design-specialist/SKILL.md) | [arena-layout](roblox-level-design-specialist/subskills/arena-layout/SKILL.md) | Combat or objective arenas with sightlines, cover and flow. |
|  | [obbie-and-spawn-flow](roblox-level-design-specialist/subskills/obbie-and-spawn-flow/SKILL.md) | Obstacle courses, checkpoints and spawn layouts that teach through play. |
| [roblox-terrain-builder](roblox-terrain-builder/SKILL.md) | [biome-creation](roblox-terrain-builder/subskills/biome-creation/SKILL.md) | Distinct regions with matching materials, foliage and lighting. |
|  | [terrain-sculpting](roblox-terrain-builder/subskills/terrain-sculpting/SKILL.md) | Hills, valleys and natural landscapes with the Terrain tools. |
| [roblox-environment-lighting-artist](roblox-environment-lighting-artist/SKILL.md) | [day-night-cycles](roblox-environment-lighting-artist/subskills/day-night-cycles/SKILL.md) | Time-of-day lighting transitions with sky and ambient shifts. |
|  | [lighting-mood](roblox-environment-lighting-artist/subskills/lighting-mood/SKILL.md) | Atmospheric lighting that supports genre and emotional tone. |
| [roblox-character-artist](roblox-character-artist/SKILL.md) | [character-modeling](roblox-character-artist/subskills/character-modeling/SKILL.md) | Original character, pet and enemy models with clean topology. |
|  | [pet-and-npc-assets](roblox-character-artist/subskills/pet-and-npc-assets/SKILL.md) | Companion creatures and NPC models with expressive proportions. |
| [roblox-asset-pipeline-engineer](roblox-asset-pipeline-engineer/SKILL.md) | [asset-import-workflow](roblox-asset-pipeline-engineer/subskills/asset-import-workflow/SKILL.md) | Consistent FBX/glTF import, naming, scale and LOD pipeline into Studio. |
|  | [pipeline-automation](roblox-asset-pipeline-engineer/subskills/pipeline-automation/SKILL.md) | Automate repetitive asset processing, naming checks and build steps. |
| [roblox-sprite-art-director](roblox-sprite-art-director/SKILL.md) | [sprite-pixel-art](roblox-sprite-art-director/subskills/sprite-pixel-art/SKILL.md) | Original pixel art sprites, sheets and animation frames. |
|  | [ui-sprite-sheets](roblox-sprite-art-director/subskills/ui-sprite-sheets/SKILL.md) | Packed sprite sheets for buttons, icons and HUD elements. |
| [roblox-vfx-qa-engineer](roblox-vfx-qa-engineer/SKILL.md) | [vfx-performance-impact](roblox-vfx-qa-engineer/subskills/vfx-performance-impact/SKILL.md) | Measure emitter cost, overdraw and frame impact of particle effects. |
|  | [vfx-quality-testing](roblox-vfx-qa-engineer/subskills/vfx-quality-testing/SKILL.md) | Review VFX for clarity, timing and visual bugs across devices. |
| [roblox-sfx-designer](roblox-sfx-designer/SKILL.md) | [sfx-audio-cues](roblox-sfx-designer/subskills/sfx-audio-cues/SKILL.md) | Footsteps, impacts, UI clicks and gameplay feedback sounds. |
|  | [spatial-audio-mixing](roblox-sfx-designer/subskills/spatial-audio-mixing/SKILL.md) | 3D-positioned audio with distance attenuation and reverb zones. |
| [roblox-cutscene-director](roblox-cutscene-director/SKILL.md) | [cinematic-sequencing](roblox-cutscene-director/subskills/cinematic-sequencing/SKILL.md) | Shot order, pacing and story beats for scripted sequences. |
|  | [scripted-camera-work](roblox-cutscene-director/subskills/scripted-camera-work/SKILL.md) | Camera paths, framing and transitions for cinematic moments. |
| [roblox-live-incident-responder](roblox-live-incident-responder/SKILL.md) | [crash-response](roblox-live-incident-responder/subskills/crash-response/SKILL.md) | Triage, reproduce and roll back place crashes quickly. |
|  | [exploit-incident-management](roblox-live-incident-responder/subskills/exploit-incident-management/SKILL.md) | Contain exploitation, preserve evidence and deploy server-side mitigations. |
| [roblox-npc-ai-engineer](roblox-npc-ai-engineer/SKILL.md) | [npc-state-machines](roblox-npc-ai-engineer/subskills/npc-state-machines/SKILL.md) | Idle, patrol, chase, attack and flee states with clean transitions. |
|  | [pathfinding-crowd](roblox-npc-ai-engineer/subskills/pathfinding-crowd/SKILL.md) | NavMesh paths, obstacle avoidance and group movement for crowds. |
| [roblox-procedural-content-engineer](roblox-procedural-content-engineer/SKILL.md) | [dungeon-generation](roblox-procedural-content-engineer/subskills/dungeon-generation/SKILL.md) | Seeded room and corridor layouts with placed encounters and loot. |
|  | [loot-table-design](roblox-procedural-content-engineer/subskills/loot-table-design/SKILL.md) | Weighted drop tables, rarity tiers and reward balancing. |
| [roblox-camera-systems-engineer](roblox-camera-systems-engineer/SKILL.md) | [first-person-camera](roblox-camera-systems-engineer/subskills/first-person-camera/SKILL.md) | Stable first-person look, aim and FOV behavior with comfort settings. |
|  | [third-person-camera](roblox-camera-systems-engineer/subskills/third-person-camera/SKILL.md) | Orbit, follow, deadzone and look-ahead camera for third-person play. |
| [roblox-vehicle-systems-engineer](roblox-vehicle-systems-engineer/SKILL.md) | [chassis-constraints](roblox-vehicle-systems-engineer/subskills/chassis-constraints/SKILL.md) | Vehicle chassis, spring/suspension constraints and drivetrain. |
|  | [steering-suspension](roblox-vehicle-systems-engineer/subskills/steering-suspension/SKILL.md) | Steering response, suspension tuning and network ownership for vehicles. |
| [roblox-player-communication-safety-engineer](roblox-player-communication-safety-engineer/SKILL.md) | [chat-safety](roblox-player-communication-safety-engineer/subskills/chat-safety/SKILL.md) | Text filtering, rate limits and moderation for player-to-player messages. |
|  | [text-filtering-moderation](roblox-player-communication-safety-engineer/subskills/text-filtering-moderation/SKILL.md) | Roblox filtering compliance, appeal paths and abuse reporting. |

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
