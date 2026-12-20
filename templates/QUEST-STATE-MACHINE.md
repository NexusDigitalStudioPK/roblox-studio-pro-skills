# Quest Systems Designer — Working Template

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
Keep definitions data-driven and runtime state separate. Progress events are validated and claims are idempotent server transitions.

### Inspection checklist
- [ ] Inventory objective events, profile schema, quest catalog, reward grants, reset timezone, duplicate claim protection and UI state

### Implementation sequence
1. Define objective grammar, event names, target counts, scopes and eligibility.
2. Validate versioned IDs, prerequisites, expiry, rewards and localization keys.
3. Map trusted gameplay events to progress; deduplicate events and block client-fabricated progress.
4. Model locked, active, complete, claimed and expired states with atomic claims.
5. Define UTC reset windows and test late joiners and boundaries.
6. Test partial progress, rejoin, duplicate claims, expiry and reward delivery.

### Invariants
- Clients can request claims but cannot assert completion or grant rewards.
- Do not wipe progress when quest catalog changes.
- Avoid punitive streak pressure or unavailable paid-item objectives by default.

## 5. Failure and edge-case review
- [ ] Repeated claims
- [ ] Reset boundary bugs
- [ ] Event miscounts
- [ ] Migration loss and unclear quest text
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
Definitions validate; progress is trusted; claims are idempotent; reset/rejoin pass; objectives are clear.
- Implemented:
- Read-back performed:
- Tests run:
- Tests not run:
- Known risks:
- Remaining decisions:
- Cost: $0 / 0 Robux
