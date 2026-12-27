# Cross-server coordination

| Service | Appropriate use | Do not use as |
|---|---|---|
| MemoryStoreService | Expiring queues, leases and short-lived shared state | Durable player save |
| MessagingService | Best-effort notifications between servers | Transaction log or guaranteed delivery |
| DataStoreService | Durable player/experience data | High-frequency ephemeral queue |
| TeleportService | Server-directed transfer to another place/server | Proof that a player arrived |

Operational pattern:
1. Write a short-lived queue/lease record with an expiry.
2. Make consumers idempotent; a message may be duplicated or missed.
3. Validate membership and eligibility again on the server before match assignment.
4. Use TeleportAsync from server code and catch failures.
5. On failure, restore a safe queue/lobby state; do not strand a player.
6. Persist only the durable outcome in the existing data layer.

MessagingService delivery is best-effort. A missed notification must not corrupt durable data. MemoryStore entries expire and are not a substitute for DataStores.

Official references:
- https://create.roblox.com/docs/cloud-services/memory-stores
- https://create.roblox.com/docs/reference/engine/classes/MessagingService
- https://create.roblox.com/docs/reference/engine/classes/TeleportService
