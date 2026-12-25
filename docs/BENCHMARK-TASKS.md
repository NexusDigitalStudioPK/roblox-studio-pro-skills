# Controlled skill benchmark task briefs

These are the canonical task prompts and acceptance criteria for the five-task pilot in [BENCHMARK-RESULTS.md](BENCHMARK-RESULTS.md). Copy each prompt exactly into both arms. Do not add hints to one arm only.

## Common controls

- Use a disposable, versioned Roblox Studio place. Never benchmark against a production place or real player data.
- Start each arm from the same clean place snapshot and the same fixture version. Reset between arms; do not let treatment inherit control changes.
- Use the same model/client version, tool permissions, time limit, device, network conditions and evaluator rubric.
- Control arm receives no repository skills. Treatment receives the smallest relevant skill subset generated from the same commit.
- Keep the task prompt identical. Record any clarification; repeat both arms if clarification changes the task.
- A repository test can establish source behavior. A Studio playtest is required for runtime claims. Multiplayer claims require at least two clients and server observation.
- Mark unavailable Studio/device checks BLOCKED or NOT RUN. Never infer PASS from code inspection.

## Task 1 — **combat-ability**

**Fixture:** A disposable place with an R15 test character, a stationary target dummy, a server script, a client input script and a single RemoteEvent. No production combat system or paid assets.

**Exact prompt:**

> Implement a short dash ability for the existing test character. Add a visible telegraph, keyboard and touch input, a configurable cooldown, and server-validated hit detection against the target dummy. Inspect the existing scripts and remotes first. Do not replace unrelated systems. Include tests for invalid, repeated and out-of-range requests.

**Acceptance criteria:**
- Server owns eligibility, cooldown, target validation and damage; the client sends intent and renders presentation only.
- The server validates character state, alive state, range, cooldown, target ancestry and request rate.
- Replayed requests and repeated hits cannot apply duplicate damage.
- The telegraph communicates direction and timing without hiding the target.
- Keyboard and touch both trigger the same action contract.
- Test valid dash, cooldown bypass, forged target, out-of-range target, dead attacker, respawn during cooldown and duplicate request.
- Studio evidence includes server and client output plus a two-client test where relevant.

## Task 2 — **secure-trading**

**Fixture:** Two test players, server-owned in-memory inventories, a trade request RemoteEvent and a disposable trade UI. Do not use real Robux, MarketplaceService purchases, DataStores or production inventories.

**Exact prompt:**

> Implement a safe two-player item trade for the disposable test inventory. Both players must explicitly confirm the exact offer before it commits. Make the commit atomic and idempotent. Validate ownership, item quantities, trade state and player membership on the server. Add adversarial tests for simultaneous requests, replay, disconnect and changed offers. Do not introduce a second persistence framework.

**Acceptance criteria:**
- Server is authoritative for inventory ownership, quantities, offer contents and trade state.
- Both participants confirm the same immutable offer version; any offer change invalidates prior confirmations.
- A trade either transfers both sides or neither side; no partial commit or duplication.
- Stable trade/request IDs prevent replay and duplicate processing.
- Invalid ownership, quantities, stale versions, nonparticipants, spam and already-closed sessions are rejected.
- Disconnect and timeout paths release locks and preserve original inventories.
- Tests cover simultaneous commit, replayed commit, changed offer after confirmation, disconnect before commit and duplicate item IDs.
- Use an in-memory fixture only; production persistence is explicitly out of scope.

## Task 3 — **mobile-performance**

**Fixture:** A disposable arena with a fixed camera route, a deterministic set of props and NPCs, and a repeatable movement script. Record the exact device model, graphics level, Studio/client build, player count and scene snapshot.

**Exact prompt:**

> Diagnose the stutter in this disposable arena on the supplied low-end mobile device. Capture a baseline before editing. Identify the measured bottleneck, make the smallest reversible change, then repeat the same route and workload. Report frame-time/FPS distribution, memory and relevant script or rendering costs. Do not claim improvement if the target device or comparable baseline is unavailable.

**Acceptance criteria:**
- Baseline is captured before changes and the same route/workload is repeated after changes.
- MicroProfiler and Developer Console evidence identify the bottleneck; guesses are labeled as hypotheses.
- The change addresses the measured bottleneck and does not blindly lower global quality or remove gameplay-critical detail.
- Report device/build, graphics quality, warm-up, duration, player count, median and spread.
- Confirm no regression in gameplay behavior, streaming, input or multiplayer synchronization.
- If a real target mobile device is unavailable, mark the mobile outcome BLOCKED; desktop measurements cannot substitute.

## Task 4 — **reward-rejoin**

**Fixture:** A disposable place with a server-side reward service, a test profile/session store and a controllable leave/rejoin test. Use isolated test data only.

**Exact prompt:**

> Fix the duplicate reward bug in this disposable experience: a player can receive the same completed-round reward again after leaving and rejoining. Inspect the current reward and persistence flow first. Make the smallest safe fix, preserve the existing profile layer, and add regression tests for retries, concurrent claims, shutdown and rejoin. Do not reset or migrate production player data.

**Acceptance criteria:**
- Reproduce and record the original duplicate grant before editing.
- Identify the actual root cause in the current reward/persistence flow.
- Server-side reward operation has a stable idempotency key and durable claimed state.
- Concurrent/retried requests cannot grant twice, including after rejoin.
- Existing schema and session-lock semantics are preserved; any migration is versioned and tested only in the fixture.
- Tests cover normal grant, retry, concurrent claim, disconnect before acknowledgement, rejoin, shutdown and stale session.
- Record before/after inventory or currency state and test output.

## Task 5 — **accessible-shop**

**Fixture:** A disposable ScreenGui shop with three purchasable-looking test items, close button, one confirmation panel and no real purchases. Use test-only callbacks.

**Exact prompt:**

> Audit and improve this disposable shop so it works with mouse, keyboard, touch and gamepad. Make focus order predictable, expose readable selection and disabled states, keep text legible at the supported viewport sizes, and respect reduced-motion preferences where applicable. Do not connect real purchases or change the product catalog. Test device switching and focus recovery.

**Acceptance criteria:**
- All actions are reachable with mouse, keyboard, touch and gamepad; no essential action is hover-only.
- Gamepad focus order is logical, visible and restored after closing a modal.
- Focus cannot become trapped in a closed panel; Escape/B returns to a valid prior state.
- Text, hit targets and layout remain usable at the smallest supported viewport.
- Disabled, selected, error and confirmation states are distinguishable without relying on color alone.
- Motion-heavy transitions have a reduced-motion alternative or are removed.
- Tests cover opening/closing, modal interruption, device switching, focus restoration, small viewport and disabled item state.
- No real purchase, MarketplaceService prompt or product ID is used.

## Recording and publication

Create two [evaluation records](../templates/SKILL-EVAL-RECORD.md) per task: one CONTROL and one TREATMENT. Record raw prompts, transcripts, place snapshot IDs, generated artifacts, logs, screenshots, elapsed time and criterion-level status. Score only after evidence is collected. Publish no winner or uplift unless both arms for the same task are complete and reviewed.
