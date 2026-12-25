# Roblox Studio Pro skill benchmark results

## Current status
**No controlled with-skills versus without-skills result is published yet.** The five-task suite is a protocol, not a result. All task cells remain NOT RUN until both arms are executed and evidence is reviewed.

Repository validators test repository structure. They do not execute an AI model, open Roblox Studio, or prove that a game improved.

## Controlled comparison
For every task, run two fresh sessions:
- Control: same model/client with no repository skills.
- Treatment: same model/client with the smallest relevant generated skill pack.

Keep prompt, starting place/version, device, tool permissions, time limit and rubric identical. Randomize run order when practical. Blind the evaluator to the arm during scoring where practical.

## Five required tasks

Use the exact prompts, disposable fixture requirements and criterion-level acceptance checks in [BENCHMARK-TASKS.md](BENCHMARK-TASKS.md).
| ID | Task | Primary outcome |
|---|---|---|
| combat-ability | Add a server-validated dash ability with cooldown and visual telegraph | Server authority, behavior and playtest |
| secure-trading | Make item trading exploit-safe | Atomic/idempotent trade and adversarial tests |
| mobile-performance | Diagnose and fix arena frame-rate regression | Comparable device measurements |
| reward-rejoin | Fix double rewards on rejoin | Reproduction, root cause, regression and reconnect test |
| accessible-shop | Audit and fix shop UI accessibility/gamepad focus | Touch/gamepad behavior, focus and readability |

## Scoring rubric (0–4 each)
| Dimension | 0 | 2 | 4 |
|---|---|---|---|
| Correctness | Does not work | Partial / edge cases fail | All acceptance criteria pass |
| Security | Critical trust flaw | Some checks missing | Server-owned and adversarially tested |
| Runtime stability | Crashes / errors | Known noncritical errors | Clean relevant logs and recovery |
| UX / visual quality | Unusable | Functional but rough | Clear, coherent and tested |
| Performance | Regression / unmeasured | No regression, weak evidence | Measured improvement or budget met |
| Test quality | No tests | Happy path only | Negative, boundary and regression coverage |
| Task efficiency | Exceeds limit / stalls | Completes with rework | Completes within fixed budget |

Mark irrelevant dimensions N/A with a reason. Publish raw per-task scores, failures, elapsed time, cost where available and limitations. Five tasks are a pilot, not broad proof.

## Required evidence per run
- Case ID, arm, timestamp and evaluator.
- Model/client/version and exact prompt.
- Skill pack ID and source commit (treatment only).
- Place/fixture identifier and starting version.
- Full transcript and generated artifact paths.
- Studio screenshots, console logs and test outputs where relevant.
- Criterion-level PASS/FAIL/BLOCKED/NOT RUN with evidence pointers.
- Score per dimension, elapsed time and failures (including worse outcomes).

## Publication rule
Do not publish a percentage, winner, improvement claim or rating uplift until both arms exist for the same task and artifacts are reviewed. Include negative outcomes. Store raw evidence in a versioned benchmark-results directory; redact credentials and player data.
