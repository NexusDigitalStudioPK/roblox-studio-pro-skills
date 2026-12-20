# Level Design Specialist — Working Template

> Optional worksheet. Fill observed facts; do not invent measurements or treat this template as permission to edit or publish.

## 1. Request and ownership
- Project / experience:
- Target place / environment:
- Request owner:
- Implementer:
- Related specialists:
- Budget: $0 / 0 Robux unless owner changes it
- Approval boundaries:

## 2. Current state — evidence only
| Item | Observed value | Evidence / path | Evidence label | Unknowns |
|---|---|---|---|---|
| Current behavior | | | | |
| Existing implementation | | | | |
| Dependencies | | | | |
| Target devices / player load | | | | |

## 3. Goal and acceptance
- Player-facing outcome:
- In scope:
- Out of scope:
- Acceptance checks:
- Regression risks:

## 4. Domain design
Block out with simple geometry before art. Design decisions, movement and counterplay; test abilities before detailing.

### Inspection checklist
- [ ] Measure geometry, spawns, objectives, movement, camera, traversal time, sightlines, cover, chokepoints, dead ends and streaming

### Implementation sequence
1. Define player objective, intended session and key decisions.
2. Sketch zones, routes, landmarks, vertical layers, shortcuts and recovery paths.
3. Block out with inexpensive geometry and consistent scale.
4. Test route times, exploits, combat balance, accessibility and camera obstruction.
5. Fix confusion, dominance, camping and navigation before art.
6. Set content budgets and document collision, spawn and streaming.

### Invariants
- Do not decorate an untested blockout.
- Protect spawn exits and objective access; test spawn traps.
- Keep navigation readable at small screen sizes and without color-only cues.

## 5. Failure and edge-case review
- [ ] Dead zones
- [ ] Dominant high ground
- [ ] Spawn traps
- [ ] Scale mismatch
- [ ] Sightline abuse and detail harming traversal
- [ ] Duplicate request / repeated execution
- [ ] Disconnect, rejoin or respawn where relevant
- [ ] Invalid, stale or missing data
- [ ] Device, latency or scale edge case
- [ ] Cleanup, rollback and recovery behavior

## 6. Verification record
| Check | Expected | Actual | Evidence | Status |
|---|---|---|---|---|
| Static/schema validation | | | | NOT RUN |
| Normal flow | | | | NOT RUN |
| Negative/abuse flow | | | | NOT RUN |
| Multiplayer/rejoin | | | | NOT RUN |
| Target device/performance | | | | NOT RUN |
| Regression | | | | NOT RUN |

Use PASS, FAIL, BLOCKED or NOT RUN. Explain BLOCKED. Repository tests do not substitute for Studio playtests.

## 7. Rollout and rollback
- Changed paths / instances:
- Data compatibility impact:
- Feature flag / staged rollout:
- Rollback trigger:
- Rollback steps:
- Owner approval required:
- Save state:
- Publish state: NOT PUBLISHED unless authorized

## 8. Completion report
Objectives/routes are understandable; fairness and spawn safety are playtested; performance and streaming risks are documented.
- Implemented:
- Read-back performed:
- Tests run:
- Tests not run:
- Known risks:
- Remaining decisions:
- Cost: $0 / 0 Robux
