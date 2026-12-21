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

## Bundled skill assets

The three portable helpers are in `assets/`:
- `assets/audit_and_fix.luau` — historical filename; read-only environment diagnostics.
- `assets/elevate_environment.luau` — dry-run environment preset; applies global Lighting values only when both confirmation flags are enabled.
- `assets/InteractiveGuide.luau` — temporary pointer/Highlight/Beam helper with an idempotent cleanup callback.
- `assets/README.md` — asset roles and safe-use notes.
- `../references/audit-playbooks.md` — staged read-only audit and controlled-apply workflow.

These skill-local files are synchronized copies of repository-root `scripts/` templates; CI verifies they remain identical. Read the complete helper before use. The audit remains read-only and the Lighting preset remains opt-in.


## Included diagnostic assets

The three starter scripts are under `scripts/`. `audit_and_fix.luau` is read-only and intentionally does not apply generic repairs. `elevate_environment.luau` prints a baseline and has an explicit `APPLY_CHANGES=false` gate; the example values are not a universal art preset. `InteractiveGuide.luau` is a local visual marker helper, not a replacement for accessible tutorial text or game-specific onboarding. Inspect the place, scope the target, checkpoint, and test before adapting any template. Validate scripts in Roblox Studio.

## Extended environment-quality workflow (reviewed from the supplied source pack)

### Category-based batches
Use separate review batches:
1. Geometry/physics: z-fighting candidates, assemblies, collision, decorative vs gameplay parts, moving platforms, doors, vehicles and constraints.
2. Materials/environment: default-material overuse, inconsistent roughness, flat lighting, missing architectural depth and excessive fake neon.
3. UI/onboarding: emoji placeholders, clipped text, tiny controls, slideshow tutorials and unclear first objective.

Do not enforce arbitrary zero-count goals from heuristics. A scanner can flag intentional overlapping geometry, unanchored moving assemblies, invisible collision volumes, or stylized material choices. Report false-positive risk and use the actual gameplay context.

### Visual elevation
Where appropriate, use depth layers (plinths, recessed panels, roof/corner trim), restrained accent lighting, color temperature, Atmosphere and subtle environmental effects. Preserve the original art direction; do not impose a generic AAA/neon preset on every experience. Compare the same camera locations before/after, and test visibility, collision, low-end performance and readability.

### Interactive onboarding
Prefer a contextual guide tied to the actual next action. The guide must be dismissible, cleanup-safe, and removed on completion, respawn or leaving the tutorial. Do not replace a working tutorial without inspecting its state/progress logic.

### Apply gate
A user request to polish the map authorizes only small, reversible and clearly scoped fixes after inspection. Broad anchoring/collision changes, Lighting presets, mass material changes, terrain/map redesign or disabling existing UI require explicit approval. The audit script must remain read-only; apply logic must be separate and target-path allowlisted.
## Acceptance checks

- The audit defaults to read-only; apply requires an explicit opt-in and allowlisted target paths.
- Findings are categorized and backed by screenshot or console evidence.
- Environment polish is scoped and never mass-edits Lighting, anchoring or materials without approval.
- Before/after verification is captured, and no unmeasured improvement is claimed.
- The completion report lists what was saved versus published.

## Peer skills

- `../roblox-game-polish/SKILL.md` — routed specialist dependency.
- `../roblox-detailed-modeling/SKILL.md` — routed specialist dependency.
- `../roblox-performance-optimization/SKILL.md` — routed specialist dependency.

## Starter templates

- `../AGENT_EXECUTION_CONTRACT.md` — required execution, safety and completion contract.

## Sources

- Roblox 3D art documentation: https://create.roblox.com/docs/art
- Roblox performance optimization documentation: https://create.roblox.com/docs/performance-optimization
