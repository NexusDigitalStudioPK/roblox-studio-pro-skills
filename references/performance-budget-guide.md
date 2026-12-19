# Roblox Performance Budget Guide

## Measure before setting thresholds

There is no single part count, mesh triangle count, particle count or frame-time threshold that is safe for every Roblox experience and device. Establish budgets from the genre, visual style, player count, target hardware and representative gameplay. Record baseline and target values in a project-specific config.

## Workspace and streaming
- Inspect whether instance streaming is appropriate for the experience's world layout and content.
- Verify Workspace.StreamingEnabled and streaming model settings in Studio; do not blindly toggle them in a live project.
- Test joins, teleport/respawn, high-speed movement, interiors, persistent models and gameplay that references streamed-out instances.
- Avoid scripts that assume every Workspace descendant is always present on the client.
- Use model streaming modes intentionally and test their behavior.

## Parts, instances and rendering
- Track total instances and BaseParts by major map zone and by representative player view.
- Prefer reusable modular meshes and unions only when their runtime/rendering trade-offs are understood.
- Reduce unnecessary transparent layers, overlapping effects, high-cost materials and excessive unique meshes.
- Use LOD, impostors or simpler distant geometry where supported and appropriate.
- Set project-specific mesh complexity/triangle budgets by asset category; do not invent a universal maximum.

## VFX and particles
- Define per-effect particle emission rate, lifetime, maximum simultaneous emitters and cleanup.
- Use quality tiers (high/medium/low) and reduced-motion/accessibility options where relevant.
- Pool or reuse transient objects when profiling shows allocation churn.
- Stop emitters and destroy/recycle temporary effects after completion.
- Verify maximum simultaneous combat/reward effects in a multiplayer stress scene.

## Scripting, physics and networking
- Prefer event-driven work over unnecessary per-frame loops.
- Avoid unbounded connections, tasks, loops and repeated deep hierarchy scans on hot paths.
- Minimize remote payload size and frequency; validate and rate-limit server requests.
- Profile physics ownership, collision complexity and server simulation under concurrent players.
- Avoid needless replication of visual-only state.

## Mobile and low-end verification
- Test on physical or representative low-end mobile devices where possible, not only Studio's desktop emulator.
- Exercise touch input, camera framing, UI safe areas, memory pressure, long sessions, low network quality and thermal throttling.
- Record device class, graphics setting, server player count, scene and measurement method.
- A change is a performance improvement only when comparable before/after measurements support that claim.

## Project budget template

| Budget category | Baseline | Target | Device/scenario | Evidence |
|---|---:|---:|---|---|
| Frame time / FPS | UNKNOWN | Set per target device | UNKNOWN | NOT MEASURED |
| Client memory | UNKNOWN | Set per target device | UNKNOWN | NOT MEASURED |
| Server frame time | UNKNOWN | Set per player count | UNKNOWN | NOT MEASURED |
| Workspace instances | UNKNOWN | Set per map zone | UNKNOWN | NOT MEASURED |
| Visible mesh complexity | UNKNOWN | Set per category | UNKNOWN | NOT MEASURED |
| Simultaneous particles | UNKNOWN | Set per effect class | UNKNOWN | NOT MEASURED |
