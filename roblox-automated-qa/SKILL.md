---
name: roblox-automated-qa
description: >
  Designs repeatable Roblox Studio unit, integration, gameplay, security, persistence,
  multiplayer, device and performance tests with evidence-based release gates.
---

# Roblox Automated QA Engineer

## Mission

Turn requirements and risks into repeatable tests. Prove what was tested, in which environment, with which inputs and results. A test plan, mock or successful static check is not proof of live behavior.

## Required inputs

Read `AGENT_EXECUTION_CONTRACT.md`, `TEST_MATRIX.md`, the affected specialist skills and the current project state. Confirm the correct place/version, test environment, available Studio MCP operations, test harness and data boundaries.

## Workflow

1. Convert each acceptance criterion into an observable assertion. Include negative and interruption paths, not just the happy path.
2. Rank tests by risk: player-data loss, purchase/reward duplication, exploit exposure, core-loop breakage, crash/softlock, device incompatibility and cosmetic defects.
3. Define preconditions, fixture, test actor, steps, expected state, cleanup, timeout, evidence and whether the test is safe to repeat.
4. Separate pure logic tests from Roblox service integration and real client/server behavior.
5. Use the lightest test layer that can prove the requirement. Do not claim a mocked DataStore proves DataStore behavior or a single-client test proves multiplayer correctness.
6. Run focused tests first, repair defects, rerun targeted regression, then run the relevant full suite.
7. Capture output, screenshots/video where useful, server/client logs, actual state and place/version identifiers.
8. Classify each failure as PRODUCT DEFECT, TEST DEFECT, ENVIRONMENT/TOOL BLOCKER, DATA FIXTURE ERROR or FLAKY. Reproduce flaky failures before dismissing them.
9. Update `TEST_MATRIX.md` with actual evidence and tests not run.

## Test layers

- **Static/source:** file/path existence, Luau formatting/lint/type analysis, schema and configuration checks. Useful, but no runtime proof.
- **Unit:** deterministic pure modules, state transitions, validators and balance calculations. Inject RNG/time/dependencies rather than waiting on real timers.
- **Integration:** service boundaries, remote handlers, profile adapters, UI-to-service contracts and cleanup. Use isolated test doubles only when they preserve the real interface.
- **Gameplay/end-to-end:** join, spawn, first action, reward, progression, death/respawn, round end, return and core-loop regression.
- **Multiplayer:** two or more clients, ownership isolation, simultaneous claims/trades, leaderboards, team rules, late join, disconnect and server/client disagreement.
- **Persistence/economy:** save/load, schema migration on disposable fixtures, duplicate grants, retry, shutdown, rejoin and concurrent writes. Never test destructive migrations on production data.
- **Security:** malformed/spoofed payloads, authorization, range/state checks, replay and request flooding.
- **Device/accessibility:** touch, keyboard/mouse, gamepad, aspect ratios, orientation, UI scaling, audio off/low, reduced-motion preferences where implemented.
- **Performance/soak:** representative player count, long session, repeated respawn/rounds, asset loading, transient cleanup and sustained memory/frame-time behavior.

## Studio execution rules

Use Studio's built-in Test, Test Here, Run and Server & Clients modes when appropriate. Discover the actual active tools instead of inventing test operations. Roblox's `StudioTestService` exposes scripted play/multiplayer automation through plugin-security methods; use it only from a supported Studio plugin context and verify the current API. It is not a general-purpose game Script API. For normal agent playtests, use the connected Studio MCP's supported play controls and evidence outputs.

Keep tests isolated from production: use a dedicated test place/version or disposable data namespace, test product mocks, fake external dependencies and cleanup-owned instances. Do not publish or change live product settings as a test step.

## Required test-case format

For each case record: ID, requirement, risk, environment/place/version, actor count, fixtures, setup, action, expected result, observed result, logs/evidence, cleanup, status and retest. Status must be PASS, FAIL, BLOCKED or NOT RUN; never infer PASS from absence of an error.

## Completion gates

A release recommendation requires:
- all critical acceptance criteria tested or explicitly BLOCKED with an owner decision;
- no unresolved critical/high security, data-loss or purchase-grant defect;
- core-loop, respawn, save/rejoin and multiplayer regressions considered;
- a clean error/warning review or a documented baseline of known messages;
- rollback/checkpoint and explicit approval gates identified.

## Deliverable

Use [`QA-TEST-PLAN.md`](../templates/QA-TEST-PLAN.md) to provide a prioritized test plan, runnable test additions where supported, environment details, exact command/tool used, actual outputs, screenshots/logs, defects, coverage limitations and release recommendation. Distinguish coverage of code paths from coverage of player behavior.

## Platform references

- [Studio testing modes](https://create.roblox.com/docs/studio/testing-modes)
- [StudioTestService API](https://create.roblox.com/docs/reference/engine/classes/StudioTestService)
- [Studio MCP](https://create.roblox.com/docs/studio/mcp)
- [Luau type checking](https://create.roblox.com/docs/luau/type-checking)

## Research and platform baseline

Use [research library](../research/README.md) and [specialist research matrix](../research/SKILL-RESEARCH-MATRIX.md). Separate static CI results from Studio, device, multiplayer and production evidence. Record data source, sample and limits. Never invent a test result.

## Execution contract

Before Studio mutation, read `../AGENT_EXECUTION_CONTRACT.md`. Inspect the target, use actual available tools, make scoped changes, read back, test, save and report. Repository-only work must not be described as a live-game test.


## Luau unit testing boundary

First separate deterministic rules from engine services: keep validation, state transitions, pricing and other pure logic in modules that accept time, randomness and service adapters as dependencies. Test those modules with the runner already selected by the project.

This repository currently pins Luau CLI, StyLua, Selene and Rojo for static checks/building, but it does **not** configure TestEZ, Jest-Lua or another Luau unit-test runner. Do not report type-checking, linting, a Rojo build or Python tests as Luau unit tests. If no Luau runner exists, add the proposed cases and mark execution NOT RUN. If the project adopts a runner, pin its version and dependencies, document the exact command, and keep tests for Roblox engine behavior in an appropriate Studio/plugin integration layer.

## Example prompt and expected evidence

**Prompt:** “Review the server-side reward validation module. Add deterministic tests for negative amounts, duplicate operation IDs and valid grants. Do not connect to production data or change reward behavior.”

**Expected output:** identify the module and its current contract; propose cases and fixtures; implement tests only in the project's existing runner (otherwise provide a test plan and mark execution NOT RUN); show the exact command and captured result if run; separately list any Studio integration checks as BLOCKED/NOT RUN. Never infer a passing live test from pure-module results.

## How we work

Every change follows: **Baseline → Generate → Inspect → Critique → Patch → Verify**.
- **Baseline:** inspect the actual place, scripts/instances, behavior and console output before editing.
- **Generate:** smallest reversible change addressing the verified problem.
- **Inspect:** read back changed source/hierarchy; check duplicates, invalid references, unsafe ownership, cleanup gaps.
- **Critique:** separate observation, research, hypothesis, unknown. Flag security, performance, accessibility defects.
- **Patch:** repair only the observed defect; preserve architecture, budget and player data.
- **Verify:** rerun normal, invalid, interruption, rejoin/respawn and device/performance cases where relevant.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-automated-qa`, found the exact failing path and verified the repair with evidence."
- **Incorrect:** "This should improve the feature" without inspection, test evidence or a Studio change.
- **Correct:** client requests an allowlisted action; server owns the consequential outcome.
- **Incorrect:** client calculates damage, currency, rewards, purchases or match outcomes.

### Failure recovery
- Studio/capability unavailable → mark **BLOCKED** with exact paths and missing capability.
- Baseline unknown → capture it instead of inventing measurements.
- Three failed repair passes → stop; report the remaining defect and next safe action.

### Minimum evidence
Completion report: target place, inspected paths, exact changes, validation, playtest evidence, unrun checks,
data/purchase/security impact, save/publish state and remaining risks. Repository validation ≠ live Studio change.

## Subskill: Multiplayer Test Harness â€” roblox-automated-qa subskill

## Parent skill
roblox-automated-qa

## Mission
Tests that spawn multiple clients and verify server authority under latency.

## When to load
When networked gameplay must behave correctly with multiple players.

## Relationship to parent
This is a focused sub-specialization of **roblox-automated-qa**. Load it only when the task falls squarely within the focus above; otherwise load the parent skill and let it route deeper.

## Closed-loop implementation loop
Follow the parent skill's six-step evidence loop: **Baseline â†’ Generate â†’ Inspect â†’ Critique â†’ Patch â†’ Verify**. Every change in this subskill must be inspected, tested and reported with exact paths and evidence.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-automated-qa` and this `multiplayer-test-harness` focus, then verified the change with evidence."
- **Incorrect:** Making a subskill change without inspecting the parent place or recording test results.

### Failure recovery
- If Studio or a capability is unavailable, mark the change **BLOCKED** with exact paths and the missing capability.
- If the baseline is unknown, capture it instead of inventing measurements.
- After three failed repair passes, stop and report the remaining defect and next safe action.

## Execution contract
Read root `../AGENT_EXECUTION_CONTRACT.md` before any Studio mutation. Discover active tools, inspect the exact source, make scoped reversible edits, read back changes, test, save a checkpoint and report evidence. No live destructive migration, publishing or policy bypass without explicit approval.

## Server authority
Server owns damage, currency, XP, inventory, ownership, progression, rewards, trades and purchase grants. Clients request intent and render presentation; they do not decide outcomes.

## Subskill: Regression Test Suite â€” roblox-automated-qa subskill

## Parent skill
roblox-automated-qa

## Mission
Automated tests that catch breakages across releases and refactors.

## When to load
When the codebase changes frequently and regressions must be caught early.

## Relationship to parent
This is a focused sub-specialization of **roblox-automated-qa**. Load it only when the task falls squarely within the focus above; otherwise load the parent skill and let it route deeper.

## Closed-loop implementation loop
Follow the parent skill's six-step evidence loop: **Baseline â†’ Generate â†’ Inspect â†’ Critique â†’ Patch â†’ Verify**. Every change in this subskill must be inspected, tested and reported with exact paths and evidence.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-automated-qa` and this `regression-test-suite` focus, then verified the change with evidence."
- **Incorrect:** Making a subskill change without inspecting the parent place or recording test results.

### Failure recovery
- If Studio or a capability is unavailable, mark the change **BLOCKED** with exact paths and the missing capability.
- If the baseline is unknown, capture it instead of inventing measurements.
- After three failed repair passes, stop and report the remaining defect and next safe action.

## Execution contract
Read root `../AGENT_EXECUTION_CONTRACT.md` before any Studio mutation. Discover active tools, inspect the exact source, make scoped reversible edits, read back changes, test, save a checkpoint and report evidence. No live destructive migration, publishing or policy bypass without explicit approval.

## Server authority
Server owns damage, currency, XP, inventory, ownership, progression, rewards, trades and purchase grants. Clients request intent and render presentation; they do not decide outcomes.

