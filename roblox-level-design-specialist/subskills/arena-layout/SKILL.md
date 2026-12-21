---
name: roblox-level-design-specialist.arena-layout
parent: roblox-level-design-specialist
description: >
  Combat or objective arenas with sightlines, cover and flow.
---
# Arena Layout — roblox-level-design-specialist subskill

## Parent skill
[roblox-level-design-specialist](../SKILL.md)

## Mission
Combat or objective arenas with sightlines, cover and flow.

## When to load
When PvP or objective spaces need deliberate geometry.

## Relationship to parent
This is a focused sub-specialization of **roblox-level-design-specialist**. Load it only when the task falls squarely within the focus above; otherwise load the parent skill and let it route deeper.

## Closed-loop implementation loop
Follow the parent skill's six-step evidence loop: **Baseline → Generate → Inspect → Critique → Patch → Verify**. Every change in this subskill must be inspected, tested and reported with exact paths and evidence.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-level-design-specialist` and this `arena-layout` focus, then verified the change with evidence."
- **Incorrect:** Making a subskill change without inspecting the parent place or recording test results.

### Failure recovery
- If Studio or a capability is unavailable, mark the change **BLOCKED** with exact paths and the missing capability.
- If the baseline is unknown, capture it instead of inventing measurements.
- After three failed repair passes, stop and report the remaining defect and next safe action.

## Execution contract
Read root `../../AGENT_EXECUTION_CONTRACT.md` before any Studio mutation. Discover active tools, inspect the exact source, make scoped reversible edits, read back changes, test, save a checkpoint and report evidence. No live destructive migration, publishing or policy bypass without explicit approval.

## Server authority
Server owns damage, currency, XP, inventory, ownership, progression, rewards, trades and purchase grants. Clients request intent and render presentation; they do not decide outcomes.

