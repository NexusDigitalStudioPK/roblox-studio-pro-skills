# UI Motion Designer — Working Template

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
Motion communicates hierarchy and state. Keep it short, interruptible and secondary to information.

### Inspection checklist
- [ ] Inspect GUI hierarchy, layout constraints, tween ownership, input states, responsive behavior and reduced-motion settings

### Implementation sequence
1. Define appear, focus, confirm, error, dismiss and interrupt states.
2. Choose curves and durations for readability, not decoration.
3. Give each animated property one owner; cancel conflicting tweens predictably.
4. Keep layout responsive to safe areas, resolution, text and device input.
5. Provide reduced-motion behavior; never make information animation-only.
6. Profile dense screens and test rapid open/close, respawn and repeated input.

### Invariants
- Do not block core input for decorative motion.
- Restore properties and input on cancellation/error.
- Clean up connections and tweens.

## 5. Failure and edge-case review
- [ ] Tween conflicts
- [ ] Stale callbacks
- [ ] Pop-in
- [ ] Focus loss
- [ ] Motion overload
- [ ] Clipping and orphaned animations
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
Animations have purpose and cancellable lifecycle; accessibility and responsive/rapid tests pass.
- Implemented:
- Read-back performed:
- Tests run:
- Tests not run:
- Known risks:
- Remaining decisions:
- Cost: $0 / 0 Robux
