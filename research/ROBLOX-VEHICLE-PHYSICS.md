# Vehicle Physics and Systems — Roblox Evidence Note

**Research snapshot: 2026-12-20.** Re-open current Creator Hub pages before implementation; physics APIs and platform behavior may change.

## Executive guidance

A drivable Roblox vehicle is a coupled mechanism: assembly graph, attachment geometry, mechanical constraints, actuator tuning, collision, occupant/control lifecycle, physics ownership and network trust. Treat each layer explicitly. A vehicle that moves in a solo Studio test is not proven secure, replicated correctly or ready for multiplayer.

This specialist is distinct from Terrain Builder and generic gameplay code. It owns vehicle handling and physical mechanism design; gameplay owns race/mission outcomes, networking/security own trust and client/server validation, and Camera Systems owns local camera modes.

## Roblox platform evidence

### Assemblies and physical mechanisms

Roblox's [Physics guide](https://create.roblox.com/docs/physics) and [Assemblies guide](https://create.roblox.com/docs/physics/assemblies) describe a physics assembly as a rigid body formed by a part or connected parts. Forces applied to a BasePart apply to its assembly, and the engine chooses an assembly root used for consistent physics replication and network ownership.

Official references:
- [Physics](https://create.roblox.com/docs/physics)
- [Assemblies](https://create.roblox.com/docs/physics/assemblies)
- [Mechanical constraints](https://create.roblox.com/docs/physics/mechanical-constraints)
- [Mover constraints](https://create.roblox.com/docs/physics/mover-constraints)

Mechanical constraints provide deliberate degrees of freedom: Hinge rotates around one axis; Spring applies force based on spring/damper behavior; Universal maintains perpendicular axes; Prismatic slides along one axis; Cylindrical combines slide and rotation; BallSocket allows multi-axis rotation. Mover constraints include LinearVelocity, AngularVelocity, AlignPosition, AlignOrientation and VectorForce. Choose the smallest set that represents the intended mechanism rather than stacking opposing controllers.

### Hinge setup and actuation

The current [HingeConstraint reference](https://create.roblox.com/docs/reference/engine/classes/HingeConstraint) and [hinge guide](https://create.roblox.com/docs/physics/constraints/hinge) document attachment alignment and motor/servo behavior:
- Attachments must occupy the same position and have correctly aligned axes; the attachment's Axis direction defines the rotation axis.
- Motor actuator mode targets AngularVelocity and is limited by MotorMaxAcceleration and MotorMaxTorque.
- Servo mode targets TargetAngle and is limited by AngularSpeed and ServoMaxTorque.
- LimitsEnabled with LowerAngle and UpperAngle constrains travel.

Correct attachment geometry comes before force tuning. Increasing torque cannot repair a misaligned axis or an impossible mechanism.

### VehicleSeat limitations

The [VehicleSeat reference](https://create.roblox.com/docs/reference/engine/classes/VehicleSeat) describes a seat that welds the seated Humanoid and forwards input to connected motor joints. The reference documents that motor discovery only sees motors connected directly to the seat or through a rigid connection. A wheel/motor connected through a hinge to the vehicle can therefore fall outside the built-in motor-control path.

Current properties include SteerFloat and ThrottleFloat; Steer and Throttle are deprecated. Use VehicleSeat for simple designs that match its documented topology. For more complex designs, build a custom, bounded driver-intent contract and retain server validation.

### Network ownership and security

The [Network ownership guide](https://create.roblox.com/docs/physics/network-ownership) explains that physics computations can be assigned to clients or the server. Automatic ownership can shift toward nearby players for unanchored parts, and SetNetworkOwner() can explicitly assign control from a server script.

The [network ownership security guide](https://create.roblox.com/docs/scripting/security/network-ownership) emphasizes that a client with ownership can influence the physical simulation. Client-owned parts can be manipulated, and Touched events for owned parts can be fired by that client. Therefore:
- Network ownership is a responsiveness/performance trade-off, not proof that movement is trustworthy.
- Validate checkpoint, race, delivery, collision/damage and reward outcomes on the server.
- Do not trust client CFrame, velocity, Touched or seat claims as the sole authority for valuable game state.
- Test owner transitions and observer replication with multiple clients.

Official source:
- [Network ownership](https://create.roblox.com/docs/physics/network-ownership)
- [Network ownership, movement validation and physics](https://create.roblox.com/docs/scripting/security/network-ownership)

## Engineering protocol

1. Draw the assembly graph and identify which joints are rigid versus independently moving.
2. Place and orient attachments before setting motor or spring values.
3. Start from a stable, low-complexity prototype on flat ground; add suspension, steering and propulsion incrementally.
4. Define the intended handling envelope and test repeatably over the same course.
5. Explicitly test collision filters, friction, mass distribution, center of mass and self-collision.
6. Treat VehicleSeat as a limited built-in controller, not a generic chassis manager.
7. Decide network ownership deliberately. If a driver owns physics for responsiveness, the server must validate the consequences that matter.
8. Test driver/passenger entry, exit, seat transfer, death, respawn, disconnect, vehicle destruction and rejoin.
9. Measure representative vehicle count, physics frame time and replication; do not invent a universal safe count.
10. Preserve a rollback copy before changing an existing vehicle's assembly or control graph.

## Evidence limits

- Creator Hub pages establish API behavior and documented limitations; they do not define a universal ideal car chassis or force constants.
- Vehicle handling values depend on scale, mass, constraints, collision geometry, target device, server load and intended game feel. Do not copy arbitrary spring/torque/speed constants from a tutorial without tuning.
- Academic vehicle-dynamics models can offer theory, but Roblox's rigid-body solver and game-specific vehicle models still require direct Studio tests.
- A vehicle test run with one client does not establish multiplayer replication/security; a network-owner display does not itself prove a secure authority model.

## Evidence classification

- **VERIFIED:** platform behavior directly documented in the official references at this snapshot; re-check before coding.
- **OBSERVED:** actual assembly/vehicle behavior seen in the user's place during playtest.
- **RESEARCH:** general physics/controls knowledge, not a guarantee of Roblox outcomes.
- **HYPOTHESIS:** tuning or architecture expected to solve a vehicle's specific handling issue; test it.
- **UNKNOWN:** model topology, device profile, server load, API rollout or play result not inspected.

Repository CI verifies files and helper code. It does not simulate Roblox vehicle physics. State live Studio and multiplayer tests separately.
