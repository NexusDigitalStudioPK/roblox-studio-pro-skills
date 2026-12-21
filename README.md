# Roblox Studio Pro — 60-Skill Unified Developer Brain

A single repository for an AI-assisted Roblox development team. It combines 60 focused skills, shared execution rules, research, production templates, helper scripts, examples, CI and tests. Start with roblox-pro-developer; the builder owns actual Studio changes and QA verifies substantive work.

## Start with the Quickstart

Use [`docs/QUICKSTART.md`](docs/QUICKSTART.md) for installation, validation and the shortest implementation routes.

- Existing game: Pro Developer → Game Builder → relevant specialists → Automated QA.
- New game: Pro Developer + AI Game Development + Game Builder + selected gameplay/world/UI skills.
- Ready-made subset: python scripts/build_skill_subset.py --list-packs then --pack <id>.
- Operating rules: AGENTS.md, AGENT_EXECUTION_CONTRACT.md and SKILL_ROUTER.md.
- Research: research/README.md.
- Compatibility, client install paths, troubleshooting and tested boundaries: [docs/COMPATIBILITY.md](docs/COMPATIBILITY.md).
- Project terms and contribution steps: [LICENSING.md](LICENSING.md), [CONTRIBUTING.md](CONTRIBUTING.md), [CHANGELOG.md](CHANGELOG.md).
- Reproducible sample task: [docs/DEMO-SESSION.md](docs/DEMO-SESSION.md).
- Skill behavior evaluation protocol: [docs/EVAL-PROTOCOL.md](docs/EVAL-PROTOCOL.md) (manual model/client runs are not claimed by CI).

## Skills included

| Skill ID | Manifest | Focus |
|---|---|---|
| `roblox-pro-developer` | [Open skill](roblox-pro-developer/SKILL.md) | Whole-project orchestration and specialist routing |
| `roblox-game-builder` | [Open skill](roblox-game-builder/SKILL.md) | Inspect, edit, verify, playtest and save the actual Studio place |
| `roblox-ai-game-development` | [Open skill](roblox-ai-game-development/SKILL.md) | Milestone-driven development from idea to tested release |
| `roblox-growth-intelligence-agent` | [Open skill](roblox-growth-intelligence-agent/SKILL.md) | Discovery, competitor research and retention diagnosis |
| `roblox-player-analytics` | [Open skill](roblox-player-analytics/SKILL.md) | Metric definitions, funnels, cohorts and experiments |
| `roblox-progression-builder` | [Open skill](roblox-progression-builder/SKILL.md) | Core loops, onboarding, quests, upgrades and mastery |
| `roblox-gameplay-systems` | [Open skill](roblox-gameplay-systems/SKILL.md) | Combat, territory, rounds, matchmaking and rewards |
| `roblox-boss-defeat-game-feel` | [Open skill](roblox-boss-defeat-game-feel/SKILL.md) | Boss defeat payoff, death choreography, camera/audio/VFX and secure reward handoff |
| `roblox-character-abilities` | [Open skill](roblox-character-abilities/SKILL.md) | Abilities, combos, hitboxes, projectiles and cooldowns |
| `roblox-security-engineer` | [Open skill](roblox-security-engineer/SKILL.md) | Server authority, remote validation and exploit resistance |
| `roblox-automated-qa` | [Open skill](roblox-automated-qa/SKILL.md) | Functional, integration, regression, persistence and multiplayer tests |
| `roblox-performance-engineer` | [Open skill](roblox-performance-engineer/SKILL.md) | Profiling, memory, replication, streaming and mobile performance |
| `roblox-monetization-engineer` | [Open skill](roblox-monetization-engineer/SKILL.md) | Secure purchases, receipts, entitlements and fairness |
| `roblox-liveops-manager` | [Open skill](roblox-liveops-manager/SKILL.md) | Events, cadence, resets and return loops |
| `roblox-world-architect` | [Open skill](roblox-world-architect/SKILL.md) | Maps, routes, arenas, landmarks and spatial onboarding |
| `roblox-cartoon-ui` | [Open skill](roblox-cartoon-ui/SKILL.md) | HUD, shops, inventory, menus, quests and responsive UI |
| `roblox-game-polish` | [Open skill](roblox-game-polish/SKILL.md) | Whole-game feel, presentation and player quality |
| `roblox-quality-fiver` | [Open skill](roblox-quality-fiver/SKILL.md) | Environment Quality Audit: lighting, materials and map polish |
| `roblox-detailed-modeling` | [Open skill](roblox-detailed-modeling/SKILL.md) | Props, weapons, buildings, vehicles, pets and meshes |
| `roblox-blender-creature` | [Open skill](roblox-blender-creature/SKILL.md) | Optional local creature/pet modeling pipeline |
| `roblox-animation-rig` | [Open skill](roblox-animation-rig/SKILL.md) | Rigs, animation, retargeting and cutscenes |
| `roblox-custom-vfx` | [Open skill](roblox-custom-vfx/SKILL.md) | Gameplay VFX/SFX architecture, readable feedback and cleanup |
| `roblox-ai-vfx-effect-forge` | [Open skill](roblox-ai-vfx-effect-forge/SKILL.md) | AI-assisted VFX creation, asset checks, Studio assembly and visual iteration |
| `roblox-chest-reward-reveal` | [Open skill](roblox-chest-reward-reveal/SKILL.md) | Blender chest prop, hinged lid, staged reward reveal and secure loot claims |
| `roblox-ai-anime-vfx` | [Open skill](roblox-ai-anime-vfx/SKILL.md) | Original 2D/2.5D art, spritesheets and flipbooks |
| `roblox-audio-cinematic-director` | [Open skill](roblox-audio-cinematic-director/SKILL.md) | Sound design, cues, camera and cinematic sequences |
| `roblox-reel-playbooks` | [Open skill](roblox-reel-playbooks/SKILL.md) | Turn creator techniques into original, verifiable improvements |
| `roblox-luau-engineer` | [Open skill](roblox-luau-engineer/SKILL.md) | Maintainable Luau modules, typed contracts and runtime architecture |
| `roblox-networking-engineer` | [Open skill](roblox-networking-engineer/SKILL.md) | Secure remotes, replication strategy, ownership and latency-tolerant multiplayer synchronization |
| `roblox-data-persistence-engineer` | [Open skill](roblox-data-persistence-engineer/SKILL.md) | Safe player-data schemas, save lifecycle, migrations and recovery |
| `roblox-build-release-engineer` | [Open skill](roblox-build-release-engineer/SKILL.md) | Reproducible Roblox builds, CI, staged releases and rollback |
| `roblox-combat-systems-engineer` | [Open skill](roblox-combat-systems-engineer/SKILL.md) | Server-authoritative combat, hit detection, damage and latency-aware fairness |
| `roblox-matchmaking-engineer` | [Open skill](roblox-matchmaking-engineer/SKILL.md) | Fair queues, parties, team assignment and cross-server matching |
| `roblox-inventory-systems-engineer` | [Open skill](roblox-inventory-systems-engineer/SKILL.md) | Secure item ownership, equipment, stacking, crafting, drops and trading |
| `roblox-quest-systems-designer` | [Open skill](roblox-quest-systems-designer/SKILL.md) | Quest definitions, progress tracking, claim states and daily resets |
| `roblox-economy-balancer` | [Open skill](roblox-economy-balancer/SKILL.md) | Currency sources and sinks, upgrade curves, prices and progression simulations |
| `roblox-social-systems-engineer` | [Open skill](roblox-social-systems-engineer/SKILL.md) | Parties, guilds, co-op and friend flows with consent and privacy |
| `roblox-onboarding-designer` | [Open skill](roblox-onboarding-designer/SKILL.md) | First-time activation, low-friction guidance and measurable onboarding |
| `roblox-retention-experiment-designer` | [Open skill](roblox-retention-experiment-designer/SKILL.md) | Controlled retention experiments with cohorts, metrics and guardrails |
| `roblox-input-accessibility-engineer` | [Open skill](roblox-input-accessibility-engineer/SKILL.md) | Accessible controls and readable feedback across keyboard, mouse, touch and gamepad |
| `roblox-ui-motion-designer` | [Open skill](roblox-ui-motion-designer/SKILL.md) | Purposeful UI transitions and microinteractions that remain accessible and performant |
| `roblox-localization-specialist` | [Open skill](roblox-localization-specialist/SKILL.md) | Multilingual text, fonts, cultural context and localized QA |
| `roblox-discovery-packaging-specialist` | [Open skill](roblox-discovery-packaging-specialist/SKILL.md) | Game title, icon, thumbnails and description with honest creative testing |
| `roblox-level-design-specialist` | [Open skill](roblox-level-design-specialist/SKILL.md) | Playable blockouts, fair routes, readable objectives and traversal |
| `roblox-terrain-builder` | [Open skill](roblox-terrain-builder/SKILL.md) | Performant terrain, biome transitions, materials, water and navigation |
| `roblox-environment-lighting-artist` | [Open skill](roblox-environment-lighting-artist/SKILL.md) | Coherent lighting, atmosphere and post-processing with gameplay readability |
| `roblox-character-artist` | [Open skill](roblox-character-artist/SKILL.md) | Roblox-ready characters, pets and NPCs with strong silhouettes and rig compatibility |
| `roblox-asset-pipeline-engineer` | [Open skill](roblox-asset-pipeline-engineer/SKILL.md) | Asset provenance, import settings, naming, collision and versioned packaging |
| `roblox-sprite-art-director` | [Open skill](roblox-sprite-art-director/SKILL.md) | Consistent spritesheets, flipbooks and 2D assets with frame and import QA |
| `roblox-vfx-qa-engineer` | [Open skill](roblox-vfx-qa-engineer/SKILL.md) | Closed-loop VFX critique, patching and comparable re-rendering |
| `roblox-sfx-designer` | [Open skill](roblox-sfx-designer/SKILL.md) | Rights-safe sound effects, spatial audio, mix and accessibility |
| `roblox-cutscene-director` | [Open skill](roblox-cutscene-director/SKILL.md) | Camera and character sequences with interruption safety and player-control restoration |
| `roblox-live-incident-responder` | [Open skill](roblox-live-incident-responder/SKILL.md) | Production incident triage, containment, evidence preservation and safe rollback |
| `roblox-npc-ai-engineer` | [Open skill](roblox-npc-ai-engineer/SKILL.md) | NPC perception, behavior states, pathfinding and scalable navigation |
| `roblox-procedural-content-engineer` | [Open skill](roblox-procedural-content-engineer/SKILL.md) | Seeded, constraint-checked maps, dungeons, encounters and parameterized models |
| `roblox-camera-systems-engineer` | [Open skill](roblox-camera-systems-engineer/SKILL.md) | Gameplay camera modes, collision, transitions and player comfort |
| `roblox-vehicle-systems-engineer` | [Open skill](roblox-vehicle-systems-engineer/SKILL.md) | Vehicle assemblies, constraints, handling, cross-device controls and secure physics |
| `roblox-player-communication-safety-engineer` | [Open skill](roblox-player-communication-safety-engineer/SKILL.md) | TextChatService, filtered player text, privacy-aware messaging and safety QA |

## Skill quality and ongoing research

New specialists are admitted only for distinct ownership boundaries. Review and refine existing skills when Roblox APIs/policies change, tests fail, or real project work exposes a gap. See [the skill quality and research standard](docs/SKILL-QUALITY-AND-RESEARCH-STANDARD.md).

## One integrated system

## Skill subsets and packs

Curated packs cover new games, gameplay features, combat, multiplayer, data/inventory/quests, progression/economy, onboarding/retention, world/level design, UI/accessibility, asset pipelines, VFX/audio, cinematics, monetization/LiveOps, performance, security, release/incident and discovery/growth. Each automatically includes the core baseline and recursive dependencies.

```bash
python scripts/build_skill_subset.py --list-packs
python scripts/build_skill_subset.py --pack combat-and-abilities --output dist/combat-team --zip
python scripts/build_skill_subset.py --skills roblox-terrain-builder,roblox-environment-lighting-artist --output dist/environment-team
```

The subset builder carries shared contracts, research, references, templates, configs, helper scripts and a filtered router. The full-studio-team pack is for broad audits, not default agent loading.

## Unified operating loop

1. Understand the player outcome and constraints.
2. Inspect the actual target place, systems and tool capabilities.
3. Route to only the required specialists.
4. Research current APIs/policy and label evidence where relevant.
5. Implement scoped, reversible changes through real Studio write tools.
6. Read back edits, validate, playtest and repair.
7. Save a checkpoint; do not publish without approval.
8. Report paths, tests, unrun checks, data impact and risks.

## Shared resources

- configs/skill-catalog.json — canonical registry of exactly 55 skills and dependencies.
- configs/skill-packs.json — ready-made subsets.
- scripts/build_skill_subset.py — focused bundle generator.
- templates/README.md — specialist and project template index.
- research/ — game-design research, Roblox platform references and skill evidence matrix.
- core/ — orchestration, execution, memory and quality gates.
- docs/BLOXBOT-INTEGRATION.md — installing and checking the 50-skill system in BloxBot.
- scripts/, examples/ and tests/ — helpers, examples and validation.

## BloxBot and Studio activation

A Git checkout does not automatically activate skills. Configure BloxBot skill roots/registry to load this repository or a generated subset while preserving relative folders. Use roblox-growth-intelligence-agent/BLOXBOT-INSTRUCTIONS.md for compact persistent instructions. For actual game edits, connect supported Roblox Studio MCP and confirm read and write operations exist. This repo is the knowledge pack, not a live Studio connection.

### Separate PR #8 integration

The additive BloxBot desktop integration is kept outside the canonical 55-skill registry under `integrations/bloxbot-desktop/`. It contains an integration skill, repository map, diagnostics and additive installer scripts. It is not counted as a Roblox specialist skill and does not replace the canonical 55-skill catalog.

## Zero-budget and safety defaults

- Default budget: $0 and 0 Robux. Unknown-cost services are not free by assumption.
- No paid assets/plugins/services unless owner changes budget and approves.
- Server owns damage, currency, XP, inventory, ownership, rewards, purchases and trades.
- Preserve current persistence and player progress; never silently reset or migrate live data.
- Publishing, destructive replacement, production data operations and live monetization changes require explicit approval.
- Never invent asset/product IDs, metrics, API methods, Studio results or tests.
- No bots, fake visits, click farms, misleading store art or guaranteed discovery claims.
- Repository CI is not proof the live game ran in Studio.

## Validation

```bash
python scripts/validate_skill_pack.py
python scripts/release_check.py
python -m unittest discover -s tests -v
python scripts/validate_skills.py
python scripts/validate_evals.py
python scripts/check_links.py
python scripts/audit_project.py
python scripts/check_blender_scripts.py
```

## Creator preferences, efficient changes and advanced systems

- `CREATOR_PREFERENCES.md` stores confirmed preferences only: $0 / 0 Robux, action-first implementation when real write tools are available, lean readable code, low-token skill loading, researched knowledge and polished 3D/UI/VFX/SFX. Unknown art direction remains unspecified.
- `core/memory/creator-preferences.md` defines safe update rules and avoids raw chat history or personal data.
- `scripts/UIWindowManager.luau` provides a reusable registered-window stack with focus restoration, Escape handling and ScreenGui display-order management. See `templates/UI-WINDOW-SYSTEM-SPEC.md`.
- `physics-and-3d-world` is a new task pack for Roblox-native physics, network ownership, procedural terrain, 3D assets, performance and QA.
- Jolt Physics is documented as an external C++ prototyping library, not a drop-in Roblox/Luau runtime replacement. Roblox runtime physics uses the native engine and supported constraints.
- `research/PHYSICS-TERRAIN-3D-WORLD.md` consolidates current Creator Hub references, Jolt compatibility boundaries, terrain voxels, Blender import, collision and current research evidence.

Example:
```bash
python scripts/build_skill_subset.py --pack physics-and-3d-world --output dist/physics-world --zip
```


## New production specialists

- [BloxBase Trend Intelligence](roblox-bloxbase-trend-intelligence/SKILL.md) — dated trend snapshots, Roblox cross-validation and free-template security/rights audits. Read-only; no undocumented API assumptions.
- [Layered 3D VFX Pipeline](roblox-layered-3d-vfx-pipeline/SKILL.md) — reconstructs layered 3D effects from references or Unreal/Niagara sources into Roblox-ready assets with depth, runtime safety and multi-angle QA.
- [BloxBase integration notes](integrations/bloxbase/README.md) — what is confirmed, what is not, and the read-only workflow.


## New production specialists

- [BloxBase Trend Intelligence](roblox-bloxbase-trend-intelligence/SKILL.md) — dated trend snapshots, Roblox cross-validation and free-template security/rights audits. Read-only; no undocumented API assumptions.
- [Layered 3D VFX Pipeline](roblox-layered-3d-vfx-pipeline/SKILL.md) — reconstructs layered 3D effects from references or Unreal/Niagara sources into Roblox-ready assets with depth, runtime safety and multi-angle QA.
- [BloxBase integration notes](integrations/bloxbase/README.md) — what is confirmed, what is not, and the read-only workflow.
