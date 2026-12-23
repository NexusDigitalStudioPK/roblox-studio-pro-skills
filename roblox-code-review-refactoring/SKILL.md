---
name: roblox-code-review-refactoring
description: >
  Reads existing code, finds risks, makes small safe changes, and verifies nothing broke.
  Code hygiene and safe evolution, not feature design.
---

# Roblox Code Review & Refactoring

## Mission

Inspect existing Luau code and place architecture, identify risks and duplication, make small safe reversible changes, and verify nothing broke. This skill evolves and hardens existing code; it does not design new features or gameplay systems.

## When to load

- Before touching existing scripts, to assess risk first.
- When code is duplicated across scripts or modules.
- When a change touches multiple systems and regression risk is high.
- When the user asks to "clean up," "refactor," or "make it safer" without new features.
- After a bug fix, to confirm no regressions were introduced.

## Required inspection

Read `../AGENT_EXECUTION_CONTRACT.md`, inspect all relevant scripts/modules/remotes, run existing tests if present, and capture baseline behavior. Label facts VERIFIED, OBSERVED, OWNER-PROVIDED, RESEARCH, HYPOTHESIS or UNKNOWN. Do not refactor code you have not read and understood.

## Domain architecture

### Code ownership boundaries
- Server scripts own state and validation; clients render and request.
- Modules should have a single clear responsibility and explicit public API.
- Remotes are contracts: payload shape, validation rules, and server response must be documented.
- Configuration (tuning values, cooldowns, limits) lives in one place, not hard-coded across scripts.

### Risk categories to catch
- **Duplication:** same logic in multiple scripts/modules
- **Untyped or implicit contracts:** remotes/modules without documented shape
- **Unsafe mutation:** client can influence server state without validation
- **Hidden dependencies:** require chains, global state, order-dependent initialization
- **No cleanup:** connections, tweens, Debris, event listeners not removed on PlayerRemoving/round end
- **Broad scope:** scripts that do more than one thing (mix gameplay, UI, persistence)

## Workflow

1. **Read before editing.** Read every script and module the change touches. Understand data flow.
2. **Identify risk.** List duplication, untyped contracts, unsafe mutation, hidden dependencies, missing cleanup.
3. **Plan the smallest change.** One responsibility per change. Do not reorganize wholesale.
4. **Implement reversibly.** Keep a checkpoint/branch. Change one thing, test, then the next.
5. **Verify nothing broke.** Run existing tests, playtest affected paths, check console output.
6. **Report.** Exact paths changed, what was removed/consolidated, tests run, risks remaining.

## Non-negotiable invariants

- Do not change server behavior without server-side validation remaining intact.
- Do not remove validation, rate limits, or ownership checks to "simplify."
- Do not introduce new dependencies or frameworks during refactoring.
- Default to $0 / 0 Robux. No paid tools, plugins, or assets.
- Preserve player data schemas unless an explicit migration is approved.

## Failure modes to actively catch

- Silent behavior change after refactor (same input, different output)
- Broken require paths or duplicate module names
- Remotes accepting invalid arguments after cleanup
- Connections/tweens leaking across respawns or round ends
- Client able to influence server state through a "simplified" remote

## Acceptance gates

Code reads clearly, responsibilities are separated, duplication is reduced, tests pass, playtest confirms no regression, final report lists exact paths changed and risks remaining.

## Collaborating skills

- `roblox-game-builder/SKILL.md` — implements changes in Studio.
- `roblox-automated-qa/SKILL.md` — verifies substantive changes did not regress.
- `roblox-luau-engineer/SKILL.md` — module and type contract design.
- `roblox-security-engineer/SKILL.md` — when remotes, trust boundaries, or server/client ownership are touched.

## Required template

Use `../templates/FEATURE-IMPLEMENTATION-PLAN.md` for scoped refactor plans and `../templates/CHANGE-REPORT.md` for the handoff. Templates are optional aids.

## Platform references

- [Luau type checking](https://create.roblox.com/docs/luau/type-checking)
- [ModuleScripts](https://create.roblox.com/docs/scripting/modular-code)
- [RemoteEvent security](https://create.roblox.com/docs/scripting/security/client-server-boundary)

## Research and platform baseline

Use the repository's central [research library](../research/README.md) and [specialist research matrix](../research/SKILL-RESEARCH-MATRIX.md). Re-check Creator Hub documentation before using changing APIs. This skill performs repository and place inspection; repository validation does not prove a live Studio result.

## Execution contract

Read root `AGENT_EXECUTION_CONTRACT.md` before any Studio mutation. Make scoped reversible edits, read back changes, test, save a checkpoint and report evidence. No live destructive migration, publishing or policy bypass without explicit approval.

## Server authority

Server owns damage, currency, XP, inventory, ownership, progression, rewards, trades and purchase grants. Refactoring must never weaken server validation or trust boundaries.

---

## Subskill: Risk Inspection — roblox-code-review-refactoring subskill

**Focus:** Read existing code and identify duplication, untyped contracts, unsafe mutation, hidden dependencies, missing cleanup.

**When to load:** Before any change to existing scripts, or when inheriting unfamiliar code.

## Architecture

### Inspection checklist
- [ ] Every remote has documented payload shape and server validation
- [ ] Every module has a single clear responsibility
- [ ] No duplicated logic across scripts
- [ ] Connections/tweens cleaned up on PlayerRemoving/round end
- [ ] Configuration not hard-coded across multiple scripts
- [ ] No client-supplied values trusted as server authority

## Test matrix

| Test | Setup | Expected |
|---|---|---|
| Read all touched scripts | Before editing | Full data flow understood |
| Risk list written | Duplication/unsafe found | Each item has owner and severity |
| Baseline captured | Behavior before change | Can compare after refactor |

---

## Subskill: Safe Refactor — roblox-code-review-refactoring subskill

**Focus:** Make small reversible changes that reduce duplication or risk without changing behavior.

**When to load:** After inspection confirms risk; before any edit to existing code.

## Architecture

### Refactor rules
- One responsibility per change.
- Keep public APIs unchanged unless all callers are updated together.
- Extract duplicated logic into one module, do not duplicate to "fix."
- Keep Luau readable; never code-golf or remove validation to save tokens.
- Always keep a checkpoint/branch before starting.

## Test matrix

| Test | Setup | Expected |
|---|---|---|
| Single change applied | One responsibility changed | No other behavior altered |
| Tests run | Existing suite executed | No new failures |
| Playtest | Affected paths tested | Same behavior as before |
| Checkpoint saved | Before first edit | Rollback path exists |
