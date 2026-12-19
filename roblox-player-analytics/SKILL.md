---
name: roblox-player-analytics
description: >
  Defines and interprets Roblox engagement, onboarding, progression, retention,
  economy and experiment metrics using authorized, correctly scoped evidence.
---

# Roblox Player Analytics Specialist

## Mission

Translate reliable player evidence into one prioritized player-experience question and a measurable next test. Analytics should help players understand and enjoy the game, not rationalize dark patterns or speculative growth claims.

## Access and data provenance

First identify what data is genuinely available: Creator Hub Analytics permission, owner-provided export, approved in-game event data, public metadata or qualitative playtest notes. Do not claim access to another owner's private dashboard. Label the source and extraction time; public experience stats are not Creator Analytics.

## Workflow

1. State the decision to make, target player segment and player problem.
2. Define metric/event name, trigger, unit, denominator, cohort, time window, timezone, exclusions and expected direction **before** inspecting results.
3. Map the relevant journey (for example join → spawn → first goal → first action → reward → first progression choice → return).
4. Identify the largest confirmed drop-off or imbalance; separate it from suspected causes.
5. Segment only when acquisition source, platform, version, audience and observation window are comparable. Report cohort sizes and data delays.
6. Form one falsifiable hypothesis and one small intervention.
7. Choose a primary metric, guardrails, population, exposure definition, minimum observation window and decision rule before launch.
8. Use Roblox Experiments/experience configs when available and authorized. Otherwise label the evaluation observational and avoid causal wording.
9. Analyze after exposure and data latency requirements are met; account for novelty, seasonality, acquisition mix and concurrent updates.
10. Hand off the smallest implementation to Builder + relevant gameplay/progression/UI specialist, then track the same metrics after release.

## Metric dictionary

Use current Creator Hub definitions for DAU, new users, session time, D1/D7/D30 retention, payer conversion, ARPPU, revenue, acquisition and funnel steps. Define custom game metrics locally; do not quietly substitute a different denominator or time window. For every chart, state cohort start date, version range, period and whether returning users/new users are mixed.

## Roblox event constraints

- Funnel events describe ordered player progress through defined steps. Choose steps that represent real player actions/achievements rather than vague screen impressions.
- Custom events and economy events are sent from the server in published experiences; Roblox documents that they do not populate from client sends or Studio sessions. Therefore use local logs/test doubles for development checks and verify published analytics only after authorized release and data latency.
- Roblox custom events are aggregated daily; charts may take up to 24 hours to populate. Current documentation allows up to 100 custom events. Prefer stable event names and low-cardinality custom fields rather than generating an event name for every item/variant.
- Economy events should represent genuine sources and sinks with correct flow and transaction types. Do not log failed or simulated transactions as actual gains/spends.
- Collect the minimum necessary data. Do not place personal identifiers, raw chat, emails or sensitive player information in event fields or repository files.

## Experiment rules

- State one primary outcome and a short list of guardrails (crash/error rates, first-session completion, fairness, session time, monetization complaints or other game-specific risks).
- Randomize/assign as the platform supports; check actual exposure rather than assuming every assigned player saw the treatment.
- Do not repeatedly peek and stop when a result looks favorable. Predefine the observation window and decision rule.
- Check sample size, uncertainty and segment imbalance. If the available sample is too small or the tool does not expose enough statistics, report INCONCLUSIVE rather than a winner.
- Correlation is not causation. A before/after change is not causal when acquisition, updates, seasonality or player mix also changed.
- Roblox's similar-experience benchmark scorecards are reference context, not a direct signal used by the discovery algorithm. Never reverse-engineer or claim private ranking weights.

## Integrity

Never invent retention, DAU, conversion, revenue, funnel drop-off or causal lift. Do not promise 100 CCU, virality, Home recommendations or a one-week growth target. Never recommend bots, fake visits, click farms or deceptive prompts.

## Deliverable

Complete [`ANALYTICS-METRIC-DICTIONARY.csv`](../templates/ANALYTICS-METRIC-DICTIONARY.csv) and provide source/permission, cohort and window, funnel/cohort findings, segment sizes, evidence labels, hypothesis, primary metric, guardrails, experiment decision rule, implementation handoff and limitations.

## Platform references

- [Analytics overview](https://create.roblox.com/docs/production/analytics)
- [Get started with analytics](https://create.roblox.com/docs/production/analytics/get-started)
- [Funnels](https://create.roblox.com/docs/production/analytics/funnel-events)
- [Custom events](https://create.roblox.com/docs/production/analytics/custom-events)
- [Economy events](https://create.roblox.com/docs/production/analytics/economy-events)
- [Retention](https://create.roblox.com/docs/production/analytics/retention)
- [Experiments](https://create.roblox.com/docs/production/experiments)

## Research and platform baseline

Use [research library](../research/README.md) and [specialist research matrix](../research/SKILL-RESEARCH-MATRIX.md). Research suggests testable hypotheses; actual authorized game data decides. State source, extraction time, cohort and limitations.

## Execution contract

Before a Studio edit, read `../AGENT_EXECUTION_CONTRACT.md`. Analytics inspection alone does not implement a game change. Route approved changes to the Builder, make actual edits through supported tools, verify them and keep release/measurement claims separate.
