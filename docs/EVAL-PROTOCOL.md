# Skill behavior evaluation protocol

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

## Five-task before/after benchmark

The active benchmark specification is [LEAN-PACK-EVALUATION.md](LEAN-PACK-EVALUATION.md). It replaces the earlier draft task list with the requested five Studio tasks:

1. Responsive UI.
2. Server-authoritative combat.
3. Safe persistence and rejoin.
4. Event-driven VFX and cleanup.
5. Reproducible bug fix with regression evidence.

Each task must be run once with the active skills and once without them, using the same model/version, starting place/version, prompt, tool permissions and budget. Record pass/fail, errors, repair attempts, tokens and Studio evidence.

**Current status: NOT RUN.** No connected Studio test place or controlled model runner was available during this refactor. Do not report a score or claim that skills improve game output until both conditions have been executed comparably.
