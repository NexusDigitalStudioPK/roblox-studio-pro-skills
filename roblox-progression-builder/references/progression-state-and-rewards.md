# Progression state and reward protocol

Represent each objective as a server-owned state machine:

`Locked → Available → InProgress → Claimable → Claimed`

Rules:
- The server evaluates prerequisites and progress.
- A claim includes a stable objective ID; the server checks eligibility.
- The grant and claimed state must be committed together in the existing profile/transaction layer.
- Repeated claim requests return the prior result and do not grant again.
- Timed resets use a documented UTC boundary and tolerate rejoin/server restart.
- UI displays server state and is never the authority for eligibility.

Before adding fields, inspect the current profile library and migration path. See `../../roblox-automated-qa/references/data-persistence-patterns.md` for the storage boundary.
