# Rollback and Recovery Protocol

## Before a risky change
Record baseline behavior, exact affected paths, existing source/version, data schema, remote contracts and a restoration procedure. Prefer additive feature flags or isolated modules over replacing working systems.

## Rollback triggers
- Existing feature/regression failure.
- Data loss, duplicate rewards or ambiguous purchase receipt handling.
- Exploit/security regression.
- Performance regression beyond the agreed guardrail.
- Unexpected changes outside approved scope.
- Unexplained test failure that cannot be repaired safely.

## Recovery
1. Stop further writes and do not publish.
2. Preserve logs, screenshots and the failing version.
3. Restore changed source/assets from checkpoint or revert the scoped commit.
4. Verify persistence and core loops.
5. Re-run the relevant regression matrix.
6. Document the failure and next safe action.

Do not attempt to repair destructive live-data issues by resetting or bulk-writing player records. Escalate and preserve evidence. Saving a place version is not publishing it.
