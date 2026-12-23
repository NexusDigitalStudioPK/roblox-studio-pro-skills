---
name: roblox-progression-builder
description: >
  Designs and implements progression systems in an existing Roblox game: first-session activation,
  core/session loops, upgrades, quests, achievements, mastery, collections, skill ranks, economy
  pacing, unlocks, and prestige. Use whenever the user asks to improve retention or progression
  or asks an agent to add meaningful long-term goals. Works with the growth-intelligence companion
  and Roblox Studio Builder workflow.
---

# Roblox Progression Builder

## Mandatory action rule

This is an implementation skill. When the user asks to add or improve progression, inspect the live Studio project, design the best-fit loops, implement the server/data/UI changes in small phases, and playtest them. Do not stop after producing generic ideas.

Read:
- `../AGENT_EXECUTION_CONTRACT.md`
- `../roblox-growth-intelligence-agent/docs/PROGRESSION-LOOP-PLAYBOOK.md`
- The current game's own save/economy/round/quest scripts.

## Workflow

Execute the following implementation phases in order, preserving the existing project architecture and player data.

## Phase 1 — Inspect the actual game

Use the available Studio MCP read tools to inspect:
- Core gameplay loop and first-session onboarding.
- Existing currencies, earning sources, sinks, XP, levels/ranks, upgrades, loadouts, cosmetics, inventory, quests, achievements, badges, collections, rebirth/prestige, shops, and events.
- Server scripts, modules, RemoteEvents/RemoteFunctions, player attributes/leaderstats, profile/DataStore implementation, client UI, and analytics.
- Save schema, session locks, retry logic, and any existing product receipt handling.

Create an Existing / Missing / Risk matrix. Do not assume the project is a simulator, clicker, or RPG. Do not add duplicate currencies, quest frameworks, remotes, UIs, or save systems.

## Phase 2 — Design the connected player journey

Use `../templates/PROGRESSION-DESIGN.md` to record first-session, session, short-, medium- and long-term goals, exact triggers, rewards and pacing. Use `../templates/MONETIZATION-CATALOG.csv` only when the game already has products or paid entitlements; do not create a shop just because a template exists.


Choose the fewest loops that create a complete experience:

1. **First-minute activation:** understand the fantasy → perform the real core action → receive clear feedback and first payoff → see the next goal.
2. **Core loop:** player action → meaningful decision/challenge → readable feedback → earned progress/reward → new choice or variation.
3. **Session loop:** clear start goal → a few optional milestones → meaningful round/session result → natural stopping point.
4. **Short-term goals:** one-session achievements or small unlocks.
5. **Medium-term goals:** multi-session projects, collection sets, specialization, quest chains, areas, or rank tiers.
6. **Long-term goals:** mastery, difficult fair challenges, full collections, advanced content, or optional prestige.
7. **Identity/social loops:** titles, cosmetics, personal records, teams, cooperative goals, or rivalry only where genre-fit.
8. **Live content:** rotating challenges/events only when maintainable and never punitive for absence.

Every proposed loop must create skill expression, strategy, discovery, player choice, or identity. Reject repetitive chores and stat inflation that merely extend time.

## Phase 3 — Define exact progression data

For every goal/objective define:
- Stable ID and display name.
- Triggering server-validated event.
- Quantity/threshold and progress persistence.
- Prerequisites and alternate paths.
- Reward and why it is proportionate.
- Repeat/reset/expiry policy (including UTC/timezone behavior if timed).
- Idempotency/claim key and duplicate-request behavior.
- UI copy, progress state, and completion feedback.
- Analytics milestone and guardrail.

Prefer data-driven definitions if the current architecture supports them. Keep configuration separate from per-player runtime state. Extend the existing profile system instead of making a parallel one.

## Phase 4 — Economy and balance

Map all sources/sinks and model the time-to-earn from actual reward rates. Compare casual, typical, and highly engaged player scenarios only when the game provides evidence. If data is missing, mark HYPOTHESIS/UNKNOWN; never invent a universal target.

Use the integrated growth skill's optional simulator if Python is actually available (run it from the growth skill folder):
`cd roblox-growth-intelligence-agent && python -m tools.progression_intelligence.cli <actual-config.json> --output reports/progression-simulation.json`

Do not use the synthetic example values as recommendations. Simulator warnings are diagnostic prompts, not automatic price-change instructions.

Every upgrade must have a clear, noticeable effect and a meaningful trade-off. Preserve a viable non-paying path and a satisfying game without Robux.

Before adding or changing remotes, record the request schema and validation in `../templates/REMOTE-CONTRACT.md`. If a save field or profile shape changes, complete `../templates/DATA-SCHEMA-MIGRATION.md` first and reuse the existing profile library.

## Shared transaction ownership

Progression is the orchestrator for player goals and pacing, not a second owner of inventory, quests, persistence, purchases or currency.

- Route quest definitions/progress/reset/claims to ../roblox-quest-systems-designer/SKILL.md.
- Route item ownership, crafting, stack operations, drops and trades to ../roblox-inventory-systems-engineer/SKILL.md.
- Route currency sources/sinks, inflation and repeatable economy simulation to ../roblox-economy-balancer/SKILL.md.
- Route all permanent profile schema/save/lock/recovery work to ../roblox-data-persistence-engineer/SKILL.md.
- Route developer-product/pass/subscription receipts and paid-random-item policy to ../roblox-monetization-engineer/SKILL.md.
- Route cross-domain trust validation and replay/race testing to ../roblox-security-engineer/SKILL.md.

Use one server-domain event contract and one existing player profile owner. Each progress event carries a stable server-generated EventId; processors deduplicate replay. Each reward claim/upgrade/craft grant has a stable OperationId and a durable outcome record. A retry after disconnect, lost response or uncertain save must resolve the existing operation instead of granting again.

Do not assume separate profile, inventory and currency DataStore keys commit atomically. Use the existing transaction/journal service for cross-resource grants or split a compound reward into individually recoverable operations. If the project lacks a safe transaction boundary, do not ship a feature whose correctness depends on it.

## Phase 5 — Implement the server-authoritative pipeline

Use the existing architecture and this conceptual event flow:

Validated gameplay outcome → typed server domain event → prerequisite/progress evaluation → idempotent reward transaction → existing profile save queue → client presentation update → analytics event.

Server owns currency, XP, quest completion, claims, unlocks, purchases, inventory ownership, and prestige. Domain specialists own their respective mutations; Progression Builder defines the player journey and coordinates them without duplicate reward handlers. Clients only display progress and request actions. Validate type, size, permission, distance, timing, state, cooldown, ownership, and rate limits. Never trust client-supplied reward amounts or progression claims.

Do not yield inside a DataStore UpdateAsync transform. Follow the existing persistence library's locking and retry contract. Version schema changes and maintain backwards compatibility. Test retries, rejoin, concurrent claims, player leave, server shutdown, and save failure. Never test destructive migrations against production data.

## Phase 6 — Build the player-facing layer

Use `roblox-cartoon-ui` for quest panels, upgrade cards, progress indicators, reward reveals, and responsive HUD work. Use `roblox-custom-vfx` only for optional feedback effects. The UI may request purchases or claims but must never grant rewards or determine eligibility.

## Phase 7 — Validate and prove

Playtest:
- Fresh profile and returning/legacy profile.
- First-time and repeated milestone claim.
- Rapid duplicate remote requests and simultaneous claims.
- Player leaves or reconnects during a reward.
- Invalid/oversized client payload and unmet prerequisites.
- Mobile and desktop layouts (plus gamepad if supported).
- DataStore failure in a safe test environment.

Record source checks, playtest screenshots, console output, and remaining unknowns. Limit repair loops to three focused passes per issue. Do not claim retention or CCU improvement without measured cohorts.

## Required output

Use `../templates/CHANGE-REPORT.md` for the final evidence report and `../templates/QA-TEST-MATRIX.csv` for test results. A filled design is not proof that the live system was implemented.


Show the current architecture map, selected progression loops and rationale, milestone/reward table, economy sources/sinks, implementation paths changed, save/schema impact, security checks, analytics, playtest results, and rollback path. Then give the user a clear summary of actual completed changes, not a generic roadmap.


## Research and platform baseline

Use the repository's central [research library](../research/README.md) and [skill research matrix](../research/SKILL-RESEARCH-MATRIX.md) as the shared evidence index. Re-check current Creator Hub documentation before using changing APIs or platform policy. Research findings are design inputs, not guarantees of Roblox-specific outcomes. Relevant sources:
- Onboarding: https://create.roblox.com/docs/production/game-design/onboarding
- funnel events: https://create.roblox.com/docs/production/analytics/funnel-events
- DataStore best practices: https://create.roblox.com/docs/cloud-services/data-stores/best-practices
- SDT/game motivation literature is summarized with limitations in ../research/GAME-DESIGN-RESEARCH.md

Apply only what fits the inspected project. Separate verified facts, observations, research findings, hypotheses and unknowns. Never invent APIs, asset IDs, analytics, performance wins or test outcomes. CI is not proof of in-Studio correctness.

## How we work

Every change follows: **Baseline → Generate → Inspect → Critique → Patch → Verify**.
- **Baseline:** inspect the actual place, scripts/instances, behavior and console output before editing.
- **Generate:** smallest reversible change addressing the verified problem.
- **Inspect:** read back changed source/hierarchy; check duplicates, invalid references, unsafe ownership, cleanup gaps.
- **Critique:** separate observation, research, hypothesis, unknown. Flag security, performance, accessibility defects.
- **Patch:** repair only the observed defect; preserve architecture, budget and player data.
- **Verify:** rerun normal, invalid, interruption, rejoin/respawn and device/performance cases where relevant.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-progression-builder`, found the exact failing path and verified the repair with evidence."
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

## Subskill: Core Loops â€” roblox-progression-builder subskill

## Parent skill
roblox-progression-builder

## Mission
The repeatable play loop that drives the core fun and retention.

## When to load
When the game needs a compelling moment-to-moment loop.

## Relationship to parent
This is a focused sub-specialization of **roblox-progression-builder**. Load it only when the task falls squarely within the focus above; otherwise load the parent skill and let it route deeper.

## Closed-loop implementation loop
Follow the parent skill's six-step evidence loop: **Baseline â†’ Generate â†’ Inspect â†’ Critique â†’ Patch â†’ Verify**. Every change in this subskill must be inspected, tested and reported with exact paths and evidence.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-progression-builder` and this `core-loops` focus, then verified the change with evidence."
- **Incorrect:** Making a subskill change without inspecting the parent place or recording test results.

### Failure recovery
- If Studio or a capability is unavailable, mark the change **BLOCKED** with exact paths and the missing capability.
- If the baseline is unknown, capture it instead of inventing measurements.
- After three failed repair passes, stop and report the remaining defect and next safe action.

## Execution contract
Read root `../AGENT_EXECUTION_CONTRACT.md` before any Studio mutation. Discover active tools, inspect the exact source, make scoped reversible edits, read back changes, test, save a checkpoint and report evidence. No live destructive migration, publishing or policy bypass without explicit approval.

## Server authority
Server owns damage, currency, XP, inventory, ownership, progression, rewards, trades and purchase grants. Clients request intent and render presentation; they do not decide outcomes.

## Subskill: Onboarding Quests & Mastery â€” roblox-progression-builder subskill

## Parent skill
roblox-progression-builder

## Mission
First quests, achievement milestones and skill-mastery tracking.

## When to load
When new players need guided progression.

## Relationship to parent
This is a focused sub-specialization of **roblox-progression-builder**. Load it only when the task falls squarely within the focus above; otherwise load the parent skill and let it route deeper.

## Closed-loop implementation loop
Follow the parent skill's six-step evidence loop: **Baseline â†’ Generate â†’ Inspect â†’ Critique â†’ Patch â†’ Verify**. Every change in this subskill must be inspected, tested and reported with exact paths and evidence.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-progression-builder` and this `onboarding-quests-mastery` focus, then verified the change with evidence."
- **Incorrect:** Making a subskill change without inspecting the parent place or recording test results.

### Failure recovery
- If Studio or a capability is unavailable, mark the change **BLOCKED** with exact paths and the missing capability.
- If the baseline is unknown, capture it instead of inventing measurements.
- After three failed repair passes, stop and report the remaining defect and next safe action.

## Execution contract
Read root `../AGENT_EXECUTION_CONTRACT.md` before any Studio mutation. Discover active tools, inspect the exact source, make scoped reversible edits, read back changes, test, save a checkpoint and report evidence. No live destructive migration, publishing or policy bypass without explicit approval.

## Server authority
Server owns damage, currency, XP, inventory, ownership, progression, rewards, trades and purchase grants. Clients request intent and render presentation; they do not decide outcomes.

