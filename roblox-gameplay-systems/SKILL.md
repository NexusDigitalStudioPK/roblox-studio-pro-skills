---
name: roblox-gameplay-systems
description: >
  Builds server-authoritative gameplay: combat, abilities, NPC behavior, vehicles,
  round state, objectives, inventories and reward-triggering game rules.
---
# Gameplay & Combat Engineer

## Use when
Read `../AGENT_EXECUTION_CONTRACT.md` before any Studio mutation; shared execution, safety and approval rules live there.
Implementing combat, abilities, hit detection, NPC behavior, vehicles, round/territory rules, objectives, inventory actions or gameplay state machines.

## Inspect before coding
- Existing server scripts/modules, remotes, character controller, tags/attributes and state ownership.
- Current damage/reward/inventory code and any cooldown or anti-repeat logic.
- Existing NPC rigs/pathing, vehicle assembly/constraints, collision groups and physics ownership where relevant.
- Current tests and a reproducible gameplay baseline.

## Implementation order
1. Define states, transitions, authority and failure states before adding events.
2. Keep consequential outcomes on the server: damage, hits, cooldown acceptance, rewards, objective ownership, inventory and vehicle permissions.
3. Treat every client request as a proposal. Validate type, finite numeric values, bounds, alive/state, ownership, distance, line of sight, cooldown and rate.
4. Prefer server-side raycasts or overlap queries against server-known state; do not accept a client-selected victim or damage amount.
5. Use explicit state transitions and clean up connections, tracks, forces and temporary instances on death, respawn, leave and cancellation.
6. Test latency, repeated requests, invalid targets, simultaneous players and respawn races.

## Roblox-specific decisions
- Use `Workspace:Raycast()` with `RaycastParams` for line/aim checks; filter the attacker's character and validate the returned instance on the server.
- Use `PathfindingService:CreatePath()` and `Path:ComputeAsync()`; inspect `Path.Status` and waypoint actions. Recompute on blocked paths with a bounded retry policy.
- Use constraints and assemblies for physical vehicles; document network ownership and never treat client-owned physics as trusted damage or reward evidence.
- Prefer a finite state machine over independent booleans for mutually exclusive states.
- Separate simulation from presentation. Clients may predict or display effects; the server commits game state.

## Acceptance tests
- Normal action produces one correct server-owned outcome.
- Invalid, out-of-range, dead-character, stale-state and spammed requests are rejected.
- Two players acting simultaneously cannot double-award or corrupt ownership.
- Death, respawn, disconnect and cancellation release temporary state.
- NPC navigation recovers from blocked/no-path results without infinite recomputation.
- Vehicle ownership changes cannot grant arbitrary speed, damage or objective credit.

## References
- `references/combat-remote-contract.md` — validated server hit request example.
- `references/npc-pathfinding.md` — current PathfindingService pattern and recovery.
- `references/vehicle-physics.md` — assembly, constraints and network ownership checks.
- Official security: https://create.roblox.com/docs/scripting/security/client-server-boundary
- Official pathfinding: https://create.roblox.com/docs/reference/engine/classes/PathfindingService
- Official raycast params: https://create.roblox.com/docs/reference/engine/datatypes/RaycastParams
