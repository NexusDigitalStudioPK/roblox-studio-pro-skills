---
name: roblox-data-persistence
description: >
  Implements and repairs persistent Roblox player data, profile ownership, ordered retries,
  migrations, shutdown saves and recovery. Use whenever player progress or durable records change.
---

# Roblox Data Persistence

Read `../AGENT_EXECUTION_CONTRACT.md`. Inspect the game's current profile library, schema, write queue and receipt/reward paths first. Never replace a working persistence library with a parallel store.

## Ownership and schema

- Use a small, deterministic set of DataStores and stable per-player keys. Keep values that must update atomically together in one record where practical.
- Load a player profile under an atomic session-ownership/lock protocol before allowing gameplay mutations. A failed or conflicting load must not create a default profile that can overwrite owned data.
- Maintain schema versions and explicit, repeatable migrations. Migrations must be backward-aware, bounded, and testable on copied data; never test destructive migration against production keys.
- Keep ephemeral coordination in MemoryStore, not as the durable source of player progress.

## Writes, retries and shutdown

- Prefer `UpdateAsync()` when writes depend on current data or multiple servers can touch a key. Its transform must be deterministic, side-effect free and non-yielding; it may be called more than once.
- Serialize writes per key. Never allow an older delayed retry to overwrite a newer successful snapshot. Treat a timeout/failed response as an unknown outcome when the backend may have completed the write.
- Retry only transient failures with bounded exponential backoff and jitter. Do not retry invalid requests indefinitely. Track attempt count and surface persistent save failures.
- Save periodically with stagger/jitter, on leave, on shutdown, and at critical durable checkpoints. Budget request volume; do not issue a DataStore request for every gameplay mutation.
- Release session ownership only after the final save path has completed according to the existing library contract. Prevent stale servers from writing after losing ownership.
- Make reward/purchase grants idempotent with stable transaction identifiers and existing receipt semantics.

## Failure policy and validation

- If profile load cannot be trusted, deny data-dependent play or use the game's documented safe fallback. Never silently grant an empty profile over inaccessible data.
- Test server shutdown, rapid rejoin/teleport, concurrent servers, throttling, unknown write outcomes, duplicate reward requests, migration rollback and malformed legacy records in an isolated test store.
- Record profile state transitions and operational errors without logging secrets or unnecessary personal data.
- Verify conservation invariants for currency/items before and after retries and migration.

## Peer skills

- `../roblox-progression-builder/SKILL.md` — progression loops, economy balance and data structures.
- `../roblox-publishing-release/SKILL.md` — product receipts, purchase safety and staging.
- `../roblox-networking-security/SKILL.md` — server authority and payload validation.

## Starter templates

- `../scripts/DataStoreProfile.luau` — session-locked DataStore profile module.

## Acceptance checks

- At most one active writer owns a profile key; stale ownership cannot overwrite newer data.
- Per-key writes are ordered; retry count/backoff is bounded; transform callbacks do not yield or perform side effects.
- Migration is versioned, repeatable and tested against fixtures; failed loads never overwrite stored data.
- Leave/shutdown paths flush safely within the request budget, and duplicate grants are idempotent.

## Sources

- Roblox [DataStore best practices](https://create.roblox.com/docs/cloud-services/data-stores/best-practices): `UpdateAsync`, retry ordering, request staggering and save cadence.
- Roblox [Implement player data and purchasing systems](https://create.roblox.com/docs/cloud-services/data-stores/player-data-purchasing): session locking and stale-session failure cases.
- Roblox [Data stores](https://create.roblox.com/docs/cloud-services/data-stores): durable storage capabilities and limits.

Use these platform patterns with the project's actual persistence library; do not imply that a particular third-party profile package is mandatory.
