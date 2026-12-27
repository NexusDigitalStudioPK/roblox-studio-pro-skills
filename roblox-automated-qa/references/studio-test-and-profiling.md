# Studio test layers and profiling

## Test layers
1. Pure Luau tests for deterministic rules and edge cases.
2. Static checks for syntax, types, required paths and accidental duplicate declarations.
3. Studio solo test for basic integration.
4. Studio Server & Clients for replication, remotes, latency and disconnect behavior.
5. Device simulation for viewport, touch and gamepad.
6. Published/private test universe only when a platform behavior requires it and the owner authorizes the environment.

## Evidence record
For each scenario record: starting place/version, client count, device, steps, expected/actual result, console errors, repair attempts and status. Use NOT RUN if no Studio connection exists.

## Performance
Use MicroProfiler around a reproducible workload. Compare equivalent place state, device, player count and action. Record frame time, memory, script time and the hotspot; do not claim optimization from code inspection alone.

References:
- https://create.roblox.com/docs/studio/testing-modes
- https://create.roblox.com/docs/performance-optimization/microprofiler
