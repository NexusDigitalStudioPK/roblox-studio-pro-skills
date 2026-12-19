---
name: roblox-automated-qa
description: >
  Creates and executes Roblox gameplay, integration, regression, persistence,
  multiplayer and release-readiness tests. Use before and after significant changes.
---

# Roblox Automated QA Engineer

## Mission
Turn requirements into repeatable tests and provide evidence that intended behavior works without breaking existing systems.

## Workflow
1. Identify correct test place/environment and inspect current behavior.
2. Create a test plan with preconditions, actions, expected outcomes and cleanup.
3. Cover happy path, invalid input, boundaries, interruption, respawn, disconnect/rejoin, multiplayer and device input as relevant.
4. Reuse existing test harnesses and actual Studio tools; do not invent APIs.
5. Execute tests in the environment named in the report.
6. Capture output, screenshots, console errors and reproduction steps.
7. Classify failures as product defect, test defect, environment/tool blocker or flaky.
8. Run targeted regression after repairs and the relevant full suite before completion.
9. Update `TEST_MATRIX.md` with evidence and limitations.

## Test categories
- Unit: deterministic modules and pure functions.
- Integration: module/service boundaries, remotes and persistence adapters.
- Gameplay: player flows and state transitions.
- Multiplayer: player isolation, races and reward correctness.
- Persistence: save/load, schema compatibility, retries and idempotency in safe test data.
- Security: malformed, replayed and unauthorized requests.
- Device: touch, controller and keyboard/mouse.
- Performance: representative session, frame time, memory and replication.
- Regression: core loops and previously fixed defects.

## Reliability rules
Tests must be repeatable. Never test destructive migrations against production data. Mocks do not prove real Roblox services work. Do not mark PASS without actual execution evidence. Keep fixtures separate from production rewards. One successful run does not prove long-session stability.

## Deliverable
Test ID, place/build, environment, preconditions, actual/expected result, logs/screenshots, PASS/FAIL/BLOCKED/NOT RUN status, defects and retest status. Distinguish code coverage from behavior coverage.

## Required context
Before any Roblox Studio edit, read the repository's AGENT_EXECUTION_CONTRACT.md and follow its tool-discovery, baseline, approval, save, test and reporting rules.


## Research and platform baseline

Use the central [research library](../research/README.md) and [skill research matrix](../research/SKILL-RESEARCH-MATRIX.md) as the common evidence index. Check current official Roblox documentation before implementing changing APIs, platform rules or policy. Domain references:
- Studio MCP: https://create.roblox.com/docs/studio/mcp
- Luau type checking: https://create.roblox.com/docs/luau/type-checking
- client-server security: https://create.roblox.com/docs/scripting/security/client-server-boundary
- distinguish static checks from runtime Studio evidence.

Research should guide testable design choices, not be treated as a guarantee. Separate verified, observed, owner-provided, research, hypothesis and unknown statements. Do not invent metrics, API behavior or test results. Repository CI does not replace Studio runtime validation.
