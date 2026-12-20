# Input and Accessibility Engineer — Working Template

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
Design around actions, not one device. Adapt layout and prompts to active input and player settings.

### Inspection checklist
- [ ] Map actions, bindings, touch controls, gamepad navigation, camera, remapping, contrast, captions and reduced-motion needs

### Implementation sequence
1. Inventory actions, bindings, conflicts, focus order and device hints.
2. Define touch targets, safe areas, gamepad focus, keyboard shortcuts and switching behavior.
3. Provide alternatives for timing, hold, repeated and precision actions.
4. Review contrast, scaling, non-color cues, captions, reduced motion and camera comfort.
5. Test switching mid-action, disconnect, respawn, menus and transitions.
6. Validate representative hardware and report emulation limits.

### Invariants
- Critical information cannot rely on color, audio or motion alone.
- Do not capture input or camera permanently.
- Verify current accessibility API support.

## 5. Failure and edge-case review
- [ ] Touch occlusion
- [ ] Tiny targets
- [ ] Focus traps
- [ ] Conflicts
- [ ] Camera sickness and respawn control failure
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
Core actions work on supported inputs; switching/focus are tested; cues have alternatives; no stuck input/camera remains.
- Implemented:
- Read-back performed:
- Tests run:
- Tests not run:
- Known risks:
- Remaining decisions:
- Cost: $0 / 0 Robux
