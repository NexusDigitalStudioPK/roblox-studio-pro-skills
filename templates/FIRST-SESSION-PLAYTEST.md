# First-Session Onboarding Designer — Working Template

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
Teach by doing one decision at a time. Make the first objective obvious, provide safe practice and reinforce player agency.

### Inspection checklist
- [ ] Observe new players from spawn to first meaningful action
- [ ] Capture confusion, UI, device prompts, loading, queues, reward and funnel definitions

### Implementation sequence
1. Define the game promise and smallest meaningful first-session success event.
2. Map the first minute into observable actions and feedback.
3. Remove nonessential gates before the first core-loop repetition.
4. Use contextual prompts for keyboard, touch and gamepad; provide recovery.
5. Instrument entry, first action, success, reward and return-to-loop with clear definitions.
6. Run neutral playtests; compare completion and confusion without unsupported causal claims.

### Invariants
- Do not assume all players read prompts or use one device.
- Never disguise purchases as tutorial requirements.
- Avoid forced camera lock or inaccessible movement.

## 5. Failure and edge-case review
- [ ] Over-tutorialization
- [ ] Unclear goal
- [ ] Delayed fun
- [ ] Missing mobile prompts
- [ ] Softlocks and irrelevant rewards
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
A new player can identify the goal, perform a core action and understand the next choice; events and playtests support the result.
- Implemented:
- Read-back performed:
- Tests run:
- Tests not run:
- Known risks:
- Remaining decisions:
- Cost: $0 / 0 Robux
