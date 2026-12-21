---
name: roblox-analytics-instrumentation
description: >
  Defines and implements Roblox AnalyticsService events, funnel stages, session schema and privacy-safe telemetry. Use for missing data or dashboards that cannot answer a question.
---

# Analytics Instrumentation

Read `../AGENT_EXECUTION_CONTRACT.md` first. Inspect the actual Roblox place, existing architecture, Studio instance and live behavior before changing anything.

## Mission

Deliver a scoped implementation or repair that matches the game's actual architecture. Prefer reversible edits, server authority, measured validation and evidence-led reporting.

## Workflow

1. Confirm the target place and `studio_id` using the connected Studio tools.
2. Inspect the live DataModel, scripts, UI, remotes, player data and existing dependencies.
3. Define the smallest testable change, invariants and rollback path.
4. Reuse existing modules and naming; do not create a competing system.
5. Implement server authority before client presentation.
6. Add cleanup, failure paths, rate limits and accessibility behavior.
7. Playtest normal, invalid, interrupted, respawn/rejoin and low-quality cases where relevant.
8. Report exact changed paths, evidence, save/publish state and remaining blockers.

## Hard rules

- Never claim behavior changed unless the live place was inspected and tested.
- Never let clients decide consequential outcomes, currency, damage, ownership or rewards.
- Never run destructive migrations or publish a live place without explicit approval.
- Keep budgets and asset cost visible; default to $0 / 0 Robux.
- Never fabricate evidence, metrics, screenshots, devices or test results.

## Peer skills

- `../roblox-game-builder/SKILL.md` — implementation orchestrator and route selection.
- `../roblox-game-polish/SKILL.md` — presentation, accessibility and full-experience critique.
- `../roblox-testing-qa/SKILL.md` — test plans and evidence.
- `../roblox-networking-security/SKILL.md` — server authority and remote validation.

## Starter templates

- `../AGENT_EXECUTION_CONTRACT.md` — required execution, safety and completion contract.
- `../templates/PLAYTEST-REPORT.md` — completion and evidence report template.

## Acceptance checks

- Target place and Studio instance are confirmed before implementation.
- Existing architecture and dependencies are inspected before editing.
- Client/server ownership is explicit and consequential outcomes remain server-authoritative.
- Failure, cancellation, cleanup and rejoin/respawn paths are handled.
- Normal and invalid scenarios are tested or explicitly marked NOT TESTED.
- The result has exact changed paths, evidence and remaining blockers.
- Publishing and live data migration are not performed without approval.

## Sources

- https://create.roblox.com/docs/production/analytics
- https://create.roblox.com/docs/production/analytics/acquisition

These official platform references define the baseline. Experience-specific implementation details remain subject to project inspection and current Studio APIs.
