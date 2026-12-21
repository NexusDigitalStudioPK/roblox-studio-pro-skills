# NPC AI and Navigation Specification

## NPC role and player purpose
- Role/fantasy:
- Gameplay purpose:
- Intended population per server:
- Target devices/server profile:

## Existing system inspection
- NPC model/rig paths:
- Existing controller/state service:
- Humanoid/animation/collision setup:
- Combat and faction services:
- Network ownership/replication:
- Navigation geometry, modifiers, links and streaming:
- Baseline defects/measurements:

## Behavior contract
| State | Entry condition | Actions | Exit condition | Timeout/fallback |
|---|---|---|---|---|
| Idle | | | | |
| Patrol | | | | |
| Investigate | | | | |
| Chase | | | | |
| Attack | | | | |
| Return/Flee | | | | |
| Stunned/Dead | | | | |

## Perception and target rules
- Candidate source:
- Range/field-of-view:
- Line-of-sight rule:
- Team/ownership/eligibility:
- Last-known-position policy:
- Update cadence and limits:

## Navigation contract
- Agent radius/height:
- Jump/climb:
- Waypoint spacing:
- Traversal costs:
- PathfindingModifier labels:
- PathfindingLink actions:
- Blocked path policy:
- Stuck detection and recovery:
- Streaming assumptions:

## Authority and security
- Server-owned decisions:
- Client-only presentation:
- Remote payloads (if any):
- Damage/reward integration:
- Rate limits/idempotency:

## Performance and QA
- NPC population test:
- Path requests per interval:
- Raycasts and update rate:
- Server frame time/memory:
- Normal/failure/respawn/disconnect tests:
- Multi-client tests:
- Rollback path:

## Evidence and completion
- VERIFIED / OBSERVED / OWNER-PROVIDED / RESEARCH / HYPOTHESIS / UNKNOWN:
- Exact files and instances changed:
- Studio read-back and screenshots:
- Tests run / NOT RUN / BLOCKED:
- Saved or published (never conflate):
