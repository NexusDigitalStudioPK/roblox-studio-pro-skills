# Networking and Replication Engineer — Working Template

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
Client messages express intent, never outcomes. Server validates identity, types, bounds, permissions, state, distance, cooldown and rate. Replicate only necessary state.

### Inspection checklist
- [ ] Inventory each remote, caller, payload, frequency, direction, handler and replicated object
- [ ] Trace authority, visibility and disconnect behavior

### Implementation sequence
1. Draw client/server flows for success, invalid request, duplicate, timeout, disconnect and rejoin.
2. Define versioned payload schemas with strict type, size, enum and numeric-bound checks.
3. Implement server validation, per-player/per-action rate limits and idempotency.
4. Choose replication ownership and visibility deliberately.
5. Test latency, duplicate delivery, respawn, concurrency and malicious payloads.
6. Measure remote frequency, bytes, server work and reconciliation before and after.

### Invariants
- Never trust client-computed currency, damage, hit, ownership or reward outcomes.
- Do not make yielding remotes an unbounded queue.
- Review network ownership as a security boundary.

## 5. Failure and edge-case review
- [ ] Remote spam
- [ ] Oversized payloads
- [ ] Replay
- [ ] Races
- [ ] Replication leaks
- [ ] Client/server disagreement and ownership exploits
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
Every remote has a documented contract and server validation; invalid/replayed requests fail; latency and disconnect tests pass.
- Implemented:
- Read-back performed:
- Tests run:
- Tests not run:
- Known risks:
- Remaining decisions:
- Cost: $0 / 0 Robux
