# NPC navigation with bounded recovery

Use PathfindingService for logical routes, then let the NPC's Humanoid traverse returned waypoints. Do not describe the system as a NavMesh API.

```lua
local PathfindingService = game:GetService("PathfindingService")

local function computeWaypoints(
    startPosition: Vector3,
    goalPosition: Vector3
): {PathWaypoint}?
    local path = PathfindingService:CreatePath({
        AgentRadius = 2,
        AgentHeight = 5,
        AgentCanJump = true,
        WaypointSpacing = 4,
    })

    local ok, err = pcall(function()
        path:ComputeAsync(startPosition, goalPosition)
    end)
    if not ok then
        warn("Path computation failed:", err)
        return nil
    end
    if path.Status ~= Enum.PathStatus.Success then
        return nil
    end
    return path:GetWaypoints()
end
```

Implementation requirements:
- Use dimensions and jump capability matching the actual rig.
- Check `Path.Status`; do not follow incomplete paths.
- Connect `Path.Blocked` and invalidate/recompute only when the blocked waypoint is ahead of the NPC.
- Bound retries and add a cooldown; do not recompute every Heartbeat.
- Handle missing/dead Humanoid, target removal, NPC despawn and cancellation.
- Test narrow doors, moving obstacles, jump gaps, crowded routes and server load.

Official API: https://create.roblox.com/docs/reference/engine/classes/PathfindingService
