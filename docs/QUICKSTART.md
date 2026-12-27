# Quickstart — 12-skill active pack

## Install

The installer reads `configs/skill-catalog.json`. It copies the 12 active manifests and only the per-skill references explicitly linked by each manifest; it does not copy the legacy 41-manifest set.

### Windows

```powershell
./install.ps1
./install.ps1 -Target "$HOME/.config/opencode/skills" -Force
```

### macOS / Linux

```bash
./install.sh
./install.sh "$HOME/.config/opencode/skills" --force
```

Python 3 is required. The installer does not delete the target directory; `--force` replaces only the selected skill directories and shared files it installs. Unknown/pre-existing skill folders are preserved and reported for manual review rather than deleted.

## Validate

```bash
python scripts/validate_skills.py
python scripts/validate_evals.py
python scripts/audit_skill_content.py
python -m unittest discover -s tests -v
python -m compileall -q scripts tests
```

These checks validate repository structure, links, duplicate sections and tests. They do not prove Roblox Studio behavior.

## Use

1. Read `AGENT_EXECUTION_CONTRACT.md` before any Studio mutation.
2. Start broad implementation requests with `roblox-game-builder/SKILL.md`.
3. Load only the specialist(s) needed for the task.
4. Open linked references only when their detail is required.
5. Use the active catalog and router; old 41-skill manifests are retained as historical source material and are not installed or routed.
6. Never publish, migrate live DataStores or spend Robux without explicit approval.

## Task routes

| Request | Start with |
|---|---|
| Build or repair a whole experience | `roblox-game-builder/SKILL.md` |
| Combat, abilities, NPCs, vehicles, rounds | `roblox-gameplay-systems/SKILL.md` |
| Remotes, replication, parties, matchmaking | `roblox-networking-engineer/SKILL.md` |
| Terrain, maps, procedural worlds, lighting | `roblox-world-architect/SKILL.md` |
| Characters, props, Blender, meshes | `roblox-3d-modeling/SKILL.md` |
| Animation, camera, cinematics, audio | `roblox-animation-rig/SKILL.md` |
| VFX, SFX, particles, polish | `roblox-custom-vfx/SKILL.md` |
| HUD, menus, input, onboarding, localization | `roblox-ui/SKILL.md` |
| Quests, upgrades, rewards, economy, events | `roblox-progression-builder/SKILL.md` |
| Analytics, retention, discovery | `roblox-player-analytics/SKILL.md` |
| Luau, saving, debugging, profiling, QA | `roblox-automated-qa/SKILL.md` |
| Exploits, player text, policy, incidents | `roblox-security-engineer/SKILL.md` |

See [LEGACY-SKILL-MERGE-MAP.md](LEGACY-SKILL-MERGE-MAP.md) for the disposition of every source skill.

## Behavioral benchmark

See [LEAN-PACK-EVALUATION.md](LEAN-PACK-EVALUATION.md). The five controlled UI, combat, saving, VFX and bug-fix comparisons remain NOT RUN until executed with the same model and starting place.
