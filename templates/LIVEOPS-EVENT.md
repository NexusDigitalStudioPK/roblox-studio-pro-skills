# Live Operations Event Plan

## Event identity
- Event name / stable ID: [Fill in]
- Player fantasy / theme: [Fill in]
- Start and end (UTC): [Explicit timestamps]
- Eligible servers / player cohorts: [Define]
- Event owner / shutdown owner: [Define]
- Dependencies / feature flags: [Define]

## Player value
- Core activity: [What players actually do]
- Meaningful variation from the base loop: [Fill in]
- Solo / co-op / competitive rules: [Fill in]
- Rewards: [Exact server grant]
- Non-paying path: [Must be available]
- Catch-up / late join policy: [Define]
- Absence fairness: [No punitive FOMO; explain]

## Technical design
- Server state machine: [States and transitions]
- Eligibility / repeat rules: [Server validated]
- Time source: Use UTC timestamps and define boundary behavior.
- Persistence fields / schema version: [Observed]
- Remote contracts: [Link REMOTE-CONTRACT.md]
- Idempotency / duplicate claim handling: [Define]
- Analytics events: [Event + properties; no sensitive data]
- Rate limits / anti-farm rules: [Define]

## Operations and failure plan
| Failure | Player-safe behavior | Operator action |
|---|---|---|
| Event config missing | [Fill in] | [Fill in] |
| Server restart | [Fill in] | [Fill in] |
| Player reconnects | [Fill in] | [Fill in] |
| Reward retry | [Fill in] | [Fill in] |
| Event ends mid-session | [Fill in] | [Fill in] |
| Abuse / exploit detected | [Fill in] | [Fill in] |

## Tests and release
- [ ] Start/end boundaries tested in a safe test environment.
- [ ] Rejoin, multiple servers and duplicate claims tested.
- [ ] No reward depends on client-provided amounts or eligibility.
- [ ] Event can be disabled safely without destroying progress.
- [ ] Mobile / desktop / gamepad paths checked where relevant.
- [ ] Rollback and monitoring owner assigned.
- [ ] Live configuration changes approved under the execution contract.
