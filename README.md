# Roblox Studio Pro — 12-Skill Lean Developer Pack

A lean AI-assisted Roblox development pack. Twelve broad disciplines own implementation; short manifests route to focused references only when needed. Shared safety and execution rules live in AGENT_EXECUTION_CONTRACT.md. Repository tests do not prove in-Studio behavior.

## Start with the Quickstart

Use [`docs/QUICKSTART.md`](docs/QUICKSTART.md) for installation, validation and the shortest implementation routes.

- Existing game: Game Builder → relevant specialists → Automated QA.
- New game: Game Builder → Gameplay + World + UI + Progression → QA.
- Ready-made subset: python scripts/build_skill_subset.py --list-packs then --pack <id> (use `core-implementation` for the default install).
- Upgrading from an earlier version? Reinstall cleanly instead of copying over an old install: skill names changed across versions.
- Operating rules: AGENTS.md, AGENT_EXECUTION_CONTRACT.md and SKILL_ROUTER.md.
- Research: research/README.md.
- Compatibility, client install paths, troubleshooting and tested boundaries: [docs/COMPATIBILITY.md](docs/COMPATIBILITY.md).
- Project terms and contribution steps: [LICENSING.md](LICENSING.md), [CONTRIBUTING.md](CONTRIBUTING.md), [CHANGELOG.md](CHANGELOG.md).
- Reproducible sample task: [docs/DEMO-SESSION.md](docs/DEMO-SESSION.md).
- Skill behavior evaluation: [docs/LEAN-PACK-EVALUATION.md](docs/LEAN-PACK-EVALUATION.md) (manual model/client runs are not claimed by CI).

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

The full 41 original manifests are preserved under `references/legacy-skill-manifests/`; short root aliases are not included in generated subsets or active routing.

## One integrated system

## Skill subsets and packs

The active pack contains seven curated bundles. Every generated subset includes the core builder/QA baseline and only the selected skill manifests plus their explicitly linked lazy references.

```bash
python scripts/build_skill_subset.py --list-packs
python scripts/build_skill_subset.py --pack combat-and-multiplayer --output dist/combat-team --zip
python scripts/build_skill_subset.py --pack art-and-presentation --output dist/art-team
```

The full-studio-team pack contains all 12 active skills and is intended for broad audits, not default agent loading. The builder and installer do not copy the legacy 41-skill manifests or their unreferenced folders.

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

- configs/skill-catalog.json — canonical registry of 12 active disciplines; legacy manifests are not routed or installed.
- docs/LEGACY-SKILL-MERGE-MAP.md — disposition of all 41 source skills into the active 12.
- docs/PHASE-2-REPORT.md — changes, verification status and remaining blockers.
- configs/skill-packs.json — ready-made subsets.
- scripts/build_skill_subset.py — focused bundle generator.
- templates/README.md — specialist and project template index.
- research/ — game-design research, Roblox platform references and skill evidence matrix.
- core/ — orchestration, execution, memory and quality gates.
- docs/LEAN-PACK-EVALUATION.md — five controlled UI/combat/saving/VFX/bug-fix comparisons (currently NOT RUN).
- scripts/, examples/ and tests/ — helpers, examples and validation.

## Studio activation and capability boundaries

A Git checkout or installed skill pack does not automatically create a Roblox Studio connection. For actual game edits, connect the official Roblox Studio MCP, verify the intended place and `studio_id`, and confirm that read and write operations are available. The skill pack provides instructions and references; it is not itself a live Studio connection.

The 12 active manifests route to focused Roblox implementation references. Historical skill files and optional desktop integrations are not part of the active catalog or default install.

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
python scripts/validate_skills.py
python scripts/validate_evals.py
python scripts/audit_skill_content.py
python -m unittest discover -s tests -v
python -m compileall -q scripts tests
```

## Creator preferences, efficient changes and advanced systems

- `CREATOR_PREFERENCES.md` stores confirmed preferences only: $0 / 0 Robux, action-first implementation when real write tools are available, lean readable code, low-token skill loading, researched knowledge and polished 3D/UI/VFX/SFX. Unknown art direction remains unspecified.
- `core/memory/creator-preferences.md` defines safe update rules and avoids raw chat history or personal data.
- `scripts/UIWindowManager.luau` provides a reusable registered-window stack with focus restoration, Escape handling and ScreenGui display-order management. See `templates/UI-WINDOW-SYSTEM-SPEC.md`.
- `art-and-presentation` is the consolidated task pack for 3D assets, world integration, animation, VFX and QA.
- Jolt Physics is documented as an external C++ prototyping library, not a drop-in Roblox/Luau runtime replacement. Roblox runtime physics uses the native engine and supported constraints.
- `research/PHYSICS-TERRAIN-3D-WORLD.md` consolidates current Creator Hub references, Jolt compatibility boundaries, terrain voxels, Blender import, collision and current research evidence.

Example:
```bash
python scripts/build_skill_subset.py --pack art-and-presentation --output dist/art-presentation --zip
```
