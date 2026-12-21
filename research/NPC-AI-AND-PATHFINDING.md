# NPC AI and Pathfinding — Roblox Evidence Note

**Research snapshot: 2026-12-20.** Re-open Creator Hub pages before implementation because APIs and engine behavior can change.

## Executive engineering guidance
Use a layered NPC architecture: perception → decision/state machine → navigation → presentation. Keep consequential NPC decisions server-owned. Use Roblox `PathfindingService` as the default navigation system, but treat a computed path as a route proposal that must be followed, monitored and recovered when the environment changes.

A successful path computation does not prove a character will physically reach its destination. Collision geometry, agent dimensions, blocked routes, moving objects, streaming, jump/climb support, custom interactions and the actual rig all affect execution.

## Current Roblox platform evidence

### Path creation and waypoint execution
The [Roblox Pathfinding guide](https://create.roblox.com/docs/characters/pathfinding) documents `PathfindingService:CreatePath()`, agent parameters, `ComputeAsync()`, path waypoints, navigation visualization and blocked-path handling. Agent parameters include radius, height, jump/climb capability, waypoint spacing and traversal costs. The navigation mesh and modifier visualization are useful debugging tools, but need a real traversal playtest.

**Critical blocked-path nuance:** the guide explicitly explains that a blocked waypoint behind the agent should not trigger replanning. Compare the blocked waypoint index with the current waypoint index and replan only when the blockage is ahead. This prevents unnecessary interruption when the NPC has already passed the obstruction.

Official sources:
- [Pathfinding guide](https://create.roblox.com/docs/characters/pathfinding)
- [PathfindingService API](https://create.roblox.com/docs/reference/engine/classes/PathfindingService)
- [Path class](https://create.roblox.com/docs/reference/engine/classes/Path)
- [PathWaypoint type](https://create.roblox.com/docs/reference/engine/datatypes/PathWaypoint)

### Traversal costs and custom links
[PathfindingModifier](https://create.roblox.com/docs/reference/engine/classes/PathfindingModifier) labels regions and assigns traversal cost through `CreatePath()`. Use costs to make NPCs avoid hazards or prefer safe routes; shortest geometric distance is not always the best gameplay route.

[PathfindingLink](https://create.roblox.com/docs/reference/engine/classes/PathfindingLink) connects otherwise disconnected navigation locations using Attachment0 and Attachment1, with a label that can trigger a custom traversal action. Links are appropriate for authored transitions such as a boat ride, lift or special jump. The custom action must be implemented and tested; a link alone does not move the NPC across the gap.

Official sources:
- [PathfindingModifier API](https://create.roblox.com/docs/reference/engine/classes/PathfindingModifier)
- [PathfindingLink API](https://create.roblox.com/docs/reference/engine/classes/PathfindingLink)
- [Pathfinding link guide section](https://create.roblox.com/docs/characters/pathfinding)

### Streaming, trust and runtime ownership
[Workspace streaming](https://create.roblox.com/docs/workspace/streaming) affects which instances are present on clients. The Pathfinding guide warns that client-side pathfinding can fail when its destination is not streamed in; server-side scripts have a complete view of the world. For authoritative NPCs, prefer server-side route decisions and replicate the resulting NPC movement/presentation. Verify current behavior in the target experience rather than assuming every reference is always available.

Use the [client-server security boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary) as the authority rule: clients may not choose authoritative NPC targets, damage, rewards or progression. Treat client aim/position data as an untrusted request.

Profile real server/client behavior with [MicroProfiler](https://create.roblox.com/docs/performance-optimization/microprofiler) and compare equivalent scenarios. Do not claim universal NPC counts, route budgets or performance gains from a generic article.

## Research evidence and limits
- [A Comprehensive Study on Pathfinding Techniques for Robotics and Video Games](https://doi.org/10.1155/2015/736138) (2015) surveys graph generation and 2D/3D search approaches across robotics and games. It supports comparing search-space representation and environment dynamics; it does **not** describe Roblox's internal pathfinding implementation.
- [A Survey of Planning and Learning in Games](https://www.mdpi.com/2076-3417/10/13/4529) (2020) reviews game planning, search and learning techniques, including A* and real-time planning. It supports a measured choice of planning strategy, not an assumption that a custom algorithm will outperform Roblox navigation.
- Roblox Creator Hub documentation remains the primary source for supported API behavior. Academic algorithms are optional design tools, not reasons to replace a working engine service.

## Implementation checklist
1. Match `AgentRadius` and `AgentHeight` to the actual collision body.
2. Make the state machine explicit, with transition priority, timeout and cleanup.
3. Throttle perception and route requests; stagger work across NPCs.
4. Check path status before waypoint execution.
5. Replan only for a meaningful destination change, a blockage ahead or a measured stuck condition.
6. Use modifiers for terrain costs and links for custom traversal actions.
7. Test moving obstacles, streamed geometry, target disappearance, death, respawn, disconnect and multiple NPCs.
8. Measure server frame time, path request frequency, raycasts and replication at the intended population.

## Evidence classification
- **VERIFIED:** current API semantics confirmed in official Creator Hub documentation at the snapshot date; re-check before coding.
- **RESEARCH:** general planning/pathfinding principles from the cited surveys.
- **HYPOTHESIS:** an NPC cadence, population tier or steering choice expected to work in a particular game; test it.
- **UNKNOWN:** behavior not inspected in the target place or not available through the connected Studio tools.

Repository checks do not establish live navigation quality. Report Studio playtests separately.
