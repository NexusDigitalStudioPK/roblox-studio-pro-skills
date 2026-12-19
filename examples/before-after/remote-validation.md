# Before/After: Secure a Territory Remote

This example is instructional. The first version is intentionally unsafe and must not be copied into a live experience.

## Before — client-controlled outcome (unsafe)

```lua
CaptureRemote.OnServerEvent:Connect(function(player, zone, reward, clientPosition)
    player.leaderstats.Coins.Value += reward
    zone.Owner.Value = player.Name
end)
```

Problems:
- The client chooses the target instance, reward amount and claimed position.
- No type/allowlist validation, state check, distance check or rate limit exists.
- A caller can replay the request or pass an unrelated object.

## After — client requests intent; server validates

```lua
requestCapture.OnServerEvent:Connect(function(player, requestedZoneId)
    if typeof(requestedZoneId) ~= "string" or requestedZoneId ~= "central" then
        return
    end

    local character = player.Character
    local root = character and character:FindFirstChild("HumanoidRootPart")
    if not root or not root:IsA("BasePart") then
        return
    end

    if (root.Position - centralZone.Position).Magnitude > MAX_DISTANCE then
        return
    end

    if not rateLimiter:Allow(player.UserId, "capture") then
        return
    end

    -- Server selects the trusted zone and derives the reward from game state.
    awardServerDefinedCapture(player, centralZone)
end)
```

The complete runnable example is in `examples/territory-demo/`. It uses a pure allowlist helper, server-owned character position, a per-player cooldown and a fixed server-side reward counter. It is intentionally not a persistence example.
