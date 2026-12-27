# Vehicle physics and ownership

## Assembly and constraints
- Inspect the actual vehicle assembly, mass distribution, welds, collision groups and root part before tuning.
- Use supported constraints such as HingeConstraint, SpringConstraint and VectorForce according to the intended drivetrain/suspension design.
- Keep attachments aligned and constraint limits/axes explicit. Verify the assembly does not contain unintended anchored parts.
- Use VehicleSeat only when its built-in throttle/steer behavior matches the design; custom input requires an explicit server/client contract.
- Tune steering, braking, suspension and traction against a repeatable test track and target device.

## Network ownership
- Decide which assembly is client-simulated for responsiveness and which outcomes remain server-authoritative.
- Client-owned physics is not trusted proof of speed, collision damage, checkpoint credit or race completion.
- Validate server-side speed/acceleration bounds, route/checkpoint sequence, driver identity and current vehicle state before awarding outcomes.
- Reassign/clear ownership on seat exit, driver change, respawn and vehicle destruction; handle nil/automatic ownership safely.
- Test two or more clients under latency and compare observed desync, collision and ownership behavior.

## Pitfalls
- Never let a client report arbitrary vehicle velocity or damage.
- Do not apply forces every frame from multiple controllers; establish one controller owner.
- Bound force/torque and reject non-finite input.
- Jolt is an external C++ physics library, not a Roblox runtime service or Luau replacement.

Official references:
- https://create.roblox.com/docs/physics
- https://create.roblox.com/docs/reference/engine/classes/VehicleSeat
- https://create.roblox.com/docs/reference/engine/classes/HingeConstraint
- https://create.roblox.com/docs/reference/engine/classes/BasePart
