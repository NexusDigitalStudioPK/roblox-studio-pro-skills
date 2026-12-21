---
name: roblox-pro-developer.specialist-routing
parent: roblox-pro-developer
description: >
  Route tasks to the right specialist and load the minimum sufficient set.
---
# Specialist Routing — roblox-pro-developer subskill

## Parent skill
[roblox-pro-developer](../SKILL.md)

## Mission
Route tasks to the right specialist and load the minimum sufficient set.

## When to load
When it is unclear which skill should handle a request.

## Relationship to parent
This is a focused sub-specialization of **roblox-pro-developer**. Load it only when the task falls squarely within the focus above; otherwise load the parent skill and let it route deeper.

## Closed-loop implementation loop
Follow the parent skill's six-step evidence loop: **Baseline → Generate → Inspect → Critique → Patch → Verify**. Every change in this subskill must be inspected, tested and reported with exact paths and evidence.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-pro-developer` and this `specialist-routing` focus, then verified the change with evidence."
- **Incorrect:** Making a subskill change without inspecting the parent place or recording test results.

### Failure recovery
- If Studio or a capability is unavailable, mark the change **BLOCKED** with exact paths and the missing capability.
- If the baseline is unknown, capture it instead of inventing measurements.
- After three failed repair passes, stop and report the remaining defect and next safe action.

## Execution contract
Read root `../../AGENT_EXECUTION_CONTRACT.md` before any Studio mutation. Discover active tools, inspect the exact source, make scoped reversible edits, read back changes, test, save a checkpoint and report evidence. No live destructive migration, publishing or policy bypass without explicit approval.

## Server authority
Server owns damage, currency, XP, inventory, ownership, progression, rewards, trades and purchase grants. Clients request intent and render presentation; they do not decide outcomes.

