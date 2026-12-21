---
name: roblox-localization-specialist.locale-adaptation
parent: roblox-localization-specialist
description: >
  Date, number and format adaptation plus right-to-left layout checks.
---
# Locale Adaptation — roblox-localization-specialist subskill

## Parent skill
[roblox-localization-specialist](../SKILL.md)

## Mission
Date, number and format adaptation plus right-to-left layout checks.

## When to load
When text must feel native in each target region.

## Relationship to parent
This is a focused sub-specialization of **roblox-localization-specialist**. Load it only when the task falls squarely within the focus above; otherwise load the parent skill and let it route deeper.

## Closed-loop implementation loop
Follow the parent skill's six-step evidence loop: **Baseline → Generate → Inspect → Critique → Patch → Verify**. Every change in this subskill must be inspected, tested and reported with exact paths and evidence.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-localization-specialist` and this `locale-adaptation` focus, then verified the change with evidence."
- **Incorrect:** Making a subskill change without inspecting the parent place or recording test results.

### Failure recovery
- If Studio or a capability is unavailable, mark the change **BLOCKED** with exact paths and the missing capability.
- If the baseline is unknown, capture it instead of inventing measurements.
- After three failed repair passes, stop and report the remaining defect and next safe action.

## Execution contract
Read root `../../AGENT_EXECUTION_CONTRACT.md` before any Studio mutation. Discover active tools, inspect the exact source, make scoped reversible edits, read back changes, test, save a checkpoint and report evidence. No live destructive migration, publishing or policy bypass without explicit approval.

## Server authority
Server owns damage, currency, XP, inventory, ownership, progression, rewards, trades and purchase grants. Clients request intent and render presentation; they do not decide outcomes.

