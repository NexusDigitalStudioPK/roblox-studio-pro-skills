# Social Systems Engineer — Working Template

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
Social features support opt-in collaboration. Server owns membership, consent and lifecycle transitions.

### Inspection checklist
- [ ] Map group ownership, roles, permissions, invite flows, privacy controls, moderation and persistence

### Implementation sequence
1. Define group types, roles, permissions, size limits, transfer and disband behavior.
2. Design invites with expiry, duplicate handling, decline, block/privacy and consent.
3. Make join, leave, kick and promote transitions atomic.
4. Separate public, member-only and private data; expose only needed fields.
5. Handle disconnect, server hop, leader departure and moderation consistently.
6. Playtest group sizes and measure friction without rewarding invite spam.

### Invariants
- Never expose private data or bypass platform safety controls.
- Client claims do not prove membership or authority.
- Avoid forced sharing or punitive decline mechanics.

## 5. Failure and edge-case review
- [ ] Stale membership
- [ ] Forged leader actions
- [ ] Invite spam
- [ ] Privacy leaks
- [ ] Orphaned groups and alt-account abuse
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
Membership is authoritative; consent works; permissions cover actions; disconnect and moderation cases pass.
- Implemented:
- Read-back performed:
- Tests run:
- Tests not run:
- Known risks:
- Remaining decisions:
- Cost: $0 / 0 Robux
