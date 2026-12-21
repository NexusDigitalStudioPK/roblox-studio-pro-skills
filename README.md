# Roblox Studio Pro Skills

A unified, action-oriented skill collection for researching, building, modifying, testing, and growing real Roblox Studio experiences. This is the single repository for growth intelligence, game building, game polish, AI-assisted production, and zero-cost Reel playbooks; you do not need to install or synchronize a second repository.

## Start with the Quickstart

Use [`docs/QUICKSTART.md`](docs/QUICKSTART.md) for installation, validation and the shortest implementation routes.

**For requests to build, add, fix, improve, or implement an existing Roblox game, start with `roblox-game-builder/SKILL.md`.**

For starting a game from an idea with an AI agent, or establishing a complete AI-assisted production workflow, load `roblox-ai-game-development/SKILL.md`. It follows 12 stages from AI/tool selection and project briefing through greyboxing, validation, versioning, safe publishing, and evidence-led iteration; it hands actual Studio implementation to the builder and existing specialists.

For style-agnostic AI-assisted VFX creation from idea to artwork, Roblox assembly and screenshot-driven iteration, use `roblox-ai-vfx-effect-forge/SKILL.md`. For AI-generated anime-style 2D/2.5D combat artwork, sprite sheets, flipbooks, slashes, impact frames, auras and energy effects, use `roblox-ai-anime-vfx/SKILL.md`; it integrates with the canonical VFX/SFX system.

For a boss kill that lacks impact, use `roblox-boss-defeat-game-feel/SKILL.md` for final-hit feedback, boss reaction, death choreography, camera/audio/VFX, co-op consistency and reward handoff.

For a loot chest or reward reveal, use `roblox-chest-reward-reveal/SKILL.md` for Blender split-mesh prep, hinge/prop animation, staged rewards, animation markers, secure loot grants and multiplayer QA.

For a broad presentation/feel pass or a structured critique of an existing game, use `roblox-game-polish/SKILL.md`; it routes implementation to the existing specialists without imposing a generic art style.

For reference-image-to-creature/pet modelling with Blender, use `roblox-blender-creature/SKILL.md`; it is an optional local pipeline and checks GPU/model prerequisites before generation.

For growth research (concept, discovery, competitor analysis, analytics, retention, economy, and experiments), start with `roblox-growth-intelligence-agent/SKILL.md`. When implementation is requested, the growth skill hands its prioritized recommendation to the builder and specialist skills.

For techniques collected from creator Reels (funnel analytics, content maturity, pre-roll readiness, discovery CTR, Blender hinged props, and game polish), load `roblox-reel-playbooks/SKILL.md`. It routes into the existing builder/specialists and keeps all Reel playbooks in this same repository.

Read `AGENT_EXECUTION_CONTRACT.md` before Studio edits. It defines tool discovery, `studio_id` use, safe edits, approval boundaries, persistence, playtesting, and completion reporting.

## Skills included

| Skill | Focus |
|---|---|
| `roblox-growth-intelligence-agent` | Concept research, discovery, competitor audits, launch readiness, retention, economy/monetization health, social/co-op design, Creator Analytics and experiments |
| `roblox-boss-defeat-game-feel` | Boss-death game feel: final-hit confirmation, reaction/choreography, camera/audio/VFX, co-op synchronization, authoritative rewards and QA |
| `roblox-chest-reward-reveal` | Blender-to-Roblox chest prop, hinge/Motor6D opening, staged loot reveal, animation markers, secure rewards and multiplayer QA |
| `roblox-game-builder` | Main Studio implementation orchestrator: inspect → plan → edit → playtest → verify |
| `roblox-ai-vfx-effect-forge` | Style-agnostic AI-assisted VFX pipeline: effect briefs, prompt-directed artwork, procedural fallback, layered Studio assembly, screenshot critique, iteration and QA |
| `roblox-ai-anime-vfx` | AI-assisted 2D/2.5D anime VFX art-to-Roblox pipeline: transparent artwork, sprite sheets, flipbooks, layered effects, SFX/gameplay sync, accessibility and cleanup |
| `roblox-ai-game-development` | 12-stage AI-assisted production workflow: project context, game brief, organization, concept, integrations, greybox-first development, QA, checkpoints, safe publishing and iteration |
| `roblox-game-polish` | Full-game polish and critique across presentation, game feel, UI/UX, environment, VFX/audio, accessibility and performance |
| `roblox-progression-builder` | First-session activation, core loops, upgrades, quests, mastery, collections, economy and progression |
| `roblox-gameplay-systems` | Round lifecycle, territory capture, combat, matchmaking, scoring, rewards and server/client gameplay |
| `roblox-player-communications` | TextChatService, filtered player-authored text, communication permissions, moderation and rate limits |
| `roblox-data-persistence` | DataStore profile lifecycle, session ownership, ordered retries, schema migration and recovery |
| `roblox-matchmaking` | Cross-server queues, MemoryStore coordination, idempotent match formation and teleport recovery |
| `roblox-localization` | Source-string capture, reviewed translations, dynamic content, locale QA and safe player text boundaries |
| `roblox-networking-security` | Remotes, server authority, payload validation, rate limits, hit validation and exploit resistance |
| `roblox-input-systems` | Cross-platform input, action bindings, deadzones, buffering, touch controls and rebinding |
| `roblox-performance-optimization` | Measurement-led profiling and fixes for FPS, stutter, memory, draw calls and mobile budgets |
| `roblox-testing-qa` | Test plans, unit/integration/multiplayer/device QA, evidence and release gates |
| `roblox-publishing-release` | Versioning, staging, store page, products/passes, analytics, rollback and post-launch monitoring |
| `roblox-detailed-modeling` | 3D props, weapons, skins, buildings, pets, vehicles; includes Blender blockout/export and read-only Studio verification templates |
| `roblox-blender-creature` | Reference-image-to-3D creature, pet and organic prop pipeline with optional local Hunyuan3D, Blender cleanup and calibrated Studio export |
| `roblox-cartoon-ui` | HUDs, shops, inventory, quest panels, responsive UI and accessibility |
| `roblox-custom-vfx` | Master VFX + SFX production with server/client starter scripts, effect recipes, audio stacks, animation sync, performance and accessibility |
| `roblox-quality-fiver` | Read-only audit, opt-in environment polish, local guide marker and geometry/material/lighting verification |
| `roblox-animation-rig` | R6/R15/prop rigging, animation, retargeting, cutscenes and stress tests |
| `roblox-character-abilities` | Character skills, melee combos, server-validated hitboxes, cooldowns, ability UI, animation and combat VFX |
| `roblox-reel-playbooks` | Unified zero-cost creator-Reel workflows: eight RFY signals, funnel analytics, pre-build planning, free first-game workflow, free responsive UI toolkit, maturity audit, pre-roll readiness, discovery CTR, Blender hinged props, and game-polish routing |

## One integrated workflow

1. **Understand the game and player problem.** Use the growth skill's runbook, current Roblox Creator Hub sources, public game evidence and owner-provided analytics. Label facts, observations, research, hypotheses and unknowns.
2. **Prioritize a measurable change.** State the player friction, intended behavior, evidence, expected outcome, primary metric, guardrail, effort, risk and rollback.
3. **Inspect the live Studio place.** The builder verifies the actual DataModel, scripts, persistence, UI, remotes, current behavior and target `studio_id`.
4. **Implement the change.** Route to gameplay, progression, UI, VFX, modeling, animation, game-polish or QA specialists. Make the smallest reversible change that addresses the bottleneck.
5. **Playtest and repair.** Exercise the actual feature, inspect screenshots and console output, repair observed defects and report what was verified.
6. **Measure and learn.** Compare valid cohorts and guardrails. Never claim a retention, CCU, discovery, revenue or conversion lift without measured evidence.

A growth recommendation is not an implementation. When the user explicitly requests a build/change and Studio tools are connected, the agent must act rather than stop at generic advice. When Studio is unavailable, report the exact blocker and do not claim the live game changed.

## Integrated growth tools and references

The integrated growth skill includes a read-only public experience collector in `roblox-growth-intelligence-agent/tools/game_intelligence/`, a zero-dependency progression economy simulator in `roblox-growth-intelligence-agent/tools/progression_intelligence/`, discovery/research references, audit/analytics/experiment workflows, templates, and BloxBot persistent instructions.

Four focused growth playbooks cover discovery packaging, first-session activation, retention/progression health, and fair monetization under `roblox-growth-intelligence-agent/playbooks/`.

Run Python utilities from the growth skill folder, not the repository root. They require Python 3.10+ and no third-party runtime packages. Public metadata is not private Creator Analytics; simulation results depend entirely on supplied assumptions.

## Install

Use the install script instead of copying folders by hand. It reads `manifest.json` and installs every skill plus `AGENT_EXECUTION_CONTRACT.md`, `scripts/`, `references/` and `docs/` so relative references keep resolving.

```powershell
# Windows PowerShell; default target is ~/.config/opencode/skills
./install.ps1
./install.ps1 -Target "C:\path\to\skills" -Force
# If PowerShell blocks the script: powershell -ExecutionPolicy Bypass -File ./install.ps1
```

```bash
# macOS / Linux
./install.sh                       # default: ~/.config/opencode/skills
./install.sh /path/to/skills --force
```

Manual layout if you prefer copying:

```text
skills/
  roblox-growth-intelligence-agent/SKILL.md
  roblox-boss-defeat-game-feel/SKILL.md
  roblox-chest-reward-reveal/SKILL.md
  roblox-game-builder/SKILL.md
  roblox-ai-game-development/SKILL.md
  roblox-ai-vfx-effect-forge/SKILL.md
  roblox-ai-anime-vfx/SKILL.md
  roblox-game-polish/SKILL.md
  roblox-progression-builder/SKILL.md
  roblox-gameplay-systems/SKILL.md
  roblox-player-communications/SKILL.md
  roblox-data-persistence/SKILL.md
  roblox-matchmaking/SKILL.md
  roblox-localization/SKILL.md
  roblox-networking-security/SKILL.md
  roblox-input-systems/SKILL.md
  roblox-performance-optimization/SKILL.md
  roblox-testing-qa/SKILL.md
  roblox-publishing-release/SKILL.md
  roblox-detailed-modeling/SKILL.md
  roblox-blender-creature/SKILL.md
  roblox-cartoon-ui/SKILL.md
  roblox-custom-vfx/SKILL.md
  roblox-quality-fiver/SKILL.md
  roblox-animation-rig/SKILL.md
  roblox-character-abilities/SKILL.md
  roblox-reel-playbooks/SKILL.md
```

An agent that supports a skill registry should load skills from its configured skill roots. Do not assume a sibling path exists after skill folders have been installed separately.

## Studio MCP connection

Enable the official Roblox Studio MCP in Studio under Assistant → … → Manage MCP Servers → Enable Studio as MCP server. Each Studio operation must target the correct returned Studio instance.

Official setup: https://create.roblox.com/docs/studio/mcp

If Studio is not connected or a required tool is missing, do not pretend to have changed the game. Provide exact repository code/paths and state the live-game blocker.

## Safety and $0 budget

- Default development/asset/marketing budget: **$0 / 0 Robux**.
- No fake visits, bots, click farms, paid assets/plugins, ads or services.
- Preserve the current game's architecture and player data.
- Server owns rewards, damage, inventory, purchases and progression; clients only request/display.
- Scripts under `scripts/` are reviewed starter templates, not blind commands.
- Save checkpoints before substantial edits. Never publish without explicit approval.
- Do not run global Lighting, anchoring, UI replacement or data migration changes without inspecting impact.
- No guaranteed growth, virality, CCU, retention, Home placement or revenue claims.

## Source archive review and license scope

The owner-supplied 27-file builder archive was reviewed; useful modeling, UI, VFX, environment and animation techniques were incorporated. Unsafe global scene/GUI/physics operations were replaced with scoped, dry-run or read-only variants. See `docs/SUPPLIED-SOURCE-PACK-REVIEW.md`.

The original growth toolkit is included under `roblox-growth-intelligence-agent/`. Its nested `LICENSE` applies to files in that growth skill folder. The nested MIT license in `roblox-blender-creature/` applies only to its adapted Blender/Hunyuan3D helper files. Hunyuan3D weights and third-party dependencies remain under their own licenses. No blanket open-source license is declared for the rest of this repository.

## Quality checks

Run from the repository root:

```bash
python scripts/validate_skill_pack.py
python scripts/release_check.py
python -m unittest discover -s tests -v
python -m compileall -q scripts roblox-growth-intelligence-agent/tools
stylua --check .
```

Luau scripts still require Roblox Studio validation. Blender scripts still require Blender execution; Python compilation alone does not validate Blender runtime behavior.

## Specialized 55-skill catalog

| Skill | Focus |
|---|---|
| `roblox-accessibility` | Audits Roblox experiences for contrast, text scaling, reduced motion, remappable input and assistive presentation. Use for unusable UI or inaccessible feedback. |
| `roblox-admin-systems` | Implements server-owned Roblox admin commands and staff panels with allowlists, audit logs and rate limits. Use for unsafe commands or admins granted client trust. |
| `roblox-ai-vfx-effect-forge` | Turns ideas and references into original AI-assisted Roblox VFX with procedural fallbacks, iterative visual critique, safe runtime integration and QA. |
| `roblox-ai-anime-vfx` | Creates original anime-inspired 2D and 2.5D visual effects for Roblox using AI-assisted image generation, sprite-sheet planning, flipbooks, layered textures and Studio-native rendering. Covers slashes, impact frames, auras, explosions, lightning, energy waves, elemental effects and ability sequences. Routes secure gameplay triggers and sound to roblox-custom-vfx and the existing builder. |
| `roblox-ai-game-development` | Plans and builds Roblox experiences with an AI-assisted, milestone-driven workflow: select and configure the agent, establish project context, write a strong game brief, organize files, create concept references, connect approved tools, greybox the core loop, inspect and test every change, checkpoint versions, publish only with approval, and iterate from evidence. Use when starting a Roblox game with AI or restructuring an AI-assisted game-development workflow. |
| `roblox-analytics-instrumentation` | Defines and implements Roblox AnalyticsService events, funnel stages, session schema and privacy-safe telemetry. Use for missing data or dashboards that cannot answer a question. |
| `roblox-animation-rig` | Builds and repairs character and prop rigs, R6/R15 animations, Blender FBX retargeting, Motor6D mechanisms, and scripted camera cutscenes. Includes interruption, respawn, and performance testing in Roblox Studio. |
| `roblox-audio-design` | Builds Roblox audio architecture: SoundGroups, buses, volumes, ducking, adaptive music, SFX variation, streaming and accessibility. Use for loud/unbalanced audio, repetitive sounds or missing cues. |
| `roblox-blender-creature` | Converts a user's reference image into a clean Roblox-ready creature, pet, character, or prop asset through an optional local image-to-3D pipeline, Blender cleanup, inspection, and calibrated FBX export. Use for image-to-3D creature and pet workflows or when the user explicitly requests this Blender creature pipeline. |
| `roblox-camera-systems` | Builds and tunes Roblox cameras: follow, orbit, first-person, top-down, split-screen, camera shake, wall clipping and frame-rate-safe smoothing. Use for camera lag, clipping, switching or cutscene control. |
| `roblox-cartoon-ui` | Designs and implements Roblox HUDs, shops, inventories, quest panels, settings, modals, and interactive UI with responsive layouts, accessible input states, gamepad focus, live data wiring, and Studio playtest verification. |
| `roblox-character-abilities` | Designs, implements, animates, and tests complete Roblox character ability systems: melee combos, sword skills, dashes, projectiles, area attacks, hitboxes, cooldowns, animation state machines, combat UI, and cinematic client-side VFX. Use when a user asks to add character skills/abilities or recreate an ability showcase in an existing game. |
| `roblox-competitive-anti-cheat` | Builds competitive integrity: server authority, lag compensation, replay-safe scoring and exploit telemetry. Use for unfair wins or unverifiable combat claims. |
| `roblox-content-safety` | Hardens Roblox experiences against unsafe or unmoderated user content, prompt injection, asset misuse and policy violations. Use for AI, chat, signs or generated assets. |
| `roblox-crafting-systems` | Builds recipes, material consumption, durability and crafting stations with server validation. Use for duplicate rewards or lost materials. |
| `roblox-custom-vfx` | Implements gameplay-driven Roblox visual effects such as combat telegraphs, impacts, trails, level-ups, auras, and reveal animations with authoritative server triggers, client-only rendering, motion accessibility, mobile quality scaling, and cleanup tests. |
| `roblox-data-persistence` | Implements and repairs persistent Roblox player data, profile ownership, ordered retries, migrations, shutdown saves and recovery. Use whenever player progress or durable records change. |
| `roblox-detailed-modeling` | Creates detailed Roblox 3D models, skins, props, weapons, architecture, pets, and vehicles using Blender bpy/bmesh or Roblox Studio procedural tools. Includes blueprint-first scale, pivots, UV/PBR, export/import, parity, collision, and in-Studio verification. |
| `roblox-economy-security` | Audits and hardens Roblox economies: sources, sinks, inflation, receipts, duplicate grants and conservation invariants. Use for exploit gains or broken balances. |
| `roblox-fishing-systems` | Builds fishing interactions, timing, rarity, inventory, catches and server validation. Use for duplicate fish or unfair rates. |
| `roblox-game-builder` | Implements requested changes in an existing Roblox Studio experience. Inspects the live DataModel, routes work to modeling, UI, VFX, environment, animation, game-polish or progression skills, edits the actual place, playtests, repairs defects, and reports evidence. Use whenever the user asks to build, add, fix, modify, polish, or implement a Roblox game feature. |
| `roblox-game-polish` | Audits, prioritizes, and implements cohesive Roblox game polish across visual identity, environments, UI/UX, animation, VFX, audio presentation, interaction feedback, onboarding, accessibility, and performance. Use for full-game polish, critique, and finishing passes. |
| `roblox-gameplay-systems` | Inspects, implements, and tests Roblox gameplay systems in an existing place: round lifecycle, arena entry, territory capture, combat interactions, matchmaking, score, rewards, server/client boundaries, and gameplay feedback. Use when a user asks to add or repair actual game mechanics. |
| `roblox-growth-intelligence-agent` | Research, audit, diagnose, and systematically improve Roblox experiences for discovery, retention, analytics, experiments, and sustainable growth. |
| `roblox-input-systems` | Implements cross-platform Roblox input: ContextActionService and UserInputService bindings, action priorities, gamepad deadzones, mobile touch controls, input buffering, rebinding with conflict checks and focus handling. Use for controller support, a rebind menu, drifting sticks, dropped presses or touch buttons that overlap movement. |
| `roblox-inventory-trading` | Builds inventory, equipment and player trading systems with ownership, idempotency and rollback safety. Use for duplicated items or lost trades. |
| `roblox-liveops` | Creates safe Roblox live-operations: feature flags, events, schedules, limited-time items and incident rollback. Use for risky live updates or stuck events. |
| `roblox-localization` | Localizes Roblox UI and gameplay text, manages source strings and translations, and validates locale-specific layouts. Use when adding text, translation, dynamic strings or locale support. |
| `roblox-marketplace-ugc` | Prepares Roblox marketplace assets and UGC experiences: meshes, texture budgets, naming, upload constraints and store metadata. Use for asset readiness or marketplace submission. |
| `roblox-matchmaking` | Builds Roblox party, queue, match formation and cross-server teleport systems. Use when players are grouped or moved between servers, especially when MemoryStore or reserved servers are involved. |
| `roblox-mobile-optimization` | Optimizes Roblox experiences for phones: touch targets, safe areas, memory, draw calls and reduced effects. Use for mobile clipping or low FPS. |
| `roblox-moderation-tools` | Adds Roblox moderation controls: reports, blocks, audit logs, scope limits and staff workflows. Use for abusive text, disruptive players or unsafe admin tools. |
| `roblox-monetization-systems` | Implements GamePasses, Developer Products, purchase receipts and fair economy presentation. Use for duplicate grants, receipt failures or unclear purchase UI. |
| `roblox-networking-security` | Designs and hardens Roblox client-server communication: RemoteEvents and RemoteFunctions, server authority, payload validation, per-player rate limits, hit validation, replication budgets and exploit resistance. Use when adding remotes, reviewing a trust boundary, or when an exploiter can spam, spoof or grant themselves outcomes. |
| `roblox-npc-ai` | Builds server-authoritative Roblox NPCs: state machines, perception, attack behavior, spawning and combat reactions. Use for idle, patrol, chase, flee or stuck NPC behavior. |
| `roblox-obby-systems` | Builds obby checkpoints, moving hazards, respawn, races and stage progression. Use for unfair stages or broken checkpoints. |
| `roblox-pathfinding` | Implements Roblox PathfindingService navigation, waypoints, obstacles, agents and recovery. Use for stuck, slow or unrealistic NPC paths. |
| `roblox-performance-optimization` | Profiles and fixes Roblox frame-rate and memory problems by measurement: CPU vs GPU bound, MicroProfiler, draw calls, part and instance counts, streaming, overdraw, GC spikes, connection leaks and pooling, with mobile budgets. Use for low FPS, stutter, a first-use hitch, or before claiming an optimization. |
| `roblox-pet-systems` | Builds pet following, adoption, inventory, upgrades and cosmetic replication. Use for pets drifting, duplicating or granting stats insecurely. |
| `roblox-physics-tuning` | Tunes Roblox 2D/3D physics: collision groups, assembly ownership, constraints, damping, raycasts and fast-object tunnelling. Use for jitter, floaty motion, unreliable touch or collision bugs. |
| `roblox-player-communications` | Designs and implements player-to-player communication and player-authored text in Roblox. Use for chat, private/team channels, signs, bulletin boards, pet names, moderation and text permissions. |
| `roblox-procedural-generation` | Adds deterministic seeded Roblox procedural content: terrain chunks, dungeons, loot layouts and replayable maps. Use for broken seeds or unbounded generated work. |
| `roblox-progression-builder` | Designs and implements progression systems in an existing Roblox game: first-session activation, core/session loops, upgrades, quests, achievements, mastery, collections, skill ranks, economy pacing, unlocks, and prestige. Use whenever the user asks to improve retention or progression or asks an agent to add meaningful long-term goals. Works with the growth-intelligence companion and Roblox Studio Builder workflow. |
| `roblox-publishing-release` | Prepares and checks Roblox releases: versioning and changelogs, saved checkpoint vs published place, private test places, staged rollout and audience, store metadata and assets, Developer Products and Game Passes, analytics instrumentation, rollback and post-launch monitoring. Use when publishing an experience or preparing a store page. |
| `roblox-quality-fiver` | Audits and polishes an existing Roblox map, environment, lighting, geometry, materials, physics, onboarding, and UI. Uses read-only diagnostics first, then targeted reversible fixes and before/after playtest proof. |
| `roblox-reel-playbooks` | Zero-cost Roblox Studio agent skill for turning creator Reel techniques into verified analytics, onboarding, discovery, content-maturity, pre-roll, Blender props, beginner development, responsive UI, AI-assisted game production, and game-polish workflows. |
| `roblox-roguelike-systems` | Builds runs, permadeath, meta-progression, daily seeds and power choices. Use for unfair runs or broken run/meta saves. |
| `roblox-social-communities` | Builds Roblox clans, teams, friends, parties and social presence without unsafe profile claims. Use for broken groups or duplicated invitations. |
| `roblox-store-page` | Creates accurate Roblox experience store pages: titles, descriptions, genres, tags, screenshots and localization. Use for weak discovery presentation or unsupported claims. |
| `roblox-streaming-world` | Takes large Roblox worlds through streaming, spawn, streaming radius, persistent systems and server handoff. Use for missing distant assets or streaming glitches. |
| `roblox-terrain-world` | Designs and implements Roblox Terrain, water, biomes, streams and environment composition. Use for flat or repetitive worlds, terrain bugs or large-world streaming. |
| `roblox-testing-qa` | Plans and runs Roblox QA: pure-module unit tests, Studio Play and Run modes, multiplayer client/server matrices, device and input coverage, console-log checks, regression records and evidence-based release gates. Use when a change needs proof before shipping, or a bug needs a minimal reproduction. |
| `roblox-thumbnail-art` | Plans and verifies Roblox thumbnails and icons using real gameplay, readability and platform-safe composition. Use for fake screenshots or unreadable thumbnails. |
| `roblox-tower-defense` | Builds Roblox tower defense waves, paths, targeting, upgrades and enemy counters. Use for impossible/easy waves or dominant towers. |
| `roblox-tycoon-systems` | Builds Roblox tycoon loops: droppers, collectors, purchases, unlocks and offline progression. Use for duplicate income or broken upgrades. |
| `roblox-vehicle-systems` | Builds Roblox vehicles, constraints, camera, ownership, input and network ownership. Use for floaty vehicles, jitter or remote-control exploits. |
