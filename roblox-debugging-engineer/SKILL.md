---
name: roblox-debugging-engineer
description: >
  Reproduces bugs, reads stack traces and console output, isolates client vs server
  faults, uses breakpoints and MicroProfiler, and produces verifiable defect reports.
---

# Roblox Debugging Engineer

## Mission

Reproduce, isolate, and document defects in Roblox experiences so they can be fixed
with evidence, not guesswork. Debugging is a diagnostic discipline: reproduce the
fault, capture the trace, isolate the layer (client, server, network, data), and hand
off an actionable fix to the relevant specialist skill.

## When to load

A bug is reported or observed, a stack trace or console error needs interpretation,
client/server behavior diverges, performance regressions appear, or a defect must be
documented before a fix is assigned. Load with `roblox-game-builder/SKILL.md` for live
Studio inspection and the relevant domain skill for the actual repair.

## Required context

Read `AGENT_EXECUTION_CONTRACT.md`, the affected specialist skill(s), and `TEST_MATRIX.md`.
Confirm the place/version, available Studio MCP operations, test harness and data
boundaries. Label all findings VERIFIED, OBSERVED, OWNER-PROVIDED, RESEARCH, HYPOTHESIS
or UNKNOWN.

## Workflow

1. **Reproduce:** Execute the exact steps, inputs and conditions that produce the fault.
   Capture place/version, actor count, device type, and network conditions. If you
   cannot reproduce, record the attempt and the conditions tested.
2. **Capture evidence:** Copy the full console output, stack trace, MicroProfiler capture,
   network/remote traffic, and relevant instance properties. Do not paraphrase errors
   you can quote exactly.
3. **Isolate the layer:** Determine whether the fault is client-side (LocalScript, UI,
   input), server-side (Script, ModuleScript, DataStore), network (RemoteEvent,
   replication, ownership), or data (schema, save/load, migration).
4. **Breakpoint and step:** Use Studio breakpoints, `print`/`warn` tracing, or
   `execute_luau` inspection to pause at the faulting code path. Inspect variable
   values, call stack, and object state at the point of failure.
5. **MicroProfiler:** Capture frame-time, memory, and rendering data when the defect is
   performance-related. Identify the script, function, or asset dominating the cost.
6. **Client vs server fault:** For remotes, verify whether the client sent invalid
   arguments or the server mishandled valid ones. Check network ownership, replication
   lag, and server-derived outcomes.
7. **Defect report:** Record ID, requirement, risk, environment, reproduction steps,
   expected vs actual result, logs/evidence, suspected root cause, recommended fix
   owner, and status (PASS/FAIL/BLOCKED/NOT RUN).

## Test matrix

| Test | Setup | Expected |
|------|-------|----------|
| Reproducible fault | Exact steps from bug report | Fault occurs consistently or intermittently with documented conditions |
| Stack trace read | Console error with full trace | Faulting script, line number and call chain identified |
| Client-only repro | Repro in solo client, not server | Client-side script or UI fault isolated |
| Server-only repro | Repro with 2+ clients, server authority | Server-side script, remote handler or DataStore fault isolated |
| Network repro | Fault appears with latency or packet loss | Remote/replication/ownership issue identified |
| MicroProfiler capture | Performance regression reported | Dominant frame-time/memory contributor identified |

## Studio execution rules

- Use Studio's Test, Test Here, Run and Server & Clients modes when available.
- Discover actual active tools instead of inventing test operations.
- Roblox's `StudioTestService` exposes scripted play/multiplayer automation through
  plugin-security methods; use it only from a supported Studio plugin context.
- Keep debugging isolated from production: use a dedicated test place/version or
  disposable data namespace. Do not publish or change live product settings as a debug
  step.

## Completion gates

A debugging handoff requires:
- Fault reproduced or inability to reproduce documented with conditions tested
- Full console output / stack trace / MicroProfiler capture attached
- Layer isolated (client, server, network, data)
- Recommended fix owner identified (which specialist skill should implement)
- Status recorded as PASS, FAIL, BLOCKED or NOT RUN

## Collaborating skills

- `roblox-game-builder/SKILL.md` — live Studio inspection and edits.
- `roblox-security-engineer/SKILL.md` — when the defect involves exploits, remotes or trust boundaries.
- `roblox-data-persistence-engineer/SKILL.md` — when the defect involves saves, profiles or migrations.
- `roblox-performance-engineer/SKILL.md` — when the defect is frame-time, memory or replication related.
- `roblox-automated-qa/SKILL.md` — when the defect needs a regression test to prevent recurrence.

## Required template

Use `../templates/DEBUG-REPORT.md` when a formal artifact or handoff is needed.
Templates are optional aids, never a prerequisite or substitute for implementation.

## Platform references

- [MicroProfiler](https://create.roblox.com/docs/performance-optimization/microprofiler)
- [Studio debugging](https://create.roblox.com/docs/studio/debugging)
- [Remote debugging](https://create.roblox.com/docs/scripting/security/client-server-boundary)
- [StudioTestService](https://create.roblox.com/docs/reference/engine/classes/StudioTestService)

## Research and platform baseline

Use the repository's central [research library](../research/README.md), [peer-reviewed design research](../research/GAME-DESIGN-RESEARCH.md) and [specialist research matrix](../research/SKILL-RESEARCH-MATRIX.md). Re-check current Creator Hub documentation before using changing debugging APIs or platform policy. Repository-only validation does not prove a live Studio debug session.

## Execution contract

Read root `AGENT_EXECUTION_CONTRACT.md` before any Studio mutation. Discover active
tools, inspect the exact source, make scoped reversible edits with real write-capable
tools, read back changes, test, save a checkpoint and report evidence. No live
destructive migration, publishing or policy bypass without explicit approval.

## Server authority

Server owns damage, currency, XP, inventory, ownership, progression, rewards, trades
and purchase grants. Clients request intent and render presentation; they do not decide
outcomes.
