# Rollback and Recovery Protocol

## Before a risky change

1. Confirm the correct place and record its place ID and Studio instance ID.
2. Save a local place copy through **File → Save to File** (use a unique dated filename).
3. In Studio, create a named checkpoint with **File → Save to Roblox with Notes**. A saved version is not a published release.
4. If the project is source-controlled, commit the known-good Rojo/source tree and record the commit SHA.
5. Record baseline screenshots, console output, exact affected paths, data schema, remote contracts and current version.
6. Prefer additive modules/feature flags over replacement. Define the restore operation before editing.

Current Roblox Version History reference: https://create.roblox.com/docs/projects/version-history

## Rollback triggers
- Existing feature/regression failure.
- Data loss, duplicate rewards or ambiguous purchase receipt handling.
- Exploit/security regression.
- Performance regression beyond the agreed guardrail.
- Unexpected changes outside approved scope.
- Unexplained test failure that cannot be repaired safely.

## Repository rollback
1. Stop further edits.
2. Preserve the failing commit, logs and screenshots.
3. Use a revert commit for an isolated source change, or restore only the affected files from the recorded checkpoint.
4. Re-run repository checks and inspect the diff before pushing.
5. Do not rewrite shared history or force-push published release tags.

## Roblox place rollback
1. Stop further mutations and do not publish.
2. Open **Window → Version History** in Studio or the target place's Version History in Creator Dashboard.
3. Find the checkpoint by its version note/date and open a local copy first.
4. Inspect the restored copy and confirm it is the correct place/version.
5. To restore the selected checkpoint to the target place, use **File → Save to Roblox As** and select the intended game/place, or use Creator Dashboard's Restore action. Roblox creates a new place version; it does not automatically publish that version.
6. Re-run relevant validation and regression tests.
7. Publishing the restored version to players is a separate live release and requires explicit user approval.

## Data safety
Do not attempt to repair destructive live-data issues by resetting or bulk-writing player records. Preserve evidence, use a safe test environment and escalate for an approved recovery plan. Place rollback does not restore DataStore player records.
