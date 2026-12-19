# Cross-System Test Matrix

Record each test as PASS, FAIL, BLOCKED or NOT RUN, with place/build, date and evidence. Never convert NOT RUN into PASS.

| Area | Scenario | Expected result | Result / evidence |
|---|---|---|---|
| Fresh join | First-time player enters | Spawn and first objective are clear | NOT RUN |
| Core loop | Complete one gameplay loop | Correct transition and reward | NOT RUN |
| Progression | Buy/unlock earned upgrade | Server validates affordability/ownership | NOT RUN |
| Rejoin | Leave and rejoin | Progress persists without duplication | NOT RUN |
| Multiplayer | Multiple players act together | No state leakage or duplicated rewards | NOT RUN |
| Remote security | Malformed remote payload | Request rejected safely | NOT RUN |
| Remote abuse | Rapid repeated requests | Rate limit/cooldown behaves correctly | NOT RUN |
| Combat | Invalid target/range request | Server rejects invalid hit | NOT RUN |
| Purchases | Successful test receipt | Correct idempotent grant | NOT RUN |
| Purchases | Retried receipt | No duplicate grant | NOT RUN |
| Mobile | Touch controls and UI | Controls are reachable and responsive | NOT RUN |
| Controller | Gamepad navigation/input | Essential actions are accessible | NOT RUN |
| Low-end device | Representative sustained session | No unacceptable stutter/memory growth | NOT RUN |
| Disconnect | Disconnect during critical action | No inconsistent saved state | NOT RUN |
| Regression | Existing features after change | No previous behavior regresses | NOT RUN |
| Accessibility | Contrast, feedback and alternatives | Important state is understandable | NOT RUN |

## Evidence record
- Test place/build:
- Studio instance:
- Date:
- Tester:
- Screenshots/logs:
- Known limitations:
