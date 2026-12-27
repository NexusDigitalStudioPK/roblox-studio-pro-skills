# Server-owned combat request

The client sends intent, never a target Humanoid, damage amount, reward, or final hit result. The server derives the origin from the equipped server-known tool/character and performs the raycast itself.

```lua
-- ServerScriptService/Combat.server.lua
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Workspace = game:GetService("Workspace")

local fireRequest = ReplicatedStorage.Remotes:WaitForChild("FireRequest")
local MAX_RANGE = 300
local COOLDOWN = 0.18
local lastShotAt: {[Player]: number} = {}

local function finiteVector3(value: any): boolean
    return typeof(value) == "Vector3"
        and value.X == value.X and value.Y == value.Y and value.Z == value.Z
        and math.abs(value.X) < 1e5
        and math.abs(value.Y) < 1e5
        and math.abs(value.Z) < 1e5
end

fireRequest.OnServerEvent:Connect(function(player: Player, aimDirection: any)
    if not finiteVector3(aimDirection) then return end
    if aimDirection.Magnitude < 0.9 or aimDirection.Magnitude > 1.1 then return end

    local now = os.clock()
    if now - (lastShotAt[player] or 0) < COOLDOWN then return end

    local character = player.Character
    if not character then return end
    local humanoid = character:FindFirstChildOfClass("Humanoid")
    local root = character:FindFirstChild("HumanoidRootPart")
    if not humanoid or humanoid.Health <= 0 or not root then return end

    -- Replace this with the game's server-owned equipped-tool check.
    if not character:FindFirstChildOfClass("Tool") then return end

    lastShotAt[player] = now
    local params = RaycastParams.new()
    params.FilterType = Enum.RaycastFilterType.Exclude
    params.FilterDescendantsInstances = {character}

    local origin = root.Position
    local result = Workspace:Raycast(origin, aimDirection.Unit * MAX_RANGE, params)
    if not result then return end

    local model = result.Instance:FindFirstAncestorOfClass("Model")
    local targetHumanoid = model and model:FindFirstChildOfClass("Humanoid")
    if not targetHumanoid or targetHumanoid.Health <= 0 then return end
    if model == character then return end

    -- Apply server-defined damage only after game-specific team, range,
    -- line-of-sight, invulnerability and weapon-state checks.
    targetHumanoid:TakeDamage(20)
end)

game:GetService("Players").PlayerRemoving:Connect(function(player)
    lastShotAt[player] = nil
end)
```

**Adapt before use:** This is a minimal pattern, not a drop-in weapon. Add server-owned ammo/reload state, team rules, muzzle origin, obstruction policy, lag compensation if justified, and a token-bucket limiter for high-frequency weapons. Never accept client damage or client-selected victims.

API reference: https://create.roblox.com/docs/reference/engine/classes/RemoteEvent and https://create.roblox.com/docs/reference/engine/datatypes/RaycastParams
