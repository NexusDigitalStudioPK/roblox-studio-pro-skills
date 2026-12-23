# Retention & Session Quality Playbook

## Purpose

Diagnose why players do or do not return, then improve the experience without manufacturing grind. Retention is an outcome of value, clarity, reliability and fit—not a mechanic to force players to stay.

## 1. Establish the cohort

For every analysis, record:
- Acquisition source and campaign/organic context where available.
- First-play date range, timezone and cohort definition.
- Platform/device, geography where valid, new vs returning status.
- Metric name and current Creator Analytics definition.
- Sample size, missingness, privacy limitations and data freshness.

Keep all-source health separate from source-specific cohorts such as Roblox recommendation traffic. Do not compare different definitions or windows as if identical.

## 2. Diagnose the journey

Map observable steps:
1. Experience page impression → visit.
2. Join → character/control readiness.
3. First objective understood.
4. First meaningful action.
5. First reward/feedback.
6. First progression choice.
7. Session end / next-session intent.
8. Return session.

For each step, ask: is the event measured correctly, is the action understandable, is the wait too long, does the player have agency, and does the game work on their device?

## 3. Common symptom-to-investigation map

| Symptom | Investigate | Avoid |
|---|---|---|
| Many joins, few first actions | Loading, spawn, controls, objective clarity | Adding more tutorial text |
| Tutorial completion weak | Step friction, input parity, skip/retry, device cohorts | Assuming one device explains all users |
| First session ends after reward | No next meaningful goal, weak loop variation | Increasing grind or withholding rewards |
| Return is weak | Content freshness, social context, goal continuity, reliability | Spam notifications or streak punishment |
| Long sessions but low satisfaction | AFK time, repetitive tasks, confusion, social pressure | Treating duration as proof of fun |
| One platform cohort struggles | UI/input/performance reproduction on that platform | Global redesign from one aggregate metric |

## 4. Intervention design

Use the smallest change that addresses the measured friction:
- Teach by doing; explain only the next useful action.
- Add a clear next goal after the first success.
- Give players a meaningful choice rather than a larger list of chores.
- Reduce downtime and confusing travel where it does not serve the fantasy.
- Improve recovery after failure and preserve earned progress.
- Add co-op only when it strengthens the core loop.
- Make repeat sessions meaningfully different through mastery, challenge variation or player expression.

Every intervention must define:
- Target cohort and observed friction.
- Expected behavior change (hypothesis).
- Primary metric and guardrails.
- Implementation owner and exact systems touched.
- Minimum observation window and sample caveats.
- Rollback condition.

## 5. Healthy retention principles

- Respect player time; provide natural stopping points.
- Avoid loss-aversion traps, punitive streak resets, artificial wait walls and manipulative scarcity.
- Do not make paid purchases necessary to recover from a deliberately frustrating loop.
- Keep tutorials accessible, skippable where safe and compatible with mobile/controller.
- Protect new-player fairness when matchmaking or progression is involved.

## 6. Validation

Compare valid cohorts and periods. Check for seasonality, updates, acquisition mix, outages and device changes. A positive aggregate shift can hide a harmed subgroup. Review qualitative feedback and actual playtest recordings where consent and policy allow.

Do not claim causation from a before/after comparison without controlling for other changes. Label results as observed association, directional signal or stronger experiment evidence.

## 7. Agent report

Include cohort table, funnel map, evidence confidence, leading friction, proposed change, metric/guardrails, implementation handoff, test plan and rollback. If data is absent, state the exact instrumentation or export required instead of inventing values.

## Official starting points

- Creator Analytics: https://create.roblox.com/docs/production/analytics
- AnalyticsService: https://create.roblox.com/docs/reference/engine/classes/AnalyticsService
