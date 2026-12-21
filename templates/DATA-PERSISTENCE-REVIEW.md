# Data Persistence Engineer — Working Template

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
Use one authoritative persistence layer. Model load, mutate, save, release, retry, shutdown and migration explicitly. Mutations are idempotent and schemas versioned.

### Inspection checklist
- [ ] Identify the current persistence library, key format, profile locks, schema, autosave, budgets, shutdown path, receipts and migrations

### Implementation sequence
1. Map every read/write, key namespace, profile lifecycle and dependent system.
2. Define schema types, defaults, invariants, version and maximum size.
3. Implement through the existing profile abstraction; avoid direct competing writes.
4. Handle transient failure with bounded backoff and explicit unsaved-state reporting.
5. Test old, partial, corrupt, missing and newest schemas with synthetic fixtures.
6. Run multi-session, reconnect, shutdown and duplicate reward/receipt drills.

### Invariants
- Never clear or bulk-rewrite live player data as routine repair.
- Never introduce a second profile framework silently.
- One successful save does not prove durability.

## 5. Failure and edge-case review
- [ ] Lost updates
- [ ] Profile races
- [ ] Duplicate rewards
- [ ] Schema drift
- [ ] Oversized values
- [ ] Exhausted budgets and shutdown loss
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
Schema is versioned; writes have one owner; retries are bounded; duplicates are safe; migration, rejoin and shutdown tests pass.
- Implemented:
- Read-back performed:
- Tests run:
- Tests not run:
- Known risks:
- Remaining decisions:
- Cost: $0 / 0 Robux
