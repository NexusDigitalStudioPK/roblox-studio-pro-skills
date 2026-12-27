# Roblox Studio Pro — 12-Skill Lean Developer Pack

A lean AI-assisted Roblox development pack. Twelve broad disciplines own implementation; short manifests route to focused references only when needed. Shared safety and execution rules live in AGENT_EXECUTION_CONTRACT.md. Repository tests do not prove in-Studio behavior.

## Start with the Quickstart

Use [`docs/QUICKSTART.md`](docs/QUICKSTART.md) for installation, validation and the shortest implementation routes.

- Existing game: Game Builder → relevant specialists → Automated QA.
- New game: Game Design & Scoping → Game Builder → selected gameplay/world/UI skills.
- Ready-made subset: python scripts/build_skill_subset.py --list-packs then --pack <id> (use `lean-essentials` for a small install).
- Upgrading from an earlier version? Reinstall cleanly instead of copying over an old install: skill names changed across versions.
- Operating rules: AGENTS.md, AGENT_EXECUTION_CONTRACT.md and SKILL_ROUTER.md.
- Research: research/README.md.
- Compatibility, client install paths, troubleshooting and tested boundaries: [docs/COMPATIBILITY.md](docs/COMPATIBILITY.md).
- Project terms and contribution steps: [LICENSING.md](LICENSING.md), [CONTRIBUTING.md](CONTRIBUTING.md), [CHANGELOG.md](CHANGELOG.md).
- Reproducible sample task: [docs/DEMO-SESSION.md](docs/DEMO-SESSION.md).
- Skill behavior evaluation protocol: [docs/EVAL-PROTOCOL.md](docs/EVAL-PROTOCOL.md) (manual model/client runs are not claimed by CI).

## Skills included

The active pack has 12 broad skills. Load only the owner for the current task and add related skills when boundaries cross.

| Skill | Focus |
|---|---|
| `roblox-game-builder` | [Open skill](roblox-game-builder/SKILL.md) — Whole-place orchestration and delivery |
| `roblox-gameplay-systems` | [Open skill](roblox-gameplay-systems/SKILL.md) — Combat, abilities, NPCs, vehicles and rules |
| `roblox-networking-engineer` | [Open skill](roblox-networking-engineer/SKILL.md) — Networking, matchmaking and social systems |
| `roblox-world-architect` | [Open skill](roblox-world-architect/SKILL.md) — Worlds, terrain, procedural layouts and lighting |
| `roblox-3d-modeling` | [Open skill](roblox-3d-modeling/SKILL.md) — Characters, props, meshes and asset pipeline |
| `roblox-animation-rig` | [Open skill](roblox-animation-rig/SKILL.md) — Animation, camera, cinematics and audio |
| `roblox-custom-vfx` | [Open skill](roblox-custom-vfx/SKILL.md) — VFX, SFX and game polish |
| `roblox-ui` | [Open skill](roblox-ui/SKILL.md) — UI, input, onboarding and localization |
| `roblox-progression-builder` | [Open skill](roblox-progression-builder/SKILL.md) — Progression, economy and LiveOps |
| `roblox-player-analytics` | [Open skill](roblox-player-analytics/SKILL.md) — Analytics, discovery and experiments |
| `roblox-automated-qa` | [Open skill](roblox-automated-qa/SKILL.md) — Luau, persistence, debugging, profiling and QA |
| `roblox-security-engineer` | [Open skill](roblox-security-engineer/SKILL.md) — Server authority, safety and compliance |

Legacy 41-skill source manifests are retained for audit/history and are not included in generated subsets or active routing.

## One integrated## One integrated system

## Skill subsets and packs

Curated packs cover new games, gameplay features, combat, multiplayer, data/inventory/quests, progression/economy, onboarding/retention, world/level design, UI/accessibility, asset pipelines, VFX/audio, cinematics, monetization/LiveOps, performance, security, release/incident and discovery/growth. Each automatically includes the core baseline and recursive dependencies.

```bash
python scripts/build_skill_subset.py --list-packs
python scripts/build_skill_subset.py --pack combat-and-abilities --output dist/combat-team --zip
python scripts/build_skill_subset.py --skills roblox-world-architect,roblox-environment-lighting-artist --output dist/environment-team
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

- configs/skill-catalog.json — canonical registry of exactly 41 skills and dependencies.
- configs/skill-packs.json — ready-made subsets.
- scripts/build_skill_subset.py — focused bundle generator.
- templates/README.md — specialist and project template index.
- research/ — game-design research, Roblox platform references and skill evidence matrix.
- core/ — orchestration, execution, memory and quality gates.
- docs/BLOXBOT-INTEGRATION.md — installing and checking the 41-skill system in BloxBot.
- scripts/, examples/ and tests/ — helpers, examples and validation.

## BloxBot and Studio activation

A Git checkout does not automatically activate skills. Configure BloxBot skill roots/registry to load this repository or a generated subset while preserving relative folders. Use roblox-player-analytics/BLOXBOT-INSTRUCTIONS.md for compact persistent instructions. For actual game edits, connect supported Roblox Studio MCP and confirm read and write operations exist. This repo is the knowledge pack, not a live Studio connection.

### Separate PR #8 integration

The additive BloxBot desktop integration is kept outside the canonical 41-skill registry under `integrations/bloxbot-desktop/`. It contains an integration skill, repository map, diagnostics and additive installer scripts. It is not counted as a Roblox specialist skill and does not replace the canonical 41-skill catalog.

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
