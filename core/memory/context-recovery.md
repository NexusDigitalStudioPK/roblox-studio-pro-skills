# Project Memory and Context Recovery

## Before starting a task
1. Read PROJECT_STATE.md and TASK_QUEUE.md.
2. Confirm the selected game/place matches the current user request.
3. Check the last verified date and evidence source.
4. Treat UNKNOWN, NOT INSPECTED and stale entries as prompts to inspect again.
5. Never infer the target game from a prior project if multiple projects are possible.

## After inspection
Record only stable facts needed for future development: architecture, exact paths, data ownership, remotes, dependencies, known reproducible bugs, tested device coverage and active decisions. Use a short note plus source/date.

## After a task
- Mark only executed work complete.
- Record test status and evidence.
- Update affected system paths and changed behavior.
- Keep remaining blockers and next actions explicit.
- Do not write credentials, raw chat logs, player names, emails, IDs tied to individuals, or other unnecessary personal data.

## Recovery after context loss
Re-read the contract, root instructions, project state, task queue and the relevant skill. Re-inspect the live Studio instance before continuing work that may have changed since the last session. Repository memory is a navigation aid, not a substitute for current inspection.

## Creator preference memory

- Read root `CREATOR_PREFERENCES.md` before choosing visual, UI, VFX, SFX, code-style or workflow defaults.
- Treat only explicitly stated or repeatedly confirmed preferences as stable. Mark one-off requests as task-local unless the owner confirms they are defaults.
- Preserve each preference's source/confidence and last-confirmed date. When unsure, leave the field UNKNOWN rather than guessing.
- Update the file after a clear preference correction or repeated pattern; keep it short and avoid raw chat transcripts.
- Do not store passwords, credentials, private player records, personal identifiers or sensitive personal details.
- The profile informs creative decisions; it does not override the current task, platform constraints, budget or approval gates.
