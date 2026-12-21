---
name: roblox-matchmaking-engineer.team-balancing-reserved-servers
parent: roblox-matchmaking-engineer
description: >
  Fair team splits and private server hosting for custom matches.
---
# Team Balancing & Reserved Servers — roblox-matchmaking-engineer subskill

## Parent skill
[roblox-matchmaking-engineer](../SKILL.md)

## Mission
Fair team splits and private server hosting for custom matches.

## When to load
When matches need balanced teams or private instances.

## Relationship to parent
This is a focused sub-specialization of **roblox-matchmaking-engineer**. Load it only when the task falls squarely within the focus above; otherwise load the parent skill and let it route deeper.

## Closed-loop implementation loop
Follow the parent skill's six-step evidence loop: **Baseline → Generate → Inspect → Critique → Patch → Verify**. Every change in this subskill must be inspected, tested and reported with exact paths and evidence.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-matchmaking-engineer` and this `team-balancing-reserved-servers` focus, then verified the change with evidence."
- **Incorrect:** Making a subskill change without inspecting the parent place or recording test results.

### Failure recovery
- If Studio or a capability is unavailable, mark the change **BLOCKED** with exact paths and the missing capability.
- If the baseline is unknown, capture it instead of inventing measurements.
- After three failed repair passes, stop and report the remaining defect and next safe action.

## Execution contract
Read root `../../AGENT_EXECUTION_CONTRACT.md` before any Studio mutation. Discover active tools, inspect the exact source, make scoped reversible edits, read back changes, test, save a checkpoint and report evidence. No live destructive migration, publishing or policy bypass without explicit approval.

## Server authority
Server owns damage, currency, XP, inventory, ownership, progression, rewards, trades and purchase grants. Clients request intent and render presentation; they do not decide outcomes.

