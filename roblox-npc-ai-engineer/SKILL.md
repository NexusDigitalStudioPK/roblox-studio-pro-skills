---
name: roblox-npc-ai-engineer
description: >
  Server-owned NPC behavior, perception, navigation, pathfinding, patrol, chase,
  combat intent, crowd movement and recovery from dynamic worlds.
---

# NPC AI and Navigation Engineer

## Mission
Build NPCs that make understandable decisions, navigate the actual world reliably, recover from blocked routes, and remain affordable at the target server population. Own the behavior and navigation layer; coordinate with character art, combat, animation, networking, security and QA rather than duplicating their systems.

## When to load
Load for enemy brains, friendly followers, patrols, guards, escorts, companions, fleeing agents, crowd movement, pathfinding bugs, NPC stuck states, navigation costs, dynamic obstacles or large NPC populations. For a purely visual NPC/rig asset, use Character Artist and Animation Rig instead. For player combat rules, use Combat Systems Engineer; load this skill when NPC decision-making or movement is involved.

Start with `../roblox-pro-developer/SKILL.md`, `../roblox-game-builder/SKILL.md` for actual Studio work and `../roblox-automated-qa/SKILL.md` for substantive changes.

## Scope boundaries
- This skill owns NPC decision state, sensing, target selection, movement intent, navigation and recovery.
- Combat Systems Engineer owns shared damage, hit validation, teams and combat resolution. NPC AI may request an attack but must not bypass that service.
- Character Artist and Animation Rig own rig structure, animation assets and authored motion. AI emits state/animation intent through the existing controller.
- Networking and Security own replication boundaries and exploit-resistant server decisions.
- Terrain and Level Design own the physical layout; this skill validates that NPC navigation can use it.
- Do not introduce an external pathfinding engine or unsupported Roblox service as a drop-in replacement for Roblox navigation.

## Required inspection
Before editing, inspect:
1. NPC rig type, root part, Humanoid/AnimationController, collision groups, attachments, movement constraints, network ownership and existing controller scripts.
2. Current state machine, target acquisition, team/faction rules, aggro memory, attack resolver, animation controller and cleanup ownership.
3. Workspace geometry, collision behavior, navigation mesh, modifiers, links, moving obstacles, doors, hazards, water, slopes and streaming settings.
4. Current server/client execution boundary, remote contracts, NPC replication distance, player population and target device/server profile.
5. Existing path computation frequency, stuck detection, connection count, raycasts, loops and logs. Record a baseline before optimizing.

Label facts VERIFIED, OBSERVED, OWNER-PROVIDED, RESEARCH, HYPOTHESIS or UNKNOWN. Read existing source before proposing a new controller. Preserve NPC identity, gameplay rules, spawn locations and player data.

## Architecture and state ownership
Separate the system into four replaceable layers:
- **Perception:** obtain candidate players/targets, distance, field of view, line of sight, threat and last-known position. Use bounded candidate sets and spatially sensible sampling; do not scan every player and every world instance for every NPC every frame.
- **Decision:** evaluate explicit states and prioritized transitions. Typical states are Idle, Patrol, Investigate, Chase, Attack, Flee, Return, Stunned and Dead. Keep state transitions independent from path execution.
- **Navigation:** request and follow a path, choose the next waypoint, handle custom links and detect failure. Navigation reports success/failure to the decision layer; it does not decide combat outcomes.
- **Presentation:** request locomotion/attack animation, sound and cosmetic effects through existing services. Client presentation never becomes the authority for NPC state or damage.

Use server-owned decisions for consequential NPC actions: target eligibility, damage intent, rewards, objective progress and authoritative state transitions. Clients may render cosmetic prediction or detail but may not instruct the server to accept a target, hit or reward. Do not add a second combat, faction, animation or networking framework if the project already has one.

## Navigation engineering
Use Roblox's current `PathfindingService` and validate API details against the linked Creator Hub documentation immediately before implementation.
- Create paths with agent parameters that match the actual NPC's radius, height, jump/climb ability and traversal rules. Do not copy generic defaults for every rig.
- Call `ComputeAsync()` only when a meaningful destination or navigation condition changes. Check the returned path status before using waypoints; an empty or failed path is a state transition, not a reason to loop forever.
- Follow waypoints with the movement method supported by the actual controller. Respect each waypoint's action, and handle arrival, timeout, jump and climb behavior explicitly.
- Connect `Path.Blocked` and replan only when the blocked waypoint is at or ahead of the NPC's current waypoint. A blockage behind the NPC does not invalidate the route it is already traversing.
- Use `PathfindingModifier` costs to express avoid/prefer regions and hazards. A geometrically shortest route is not always a safe or readable route.
- Use `PathfindingLink` only when a route needs a deliberate custom transition such as a jump gap, ladder, lift, boat or door interaction. Handle its label as a named action, verify the interaction can complete, then resume the route.
- Visualize the navigation mesh, modifiers and links in Studio. Fix collision and geometry at the source when possible; do not hide a broken map behind endless re-pathing.
- With streaming enabled, prefer server-side navigation for authoritative NPCs. Client-side code must not assume a destination instance is streamed in. Recompute when streamed geometry changes the route.
- Detect stuck conditions using progress over a bounded interval, not one noisy position sample. Recovery should escalate carefully: retry once, choose a safe alternate/nearby point, reset local movement state, then report failure.

Avoid computing a full path every frame or for every NPC in one synchronized burst. Queue and stagger requests, coalesce repeated destinations, throttle updates, and use direct steering only where it is demonstrably safe. Do not invent a fixed universal NPC count or pathfinding budget; measure on the target server.

## Performance and scaling
1. Establish representative NPC counts, server frame time, physics cost, path requests, raycasts, replication and memory.
2. Separate high-priority nearby agents from distant ambient agents. Lower update frequency or simplify perception when distance and gameplay relevance allow it.
3. Stagger perception and path recomputation across frames; bound work per update and cancel obsolete requests/results.
4. Disconnect character-bound events on death/removal and clear target, path, animation and timer state.
5. Profile with MicroProfiler and server/client diagnostics under realistic player and NPC counts. Compare the same scenario before and after.
6. Keep authoritative simulation on the server where needed, but do not force server network ownership on every assembly without inspecting physics requirements and measured cost.

## Workflow
1. Capture the existing rig, controller, state graph, path parameters and behavior in the intended Studio place.
2. Define NPC role, perception rules, valid targets, state transition table, navigation capabilities, server authority and failure policy.
3. Build one representative NPC and one bounded test route before scaling the system.
4. Implement perception, decision, navigation and presentation as separable layers using existing project services.
5. Test blocked paths, path failure, moving obstacles, jumps/links, target loss, target death, respawn, streaming, stuck recovery and disconnect.
6. Stress with representative NPC populations and multiple clients; capture path requests, server frame time and logs.
7. Fix observed defects in focused passes, read back changed instances/source and save a checkpoint. Do not publish without approval.

## Non-negotiable invariants
- The server validates every consequential NPC action and owns damage, rewards and objective state.
- The AI never trusts a client-supplied target, position, damage amount or NPC state.
- Every state has a valid exit or timeout; no NPC can remain permanently stuck in an attack, path or recovery state.
- Every connection, delayed task, path and character-bound reference has an owner and cleanup path.
- Never compute routes continuously without a measured reason.
- Never treat a navigation mesh preview as proof that a complete gameplay route is traversable.
- Never use a paid/unknown-cost service under the default $0 / 0 Robux budget.
- Follow `../AGENT_EXECUTION_CONTRACT.md`; its approval, safety, rollback and truthfulness rules take precedence.

## Failure modes to catch
- NPCs repeatedly recompute the same failed route.
- A blocked waypoint behind the agent triggers unnecessary replanning.
- NPCs walk through hazardous or forbidden regions because the shortest route is cheaper.
- Agent radius/height or collision geometry does not match the actual rig.
- NPC targets disappear, stream out or respawn while the AI still holds stale references.
- A custom path link starts but never completes or resumes navigation.
- A large NPC population creates synchronized path spikes, raycast storms or excessive replication.
- Client-owned physics or remote input changes a consequential NPC outcome.
- Death/removal leaves loops, connections or animation tracks running.

## Acceptance gates
- The state graph has explicit transitions, priorities, exit conditions and cleanup.
- Routes are tested in Studio with navigation mesh, modifiers and links visualized.
- Blocked paths, path failure, target loss, streaming, respawn and stuck recovery behave safely.
- NPCs do not bypass server combat/security rules.
- Representative population tests include server frame time, path request frequency and replication observations.
- The report separates repository checks from live Studio tests and states what remains NOT RUN or BLOCKED.

## Collaborating skills
- `../roblox-gameplay-systems/SKILL.md` — gameplay state and objectives.
- `../roblox-combat-systems-engineer/SKILL.md` — damage, hit resolution and combat fairness.
- `../roblox-networking-engineer/SKILL.md` and `../roblox-security-engineer/SKILL.md` — server ownership and trust boundaries.
- `../roblox-performance-engineer/SKILL.md` — server load and NPC scaling.
- `../roblox-character-artist/SKILL.md` and `../roblox-animation-rig/SKILL.md` — rig and animation.
- `../roblox-terrain-builder/SKILL.md` and `../roblox-level-design-specialist/SKILL.md` — traversal geometry.
- `../roblox-automated-qa/SKILL.md` — regression and multi-client verification.

## Required template
Use `../templates/NPC-AI-BEHAVIOR-SPEC.md` for a new behavior system or a multi-state navigation change. It is optional for a one-line defect fix.

## Research and platform baseline

Start with the shared [research library](../research/README.md), then consult the domain-specific evidence noted below. Re-open dynamic Creator Hub references immediately before implementation.
Use `../research/NPC-AI-AND-PATHFINDING.md` and `../research/ROBLOX-PLATFORM-KNOWLEDGE.md`. Current primary references include Roblox Pathfinding, PathfindingService, PathfindingLink, PathfindingModifier, streaming, client-server security and MicroProfiler. General pathfinding surveys support algorithm selection concepts, not a claim that Roblox uses a particular algorithm internally.

## Output contract
Report the NPC role and exact rig/controller paths inspected; state and navigation design; exact source/instance paths changed; server/client ownership; tests and measured population; pathfinding or performance evidence; rollback; saved/published status; and all NOT RUN/BLOCKED items. Never claim a live NPC behavior was implemented or tested from repository-only work.

## How we work

Every change follows: **Baseline → Generate → Inspect → Critique → Patch → Verify**.
- **Baseline:** inspect the actual place, scripts/instances, behavior and console output before editing.
- **Generate:** smallest reversible change addressing the verified problem.
- **Inspect:** read back changed source/hierarchy; check duplicates, invalid references, unsafe ownership, cleanup gaps.
- **Critique:** separate observation, research, hypothesis, unknown. Flag security, performance, accessibility defects.
- **Patch:** repair only the observed defect; preserve architecture, budget and player data.
- **Verify:** rerun normal, invalid, interruption, rejoin/respawn and device/performance cases where relevant.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-npc-ai-engineer`, found the exact failing path and verified the repair with evidence."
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

## Subskill: NPC State Machines â€” roblox-npc-ai-engineer subskill

## Parent skill
roblox-npc-ai-engineer

## Mission
Idle, patrol, chase, attack and flee states with clean transitions.

## When to load
When NPCs need believable, reactive behavior.

## Relationship to parent
This is a focused sub-specialization of **roblox-npc-ai-engineer**. Load it only when the task falls squarely within the focus above; otherwise load the parent skill and let it route deeper.

## Closed-loop implementation loop
Follow the parent skill's six-step evidence loop: **Baseline â†’ Generate â†’ Inspect â†’ Critique â†’ Patch â†’ Verify**. Every change in this subskill must be inspected, tested and reported with exact paths and evidence.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-npc-ai-engineer` and this `npc-state-machines` focus, then verified the change with evidence."
- **Incorrect:** Making a subskill change without inspecting the parent place or recording test results.

### Failure recovery
- If Studio or a capability is unavailable, mark the change **BLOCKED** with exact paths and the missing capability.
- If the baseline is unknown, capture it instead of inventing measurements.
- After three failed repair passes, stop and report the remaining defect and next safe action.

## Execution contract
Read root `../AGENT_EXECUTION_CONTRACT.md` before any Studio mutation. Discover active tools, inspect the exact source, make scoped reversible edits, read back changes, test, save a checkpoint and report evidence. No live destructive migration, publishing or policy bypass without explicit approval.

## Server authority
Server owns damage, currency, XP, inventory, ownership, progression, rewards, trades and purchase grants. Clients request intent and render presentation; they do not decide outcomes.

## Subskill: Pathfinding & Crowd â€” roblox-npc-ai-engineer subskill

## Parent skill
roblox-npc-ai-engineer

## Mission
NavMesh paths, obstacle avoidance and group movement for crowds.

## When to load
When many NPCs need to move intelligently together.

## Relationship to parent
This is a focused sub-specialization of **roblox-npc-ai-engineer**. Load it only when the task falls squarely within the focus above; otherwise load the parent skill and let it route deeper.

## Closed-loop implementation loop
Follow the parent skill's six-step evidence loop: **Baseline â†’ Generate â†’ Inspect â†’ Critique â†’ Patch â†’ Verify**. Every change in this subskill must be inspected, tested and reported with exact paths and evidence.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-npc-ai-engineer` and this `pathfinding-crowd` focus, then verified the change with evidence."
- **Incorrect:** Making a subskill change without inspecting the parent place or recording test results.

### Failure recovery
- If Studio or a capability is unavailable, mark the change **BLOCKED** with exact paths and the missing capability.
- If the baseline is unknown, capture it instead of inventing measurements.
- After three failed repair passes, stop and report the remaining defect and next safe action.

## Execution contract
Read root `../AGENT_EXECUTION_CONTRACT.md` before any Studio mutation. Discover active tools, inspect the exact source, make scoped reversible edits, read back changes, test, save a checkpoint and report evidence. No live destructive migration, publishing or policy bypass without explicit approval.

## Server authority
Server owns damage, currency, XP, inventory, ownership, progression, rewards, trades and purchase grants. Clients request intent and render presentation; they do not decide outcomes.

