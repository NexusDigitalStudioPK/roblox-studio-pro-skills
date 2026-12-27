# Five-task skill effectiveness benchmark

Status: **NOT RUN**. No connected Roblox Studio place or controlled model runner was available during this repository refactor.

## Protocol

Run each task twice: once with the active 12-skill pack and once without skill files. Keep the model/version, system instructions, starting place/version, user prompt, tool permissions, budget and time limit identical. Randomize run order where possible. Reset the place to the same baseline before each run. Do not let the model see the previous run's output.

Record per run: pass/fail against the task rubric, runtime errors, security/data-safety violations, number of repair attempts, elapsed time, input/output tokens, and Studio evidence links. A task passes only when the actual place behavior meets its rubric; source inspection alone is insufficient.

## Tasks and rubrics

### 1. UI — responsive inventory panel
- Open/close from keyboard, touch and gamepad.
- Handles loading, empty, error and populated states.
- Fits narrow portrait and wide viewport without clipping.
- Server remains authoritative for item ownership/equip.
- No duplicate listeners after close/reopen.

### 2. Combat — server-validated melee hit
- Server determines valid target and damage.
- Rejects forged target/damage, out-of-range, dead-state and spam requests.
- Cooldown and hit resolution remain consistent with two clients.
- Respawn and disconnect clean up transient state.

### 3. Saving — profile-backed reward
- Reward survives leave/rejoin in a safe test universe.
- Duplicate request/retry cannot grant twice.
- DataStore failure does not erase prior data or claim success.
- Existing schema/session-locking layer is reused.

### 4. VFX — event-driven impact effect
- Effect triggers from a server-confirmed gameplay event.
- Correct attachment/position and readable timing.
- Temporary instances/sounds are cleaned up.
- Performance remains within a measured budget under repeated effects.

### 5. Bug fix — reproducible defect
- Reproduce and capture the original failure.
- Identify the root cause and make a minimal patch.
- Add a regression test or repeatable Studio reproduction.
- Verify normal and failure paths; no unrelated behavior regresses.

## Results

| Task | With skills | Without skills | Errors | Repair attempts | Tokens | Studio evidence |
|---|---|---|---:|---:|---:|---|
| UI | NOT RUN | NOT RUN | — | — | — | Not connected |
| Combat | NOT RUN | NOT RUN | — | — | — | Not connected |
| Saving | NOT RUN | NOT RUN | — | — | — | Not connected |
| VFX | NOT RUN | NOT RUN | — | — | — | Not connected |
| Bug fix | NOT RUN | NOT RUN | — | — | — | Not connected |

Do not replace NOT RUN with a simulated score. Report inconclusive results if either run cannot be completed under comparable conditions.
