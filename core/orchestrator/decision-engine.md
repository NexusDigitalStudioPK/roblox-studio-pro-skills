# Decision Engine

## Evidence hierarchy
1. Directly observed behavior in the correct live/test place.
2. Owner-provided Creator Analytics or telemetry with a defined window and denominator.
3. Reproducible test results and logs.
4. Current official Roblox documentation for platform behavior.
5. Reputable research and competitor observations.
6. Hypotheses and generic design patterns.

Label every material claim.

## Decision rules
- If an implementation is unknown, inspect before designing a replacement.
- If a task touches purchases, player data, remotes or destructive edits, require security and QA review.
- If an issue is not measured, design a diagnostic test instead of promising a fix.
- Defer features that add complexity without a clear player benefit.
- Verify current official platform documentation when platform behavior may have changed.
- Mark unavailable tool operations BLOCKED; never simulate success.
- If the sample is small or biased, report directional evidence only.
- Ask before incurring costs.

## Experiment discipline
Define one falsifiable hypothesis, primary metric, guardrails, cohort, practical sample/time window and analysis method before the test. Avoid repeated peeking and claiming a winner from noise. Investigate or roll back if guardrails degrade.

## Stop conditions
Stop and request approval before publishing, spending, deleting/replacing major systems, migrating live data or modifying live monetization configuration.
