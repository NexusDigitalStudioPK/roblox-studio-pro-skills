---
name: roblox-automated-qa
description: >
  Engineers Luau, persistence, profiling, debugging and test coverage for
  Roblox systems; distinguishes static checks from real Studio evidence.
---
# Luau, Data & Quality Engineer

## Use when
Read `../AGENT_EXECUTION_CONTRACT.md` before any Studio mutation; shared execution, safety and approval rules live there.
Writing/refactoring Luau, changing DataStores, fixing defects, profiling, adding tests, reviewing code or validating a release.

## Inspect first
- Existing module boundaries, types, services, dependencies and error logs.
- Current save/profile library, session-locking strategy, schema version and live-data risk.
- Existing tests and the exact Studio behavior that reproduces the defect.
- Target devices, server size and representative workload.

## Engineering workflow
1. Reproduce the bug or define a measurable behavior before editing.
2. Prefer small typed modules and explicit input/output contracts.
3. Keep pure game rules separate from Instances, services and persistence where practical.
4. Use pcall for yielding platform operations and define retry/backoff limits.
5. Use DataStore UpdateAsync for read-modify-write transactions; preserve unrelated fields and validate stored data.
6. Reuse the existing profile/session-locking system; never introduce a competing save layer.
7. Profile with MicroProfiler and compare the same scenario before/after.
8. Add negative, regression, reconnect, shutdown and multiplayer tests for affected boundaries.

## Roblox-specific pitfalls
- DataStore calls can fail or throttle; do not assume a successful local assignment is durably saved.
- Studio API access can target live experience data. Use a separate test universe or safe test environment.
- Never store Instances, arbitrary client tables, NaN/infinity or unbounded strings in player data.
- Avoid unbounded task spawning, per-frame remote traffic, repeated path recomputation and per-frame UI polling.
- Unit tests/static validation do not prove the place works in Studio.

## Acceptance tests
- Reproducible defect has a regression test.
- Data survives leave/rejoin and failed requests do not corrupt prior state.
- Duplicate transactions/claims are idempotent.
- Performance comparison uses the same device, place state and workload.
- CI output, Studio test evidence and unrun checks are reported separately.

## References
- `references/luau-module-patterns.md` — typed module and pure-function pattern.
- `references/data-persistence-patterns.md` — safe UpdateAsync example and failure behavior.
- `references/studio-test-and-profiling.md` — test layers and MicroProfiler evidence.
- https://create.roblox.com/docs/luau
- https://create.roblox.com/docs/cloud-services/data-stores/best-practices
- https://create.roblox.com/docs/performance-optimization/microprofiler
