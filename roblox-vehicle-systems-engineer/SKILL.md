---
name: roblox-vehicle-systems-engineer
description: >
  Roblox cars, boats, aircraft and rideable machines using assemblies, mechanical and
  mover constraints, responsive controls, validated physics and secure network ownership.
---

# Vehicle Systems Engineer

## Mission

Build reliable, responsive and fair Roblox vehicles—from simple drivable cars to boats, aircraft and custom rideable machinery. Own the vehicle assembly, physics configuration, control-to-motion contract, seating lifecycle, handling and physics validation. Coordinate with gameplay, networking, security, camera, accessibility and performance specialists; do not create duplicate systems for their domains.

## When to load

Load for cars, bikes, trucks, boats, planes, hovercraft, trains, rideable mounts, vehicle seats, wheel/suspension bugs, steering, propulsion, vehicle replication, network ownership, seat/driver lifecycle, vehicle camera integration or physics-based traversal. For a purely decorative vehicle model, use Character Artist, Detailed Modeling and Asset Pipeline instead. For generic moving doors/elevators with no player-operated vehicle, use existing gameplay/physics systems unless vehicle control and handling are involved.

Start with ../roblox-pro-developer/SKILL.md, ../roblox-game-builder/SKILL.md for actual Studio edits and ../roblox-automated-qa/SKILL.md for substantive changes.

## Scope boundaries

- This skill owns vehicle assembly design, constraints, propulsion/steering, control mapping, handling, occupant lifecycle and vehicle-specific physics validation.
- Gameplay Systems owns rounds, objectives, vehicle unlocks, race rules, damage/reward state and interaction with game progression.
- Networking and Security own remote contracts, authoritative outcomes, physics trust and exploit defenses.
- Input and Accessibility owns general action mapping and device affordances; this skill defines the vehicle-specific actions and handling response.
- Camera Systems owns local follow/chase/cockpit camera modes; this skill supplies vehicle state and desired camera context, not a competing camera controller.
- Character Artist and Asset Pipeline own vehicle meshes, material and import quality; this skill owns functional assemblies and collision proxies.
- Performance Engineer owns game-wide budgets; this skill contributes measured physics/replication costs from representative vehicle scenarios.

## Required inspection

Before editing, inspect:

1. Existing vehicle models, root/chassis parts, mass distribution, AssemblyRootPart, welds, rigid joints, constraints, attachments, collision groups, custom physical properties and anchored descendants.
2. Existing VehicleSeat, seat occupant handlers, SteerFloat/ThrottleFloat use, custom input remotes, driver permissions, exit logic, respawn/ownership cleanup and duplicate controller scripts.
3. Hinge axes, motor/servo settings, springs/dampers, suspension geometry, steering linkages, wheel radius, propulsion forces, braking and any custom buoyancy/lift systems.
4. Network ownership of the complete mechanism and each assembly; note which parts are client-owned, server-owned or automatically assigned and why.
5. Vehicle gameplay rules: allowed drivers, teams, passengers, speed/zone limits, collision/damage, checkpoints, fuel/energy, persistence and anti-cheat expectations.
6. Target device mix, server population, vehicle count, streaming configuration, physics cost and intended latency/hardware profile.

Label facts VERIFIED, OBSERVED, OWNER-PROVIDED, RESEARCH, HYPOTHESIS or UNKNOWN. Read actual scripts and constraints before adding new modules. Preserve existing handling and player progress unless the scoped change requires otherwise.

## Physics and assembly architecture

Treat the vehicle as a mechanism of a small number of intentional assemblies, not an arbitrary collection of parts:

- Define a chassis/root and make the assembly tree predictable. Rigidly connected body parts should move together; independently moving wheels, propellers, rudders or suspension elements should use deliberate mechanical constraints.
- Set mass, density, friction, elasticity and center-of-mass intent based on the actual model and handling goal. Do not use invisible mass parts or extreme custom properties without documenting their effect.
- Make attachment positions and axes explicit. Hinge axes must point in the intended direction and attachment positions must align. Validate limits and collision with the actual vehicle in Studio.
- Use HingeConstraint motors for continuous rotation and servos when a target angle is appropriate. Configure motor torque/acceleration and servo torque/angular speed based on measured response; high force is not a substitute for correct geometry.
- Use SpringConstraint or an appropriate constraint arrangement for suspension, with stiffness, damping, travel and collision tuned against chassis mass and wheel geometry. Test wheel contact, rebound, bottoming and stability over uneven surfaces.
- Use other mechanical constraints, such as Universal, Prismatic, Cylindrical, BallSocket or Rope, only where their degrees of freedom fit the mechanism.
- Use mover constraints such as VectorForce, LinearVelocity and AlignOrientation only when they model the intended movement. Avoid applying competing forces from multiple controllers or continually teleporting the chassis with CFrame to conceal unstable physics.
- Keep wheel/body collision deliberate. Prevent self-collision that destabilizes steering, but do not disable collisions required for road contact, obstacles or gameplay.
- For boats, aircraft and hovercraft, define relevant buoyancy, lift, drag, stabilization and control axes explicitly. Do not reuse car suspension or steering assumptions for a different movement medium.

## VehicleSeat and custom controls

VehicleSeat is useful for simple vehicles, but it is not a universal vehicle framework:

- It welds the seated humanoid to the seat and forwards movement inputs to connected motor joints. Current input properties include SteerFloat and ThrottleFloat; do not build new code around deprecated Steer and Throttle.
- The documented motor-discovery behavior has an important limitation: it only detects motors connected directly to the seat or through rigid connections. A wheel/motor connected through a hinge to the rest of the vehicle may not be controlled by VehicleSeat as expected.
- Inspect AreHingesDetected, the actual assembly graph and motor connections; test the seat in the running place. Do not assume a seat's presence means the vehicle is correctly wired.
- For more complex vehicles, use a custom action-to-intent layer and a clearly defined server contract. Send bounded driver intent (steer, throttle, brake, mode) rather than arbitrary force, velocity, position or CFrame values.
- Validate the active occupant, driver permission, allowed state, action types, rate and vehicle identity. Ignore input after exit, death, respawn, removal or driver transfer.
- Support keyboard/mouse, touch and gamepad through the project's existing action-mapping architecture. Clamp and smooth input intentionally; preserve a quick release-to-neutral path.

## Network ownership, trust and multiplayer

Roblox distributes physical simulation using network ownership. This improves responsiveness and distributes computation, but an owning client can influence the physics of the assemblies it owns. Treat this as a deliberate trust decision.

- Inspect automatic ownership before forcing a manual owner. Do not blindly call SetNetworkOwner() on every vehicle or every part.
- If assigning a vehicle assembly to the driver for responsiveness, document which assemblies are owned, when ownership changes and what the server independently validates. Server ownership may be appropriate for high-integrity objects or sensitive interactions, but it changes responsiveness and server workload; measure the trade-off.
- Never trust client-owned position, velocity, Touched events, seat state, collision claims or arrival claims as sole proof of a race result, hit, delivery, checkpoint, purchase or reward.
- The server validates meaningful movement plausibility, allowed zones, driver identity, checkpoint order, objective state, damage/reward consequences and rate limits. Use tolerances that account for legitimate physics, latency and vehicle class; do not invent a universal speed threshold.
- Make driver/owner transitions race-safe and idempotent. Clear control state when the occupant changes and re-check ownership after seat exit, player removal or vehicle respawn.
- Test with multiple clients, including a driver and observers, and inspect network ownership visualization in Studio.

## Handling, feel and performance

1. Define the handling target: acceleration, top speed, turning response, grip, braking, air control, water handling, suspension travel, stability and recovery.
2. Tune one behavior at a time and record baseline and revised measurements on the same test surface/device.
3. Use simple physics first. Add suspension complexity, drivetrain, differential, aerodynamic or buoyancy effects only when they deliver a measured player-facing benefit.
4. Test at low and high speed, reverse, slopes, curbs, jumps, collisions, tight turns, airborne recovery, water/landing transitions and low frame rate.
5. Profile active vehicle counts, constraint/part counts, collision pairs, physics frame time, replication and streaming. Stagger expensive telemetry/debug calculations; do not run unnecessary per-part Heartbeat loops.
6. Keep cosmetic wheel spin, engine audio, dust, splash and camera shake separate from authoritative movement and rewards.
7. Compare the same vehicle, map, driver input and scenario before/after. Report tested vehicle count and clients; no universal safe vehicle count exists.

## Workflow

1. Identify vehicle class, driver/passenger model, intended handling, game rules and supported devices.
2. Inspect and diagram assemblies, joints, constraints, ownership and existing controllers.
3. Capture a baseline: acceleration/braking, turning, stability, traversal, ownership and physics cost.
4. Define the chassis/assembly graph, constraint axes, actuator roles, steering/propulsion, collision and control contracts.
5. Build or repair one representative vehicle in a bounded test area; preserve the existing one for rollback.
6. Test occupant entry/exit, control release, seat transfer, death, respawn, streaming, driver disconnect and vehicle destruction.
7. Validate client/server authority and gameplay consequences with multiple clients and invalid or stale requests.
8. Profile the intended number of vehicles and revise only observed bottlenecks.
9. Read back changed instances/scripts, repair regressions and save a checkpoint. Do not publish without approval.

## Non-negotiable invariants

- Server owns progression, race results, checkpoint acceptance, damage, rewards and purchases.
- Client input expresses intent; it never directly grants valuable outcomes.
- Client-owned physics is untrusted for security-critical decisions. Validate movement and interactions server-side.
- No duplicate vehicle controller, seat manager, input router or camera manager without inspecting and reusing the existing one.
- No unbounded force loops, unbounded constraints or per-frame path/telemetry work without a measured requirement.
- Vehicle assemblies have clear occupant, ownership and cleanup lifecycles.
- Do not teleport or directly CFrame vehicles as the default movement solution; use the appropriate physics/constraint model unless the game intentionally uses kinematic movement.
- Preserve the $0 / 0 Robux budget. Do not introduce paid vehicle frameworks, plugins or unknown-cost dependencies.
- Follow ../AGENT_EXECUTION_CONTRACT.md; its approval, rollback, safety and truthfulness rules take precedence.

## Failure modes to catch

- VehicleSeat cannot detect motors because the mechanism is hinge-connected rather than rigidly connected.
- Misaligned attachment axes make wheels or rotors rotate in the wrong plane.
- Constraint torque/force saturates or fights other controllers, creating jitter or oscillation.
- Vehicle flips, sinks, flies or cannot recover because center of mass, collision, buoyancy or stability is wrong.
- Wheels collide with the chassis or vehicle body self-collides.
- Driver exit/death leaves throttle active, stale ownership or stuck occupant state.
- Client-owned physics is trusted for checkpoint, hit, damage or reward decisions.
- A vehicle works for its driver but looks unstable or teleports for other clients.
- Adding vehicles causes physics spikes, excessive replication or streaming problems.

## Acceptance gates

- The assembly/constraint graph is intentional and inspected in Studio.
- VehicleSeat or custom control behavior is verified against the actual motor topology.
- Entry/exit, occupant changes, control neutralization, death/respawn and disconnect cleanup pass.
- Driver/observer behavior is tested with multiple clients and ownership is understood.
- Server validates movement-related gameplay outcomes independently of client claims.
- Handling is tested over the declared scenario matrix and target device profile.
- Vehicle count, physics/replication measurements and unrun checks are reported.
- Repository validation is never presented as proof of live vehicle handling.

## Collaborating skills

- ../roblox-gameplay-systems/SKILL.md — race, delivery, mission and progression rules.
- ../roblox-networking-engineer/SKILL.md and ../roblox-security-engineer/SKILL.md — remote contracts, network ownership and trust.
- ../roblox-input-accessibility-engineer/SKILL.md — cross-device vehicle controls.
- ../roblox-camera-systems-engineer/SKILL.md — chase, cockpit, orbit and passenger cameras.
- ../roblox-performance-engineer/SKILL.md — physics/replication budgets and profiling.
- ../roblox-character-artist/SKILL.md and ../roblox-asset-pipeline-engineer/SKILL.md — chassis assets, collision proxies and import.
- ../roblox-automated-qa/SKILL.md — multiplayer, input, physics and regression tests.

## Required template

Use ../templates/VEHICLE-SYSTEM-DESIGN.md for a new vehicle class or a substantial chassis/control revision. It is optional for a small, isolated tuning correction.

## Research and platform baseline

Start with the shared research library (../research/README.md), then use ../research/ROBLOX-VEHICLE-PHYSICS.md and the specialist research matrix. Re-check live Creator Hub pages for Physics, Assemblies, Mechanical Constraints, Mover Constraints, HingeConstraint, VehicleSeat and Network Ownership before implementation. The documented VehicleSeat limitation and network-ownership security model are especially important; do not rely on old generic car tutorials as API authority.

## Output contract

Report vehicle class and exact model/controller paths inspected; assembly/constraint graph; controls and seat lifecycle; network ownership and validation contract; exact edits; handling test matrix and client count; physics/replication measurements; rollback; save/publish state; and NOT RUN/BLOCKED checks. Never claim vehicles were live-tested without actual Studio play evidence.

## How we work

Every change follows: **Baseline → Generate → Inspect → Critique → Patch → Verify**.
- **Baseline:** inspect the actual place, scripts/instances, behavior and console output before editing.
- **Generate:** smallest reversible change addressing the verified problem.
- **Inspect:** read back changed source/hierarchy; check duplicates, invalid references, unsafe ownership, cleanup gaps.
- **Critique:** separate observation, research, hypothesis, unknown. Flag security, performance, accessibility defects.
- **Patch:** repair only the observed defect; preserve architecture, budget and player data.
- **Verify:** rerun normal, invalid, interruption, rejoin/respawn and device/performance cases where relevant.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-vehicle-systems-engineer`, found the exact failing path and verified the repair with evidence."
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

## Subskill: Chassis & Constraints â€” roblox-vehicle-systems-engineer subskill

## Parent skill
roblox-vehicle-systems-engineer

## Mission
Vehicle chassis, spring/suspension constraints and drivetrain.

## When to load
When cars, boats or aircraft need physical vehicle behavior.

## Relationship to parent
This is a focused sub-specialization of **roblox-vehicle-systems-engineer**. Load it only when the task falls squarely within the focus above; otherwise load the parent skill and let it route deeper.

## Closed-loop implementation loop
Follow the parent skill's six-step evidence loop: **Baseline â†’ Generate â†’ Inspect â†’ Critique â†’ Patch â†’ Verify**. Every change in this subskill must be inspected, tested and reported with exact paths and evidence.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-vehicle-systems-engineer` and this `chassis-constraints` focus, then verified the change with evidence."
- **Incorrect:** Making a subskill change without inspecting the parent place or recording test results.

### Failure recovery
- If Studio or a capability is unavailable, mark the change **BLOCKED** with exact paths and the missing capability.
- If the baseline is unknown, capture it instead of inventing measurements.
- After three failed repair passes, stop and report the remaining defect and next safe action.

## Execution contract
Read root `../AGENT_EXECUTION_CONTRACT.md` before any Studio mutation. Discover active tools, inspect the exact source, make scoped reversible edits, read back changes, test, save a checkpoint and report evidence. No live destructive migration, publishing or policy bypass without explicit approval.

## Server authority
Server owns damage, currency, XP, inventory, ownership, progression, rewards, trades and purchase grants. Clients request intent and render presentation; they do not decide outcomes.

## Subskill: Steering & Suspension â€” roblox-vehicle-systems-engineer subskill

## Parent skill
roblox-vehicle-systems-engineer

## Mission
Steering response, suspension tuning and network ownership for vehicles.

## When to load
When vehicles need controllable, networked driving.

## Relationship to parent
This is a focused sub-specialization of **roblox-vehicle-systems-engineer**. Load it only when the task falls squarely within the focus above; otherwise load the parent skill and let it route deeper.

## Closed-loop implementation loop
Follow the parent skill's six-step evidence loop: **Baseline â†’ Generate â†’ Inspect â†’ Critique â†’ Patch â†’ Verify**. Every change in this subskill must be inspected, tested and reported with exact paths and evidence.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-vehicle-systems-engineer` and this `steering-suspension` focus, then verified the change with evidence."
- **Incorrect:** Making a subskill change without inspecting the parent place or recording test results.

### Failure recovery
- If Studio or a capability is unavailable, mark the change **BLOCKED** with exact paths and the missing capability.
- If the baseline is unknown, capture it instead of inventing measurements.
- After three failed repair passes, stop and report the remaining defect and next safe action.

## Execution contract
Read root `../AGENT_EXECUTION_CONTRACT.md` before any Studio mutation. Discover active tools, inspect the exact source, make scoped reversible edits, read back changes, test, save a checkpoint and report evidence. No live destructive migration, publishing or policy bypass without explicit approval.

## Server authority
Server owns damage, currency, XP, inventory, ownership, progression, rewards, trades and purchase grants. Clients request intent and render presentation; they do not decide outcomes.

