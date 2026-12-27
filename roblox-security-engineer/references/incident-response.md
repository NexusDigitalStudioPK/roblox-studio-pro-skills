# Production incident response

1. Preserve logs, timestamps, affected version, reproduction steps and known scope.
2. Classify severity: data integrity, exploit abuse, purchase failure, availability or content safety.
3. Contain using the narrowest reversible control; do not mass-delete data or punish players based on an unverified signal.
4. Protect player data and purchase receipts; never reset live profiles as a debugging shortcut.
5. Reproduce in a safe test environment and identify the exact regression.
6. Prepare rollback/forward fix with owner approval where it changes live experience state.
7. Verify recovery, rejoin behavior, receipt retry and monitoring after remediation.
8. Report what is confirmed, suspected, mitigated, unresolved and not tested.

Do not claim an incident is resolved until the affected path has been re-tested with evidence.
