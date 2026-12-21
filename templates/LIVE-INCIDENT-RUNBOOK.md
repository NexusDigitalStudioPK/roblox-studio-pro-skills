# Live Incident Responder — Working Template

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
Stabilize first, preserve evidence, then fix. Prefer reversible controls or scoped rollback; treat data writes and purchases as high risk.

### Inspection checklist
- [ ] Collect incident time, place/version, symptoms, logs, recent changes, severity and ongoing impact
- [ ] Avoid unnecessary player identifiers

### Implementation sequence
1. Declare severity and scope by impact, data integrity, safety, exploitability and availability.
2. Preserve logs, version IDs, reproduction and timeline; redact secrets and personal data.
3. Contain with reversible steps only when approved and understood.
4. Assess player-data and receipt integrity separately; do not reset production records casually.
5. Prepare hotfix/rollback with compatibility checks and approval for live changes.
6. Verify recovery with logs and representative tests; write a blameless postmortem.

### Invariants
- Never hide incidents, fabricate recovery or erase evidence.
- Never reset live data, change purchases or publish without authorization.
- Protect credentials and player privacy.

## 5. Failure and edge-case review
- [ ] Second incident during rollback
- [ ] Data corruption
- [ ] Duplicate grants
- [ ] Secret leakage and premature recovery claims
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
Severity and scope documented; evidence preserved; containment reversible; recovery tested; risks and approvals explicit.
- Implemented:
- Read-back performed:
- Tests run:
- Tests not run:
- Known risks:
- Remaining decisions:
- Cost: $0 / 0 Robux
