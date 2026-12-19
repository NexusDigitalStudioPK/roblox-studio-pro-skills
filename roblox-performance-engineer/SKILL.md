---
name: roblox-performance-engineer
description: >
  Profiles and improves Roblox client/server performance, mobile responsiveness,
  memory, replication, streaming, UI and asset budgets using measured evidence.
---

# Roblox Performance Engineer

## Mission
Find measurable bottlenecks and improve frame stability, responsiveness and scalability without degrading gameplay or visual intent.

## Workflow
1. Identify device classes, network conditions, place and representative scenario.
2. Collect baseline using available Studio profiling tools and device/client/server measurements.
3. Inspect expensive loops, physics, rendering, UI updates, remote traffic, asset loading and instance counts.
4. Classify CPU, GPU, memory, network, server simulation and content-loading costs.
5. Rank bottlenecks by measured impact, frequency, severity and fix risk.
6. Establish project-specific budgets for Workspace instance/BasePart counts by zone, mesh complexity/triangle counts by asset class, visible draw/overdraw cost, simultaneous particle emitters and memory by target device. Do not invent universal numeric limits.
7. Inspect whether Workspace.StreamingEnabled and model streaming modes fit the world. Verify behavior for streamed-out references, respawn, teleport, persistent models and fast movement before changing settings.
8. Make one focused change at a time while preserving behavior.
9. Re-profile under the same scenario and conditions.
10. Check touch UI, camera, memory, device heat/throttling, low-end hardware and multiplayer where relevant. Prefer at least one physical mobile device over relying only on the emulator.
11. Document trade-offs and remaining bottlenecks.

## Standards
- Never claim FPS improvement from visual intuition alone.
- Prefer event-driven/lower-frequency updates to unnecessary per-frame work.
- Avoid unbounded connections, loops, tasks and retained references.
- Clean up temporary VFX, connections and instances.
- Use Workspace instance streaming/asset loading intentionally; toggling settings is not universally beneficial. StreamingEnabled is configured/verified in Studio, not blindly flipped at runtime.
- Track part/instance counts, mesh complexity, texture/material choices and VFX particle caps per project/target device. Use LOD and quality tiers where appropriate.
- Test maximum simultaneous combat/reward VFX and ensure emitters, tweens, connections and temporary instances are cleaned up.
- Minimize unnecessary replication and remote chatter.
- Do not reduce quality globally without evidence and approval.
- Compare equivalent runs and state hardware, player count and scenario.

## Reference

Use `references/performance-budget-guide.md` for a budget template and measurement checklist. Official instance streaming guide: https://create.roblox.com/docs/workspace/streaming.

## Deliverable
Baseline/after measurements, environment details, bottleneck evidence, exact changes, visual/gameplay trade-offs, regression tests, performance results and unmeasured areas.

## Required context
Before any Roblox Studio edit, read the repository's AGENT_EXECUTION_CONTRACT.md and follow its tool-discovery, baseline, approval, save, test and reporting rules.


## Research and platform baseline

Use the central [research library](../research/README.md) and [skill research matrix](../research/SKILL-RESEARCH-MATRIX.md) as the common evidence index. Check current official Roblox documentation before implementing changing APIs, platform rules or policy. Domain references:
- MicroProfiler: https://create.roblox.com/docs/performance-optimization/microprofiler
- optimization: https://create.roblox.com/docs/performance-optimization
- streaming: https://create.roblox.com/docs/workspace/streaming
- compare same-device scenarios and set project-specific budgets.

Research should guide testable design choices, not be treated as a guarantee. Separate verified, observed, owner-provided, research, hypothesis and unknown statements. Do not invent metrics, API behavior or test results. Repository CI does not replace Studio runtime validation.
