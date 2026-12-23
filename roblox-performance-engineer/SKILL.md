---
name: roblox-performance-engineer
description: >
  Measures and improves Roblox client/server frame time, memory, rendering,
  physics, replication, streaming, asset loading and mobile responsiveness.
---

# Roblox Performance Engineer

## Mission

Find the bottleneck that players actually experience, then improve it without damaging game feel, readability, fairness or device compatibility. Optimize measured work, not code aesthetics or guesses.

## Required context

Read `AGENT_EXECUTION_CONTRACT.md`, `references/performance-budget-guide.md`, project targets and relevant gameplay/art/VFX/UI skills. Confirm target devices, expected player count, target frame-time goal and a representative scene/loop. Unknown targets remain UNKNOWN until supplied or measured.

## Workflow

1. **Define the scenario:** place/version, device/OS, graphics level, network condition, player count, spawn, camera/view, time after join and exact player actions.
2. **Warm up consistently:** let assets and initial systems load; repeat the same path. Record at least one baseline capture and note variance. Do not compare an empty lobby against a busy combat scene.
3. **Capture evidence:** use MicroProfiler frame graph/timeline to identify expensive engine tasks; inspect client/server script activity, physics, rendering, memory, network/replication, asset load and instance count with supported tools.
4. **Classify the bottleneck:** client CPU, GPU/rendering, server simulation/script, network/replication, memory/GC, asset/decode/join-time, streaming hitch or thermal throttling. A high FPS average can hide long frame spikes.
5. **Rank hotspots:** impact × frequency × player exposure × confidence, balanced against fix risk. Trace to the responsible script, effect, model, UI update or network path.
6. **Set budgets:** derive per-project thresholds from target-device measurements. The example budget file is intentionally null until measured; do not copy universal part, triangle, emitter or memory limits.
7. **Change one cause at a time:** preserve behavior, add a reversible patch and avoid unrelated refactors.
8. **Re-capture under identical conditions:** compare same device, graphics, scene, player count, warm-up, duration and action. State whether improvement is average, distribution, worst spike or subjective.
9. **Stress the fix:** maximum expected simultaneous effects, respawn, round transitions, late join, streaming-out references and representative multiplayer load.
10. **Record trade-offs:** graphics/detail, latency, memory, CPU, join time, mobile readability and maintenance costs.

## Bottleneck playbook

- **Script/CPU:** remove unbounded loops and redundant per-frame work; prefer event-driven updates; cache expensive lookups when valid; batch work with a bounded cadence; profile before micro-optimizing.
- **Physics:** reduce unnecessary active/unanchored assemblies and collision pairs; simplify collision geometry where safe; do not anchor interactive physics just to improve a profiler number.
- **Rendering:** inspect overdraw, transparency, shadows, materials, lighting and visible object count; use LOD/quality tiers supported by the project.
- **Memory/assets:** inspect texture/mesh/audio size, duplicate assets, retained references and lifecycle. Unload only when streaming/replication semantics are understood.
- **Network:** reduce redundant remotes and large payloads; send intent/state deltas at an appropriate cadence; do not trade security for fewer validations.
- **VFX/audio/UI:** cap simultaneous cosmetic instances, pool only when profiling justifies it, clean tweens/connections/emitters, avoid rebuilding UI every frame.
- **Streaming:** inspect current place settings first. Roblox currently enables instance streaming by default for new places. Enabling or changing streaming changes which Workspace instances clients have; test references, teleports, fast traversal, persistent models and respawn before changing configuration.

## Standards

- MicroProfiler traces are evidence of where frame time is spent, not an automatic diagnosis; correlate them with source and gameplay scenario.
- Report frame time (ms) as well as FPS when available; frame-time consistency and spikes matter, not just average FPS.
- Test a physical low-end mobile device when available. Emulator/device simulator results are useful but do not equal physical thermal/network behavior.
- Do not lower visual quality globally or change StreamingEnabled blindly.
- Do not claim FPS, memory, join-time or scalability gains without comparable before/after evidence.

## Deliverable

Complete [`PERFORMANCE-BASELINE.md`](../templates/PERFORMANCE-BASELINE.md): scenario, devices, measurements, traces, bottleneck, exact edits, before/after data, confidence, regressions, trade-offs and unmeasured cases. Recommend a rollback if the improvement is not repeatable.

## Platform references

- [MicroProfiler](https://create.roblox.com/docs/performance-optimization/microprofiler)
- [Performance optimization](https://create.roblox.com/docs/performance-optimization)
- [Improve performance](https://create.roblox.com/docs/performance-optimization/improve)
- [Instance streaming](https://create.roblox.com/docs/workspace/streaming)

## Research and platform baseline

Use [research library](../research/README.md) and [specialist research matrix](../research/SKILL-RESEARCH-MATRIX.md). Do not invent universal budgets or compare unmatched scenarios. Record device, graphics, scene, player count and capture method.

## Execution contract

Before a Studio edit, read `../AGENT_EXECUTION_CONTRACT.md`. Inspect first, change one measured cause, read back, rerun the same scenario, check regressions and save a checkpoint. Do not claim repository CI is a live performance benchmark.


## Required task contract and example

Inputs: target place/version, device class, representative player count, scenario, current profiler evidence and budget. Deliver baseline and post-change metrics with matching setup, the single largest measured bottleneck, smallest reversible fix, regression checks, and unmeasured targets. Definition of done requires comparable measurements and no claimed improvement without them. Failure modes include measuring different workloads, optimizing an unobserved subsystem, and treating desktop data as mobile evidence.

**Example prompt:** “Investigate a hitch during a four-player round on a low-end phone. Profile first and propose one small fix.”

Expected output includes the exact capture/tool and device or emulator, time range, profiler finding, before/after values if actually collected, and checks not run. If no device or Studio MCP is connected, provide a test plan and mark measurement NOT RUN.

## How we work

Every change follows: **Baseline → Generate → Inspect → Critique → Patch → Verify**.
- **Baseline:** inspect the actual place, scripts/instances, behavior and console output before editing.
- **Generate:** smallest reversible change addressing the verified problem.
- **Inspect:** read back changed source/hierarchy; check duplicates, invalid references, unsafe ownership, cleanup gaps.
- **Critique:** separate observation, research, hypothesis, unknown. Flag security, performance, accessibility defects.
- **Patch:** repair only the observed defect; preserve architecture, budget and player data.
- **Verify:** rerun normal, invalid, interruption, rejoin/respawn and device/performance cases where relevant.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-performance-engineer`, found the exact failing path and verified the repair with evidence."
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

## Subskill: Profiling & Memory â€” roblox-performance-engineer subskill

## Parent skill
roblox-performance-engineer

## Mission
MicroProfiler, memory leaks and asset budget tracking.

## When to load
When the place runs out of memory or stutters under load.

## Relationship to parent
This is a focused sub-specialization of **roblox-performance-engineer**. Load it only when the task falls squarely within the focus above; otherwise load the parent skill and let it route deeper.

## Closed-loop implementation loop
Follow the parent skill's six-step evidence loop: **Baseline â†’ Generate â†’ Inspect â†’ Critique â†’ Patch â†’ Verify**. Every change in this subskill must be inspected, tested and reported with exact paths and evidence.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-performance-engineer` and this `profiling-memory` focus, then verified the change with evidence."
- **Incorrect:** Making a subskill change without inspecting the parent place or recording test results.

### Failure recovery
- If Studio or a capability is unavailable, mark the change **BLOCKED** with exact paths and the missing capability.
- If the baseline is unknown, capture it instead of inventing measurements.
- After three failed repair passes, stop and report the remaining defect and next safe action.

## Execution contract
Read root `../AGENT_EXECUTION_CONTRACT.md` before any Studio mutation. Discover active tools, inspect the exact source, make scoped reversible edits, read back changes, test, save a checkpoint and report evidence. No live destructive migration, publishing or policy bypass without explicit approval.

## Server authority
Server owns damage, currency, XP, inventory, ownership, progression, rewards, trades and purchase grants. Clients request intent and render presentation; they do not decide outcomes.

## Subskill: Streaming & Mobile Performance â€” roblox-performance-engineer subskill

## Parent skill
roblox-performance-engineer

## Mission
StreamingEnabled tuning, LOD and mobile frame-rate targets.

## When to load
When the place must run well on phones and low-end devices.

## Relationship to parent
This is a focused sub-specialization of **roblox-performance-engineer**. Load it only when the task falls squarely within the focus above; otherwise load the parent skill and let it route deeper.

## Closed-loop implementation loop
Follow the parent skill's six-step evidence loop: **Baseline â†’ Generate â†’ Inspect â†’ Critique â†’ Patch â†’ Verify**. Every change in this subskill must be inspected, tested and reported with exact paths and evidence.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-performance-engineer` and this `streaming-mobile-performance` focus, then verified the change with evidence."
- **Incorrect:** Making a subskill change without inspecting the parent place or recording test results.

### Failure recovery
- If Studio or a capability is unavailable, mark the change **BLOCKED** with exact paths and the missing capability.
- If the baseline is unknown, capture it instead of inventing measurements.
- After three failed repair passes, stop and report the remaining defect and next safe action.

## Execution contract
Read root `../AGENT_EXECUTION_CONTRACT.md` before any Studio mutation. Discover active tools, inspect the exact source, make scoped reversible edits, read back changes, test, save a checkpoint and report evidence. No live destructive migration, publishing or policy bypass without explicit approval.

## Server authority
Server owns damage, currency, XP, inventory, ownership, progression, rewards, trades and purchase grants. Clients request intent and render presentation; they do not decide outcomes.

