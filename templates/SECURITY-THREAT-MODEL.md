# Security Threat Model

- Experience/place/version:
- Scope and owner-approved changes:
- Reviewer/date:
- Existing architecture inspected:
- Data/profile library and session-lock model:
- Server authority model:

## Assets and trust boundaries

| Entry point / asset | Client can trigger? | Server handler / owner | Valuable state touched | Evidence/path |
|---|---|---|---|---|
| RemoteEvent / RemoteFunction | | | | |
| ProximityPrompt / ClickDetector | | | | |
| Client-owned physics / movement | | | | |
| Purchase / receipt callback | | | | |
| Admin / moderator action | | | | |
| DataStore/profile write | | | | |

## Threat register

| ID | Abuse case | Attacker capability / precondition | Impact | Likelihood | Evidence status | Severity | Mitigation / server invariant | Test ID |
|---|---|---|---|---|---|---|---|---|
| | Forged payload / replay / spam / stale state / race | | | | VERIFIED / OBSERVED / HYPOTHESIS | | | |

## Remote contract

For each mutation-capable entry point record:
- Callback-derived player identity:
- Allowed argument count/types/shapes/ranges:
- Instance class/ancestry/ownership checks:
- State/permission/distance/line-of-sight checks:
- Cooldown and per-player/per-action request budget:
- Server-derived outcomes:
- Rejection behavior and minimal diagnostics:
- Idempotency key / duplicate handling:

## Player data / purchase safety

- Existing profile/session-lock framework:
- Schema/version compatibility:
- Retry, shutdown and rejoin behavior:
- Receipt/grant idempotency:
- Test-data isolation:
- No parallel persistence or receipt callback introduced:

## Validation evidence

| Test | Expected | Actual | Environment | Evidence | Status |
|---|---|---|---|---|---|
| Valid request | | | | | NOT RUN |
| Invalid type/shape/range | | | | | NOT RUN |
| Wrong owner/state/distance | | | | | NOT RUN |
| Rate limit / replay | | | | | NOT RUN |
| Race / duplicate grant | | | | | NOT RUN |
| Rejoin / disconnect / shutdown | | | | | NOT RUN |
| Legitimate high-latency case | | | | | NOT RUN |

## Residual risk and rollback

- Confirmed defects fixed:
- Hypotheses not reproduced:
- Remaining exposure:
- Exact changed paths:
- Reversible rollback:
- Explicit owner approvals needed:
- Final status: PASS / PARTIAL / BLOCKED / NOT RUN
