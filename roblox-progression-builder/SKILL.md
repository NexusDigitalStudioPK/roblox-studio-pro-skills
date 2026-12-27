---
name: roblox-progression-builder
description: >
  Designs and implements connected Roblox progression, quests, upgrades, economy,
  rewards, monetization and live events without pay-to-win or data-integrity shortcuts.
---
# Progression, Economy & LiveOps Engineer

## Use when
Read `../AGENT_EXECUTION_CONTRACT.md` before any Studio mutation; shared execution, safety and approval rules live there.
Designing first-session activation, core loops, quests, currencies, upgrades, rebirths, achievements, passes, developer products, seasons or timed events.

## Inspect first
- Existing profile schema, currency sources/sinks, inventory, quests, receipt handler and product configuration.
- Current player journey and actual progression rates. If telemetry is absent, label assumptions as hypotheses.
- Current ownership/claim state and whether a reward can be repeated or replayed.

## Design and implementation
1. Map player action → validated server event → state transition → reward → UI feedback.
2. Define stable IDs, prerequisites, thresholds, repeat/reset policy, claim key and schema version.
3. Model sources and sinks; calculate time-to-earn from observed rates, not invented universal targets.
4. Keep progression playable without Robux. Paid items must not silently bypass fairness or policy requirements.
5. Reuse the existing persistence layer; do not add another profile system.
6. Grant rewards only after the server validates the event and commits the claim idempotently.
7. Make timed events use explicit UTC windows and define late join, reset, clock-skew and rollback behavior.
8. Use experiments only when sample size, exposure and decision rules are adequate.

## Roblox-specific pitfalls
- Developer product grants belong in server-side MarketplaceService.ProcessReceipt, not a client purchase-finished event.
- Game pass ownership is not the same flow as a repeatable developer product receipt.
- A daily reward UI timer is not authoritative; the server determines eligibility and reset time.
- Persist claim IDs/state so retries, reconnects and duplicate callbacks cannot grant twice.
- Do not promise retention, revenue, virality or a CCU target from a progression design.

## Acceptance tests
- Server rejects forged reward, currency, quest and upgrade requests.
- Repeated claims and receipt retries grant exactly once.
- Rejoin, server restart, late join and reset-window edges preserve correct state.
- Source/sink model has a reproducible input dataset and documented assumptions.
- Non-paying players retain a viable progression path.
- Event rollback and staged config changes have a tested fallback.

## References
- `references/progression-state-and-rewards.md` — idempotent claim pattern and quest state.
- `references/economy-and-monetization.md` — sources/sinks, ProcessReceipt and fairness.
- https://create.roblox.com/docs/production/monetization/developer-products
- https://create.roblox.com/docs/production/monetization/passes
- https://create.roblox.com/docs/production/game-design/onboarding
