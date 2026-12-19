# Roblox QA Test Plan

- Experience/place/version:
- Feature/bug:
- Acceptance criteria:
- Environment (Studio mode, test place, published analytics if authorized):
- Device / OS / graphics / network:
- Server and client count:
- Test build/commit:
- Test owner/date:
- Data namespace / disposable fixtures:

## Risk-based coverage

| Risk | Impact | Precondition | Test layers needed | Release blocker? |
|---|---|---|---|---|
| Player data loss / duplicate rewards | | | | |
| Security / unauthorized mutation | | | | |
| Core-loop break / softlock | | | | |
| Multiplayer race / isolation | | | | |
| Mobile/controller failure | | | | |
| Performance / memory leak | | | | |

## Test cases

| ID | Requirement | Setup / fixture | Steps | Expected result | Actual result | Logs / screenshot / state evidence | Cleanup | Status |
|---|---|---|---|---|---|---|---|---|
| QA-001 | | | | | | | | NOT RUN |

## Test layers and proof boundaries

- Static checks run:
- Unit tests run:
- Integration tests run:
- Studio play mode / server-client tests:
- Device tests:
- Persistence/economy tests with disposable data:
- Production-only analytics not available in Studio:
- Mocks/stubs and what they do not prove:

## Failure triage

For each failure classify PRODUCT DEFECT, TEST DEFECT, ENVIRONMENT/TOOL BLOCKER, DATA FIXTURE ERROR or FLAKY. Include reproduction, owner, severity and retest.

## Regression and exit criteria

- Core loop:
- Save/rejoin:
- Multiplayer:
- Security/economy:
- Touch / gamepad / keyboard-mouse:
- Console:
- Performance:
- Known failures accepted by owner:
- Tests NOT RUN / BLOCKED and why:

## Final result

- PASS / FAIL / PARTIAL / BLOCKED:
- Place/version tested:
- Exact tools and modes used:
- Approval / publish state:
- Remaining risk:
