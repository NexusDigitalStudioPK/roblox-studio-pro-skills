---
name: roblox-testing-qa
description: >
  Plans and runs Roblox QA: pure-module unit tests, Studio Play and Run modes,
  multiplayer client/server matrices, device and input coverage, console-log
  checks, regression records and evidence-based release gates. Use when a
  change needs proof before shipping, or a bug needs a minimal reproduction.
---

# Roblox Testing & QA

Read `../AGENT_EXECUTION_CONTRACT.md` first. A test that was not run is not evidence; record it as NOT TESTED.

## Build the test plan from the change

1. Read the diff or requested feature and list observable behaviors, invariants and failure paths.
2. Classify each check:
   - **Pure logic** (math, parsing, config, economy formulas): unit-test in Luau without `game` services where possible.
   - **Integration** (services, remotes, DataStore boundaries): Studio Play mode with server and client output visible.
   - **Multiplayer** (replication, hit validation, races): two or more Studio clients.
   - **Device** (touch, gamepad): emulation plus a real device when available.
   - **Performance**: measure before and after; see `../roblox-performance-optimization/SKILL.md`.
3. For a bug, write the smallest reproduction first: place, instance path, input sequence, expected vs actual.

## Test modes and what each proves

| Mode | Proves | Does not prove |
|---|---|---|
| Run (F8) | Server logic, no player | Client UI, input, replication |
| Play (F5) | Server + local client | Multiplayer races, lag |
| Multi-client | Replication, authority, race conditions | Real network latency |
| Device emulation | Layout at given viewport | Real touch hardware behavior |

Roblox's built-in test tooling is Studio-only; community frameworks such as TestEZ are free but are not bundled here. Do not claim a framework is installed unless it is in the place.

## Minimal pure-Luau assertion harness

Use this when the project has no test framework. Keep it in a ModuleScript and run it from a server Script or command bar during development.

```lua
-- ReplicatedStorage/Modules/TestHarness (example)
local Harness = {}
local failures = 0
local passed = 0

function Harness.equal(actual: any, expected: any, label: string)
	if actual == expected then
		passed += 1
	else
		failures += 1
		warn(("[FAIL] %s: expected %s, got %s"):format(tostring(label), tostring(expected), tostring(actual)))
	end
end

function Harness.throws(fn: () -> (), label: string)
	local ok = pcall(fn)
	if ok then
		failures += 1
		warn(("[FAIL] %s: expected an error"):format(label))
	else
		passed += 1
	end
end

function Harness.summary(): (number, number)
	print(("[TESTS] passed=%d failed=%d"):format(passed, failures))
	return passed, failures
end

return Harness
```

## Evidence to capture

- Exact place version or commit under test.
- Test matrix with device, scenario, expected, observed and screenshot/video reference.
- Server and client console output (warnings and errors included).
- Performance numbers with method and sample size if performance is claimed.
- Data safety: test universe, never production DataStores for destructive cases.
- What was NOT tested and why.

## Regression discipline

- Every fixed bug gets a repeatable reproduction or test recorded in the completion report.
- Re-run the affected suite after each repair pass; limit automatic repair cycles to three focused passes.
- Do not "fix" a test by weakening its assertion unless the expected behavior genuinely changed, and say so explicitly.

## Acceptance checks

- The test plan covers happy path, invalid input, permission/state rejection, interruption and cleanup.
- Multiplayer and device scenarios are either executed or explicitly marked NOT TESTED.
- Console output is inspected, and remaining warnings are reported.
- No production player data is touched by destructive tests.
- The completion report separates verified results from assumptions.

## Peer skills

- `../roblox-networking-security/SKILL.md` — routed specialist dependency.
- `../roblox-performance-optimization/SKILL.md` — routed specialist dependency.
- `../roblox-publishing-release/SKILL.md` — routed specialist dependency.

## Starter templates

- `../scripts/TestHarness.luau` — dependency-free Luau assertions and test summary.

## Sources

- Roblox Studio documentation: https://create.roblox.com/docs/studio
- Roblox scripting documentation: https://create.roblox.com/docs/scripting
