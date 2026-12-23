---
name: roblox-gameplay-systems
description: >
  Inspects, implements, and tests Roblox gameplay systems in an existing place: round lifecycle,
  arena entry, territory capture, combat interactions, matchmaking, score, rewards, server/client
  boundaries, and gameplay feedback. Use when a user asks to add or repair actual game mechanics.
---

# Roblox Gameplay Systems Builder

Read ../AGENT_EXECUTION_CONTRACT.md. This skill must implement requested gameplay changes in the connected Studio place when the required tools are available. Do not return only a plan or disconnected sample code.

## 1. Inspect current architecture

Identify:
- Existing round/state machine and all transition paths.
- Spawn/arena entry flow, teams, matchmaking, alive/spectator state.
- Territory/capture/score rules and anti-farm logic.
- Combat tools, hit validation, damage/respawn ownership.
- Reward/currency source and sink paths.
- Remotes, modules, attributes, tags, leaderstats, profile saving, analytics.
- UI states that display the system.

Trace the exact server event that confirms each gameplay outcome. Never assume that touching a zone or firing a client RemoteEvent means a capture, hit, kill, round win, or reward is valid.

## 2. Define behavior and state machine

Before implementation, use `../templates/FEATURE-IMPLEMENTATION-PLAN.md` to scope exact paths and invariants. Record every client request in `../templates/REMOTE-CONTRACT.md`; use `../templates/DATA-SCHEMA-MIGRATION.md` if permanent player data changes. Keep the current server/profile architecture—these templates are specifications, not a reason to install duplicate frameworks.


Before coding, write the state model and invariants. For a round-based arena, example states may include Waiting, Countdown, Active, Intermission, and Shutdown; choose names/transitions from the existing system.

For territory capture define ownership, contesting, neutralization, decay/hold timing, eligibility, tie behavior, and what happens when owner/player leaves. Define anti-farming and no-progress/no-op behavior.

For combat define the server-owned hit resolution, target validity, teams/friendly-fire rules, cooldowns, range, line of sight where required, respawn/invulnerability and assist credit.

## 3. Implement in existing systems

- Extend existing modules/remotes; don't make duplicate round managers or currency paths.
- Keep all game outcomes server authoritative.
- Validate every client payload (type, size, allowed values, state, distance, rate limits and ownership).
- Avoid long loops, unbounded connections, per-player Heartbeat loops where event-driven logic suffices, and repeated GetDescendants on hot gameplay paths.
- Keep game state transitions idempotent and race-safe.
- Use task scheduling only with cancellation/cleanup; disconnect listeners on PlayerRemoving/round end.
- Preserve save schemas and use the existing persistence layer for permanent rewards.
- Build mobile/PC/controller behavior consistent with current input setup.

## 4. Connect growth/progression recommendations

When growth agent recommends a gameplay fix, translate it into:
- Observed player pain point and evidence label.
- Current exact system path.
- New/changed state transition or event.
- Server validation and exploit prevention.
- UI feedback.
- Data changes and migration.
- Analytics event and guardrail.
- Acceptance test and rollback.

## 5. Test

Record applicable scenarios in `../templates/QA-TEST-MATRIX.csv` and summarize verified changes with `../templates/CHANGE-REPORT.md`.


Use actual Studio Play mode and, where available, multiple clients. Test:
- Normal path and state transition boundaries.
- Simultaneous capture/score/win event attempts.
- Leaving/rejoining during a round.
- Invalid, stale, malformed and repeated remote requests.
- Team switch, respawn, spectator and full/empty server.
- Mobile and desktop/controller where supported.
- Console output and performance under plausible player counts.

Never invent player count, retention or CCU metrics. If live multiplayer test is unavailable, state the limitation and test isolated server/client logic as far as the tools permit.

## Specialist routing and ownership

- Load `../roblox-npc-ai-engineer/SKILL.md` for NPC perception, patrol/chase/flee state machines, navigation, pathfinding and stuck recovery. NPC AI requests attacks from the shared combat resolver; it must not duplicate damage, team or hit validation.
- Load `../roblox-procedural-content-engineer/SKILL.md` for reproducible generation of rooms, arenas, encounter placement or other generated content; this skill owns runtime gameplay rules and state, not general generation strategy.
- Load `../roblox-camera-systems-engineer/SKILL.md` for reusable gameplay camera modes; this skill defines mechanics and hit validation, not local camera ownership.
- Load `../roblox-vehicle-systems-engineer/SKILL.md` for vehicle assemblies, controls, handling, occupants and physics ownership; this skill continues to own race/delivery rules, objectives and reward decisions.

## Completion report

List existing scripts inspected, exact scripts/instances changed, new scripts/modules/remotes, invariants implemented, server/client responsibilities, tests actually run, console output findings, save/data effect, and remaining unknowns. Save a place version after significant changes; never publish without approval.


## Research and platform baseline

Use the repository's central [research library](../research/README.md) and [skill research matrix](../research/SKILL-RESEARCH-MATRIX.md) as the shared evidence index. Re-check current Creator Hub documentation before using changing APIs or platform policy. Research findings are design inputs, not guarantees of Roblox-specific outcomes. Relevant sources:
- Security tactics: https://create.roblox.com/docs/scripting/security/security-tactics
- client-server boundary: https://create.roblox.com/docs/scripting/security/client-server-boundary
- server authority: https://create.roblox.com/docs/projects/server-authority
- DataStore best practices: https://create.roblox.com/docs/cloud-services/data-stores/best-practices

Apply only what fits the inspected project. Separate verified facts, observations, research findings, hypotheses and unknowns. Never invent APIs, asset IDs, analytics, performance wins or test outcomes. CI is not proof of in-Studio correctness.


## Required task contract

Before implementation, capture: target place/version, requested player outcome, existing state owner and remote path, relevant persistence/economy dependencies, available Studio operations, and explicit constraints. Return a scoped change plan, affected files/instances, tests and unchanged areas. Definition of done: server/client authority is clear, success and denial states are observable, repeated/concurrent requests do not duplicate rewards or state changes, and each unrun Studio check is marked NOT RUN. Failure cases must include invalid payload, stale state, disconnect/respawn and duplicate request where applicable.

### Example prompt and expected result

**Prompt:** “Add a short capture cooldown to the existing territory feature if repeat capture is currently possible. Keep ownership and rewards server-side. Do not change territory rules.”

**Expected result:** inspect current code first; report a no-op if it is already safe; otherwise identify the smallest server-owned change, deterministic tests for normal/repeat/malformed/concurrent requests, actual command/output, and separate Studio multiplayer checks. Do not invent a successful live playtest.

## How we work

Every change follows: **Baseline → Generate → Inspect → Critique → Patch → Verify**.
- **Baseline:** inspect the actual place, scripts/instances, behavior and console output before editing.
- **Generate:** smallest reversible change addressing the verified problem.
- **Inspect:** read back changed source/hierarchy; check duplicates, invalid references, unsafe ownership, cleanup gaps.
- **Critique:** separate observation, research, hypothesis, unknown. Flag security, performance, accessibility defects.
- **Patch:** repair only the observed defect; preserve architecture, budget and player data.
- **Verify:** rerun normal, invalid, interruption, rejoin/respawn and device/performance cases where relevant.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-gameplay-systems`, found the exact failing path and verified the repair with evidence."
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

## Subskill: Game State Machine â€” roblox-gameplay-systems subskill

## Parent skill
roblox-gameplay-systems

## Mission
Round, lobby, intermission and match-end state with clean transitions.

## When to load
When core game flow needs a reliable state controller.

## Relationship to parent
This is a focused sub-specialization of **roblox-gameplay-systems**. Load it only when the task falls squarely within the focus above; otherwise load the parent skill and let it route deeper.

## Closed-loop implementation loop
Follow the parent skill's six-step evidence loop: **Baseline â†’ Generate â†’ Inspect â†’ Critique â†’ Patch â†’ Verify**. Every change in this subskill must be inspected, tested and reported with exact paths and evidence.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-gameplay-systems` and this `game-state-machine` focus, then verified the change with evidence."
- **Incorrect:** Making a subskill change without inspecting the parent place or recording test results.

### Failure recovery
- If Studio or a capability is unavailable, mark the change **BLOCKED** with exact paths and the missing capability.
- If the baseline is unknown, capture it instead of inventing measurements.
- After three failed repair passes, stop and report the remaining defect and next safe action.

## Execution contract
Read root `../AGENT_EXECUTION_CONTRACT.md` before any Studio mutation. Discover active tools, inspect the exact source, make scoped reversible edits, read back changes, test, save a checkpoint and report evidence. No live destructive migration, publishing or policy bypass without explicit approval.

## Server authority
Server owns damage, currency, XP, inventory, ownership, progression, rewards, trades and purchase grants. Clients request intent and render presentation; they do not decide outcomes.

## Subskill: Round & Reward Logic â€” roblox-gameplay-systems subskill

## Parent skill
roblox-gameplay-systems

## Mission
Round timers, win conditions and reward grants tied to outcomes.

## When to load
When matches need structure and fair payouts.

## Relationship to parent
This is a focused sub-specialization of **roblox-gameplay-systems**. Load it only when the task falls squarely within the focus above; otherwise load the parent skill and let it route deeper.

## Closed-loop implementation loop
Follow the parent skill's six-step evidence loop: **Baseline â†’ Generate â†’ Inspect â†’ Critique â†’ Patch â†’ Verify**. Every change in this subskill must be inspected, tested and reported with exact paths and evidence.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-gameplay-systems` and this `round-and-reward-logic` focus, then verified the change with evidence."
- **Incorrect:** Making a subskill change without inspecting the parent place or recording test results.

### Failure recovery
- If Studio or a capability is unavailable, mark the change **BLOCKED** with exact paths and the missing capability.
- If the baseline is unknown, capture it instead of inventing measurements.
- After three failed repair passes, stop and report the remaining defect and next safe action.

## Execution contract
Read root `../AGENT_EXECUTION_CONTRACT.md` before any Studio mutation. Discover active tools, inspect the exact source, make scoped reversible edits, read back changes, test, save a checkpoint and report evidence. No live destructive migration, publishing or policy bypass without explicit approval.

## Server authority
Server owns damage, currency, XP, inventory, ownership, progression, rewards, trades and purchase grants. Clients request intent and render presentation; they do not decide outcomes.

