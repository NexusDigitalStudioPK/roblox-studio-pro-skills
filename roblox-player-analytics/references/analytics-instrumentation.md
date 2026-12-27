# Analytics instrumentation

Define an event before adding it:
- Stable event name and version.
- Exact server-confirmed trigger.
- Event properties with bounded, low-cardinality values.
- Cohort, denominator, timezone and observation window.
- Privacy review and retention purpose.

Examples of meaningful events: `FirstObjectiveCompleted`, `UpgradePurchased`, `RoundCompleted`. Do not log button hover, client-claimed wins or raw chat as business outcomes.

Use server-side AnalyticsService APIs in published experiences. Studio/local tests should use local logs or test doubles; they do not prove published dashboards are populated. Re-check current event and custom-field limits before implementation.

For experiments, predefine one primary metric, guardrails, exposure definition and decision rule. If sample size or observation time is inadequate, report INCONCLUSIVE.

References:
- https://create.roblox.com/docs/production/analytics/custom-events
- https://create.roblox.com/docs/production/analytics/custom-fields
- https://create.roblox.com/docs/production/experiments
