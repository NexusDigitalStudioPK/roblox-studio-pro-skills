---
name: roblox-networking-engineer
description: >
  Engineers Roblox client-server contracts, replication, latency, matchmaking,
  parties and cross-server coordination with explicit trust boundaries.
---
# Multiplayer & Social Systems Engineer

## Use when
Read `../AGENT_EXECUTION_CONTRACT.md` before any Studio mutation; shared execution, safety and approval rules live there.
A feature crosses client/server boundaries, replicates state, coordinates players/servers, uses matchmaking, parties, invitations, trading or teleportation.

## Inspect first
- RemoteEvent/RemoteFunction locations and every caller/listener.
- Server-owned state and what each client is allowed to request or observe.
- Current player lifecycle, teleport flow, party membership and disconnect handling.
- Existing MemoryStoreService, MessagingService and DataStore usage; do not substitute one for another.

## Design rules
1. Define a versioned request/response schema and server-side permission checks.
2. Send the smallest necessary payload. Prefer RemoteEvent for one-way notification; use RemoteFunction only when a response is required.
3. Validate every client payload and rate-limit consequential requests on the server.
4. Treat replication as eventual presentation, not proof of authority.
5. For ephemeral cross-server queues/leases use MemoryStoreService with expiry and recovery; durable player state belongs in DataStoreService.
6. MessagingService delivery is best-effort. A lost message must not corrupt durable state or be the sole record of a transaction.
7. Make party, invite, trade and queue transitions explicit and idempotent.
8. Handle player leave, server shutdown, teleport failure, timeout and duplicate callbacks.

## Roblox-specific boundaries
- RemoteEvent is asynchronous and does not yield for a response. Both sides need access to the instance, commonly through ReplicatedStorage.
- Use TeleportService:TeleportAsync() from server code. Wrap calls in protected error handling and define a user-facing failure/requeue path.
- Use MemoryStoreService for short-lived cross-server data, not permanent player profiles.
- MessagingService delivery is best-effort. A missed notification must not corrupt durable data.
- Client network ownership does not make a physics result trustworthy. Roblox uses its own physics engine; Jolt is a separate C++ library, not a drop-in Roblox Luau runtime or service.

## Acceptance tests
- Forged, malformed, unauthorized and excessive remote calls are rejected.
- Two clients receive consistent authoritative state after updates.
- Duplicate invite/queue/trade requests do not duplicate membership or items.
- Leave/rejoin, teleport failure and server shutdown leave recoverable state.
- A lost cross-server notification does not lose durable progress.
- Multiplayer testing uses Studio's Server & Clients mode, not only solo Play.

## References
- `references/remote-contracts.md` — payload validation and rate-limit pattern.
- `references/cross-server-coordination.md` — MemoryStore, MessagingService and teleport boundaries.
- https://create.roblox.com/docs/reference/engine/classes/RemoteEvent
- https://create.roblox.com/docs/cloud-services/memory-stores
- https://create.roblox.com/docs/reference/engine/classes/MessagingService
- https://create.roblox.com/docs/reference/engine/classes/TeleportService
