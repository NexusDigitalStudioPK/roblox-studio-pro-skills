---
name: roblox-matchmaking
description: >
  Builds Roblox party, queue, match formation and cross-server teleport systems. Use when players
  are grouped or moved between servers, especially when MemoryStore or reserved servers are involved.
---

# Roblox Matchmaking

Read `../AGENT_EXECUTION_CONTRACT.md` and `../roblox-gameplay-systems/SKILL.md`. Inspect current party, queue, round and teleport architecture before implementation.

## Model the flow

Define explicit states (for example queued, reserved, teleporting, matched, cancelled, expired), ownership of each transition, eligibility, party atomicity, timeout and fallback. Specify how skill/rank inputs are trusted and how fairness, latency, region, platform and party size affect matching. Keep solo play viable when population is low.

## Cross-server coordination

- Use MemoryStore for temporary, expiring coordination; keep durable player progress in DataStore.
- Choose the structure to match operations: queue for ordered work, sorted map for ranked selection, hash map for keyed ephemeral state. Set expiration and capacity behavior deliberately.
- Treat queue reads as at-least-once in practice: queue invisibility timeouts can make an item visible again if processing/removal fails. Claim matches with an idempotent reservation/match ID and validate membership/state before committing.
- Keep queue records minimal and validate every field. Never store secrets or assume queue contents are authoritative player state.
- Use bounded retries with jitter for transient MemoryStore/teleport errors. Handle throttling and service outages with a clear retry, cancel or return-to-lobby path.

## Teleport and recovery

- Create/validate the destination and reserve server through the supported teleport flow; pass only minimal, non-sensitive, versioned teleport data.
- Handle `TeleportInitFailed`, per-player failure in group teleports, player disconnects, destination full/closed and reservation expiry. Do not mark a player permanently matched until destination arrival is confirmed by the destination server.
- Make retries idempotent and bounded. Avoid duplicate party placement. Provide a way to cancel or safely requeue, and clean up stale tickets with TTLs.
- Revalidate player identity, party membership, match token and eligibility on arrival. Never grant match rewards from client-supplied teleport data.

## Test matrix

Test single and full parties, duplicate queue delivery, simultaneous match builders, cancellation during reservation, partial group teleport failure, disconnect/rejoin, expired tickets, low population, invalid payloads, service throttling and destination rejection. Use isolated test places and report any platform limitation; do not claim cross-server behavior from a single-server test.

## Peer skills

- `../roblox-gameplay-systems/SKILL.md` — round lifecycle, combat scoring and server-authoritative matches.
- `../roblox-networking-security/SKILL.md` — server authority and payload validation.
- `../roblox-data-persistence/SKILL.md` — durable profile persistence and session locks.

## Starter templates

- `../scripts/MemoryStoreQueue.luau` — MemoryStore matchmaking queue and teleport module.

## Acceptance checks

- Each player belongs to no more than one live ticket/match; duplicate processing cannot create duplicate matches.
- Match reservation and arrival are explicit, idempotent transitions with expiry and recovery.
- Party integrity and eligibility are server checked before and after teleport.
- MemoryStore and teleport failures have bounded, player-visible fallback behavior.
- Queue payload is minimal and no durable profile value depends on ephemeral queue state.

## Sources

- Roblox [Memory stores](https://create.roblox.com/docs/cloud-services/memory-stores): ephemeral cross-server use and matchmaking examples.
- Roblox [Memory store queue](https://create.roblox.com/docs/cloud-services/memory-stores/queue): invisibility timeout, concurrent readers and remove-after-processing behavior.
- Roblox [TeleportService](https://create.roblox.com/docs/reference/engine/classes/TeleportService): destination and teleport APIs/events.

Treat retries and duplicate delivery as normal failure cases; a queue timeout is not an exactly-once guarantee.
