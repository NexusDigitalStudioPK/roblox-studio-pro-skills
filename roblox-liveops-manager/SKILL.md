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

## Experience Configs and staged event operations

- Prefer Roblox Experience Configs for remotely tunable event flags, start/end windows, reward table version, feature visibility, limits and rollout controls when the existing project uses ConfigService.
- Treat configuration as versioned input, not the event database. Persist player progress, claim state and transaction journals in the existing durable profile/transaction layer; ConfigService does not replace persistence.
- Use ConfigService:GetConfigAsync() for global config snapshots and GetConfigForPlayerAsync(player) for conditional per-player values. Re-open current API signatures and access behavior before implementation.
- Handle config retrieval failure with a safe default: event disabled or prior known-good config, never an unbounded or more generous reward fallback.
- Roblox documents staged config changes for team Studio testing before live publication. Test staged values first, publish with a descriptive change message, and record the actual rollout window. Immediate and gradual publication affect when players receive the new config; don't infer activation from a dashboard save.
- Conditional config rules are evaluated in order; when a player matches multiple rules, the first matching rule applies. Review ordering and default values explicitly.
- Version every event config and reward table. A config version change mid-event must not reset player progress or cause the same claim to be granted twice.
- Maintain an operator kill switch/disable path and a known-good prior configuration. Disabling an event must stop new claims while preserving already committed rewards and claim history.

## Shared reward, progress and analytics ownership

- Load Quest Systems Designer for objective definitions, progress EventIds, period state and claim OperationIds. LiveOps owns event scheduling/coordination, not a parallel quest-progress engine.
- Load Inventory Systems Engineer for item grants, event drops, item claims and any tradeable reward. Never directly add items by editing a client/UI cache or a second inventory store.
- Load Economy Balancer for event currency sources/sinks, bonus multipliers and inflation impact. Do not mint an event-only currency without explicit architecture and accounting.
- Load Data Persistence Engineer for durable event progress, claim records, schema changes and recovery. Use the existing profile owner; do not create a LiveOps DataStore beside it.
- Load Monetization Engineer when event content touches Robux, paid random rewards, passes or developer products; keep policy and receipt handling separate.
- Use stable EventId for event objective signals and OperationId for each grant/claim; retries, multi-server claims and player rejoin must converge to one durable result.
- Log economy/funnel/custom analytics only after the authoritative event/claim succeeds. AnalyticsService is not a source of truth for player state.

## Content standards

- Prefer a maintainable cadence over promises of daily updates that a solo/small team cannot meet.
- Show actual event start/end, timezone, rules, requirements, reward and reset semantics.
- No fake countdowns, false scarcity, hidden eligibility, pay-to-win event reward or punishment for missing a limited-time window.
- Preserve an accessible free path; do not place essential progression behind a limited event.
- Reuse existing quest, round, reward, UI and persistence systems rather than duplicating them.
- Event config is not a player-progress store; keep progress/claims in the existing durable owner.
- A config rollback may stop future event activity, but it must not erase already committed player rewards or claim history.
- Define support plan for exploits, stuck claims, unavailable content and event cancellation.

## Operational checklist

Before activation verify config/version, all reward IDs, objective hooks, translations/UI, server clock, claim idempotency, data capacity, telemetry, moderation/community copy and rollback. After activation monitor errors and claim rates. After end, archive results and preserve a known-good config for rollback; do not delete player claim history prematurely.

## Deliverable

Complete [`LIVEOPS-RUNBOOK.md`](../templates/LIVEOPS-RUNBOOK.md): event brief, state machine, schedule/timezone, configuration schema, reward table, per-player persistence, abuse checks, rollout steps, test matrix, metrics, comms, on-call response and rollback.

## Platform references
- [Experience Configs](https://create.roblox.com/docs/production/configs)

- [Analytics](https://create.roblox.com/docs/production/analytics)
- [Funnels](https://create.roblox.com/docs/production/analytics/funnel-events)
- [Experiments](https://create.roblox.com/docs/production/experiments)
- [DataStore best practices](https://create.roblox.com/docs/cloud-services/data-stores/best-practices)
- [Studio testing modes](https://create.roblox.com/docs/studio/testing-modes)

## Research and platform baseline

Current Experience Configs support global and per-player snapshots, conditional targeting, staged Studio testing, descriptive publication history and gradual/immediate publication. See [ConfigService guidance](https://create.roblox.com/docs/production/configs); verify exact behavior before release. Use `../roblox-quest-systems-designer/SKILL.md`, `../roblox-inventory-systems-engineer/SKILL.md` and `../roblox-economy-balancer/SKILL.md` to preserve one ownership path for event progress and rewards.

Use [research library](../research/README.md) and [specialist matrix](../research/SKILL-RESEARCH-MATRIX.md). Research supports hypotheses about motivation and return value; actual participation and cohort data determine whether an event worked. Never promise retention or revenue lift.

## Execution contract

Before a Studio edit, read `../AGENT_EXECUTION_CONTRACT.md`. Inspect existing event/economy systems, use actual write-capable tools, verify state and rewards, test edge cases, save a checkpoint and report. Publishing, live reward/price changes and destructive data migration require explicit approval.

## How we work

Every change follows: **Baseline → Generate → Inspect → Critique → Patch → Verify**.
- **Baseline:** inspect the actual place, scripts/instances, behavior and console output before editing.
- **Generate:** smallest reversible change addressing the verified problem.
- **Inspect:** read back changed source/hierarchy; check duplicates, invalid references, unsafe ownership, cleanup gaps.
- **Critique:** separate observation, research, hypothesis, unknown. Flag security, performance, accessibility defects.
- **Patch:** repair only the observed defect; preserve architecture, budget and player data.
- **Verify:** rerun normal, invalid, interruption, rejoin/respawn and device/performance cases where relevant.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-liveops-manager`, found the exact failing path and verified the repair with evidence."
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

## Subskill: Live Events â€” roblox-liveops-manager subskill

## Parent skill
roblox-liveops-manager

## Mission
Timed events, rewards and seasonal themes with server-owned state.

## When to load
When running recurring events or seasonal content.

## Relationship to parent
This is a focused sub-specialization of **roblox-liveops-manager**. Load it only when the task falls squarely within the focus above; otherwise load the parent skill and let it route deeper.

## Closed-loop implementation loop
Follow the parent skill's six-step evidence loop: **Baseline â†’ Generate â†’ Inspect â†’ Critique â†’ Patch â†’ Verify**. Every change in this subskill must be inspected, tested and reported with exact paths and evidence.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-liveops-manager` and this `live-events` focus, then verified the change with evidence."
- **Incorrect:** Making a subskill change without inspecting the parent place or recording test results.

### Failure recovery
- If Studio or a capability is unavailable, mark the change **BLOCKED** with exact paths and the missing capability.
- If the baseline is unknown, capture it instead of inventing measurements.
- After three failed repair passes, stop and report the remaining defect and next safe action.

## Execution contract
Read root `../AGENT_EXECUTION_CONTRACT.md` before any Studio mutation. Discover active tools, inspect the exact source, make scoped reversible edits, read back changes, test, save a checkpoint and report evidence. No live destructive migration, publishing or policy bypass without explicit approval.

## Server authority
Server owns damage, currency, XP, inventory, ownership, progression, rewards, trades and purchase grants. Clients request intent and render presentation; they do not decide outcomes.

## Subskill: Season Management â€” roblox-liveops-manager subskill

## Parent skill
roblox-liveops-manager

## Mission
Season passes, rotations and expiry with fair player communication.

## When to load
When the game operates in seasons or battle-pass cycles.

## Relationship to parent
This is a focused sub-specialization of **roblox-liveops-manager**. Load it only when the task falls squarely within the focus above; otherwise load the parent skill and let it route deeper.

## Closed-loop implementation loop
Follow the parent skill's six-step evidence loop: **Baseline â†’ Generate â†’ Inspect â†’ Critique â†’ Patch â†’ Verify**. Every change in this subskill must be inspected, tested and reported with exact paths and evidence.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-liveops-manager` and this `season-management` focus, then verified the change with evidence."
- **Incorrect:** Making a subskill change without inspecting the parent place or recording test results.

### Failure recovery
- If Studio or a capability is unavailable, mark the change **BLOCKED** with exact paths and the missing capability.
- If the baseline is unknown, capture it instead of inventing measurements.
- After three failed repair passes, stop and report the remaining defect and next safe action.

## Execution contract
Read root `../AGENT_EXECUTION_CONTRACT.md` before any Studio mutation. Discover active tools, inspect the exact source, make scoped reversible edits, read back changes, test, save a checkpoint and report evidence. No live destructive migration, publishing or policy bypass without explicit approval.

## Server authority
Server owns damage, currency, XP, inventory, ownership, progression, rewards, trades and purchase grants. Clients request intent and render presentation; they do not decide outcomes.

