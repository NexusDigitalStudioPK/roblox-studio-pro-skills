---
name: roblox-retention-experiment-designer.retention-metrics
parent: roblox-retention-experiment-designer
description: >
  Day-1/7/30 retention tracking and cohort trend analysis.
---
# Retention Metrics — roblox-retention-experiment-designer subskill

## Parent skill
[roblox-retention-experiment-designer](../SKILL.md)

## Mission
Day-1/7/30 retention tracking and cohort trend analysis.

## When to load
When understanding long-term player retention is the goal.

## Relationship to parent
This is a focused sub-specialization of **roblox-retention-experiment-designer**. Load it only when the task falls squarely within the focus above; otherwise load the parent skill and let it route deeper.

## Closed-loop implementation loop
Follow the parent skill's six-step evidence loop: **Baseline → Generate → Inspect → Critique → Patch → Verify**. Every change in this subskill must be inspected, tested and reported with exact paths and evidence.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-retention-experiment-designer` and this `retention-metrics` focus, then verified the change with evidence."
- **Incorrect:** Making a subskill change without inspecting the parent place or recording test results.

### Failure recovery
- If Studio or a capability is unavailable, mark the change **BLOCKED** with exact paths and the missing capability.
- If the baseline is unknown, capture it instead of inventing measurements.
- After three failed repair passes, stop and report the remaining defect and next safe action.

## Execution contract
Read root `../../AGENT_EXECUTION_CONTRACT.md` before any Studio mutation. Discover active tools, inspect the exact source, make scoped reversible edits, read back changes, test, save a checkpoint and report evidence. No live destructive migration, publishing or policy bypass without explicit approval.

## Server authority
Server owns damage, currency, XP, inventory, ownership, progression, rewards, trades and purchase grants. Clients request intent and render presentation; they do not decide outcomes.

