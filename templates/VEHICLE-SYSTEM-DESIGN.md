# Vehicle System Design

## Vehicle purpose and class
- Land / water / air / rail / rideable machine:
- Player role (driver / passenger / pilot):
- Gameplay purpose and success condition:
- Target devices and intended vehicle/player count:

## Existing implementation inspection
- Vehicle model path and chassis/root:
- Assembly root and assembly graph:
- Rigid joints and mechanical constraints:
- Attachments, axes and collision groups:
- VehicleSeat/custom controls:
- Existing driver/occupant lifecycle:
- Current network ownership:
- Existing camera and input systems:
- Baseline behavior and physics measurements:

## Handling contract
| Attribute | Target behavior | Current measurement | Acceptance range / rationale |
|---|---|---|---|
| Acceleration | | | |
| Top speed | | | |
| Braking/reverse | | | |
| Steering/turn radius | | | |
| Grip/stability | | | |
| Suspension/buoyancy/lift | | | |
| Recovery after collision | | | |

## Assembly and constraint graph
- Chassis assembly:
- Wheel/propeller/rudder assemblies:
- Hinge axes and actuator modes:
- Spring/damper geometry:
- Motor/servo limits:
- Collision/self-collision policy:
- Mass/center-of-mass and physical properties:
- Force/mover constraints:
- Known geometric assumptions:

## Input and driver lifecycle
- Driver permission and occupant source:
- VehicleSeat or custom intent contract:
- Keyboard/mouse actions:
- Touch actions:
- Gamepad actions:
- Neutral/reset behavior on exit:
- Driver transfer/death/respawn/disconnect behavior:

## Network ownership and trust
- Current automatic/manual owner:
- Why the selected owner is needed:
- Ownership transfer/cleanup:
- Server-validated movement and game outcomes:
- Remote payload schema/rate limits:
- Touched/collision/checkpoint/reward validation:

## Test matrix
| Scenario | Single client | Multiple clients | Result/evidence |
|---|---|---|---|
| Enter/exit and neutral throttle | | | |
| Low-speed steering and reverse | | | |
| High-speed braking/cornering | | | |
| Slopes, bumps, jumps, obstacles | | | |
| Collision and recovery | | | |
| Death/respawn/disconnect | | | |
| Streaming and observer replication | | | |
| Invalid/stale driver input | | | |

- Tested vehicle population:
- Server/client frame time and physics:
- Replication observations:
- Low-end device observations:
- Known limitations:

## Safety, rollback and delivery
- Existing vehicle preserved:
- Backup/checkpoint:
- Rollback:
- Exact model/scripts changed:
- Studio read-back:
- Tests run / NOT RUN / BLOCKED:
- Saved or published (never conflate):
