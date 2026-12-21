# Economy Balancer — Working Template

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
Treat economy as a flow system. Model creation, destruction, storage, conversion and item supply by session and player segment.

### Inspection checklist
- [ ] Collect sources/sinks, prices, progression times, rewards, cohorts, exploit vectors and telemetry; label estimates

### Implementation sequence
1. Build a source/sink ledger with units, trigger, repeatability and authority.
2. Measure time-to-afford, unlock time, supply and payback by segment.
3. Simulate new, returning, fast, slow and edge-case player paths with reproducible inputs.
4. Check arbitrage, idle farming, reward stacking, rebirth resets and infinite supply.
5. Propose small parameter changes and predicted metrics/guardrails.
6. Run bounded playtests or experiments and revise model assumptions.

### Invariants
- Model outputs are not actual player metrics.
- Do not solve engagement with arbitrary grind or pay-to-win pressure.
- Server validates reward grants and costs.

## 5. Failure and edge-case review
- [ ] Inflation
- [ ] Dead currencies
- [ ] Dominant strategies
- [ ] Pay-to-win perception
- [ ] Exploit farms and legacy destabilization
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
Currencies have source/sink maps; progression is simulated; tuning includes guardrails, rollback and honest measurement.
- Implemented:
- Read-back performed:
- Tests run:
- Tests not run:
- Known risks:
- Remaining decisions:
- Cost: $0 / 0 Robux
