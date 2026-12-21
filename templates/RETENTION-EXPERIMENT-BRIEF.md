# Retention Experiment Designer — Working Template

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
Start with a falsifiable hypothesis. Predeclare metrics and guardrails; report uncertainty and limitations.

### Inspection checklist
- [ ] Check analytics availability, event schema, cohort definitions, sample size, exposure assignment, seasonality and concurrent changes

### Implementation sequence
1. Write player problem, mechanism hypothesis, cohort and intervention.
2. Define primary metric, denominator, window, guardrails, exclusions and feasible sample needs.
3. Validate event logging and assignment; prevent treatment/control contamination.
4. Change one major variable at a time and log dates, versions and concurrent events.
5. Monitor safety/fairness guardrails and stop conditions.
6. Analyze cohort balance and uncertainty; report null and negative results.

### Invariants
- Do not claim causality from uncontrolled before/after comparisons.
- Never invent private dashboard access or hidden algorithm signals.
- Do not withhold safety or accessibility fixes for experiments.

## 5. Failure and edge-case review
- [ ] Selection bias
- [ ] Novelty effects
- [ ] Tiny samples
- [ ] Event drift
- [ ] Multiple comparisons and harmful time-spent optimization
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
Hypothesis, cohorts, metrics and guardrails are predeclared; events validate; conclusions communicate uncertainty.
- Implemented:
- Read-back performed:
- Tests run:
- Tests not run:
- Known risks:
- Remaining decisions:
- Cost: $0 / 0 Robux
