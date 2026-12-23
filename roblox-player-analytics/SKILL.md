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

## Analytics instrumentation schema and platform constraints

Design a compact, stable event schema before adding logging:

- Keep event names low-cardinality and stable. For example, prefer one UpgradePurchased event plus fields for UpgradeType/Zone/PlayerSegment rather than a new event name for every product, map or level.
- Current Roblox custom-event guidance allows up to 100 unique custom event names. Use up to three custom fields for economy, funnel and custom events; combined distinct field-value combinations have a documented limit. Re-open the event-types/custom-fields docs before implementation because limits can change.
- Custom event names, field values and item SKUs are schema, not arbitrary debug text. Do not include UserId, email, raw chat, IP, display name or sensitive player content in custom fields.
- Define a versioning/deprecation plan for event names and fields. Never rename an event mid-experiment without documenting the measurement discontinuity.
- Track actual completed actions/outcomes. Do not log a purchase sink when the player merely opens a prompt, a reward source when a claim is rejected, or a quest completion when the server has not committed it.
- Use AnalyticsService from server code in published experiences. Studio/local test calls do not populate published dashboards; use test doubles/local logs and verify the published View Events tool after authorized release.
- Respect the global AnalyticsService request-rate limit. Batch meaningful repeated actions where supported (for example a batch count for repeated kills) instead of one telemetry request for every frame or particle.
- For recurring funnels, use funnelSessionId to distinguish separate attempts. A one-time funnel may not need one. Item upgrade journeys can use a stable player/item journey key; store sessions can use a GUID per open/checkout attempt. Current Analytics documentation retains only the ten most recent unique funnelSessionId values per user per funnel.
- A funnel should describe ordered actions/achievements, not every UI impression. Use the same cohort definition and funnel window when comparing completion rates.

## Experiment configuration and decision protocol

- Use Roblox Experiments for causal tests where the platform supports the change and the experience has approved data. In-experience experiments use Experience Configs; matchmaking experiments use custom matchmaking configurations and have separate constraints.
- Define one control and no more than two variants; set rollout, target audience, primary metric, guardrails and planned duration before scheduling. Roblox currently documents experiment durations of 14–60 days; re-check current limits when configuring.
- Check minimum detectable effect and expected sample before launch. A low-volume game may not produce a conclusive result in the permitted window. Do not announce a winner because one chart temporarily moves.
- Experiments can track default metrics and up to three custom metrics defined from existing custom/economy/funnel events. Instrument and verify required events before creating the experiment; newly added events may need up to 24 hours to appear.
- Fetch per-player config snapshots through the supported ConfigService API when the feature is conditional/experimental; do not assume every player in a server receives the same config value. Keep a safe control/default value if config retrieval fails.
- Experience Config edits are staged before publishing; staged values are available for team Studio testing, not live players. Publishing may roll values out quickly or gradually; record the change message and effective rollout window.
- Separate assignment from exposure: an assigned player is not necessarily shown the feature or reaches the feature. Where possible, instrument actual exposure and analyze exposed users with the correct intention-to-treat/eligible cohort policy defined before launch.
- Define early-harm guardrails. Roblox currently updates playtime, payer conversion and ARPU more frequently during the first day of an experiment than longer-term retention metrics; use the documented cadence and do not stop early on a noisy favorable movement.
- A before/after observational comparison is not equivalent to a randomized experiment. Keep concurrent releases, traffic source mix, seasonality, platform and eligibility changes in the interpretation.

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
- [Event types and tracking limitations](https://create.roblox.com/docs/production/analytics/event-types)
- [Custom fields](https://create.roblox.com/docs/production/analytics/custom-fields)
- [Experience configs](https://create.roblox.com/docs/production/configs)

- [Analytics overview](https://create.roblox.com/docs/production/analytics)
- [Get started with analytics](https://create.roblox.com/docs/production/analytics/get-started)
- [Funnels](https://create.roblox.com/docs/production/analytics/funnel-events)
- [Custom events](https://create.roblox.com/docs/production/analytics/custom-events)
- [Economy events](https://create.roblox.com/docs/production/analytics/economy-events)
- [Retention](https://create.roblox.com/docs/production/analytics/retention)
- [Experiments](https://create.roblox.com/docs/production/experiments)

## Research and platform baseline

The current Creator Hub documents the event-name/field limits and published-server-only event sending in [Event types](https://create.roblox.com/docs/production/analytics/event-types), recurring-funnel behavior in [Funnel events](https://create.roblox.com/docs/production/analytics/funnel-events), and experiment rollout, duration, variants and metric cadence in [Experiments](https://create.roblox.com/docs/production/experiments). Experience Configs have staged/published states and per-player snapshots; re-check the current [ConfigService](https://create.roblox.com/docs/production/configs) contract before writing code.

Use [research library](../research/README.md) and [specialist research matrix](../research/SKILL-RESEARCH-MATRIX.md). Research suggests testable hypotheses; actual authorized game data decides. State source, extraction time, cohort and limitations.

## Execution contract

Before a Studio edit, read `../AGENT_EXECUTION_CONTRACT.md`. Analytics inspection alone does not implement a game change. Route approved changes to the Builder, make actual edits through supported tools, verify them and keep release/measurement claims separate.

## How we work

Every change follows: **Baseline → Generate → Inspect → Critique → Patch → Verify**.
- **Baseline:** inspect the actual place, scripts/instances, behavior and console output before editing.
- **Generate:** smallest reversible change addressing the verified problem.
- **Inspect:** read back changed source/hierarchy; check duplicates, invalid references, unsafe ownership, cleanup gaps.
- **Critique:** separate observation, research, hypothesis, unknown. Flag security, performance, accessibility defects.
- **Patch:** repair only the observed defect; preserve architecture, budget and player data.
- **Verify:** rerun normal, invalid, interruption, rejoin/respawn and device/performance cases where relevant.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-player-analytics`, found the exact failing path and verified the repair with evidence."
- **Incorrect:** "This should improve the feature" without inspection, test evidence or a Studio change.
- **Correct:** client requests an allowlisted action; server owns the consequential outcome.
- **Incorrect:** client calculates damage, currency, rewards, purchases or match outcomes.

### Failure recovery
- Studio/capability unavailable → mark **BLOCKED** with exact paths and missing capability.
- Baseline unknown → capture it instead of inventing measurements.
- Three failed repair passes → stop; report the remaining defect and next safe action.

### Minimum evidence
Completion report: target place, inspected paths, exact changes, validation, playtest evidence, unrun checks,
data/purchase/security impact, save/publish state and remaining risks. Repository validation ≠ live Studio change.

## Subskill: Funnel & Cohort â€” roblox-player-analytics subskill

## Parent skill
roblox-player-analytics

## Mission
Onboarding funnels and player cohorts segmented by behavior.

## When to load
When understanding where players drop off is the priority.

## Relationship to parent
This is a focused sub-specialization of **roblox-player-analytics**. Load it only when the task falls squarely within the focus above; otherwise load the parent skill and let it route deeper.

## Closed-loop implementation loop
Follow the parent skill's six-step evidence loop: **Baseline â†’ Generate â†’ Inspect â†’ Critique â†’ Patch â†’ Verify**. Every change in this subskill must be inspected, tested and reported with exact paths and evidence.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-player-analytics` and this `funnel-cohort` focus, then verified the change with evidence."
- **Incorrect:** Making a subskill change without inspecting the parent place or recording test results.

### Failure recovery
- If Studio or a capability is unavailable, mark the change **BLOCKED** with exact paths and the missing capability.
- If the baseline is unknown, capture it instead of inventing measurements.
- After three failed repair passes, stop and report the remaining defect and next safe action.

## Execution contract
Read root `../AGENT_EXECUTION_CONTRACT.md` before any Studio mutation. Discover active tools, inspect the exact source, make scoped reversible edits, read back changes, test, save a checkpoint and report evidence. No live destructive migration, publishing or policy bypass without explicit approval.

## Server authority
Server owns damage, currency, XP, inventory, ownership, progression, rewards, trades and purchase grants. Clients request intent and render presentation; they do not decide outcomes.

## Subskill: Metric & Experiment Tracking â€” roblox-player-analytics subskill

## Parent skill
roblox-player-analytics

## Mission
Event definitions, experiment design and result interpretation.

## When to load
When product decisions need data-backed evidence.

## Relationship to parent
This is a focused sub-specialization of **roblox-player-analytics**. Load it only when the task falls squarely within the focus above; otherwise load the parent skill and let it route deeper.

## Closed-loop implementation loop
Follow the parent skill's six-step evidence loop: **Baseline â†’ Generate â†’ Inspect â†’ Critique â†’ Patch â†’ Verify**. Every change in this subskill must be inspected, tested and reported with exact paths and evidence.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-player-analytics` and this `metric-experiment-tracking` focus, then verified the change with evidence."
- **Incorrect:** Making a subskill change without inspecting the parent place or recording test results.

### Failure recovery
- If Studio or a capability is unavailable, mark the change **BLOCKED** with exact paths and the missing capability.
- If the baseline is unknown, capture it instead of inventing measurements.
- After three failed repair passes, stop and report the remaining defect and next safe action.

## Execution contract
Read root `../AGENT_EXECUTION_CONTRACT.md` before any Studio mutation. Discover active tools, inspect the exact source, make scoped reversible edits, read back changes, test, save a checkpoint and report evidence. No live destructive migration, publishing or policy bypass without explicit approval.

## Server authority
Server owns damage, currency, XP, inventory, ownership, progression, rewards, trades and purchase grants. Clients request intent and render presentation; they do not decide outcomes.

