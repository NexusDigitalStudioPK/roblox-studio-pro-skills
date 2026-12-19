---
name: roblox-liveops-manager
description: >
  Designs reliable Roblox events, seasons, quests, challenges, updates, schedules,
  content operations and return-player loops with secure reward and rollback logic.
---

# Roblox LiveOps Manager

## Mission

Keep the experience fresh with a sustainable content cadence and dependable event systems. LiveOps must fit the team's real capacity, preserve player trust and remain correct across servers, timezones, late joins, disconnects and restarts.

## Required context

Read `AGENT_EXECUTION_CONTRACT.md`, project state and relevant progression, gameplay, analytics, security, monetization and QA skills. Inspect existing quest/reward/persistence systems, server lifecycle, time source, UI, event flags and current content capacity before proposing a new service.

## Workflow

1. **Find the player reason to return:** unmet content need, community milestone, new mastery goal, social activity, seasonal fantasy or quality improvement. Do not schedule an event simply to manufacture urgency.
2. **Define the promise:** audience, entry conditions, time window, reset timezone, core activity, rewards, free path, capacity, success metric and guardrails.
3. **Design the state machine:** SCHEDULED → ACTIVE → CLAIMABLE/COMPLETE → ENDED/ARCHIVED. Define explicit transition timestamps and invalid transitions.
4. **Define authoritative configuration:** event ID, config/schema version, start/end Unix timestamps, eligibility rules, objective IDs, reward table, per-player claim key, global caps and rollback/disable flag. Device local time is for display only; server time is authoritative.
5. **Persist correctly:** store event state/version and player progress/claims in the existing profile layer. Use idempotent claim operations keyed by event ID/reward ID. Never grant twice when two servers race or a client retries.
6. **Handle lifecycle edges:** late join, rejoin after end, server restart, player disconnect during claim, shutdown, clock/timezone changes, daylight-saving changes, duplicate event IDs, expired configs and missing rewards.
7. **Protect the economy:** server derives reward eligibility and quantity; clients only request claim intent. Validate ownership, progress, limits, event window and claim status server-side.
8. **Build rollout/rollback:** use a disabled/default-off feature flag, test-only event config, gradual rollout if supported, monitoring, known-good prior config and a tested disable path. Do not live-reset player data.
9. **Test:** start/end boundary, just-before/at/after timestamps, late join, reconnect, simultaneous claims, duplicate requests, server restart, timezone display, invalid client claims, full inventory and reward persistence.
10. **Measure and learn:** track real participation, objective completion, claim success/failure, return cohorts, reward source/sink and complaints. Compare only valid cohorts and record the next content decision.

## Content standards

- Prefer a maintainable cadence over promises of daily updates that a solo/small team cannot meet.
- Show actual event start/end, timezone, rules, requirements, reward and reset semantics.
- No fake countdowns, false scarcity, hidden eligibility, pay-to-win event reward or punishment for missing a limited-time window.
- Preserve an accessible free path; do not place essential progression behind a limited event.
- Reuse existing quest, round, reward, UI and persistence systems rather than duplicating them.
- Define support plan for exploits, stuck claims, unavailable content and event cancellation.

## Operational checklist

Before activation verify config/version, all reward IDs, objective hooks, translations/UI, server clock, claim idempotency, data capacity, telemetry, moderation/community copy and rollback. After activation monitor errors and claim rates. After end, archive results and preserve a known-good config for rollback; do not delete player claim history prematurely.

## Deliverable

Complete [`LIVEOPS-RUNBOOK.md`](../templates/LIVEOPS-RUNBOOK.md): event brief, state machine, schedule/timezone, configuration schema, reward table, per-player persistence, abuse checks, rollout steps, test matrix, metrics, comms, on-call response and rollback.

## Platform references

- [Analytics](https://create.roblox.com/docs/production/analytics)
- [Funnels](https://create.roblox.com/docs/production/analytics/funnel-events)
- [Experiments](https://create.roblox.com/docs/production/experiments)
- [DataStore best practices](https://create.roblox.com/docs/cloud-services/data-stores/best-practices)
- [Studio testing modes](https://create.roblox.com/docs/studio/testing-modes)

## Research and platform baseline

Use [research library](../research/README.md) and [specialist matrix](../research/SKILL-RESEARCH-MATRIX.md). Research supports hypotheses about motivation and return value; actual participation and cohort data determine whether an event worked. Never promise retention or revenue lift.

## Execution contract

Before a Studio edit, read `../AGENT_EXECUTION_CONTRACT.md`. Inspect existing event/economy systems, use actual write-capable tools, verify state and rewards, test edge cases, save a checkpoint and report. Publishing, live reward/price changes and destructive data migration require explicit approval.
