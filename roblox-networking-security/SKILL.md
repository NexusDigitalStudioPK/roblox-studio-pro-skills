---
name: roblox-networking-security
description: >
  Designs and hardens Roblox client-server communication: RemoteEvents and
  RemoteFunctions, server authority, payload validation, per-player rate
  limits, hit validation, replication budgets and exploit resistance. Use when
  adding remotes, reviewing a trust boundary, or when an exploiter can spam,
  spoof or grant themselves outcomes.
---

# Roblox Networking & Remote Security

Read `../AGENT_EXECUTION_CONTRACT.md` first. Every remote is a public API that any client can call with arbitrary arguments at arbitrary times.

## Inventory before design

Inspect the actual place:

1. Search for every `RemoteEvent`, `RemoteFunction`, `UnreliableRemoteEvent`, and `BindableEvent` used across the client-server boundary.
2. For each remote, record: creator, parent container, who can fire it, who listens, payload shape, and what the server does with it.
3. Find remotes that grant currency, items, damage, unlocks, purchases, teleports or admin actions. These are the highest-risk paths.
4. Check whether server-only modules are reachable from replicated containers, and whether secrets, API keys or product configuration are stored there.
5. Capture baseline behavior and console output before changing anything.

## Trust boundary rules

- The client is untrusted. The server owns damage, rewards, currency, inventory, purchases, progression and unlocks.
- Clients may send intent only: an allowlisted action ID and minimal bounded parameters (direction, target hint, slot index).
- Never accept from a client: Instance paths, class names, script text, asset IDs to load, damage numbers, prices, reward amounts, cooldowns, or a claim that an action succeeded.
- The server recomputes range, line of sight, cooldown, state, ownership and hit results from its own data.
- RemoteFunction is for bounded server queries only. Never let a client call a server function that yields indefinitely; wrap work with timeouts and reject re-entrant calls.
- Do not put secrets in ReplicatedStorage, replicated modules or client-visible attributes.

## Validation contract

For every remote handler, validate in this order and fail closed:

1. Player and character exist and are alive.
2. Payload is a table or primitive of the expected type, with bounded string length, finite numbers and allowed enum values.
3. Action ID exists in a server allowlist.
4. Per-player rate limit passes (token bucket or last-call timestamp).
5. Gameplay state is eligible: equipped, not stunned, not in cooldown, correct team.
6. Server-computed geometry and target checks pass.
7. Apply the result once, idempotently, and log rejected abuse without spamming logs.

```lua
-- ServerScriptService/Modules/RemoteGuard (example, adapt to the project)
local Players = game:GetService("Players")

local MAX_STRING = 64
local MAX_REQUESTS_PER_SECOND = 10

local buckets: { [Player]: { tokens: number, updated: number } } = {}

local function allow(player: Player): boolean
	local now = os.clock()
	local bucket = buckets[player]
	if not bucket then
		bucket = { tokens = MAX_REQUESTS_PER_SECOND, updated = now }
		buckets[player] = bucket
	end
	local elapsed = now - bucket.updated
	bucket.tokens = math.min(MAX_REQUESTS_PER_SECOND, bucket.tokens + elapsed * MAX_REQUESTS_PER_SECOND)
	bucket.updated = now
	if bucket.tokens < 1 then
		return false
	end
	bucket.tokens -= 1
	return true
end

Players.PlayerRemoving:Connect(function(player)
	buckets[player] = nil
end)

local RemoteGuard = {}

function RemoteGuard.handle(player: Player, payload: any, doAction: (string) -> ()): boolean
	if not allow(player) then
		return false
	end
	if typeof(payload) ~= "table" then
		return false
	end
	local action = payload.action
	if typeof(action) ~= "string" or #action > MAX_STRING then
		return false
	end
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if not humanoid or humanoid.Health <= 0 then
		return false
	end
	doAction(action)
	return true
end

return RemoteGuard
```

## Hit validation

- Server computes the hitbox or raycast from server-known character position and facing, or re-simulates the client's claimed aim within a tolerance and lag window.
- Deduplicate targets per activation.
- Cap maximum range, vertical difference and hits per second.
- Never trust client-side `Touched` events or client-reported hit lists.

## Replication and spam resistance

- Bound how often a remote can replicate to all clients; batch cosmetic updates.
- Throttle VFX broadcasts through an allowlisted service after server validation.
- Disconnect connections on death, respawn, unequip and `PlayerRemoving`.
- Avoid `FireAllClients` with large tables; send minimal IDs and let clients read shared config.

## Exploit test matrix

| Attack | Expected |
|---|---|
| Fire with nil / string / huge table | Rejected, no state change |
| Unknown action ID | Rejected, no effect |
| Spam 1000 requests | Rate limited, no duplicate rewards |
| Claim out-of-range target | Server rejects |
| Replay a valid request | Idempotent, no double grant |
| Call from wrong state (dead/stunned) | Rejected |
| Inspect client for secrets | Nothing sensitive replicated |

## Peer skills

- `../roblox-gameplay-systems/SKILL.md` — combat state machines, hit validation and server authority.
- `../roblox-data-persistence/SKILL.md` — durable profile persistence and session lock integrity.
- `../roblox-testing-qa/SKILL.md` — multiplayer exploit testing and assertion harnesses.

## Starter templates

- `../scripts/RemoteGuard.luau` — payload type validation and rate limiting guard module.

## Acceptance checks

- Every remote handler validates type, bounds, allowlist, rate, state and server-computed outcome.
- No remote can grant damage, currency, items, purchases or unlocks on client input alone.
- Rate limits are per player and cleaned up on leave.
- Rejected requests are logged without leaking sensitive data or flooding output.
- The exploit test matrix is executed in a test place or Studio multiplayer, with results recorded.

## Sources

- Roblox scripting documentation: https://create.roblox.com/docs/scripting
- Roblox client-server boundary guidance: https://create.roblox.com/docs/scripting/security/client-server-boundary
