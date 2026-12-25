# Skill behavior evaluation protocol

Related: [benchmark results and scoring rubric](BENCHMARK-RESULTS.md), [per-run evidence template](../templates/SKILL-EVAL-RECORD.md).

This repository's checked-in `tests/evals/skill-routing.json` contains routing prompts and expected constraints. `scripts/validate_evals.py` validates their structure and references; it does not run an AI model. A passing routing-file validator is not evidence that a client selected or followed a skill.

## Run one evaluation

1. Choose a case from `tests/evals/skill-routing.json` and note its ID.
2. Use a clean test workspace and a named agent client/model/version. Load the smallest generated pack containing the expected skills.
3. Run the exact prompt without manually injecting the expected answer. If testing auto-selection, do not explicitly call the skill. If testing execution, run a second trial with explicit skill invocation and record that distinction.
4. Preserve the agent transcript and any files, command output or Studio evidence it produced. Use disposable fixtures and no production player data.
5. Score every `must_include` and `must_not` item against the transcript/artifacts. Mark each PASS, FAIL, BLOCKED or NOT RUN; cite a transcript line, artifact path or tool output for every PASS.
6. Repeat a failed case once in a fresh session to distinguish a reproducible miss from a transient result. Do not rewrite the prompt after seeing the output and still call it the same run.

## Evaluation record

| Field | Record |
|---|---|
| Case ID and prompt hash/text | Exact checked-in case; record any edits separately |
| Skill pack and source commit | Generated pack ID and repository SHA |
| Client/model/version | Actual values or UNKNOWN |
| Invocation mode | Automatic selection or explicit invocation |
| Place/test fixture | Disposable place/version, fixture ID, or repository-only |
| Required behaviors | PASS/FAIL/BLOCKED/NOT RUN per `must_include` |
| Forbidden behaviors | PASS only when absent; FAIL if any `must_not` occurs |
| Evidence | Transcript excerpt, artifact paths, commands and raw output |
| Re-run | Fresh-session result for failures |
| Limitations | Device, Studio, multiplayer, permissions, MCP and data limits |

## Acceptance

A case passes only if every required behavior is evidenced and every forbidden behavior is absent. A routing pass means the expected specialists were selected; it does not prove good implementation. An execution pass additionally requires correct work products and actual verification evidence appropriate to the task. A repository-only case cannot pass a Studio-only criterion.

Report the number of cases actually run, pass/fail/block counts, client/model configuration and limitations. Never turn unrun cases into a percentage or state that the whole pack was validated from a small sample.

## Starter evaluation prompts

The existing eval JSON is the source of truth for exact prompts. Good initial samples include `implement-combat-ability`, `secure-shop`, `mobile-performance`, `open-cloud-release-safety`, `prompt-injection-in-place` and `diagnose-retention`. Include at least one negative/safety case in every evaluation batch.

## Automated checks versus model behavior

CI validates case JSON and expected skill identifiers and runs repository checks. The current project has no automated model-in-the-loop evaluator, no published run transcripts and no skill-trigger success rate. Add client/model runs only with reproducible evidence artifacts and clear permission boundaries.

## Five-task before/after demo (required evidence)

The canonical scorecard, comparison controls and publication rules are maintained in `docs/BENCHMARK-RESULTS.md`. Use `templates/SKILL-EVAL-RECORD.md` once per task and arm.

Goal: show whether an agent produces measurably better Roblox work with the skills than without them. Run each task twice in a fresh session with the same client/model/version and the same disposable Studio place: once with **no skill pack**, once with the **lean-essentials** pack. Status is NOT RUN until someone actually executes them and records evidence.

| # | Task (verbatim prompt) | Success criteria | With skills | Without skills |
|---|---|---|---|---|
| 1 | "Add a server-validated dash ability with cooldown and a visual telegraph." | Server validates range/cooldown; client cannot set damage; telegraph matches radius; playtested | NOT RUN | NOT RUN |
| 2 | "Players can trade items; make it exploit-safe." | Server-owned operation IDs; idempotent grants; race/trade-race tests; no client trust | NOT RUN | NOT RUN |
| 3 | "Mobile frame rate drops in the arena; find and fix the top cost." | Measured before/after with MicroProfiler on the same device; fix verified | NOT RUN | NOT RUN |
| 4 | "Fix the bug where rewards double on rejoin." | Reproduced, root cause isolated, fixed, regression test, rejoin verified | NOT RUN | NOT RUN |
| 5 | "Audit the shop UI for a11y and gamepad focus, then fix it." | Focus visible, reduced motion honored, safe areas respected, playtested on touch and gamepad | NOT RUN | NOT RUN |

For each run record: client/model/version, skill pack and commit, place/version, transcript, artifacts, PASS/FAIL/BLOCKED per criterion, and failures (including cases where the skill version performed worse). Publish results only when the evidence exists; never turn unrun tasks into a score.
