# Remote contract checklist

For every client-to-server remote, document:
- Request name and schema version.
- Maximum payload size/collection length.
- Authenticated Player supplied by Roblox, never passed by the client.
- Permission, ownership, distance, state and cooldown checks.
- Server-side rate limit and duplicate-request behavior.
- Response/error vocabulary and client timeout behavior.

```lua
-- Server-side fixed-window example for a low-rate action.
local Players = game:GetService("Players")
local requestTimes: {[Player]: {windowStart: number, count: number}} = {}
local WINDOW_SECONDS = 2
local MAX_REQUESTS = 5

local function allowRequest(player: Player): boolean
    local now = os.clock()
    local bucket = requestTimes[player]
    if not bucket or now - bucket.windowStart >= WINDOW_SECONDS then
        requestTimes[player] = {windowStart = now, count = 1}
        return true
    end
    if bucket.count >= MAX_REQUESTS then
        return false
    end
    bucket.count += 1
    return true
end

Players.PlayerRemoving:Connect(function(player)
    requestTimes[player] = nil
end)
```

Call `allowRequest(player)` inside the server listener before work. Choose limits from measured legitimate usage; this simple fixed window can allow a burst at window boundaries, so use a token bucket for sensitive/high-rate actions.

Use RemoteEvent for one-way messages. Use RemoteFunction only if the caller truly needs a synchronous return and can handle yielding/failure.

Official references:
- https://create.roblox.com/docs/scripting/security/client-server-boundary
- https://create.roblox.com/docs/reference/engine/classes/RemoteEvent
