---
name: roblox-quality-fiver
description: >
  Audits and polishes an existing Roblox map, environment, lighting, geometry, materials, physics,
  onboarding, and UI. Uses read-only diagnostics first, then targeted reversible fixes and
  before/after playtest proof.
---

# Roblox Quality Fiver

Read `../AGENT_EXECUTION_CONTRACT.md`. This skill improves the actual place, but it must not apply generic global presets or mass property changes without inspecting the game's design and dependencies.

## Workflow

1. Capture a baseline in the open Studio place. Verify target map and important play paths.
2. Audit Workspace, Lighting, StarterGui, ReplicatedStorage, and relevant scripts. Inspect moving assemblies, constraints, physics, collision, terrain, and gameplay volumes before flagging any part.
3. Treat automated reports as candidates, not ground truth. Z-fighting heuristics and "unanchored" scans can produce false positives in modular geometry, moving mechanisms, vehicles, doors, and physics props.
4. Present the exact candidate path, observed issue, evidence, proposed minimal fix, and possible side effects.
5. Apply a small category-specific batch. Do not anchor every unanchored part; do not move parts based on a pairwise overlap heuristic; do not replace global Lighting without a matching artistic direction and baseline backup.
6. Verify the same camera locations and gameplay routes. Test collision, movement, lighting, visibility, low-end device performance, and console output.
7. Compare before/after and stop after three focused repair passes per issue. Record unresolved defects instead of applying wider unapproved changes.

## Safe defaults

- Audit scripts are read-only.
- Any script that changes geometry, anchoring, materials, Lighting, UI, or physics must have an explicit opt-in flag and ideally a target-path allowlist.
- Never treat "zero detected issues" as proof of a perfect map; report the checks and their limitations.
- Preserve the game's intended style. Do not force a generic neon/AAA preset onto a stylized or intentionally minimal world.

## Included templates

- `scripts/audit_and_fix.luau` (read-only diagnostic by default).
- `scripts/elevate_environment.luau` (opt-in lighting/ambient-life template).
- `scripts/InteractiveGuide.luau`.
- `references/audit-playbooks.md`.
