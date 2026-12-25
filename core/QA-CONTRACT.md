# Shared QA contract

This is the canonical cross-skill verification baseline. Each specialist supplies domain-specific test cases and measurable acceptance criteria.

## Required test layers
1. Static/source checks: syntax, types where supported, forbidden APIs and structural invariants.
2. Unit tests: deterministic functions and state transitions.
3. Integration tests: boundaries between services, remotes, persistence and UI.
4. Runtime playtests: actual behavior in the target Studio place.
5. Multiplayer/device tests: concurrency, latency, reconnect, touch, gamepad and lower-end devices when relevant.

## Evidence labels
- PASS: executed and supported by a retained artifact/log/result.
- FAIL: executed and failed.
- BLOCKED: unavailable due to a named blocker.
- NOT RUN: not executed. Never convert this to PASS or include it in a pass-rate denominator.

A repository test is not a Studio playtest. A screenshot alone is not proof of server correctness. Link each criterion to supporting evidence.

## Regression discipline
- Capture baseline behavior before edits.
- Reproduce reported defects before claiming a fix.
- Test normal path, invalid input, boundaries and relevant concurrency/rejoin paths.
- Read back changed source and inspect runtime output.
- Rerun failed tests after focused repair.
- Report untested devices, multiplayer conditions and Studio-only checks explicitly.
