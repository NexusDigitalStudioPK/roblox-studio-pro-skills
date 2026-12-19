# Roblox LiveOps Event Runbook

- Experience/place/version:
- Event ID/config version:
- Owner / operator:
- Player promise:
- Capacity and support window:
- Start/end: UTC Unix timestamps plus displayed timezone
- Feature flag default: DISABLED until approved
- Live activation approved? NO by default

## Event state machine

SCHEDULED → ACTIVE → CLAIMABLE/COMPLETE → ENDED/ARCHIVED

| Transition | Authoritative condition | Server action | Invalid/late action |
|---|---|---|---|
| SCHEDULED → ACTIVE | Server time >= start and < end | | |
| ACTIVE → COMPLETE | Server-validated objective | | |
| COMPLETE → CLAIMED | Idempotent claim key absent | | |
| ACTIVE → ENDED | Server time >= end | | |

## Config and reward definitions

- Versioned config schema:
- Objective IDs and progress source:
- Reward table (server-only):
- Per-player eligibility:
- Claim key (event ID + reward ID):
- Inventory/currency capacity:
- Free-path access:
- No false scarcity / no essential limited-time progression:

## Data and security

- Existing profile/session system:
- Atomic/idempotent claim:
- Simultaneous claims/race protection:
- Late join/rejoin:
- Server restart/shutdown:
- Duplicate event ID/version handling:
- Client request validation/rate limiting:
- No production data reset:

## Operations

- Preflight checklist:
- Rollout / feature flag:
- Monitoring owner and signals:
- Player comms and timezone:
- Support/incident response:
- Disable/rollback config:
- Archived prior config:
- Post-event debrief:

## Test matrix

| Test | Expected | Actual | Evidence | Status |
|---|---|---|---|---|
| Before/start/at/end/after boundary | Correct state | | | NOT RUN |
| Late join / timezone display | Correct remaining time | | | NOT RUN |
| Simultaneous/double claim | One reward only | | | NOT RUN |
| Disconnect/rejoin | Progress and claim retained | | | NOT RUN |
| Restart/server shutdown | State remains correct | | | NOT RUN |
| Invalid client reward claim | Rejected | | | NOT RUN |

## Measurement and decision

- Participation denominator:
- Completion / claim rate:
- Return cohort:
- Reward source/sink and economy impact:
- Complaints/bugs/guardrails:
- Data access and latency:
- Follow-up decision:
