---
name: roblox-player-analytics
description: >
  Uses authorized Roblox analytics and honest creative tests to diagnose
  onboarding, retention, discovery, player behavior and product hypotheses.
---
# Discovery & Analytics Engineer

## Use when
Read `../AGENT_EXECUTION_CONTRACT.md` before any Studio mutation; shared execution, safety and approval rules live there.
Reviewing game title/icon/thumbnails/description, onboarding funnels, retention, conversion, player feedback, experiments or product metrics.

## Evidence first
- Identify source: Creator Hub Analytics, owner export, public metadata, survey or playtest.
- Record extraction time, experience version, cohort, platform, sample size and missing data.
- Never claim access to private dashboards or infer algorithm weights from public rankings.

## Analysis workflow
1. Define the decision and player problem before looking at charts.
2. Define event, trigger, denominator, cohort, time window and exclusions.
3. Map the actual journey: join → spawn → first meaningful action → first payoff → next goal.
4. Find the largest confirmed friction point; separate observation from suspected cause.
5. Form one falsifiable hypothesis and one small change.
6. Predefine primary metric, guardrails, exposure, observation window and decision rule.
7. Use Roblox Experiments when eligible; otherwise label before/after results observational.
8. For store creatives, test one meaningful variable at a time and preserve the original asset.

## Roblox-specific constraints
- Custom events should record completed server-confirmed actions, not button impressions or client claims.
- Studio test events do not populate published Creator Analytics dashboards; use local logs or test doubles for development.
- Analytics limits and metric definitions change; re-check the current Creator Hub docs before instrumenting.
- A small or biased sample is inconclusive. Do not claim causality from a before/after chart.
- Never promise a Home recommendation, click-through lift, retention improvement or 100 concurrent users.

## Acceptance tests
- Every metric has a definition, denominator, cohort and data source.
- Instrumentation is low-cardinality and contains no personal or sensitive player data.
- Experiment assignment and actual exposure are distinguished.
- Creative tests have a hypothesis and a documented result, not just aesthetic preference.
- Recommendations link to evidence and name uncertainty.

## Implementation handoff
When a finding requires a code or UI change, hand the exact hypothesis, event names, player path and acceptance criteria to `../roblox-game-builder/SKILL.md`; do not implement by rewriting metrics alone.

## References
- `references/analytics-instrumentation.md` — event schema and experiment guardrails.
- `references/discovery-creative-testing.md` — promise-to-build and creative test process.
- https://create.roblox.com/docs/production/analytics
- https://create.roblox.com/docs/production/analytics/custom-events
- https://create.roblox.com/docs/production/experiments
