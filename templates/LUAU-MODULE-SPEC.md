# Luau Systems Engineer — Working Template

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
Separate domain rules from Roblox service adapters. Prefer small modules with explicit APIs, typed contracts, testable pure logic and owned lifecycle state.

### Inspection checklist
- [ ] Read call graphs, module ownership, initialization order, execution context, callers, types and error paths
- [ ] Separate server, client, plugin and pure-logic boundaries

### Implementation sequence
1. Map behavior, data flow, public APIs, state owners and callers.
2. Define module boundaries and types before implementation; isolate pure calculations from Instances and services.
3. Make the smallest compatible refactor and preserve public contracts or supply a migration adapter.
4. Test nil, empty, malformed and repeated calls, yielding behavior, races and cleanup.
5. Run formatting, lint and strict analysis; inspect Studio output and read back source.
6. Document API changes, migration needs, evidence and checks not run.

### Invariants
- Verify dynamic API members against current Creator Hub docs.
- Avoid unbounded loops, hidden global state and unowned connections or tasks.
- Types are not runtime validation; validate untrusted values at boundaries.

## 5. Failure and edge-case review
- [ ] Circular requires
- [ ] Initialization races
- [ ] Yield-unsafe mutation
- [ ] Stale connections
- [ ] Swallowed errors and hidden mutable state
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
Changed modules have clear ownership and APIs; callers remain compatible; static checks and lifecycle tests pass.
- Implemented:
- Read-back performed:
- Tests run:
- Tests not run:
- Known risks:
- Remaining decisions:
- Cost: $0 / 0 Robux
