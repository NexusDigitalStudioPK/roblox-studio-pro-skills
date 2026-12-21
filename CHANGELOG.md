# Changelog

All notable changes to this project are documented here.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project uses semantic versioning for the skill pack manifest.

## [Unreleased]

### Added

- Expanded the pack to 55 specialist skills across production, security, UX, systems, growth and publishing.
- Manifest `contract` metadata per skill: server authority, Studio requirement, evidence requirement and source floor.
- Validator now checks contract metadata and manifest skill-pack version.
- Standalone `scripts/release_check.py` aggregator for local release validation.
- `docs/RELEASE-CHECKLIST.md` for publishing and installer verification.
- CI now runs the complete release check in addition to tests and Luau formatting.
- Skill pack manifest bumped to `2.0.0` for the 55-skill expansion.
- Standalone `scripts/validate_skill_pack.py` validator with human and JSON output.
- `.stylua.toml` for consistent Luau formatting.
- `docs/QUICKSTART.md` for installation, validation and common skill routes.
- Peer-skill and starter-template coverage across all 55 skills.
- Reviewed starter modules for persistence, matchmaking, communications, localization, remote guards, input, pooling and testing.

- `roblox-player-communications`, `roblox-data-persistence`,
  `roblox-matchmaking` and `roblox-localization` specialist skills, routed from
  the main builder.
- `roblox-networking-security`, `roblox-input-systems`,
  `roblox-performance-optimization`, `roblox-testing-qa` and
  `roblox-publishing-release` specialist skills, routed from the main builder.
- `manifest.json` catalog (id, version, path, description, dependencies,
  capabilities) for every skill.
- `install.ps1` and `install.sh` to install the pack into an agent skills
  directory.
- `templates/PLAYTEST-REPORT.md` matching the execution contract's required
  completion report.
- Repository governance files: `LICENSE`, `CONTRIBUTING.md`, `SECURITY.md` and
  this changelog.
- `.gitignore` covering `__pycache__/`, `*.py[cod]`, `.uv-cache/` and
  `.DS_Store`.
- Stronger repository validation tests: Markdown link resolution, backticked
  path resolution, required skill sections, Roblox docs URL shape and
  frontmatter/manifest parity.

### Changed

- Consolidated the two overlapping CI workflows into one canonical
  `.github/workflows/ci.yml` (Python 3.12).
- Every skill now has a `## Sources` section with official documentation and an
  `## Acceptance` section with testable criteria.
- Formatted all Luau templates with StyLua 2.7.0; CI now enforces
  `stylua --check`.

### Fixed

- Case-sensitive assertion in the specialist-routing test that failed against
  `roblox-player-communications`.
- Broken relative paths in `roblox-reel-playbooks/playbooks/RECOMMENDATION-SIGNALS.md`,
  `roblox-growth-intelligence-agent/workflows/GROWTH-OPERATOR-RUNBOOK.md` and
  `roblox-growth-intelligence-agent/tools/game_intelligence/README.md`.
- Malformed playbook link in `roblox-character-abilities/SKILL.md`.
- Missing templates referenced by `roblox-ai-anime-vfx/templates/README.md`.

## [0.9.0] - 2026-12-21

### Added

- Initial reviewed skill pack: growth intelligence, game builder, AI game
  development, anime VFX, game polish, progression, gameplay systems, modeling,
  Blender creatures, cartoon UI, custom VFX, quality audit, animation/rigging,
  character abilities and Reel playbooks.
- `AGENT_EXECUTION_CONTRACT.md` defining safe Studio edits, approval gates,
  persistence rules and completion reporting.
