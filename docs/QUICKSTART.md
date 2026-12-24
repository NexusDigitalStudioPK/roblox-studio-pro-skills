# Quickstart

## Install

### Windows

```powershell
./install.ps1
# Custom location:
./install.ps1 -Target "C:\path\to\skills" -Force
```

### macOS / Linux

```bash
./install.sh
./install.sh /path/to/skills --force
```

## Validate

Run before sending changes to an agent or commit:

```bash
python scripts/validate_skill_pack.py
python scripts/release_check.py
python -m unittest discover -s tests -v
python -m compileall -q scripts tests roblox-3d-modeling/scripts roblox-3d-modeling/assets roblox-player-analytics/tools
stylua --check .
```

Machine-readable validation:

```bash
python scripts/validate_skill_pack.py --json
```

## Use

1. Read `AGENT_EXECUTION_CONTRACT.md` before any Studio edit.
2. Start implementation requests with `roblox-game-builder/SKILL.md`.
3. Load only the specialist skills named by the builder routing table.
4. Reuse the starter modules under `scripts/`; inspect and adapt every placeholder.
5. Never publish, migrate live DataStores or spend Robux without explicit approval.

## Typical routes

| Request | Start |
|---|---|
| Build or improve a game | `roblox-game-builder/SKILL.md` |
| First session / progression | `roblox-progression-builder/SKILL.md` |
| Combat / abilities | `roblox-character-abilities/SKILL.md` |
| UI or shop | `roblox-ui/SKILL.md` |
| VFX / SFX | `roblox-custom-vfx/SKILL.md` |
| Server DataStores | `roblox-data-persistence-engineer/SKILL.md` |
| Remotes / exploit review | `roblox-security-engineer/SKILL.md` |
| Cross-server matchmaking | `roblox-matchmaking-engineer/SKILL.md` |
| Localization | `roblox-localization-specialist/SKILL.md` |
| Polish / final QA | `roblox-game-polish/SKILL.md` |
| Release / publish | `roblox-build-release-engineer/SKILL.md` |
