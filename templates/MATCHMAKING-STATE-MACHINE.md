# Matchmaking Engineer — Working Template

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
Model queue, matched, reserving, teleporting, active, failed and expired states. Keep membership and assignment server-side.

### Inspection checklist
- [ ] Map place topology, capacity, queue ownership, party state, teleport payload, retries, region assumptions and rejoin behavior

### Implementation sequence
1. Define eligibility, party size, skill/latency constraints, timeout and fairness.
2. Specify atomic queue claims and unique match IDs; handle duplicates and stale entries.
3. Balance teams with necessary inputs only.
4. Handle throttling, late arrival, disconnect and rejoin using current docs.
5. Provide cancel, wait and failure recovery UX.
6. Load-test queue churn, capacity, wait time, match quality and abandon rate.

### Invariants
- Never strand a player in a state that cannot be cancelled or recovered.
- Do not trust client rank, membership or destination.
- Re-check current reservation and teleport semantics.

## 5. Failure and edge-case review
- [ ] Duplicate matches
- [ ] Party splits
- [ ] Starvation
- [ ] Teleport races
- [ ] Stale reservations
- [ ] Regional imbalance and retry storms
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
Queue transitions are idempotent; party integrity and cancellation work; failure/rejoin tests and fairness metrics exist.
- Implemented:
- Read-back performed:
- Tests run:
- Tests not run:
- Known risks:
- Remaining decisions:
- Cost: $0 / 0 Robux
