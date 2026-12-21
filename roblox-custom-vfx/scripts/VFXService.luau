--!strict
-- ModuleScript template: server-side allowlisted VFX broadcast.
-- Install in ServerScriptService or the project's existing server module location.
-- Call Broadcast only after the gameplay system has validated the underlying action.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local VFXService = {}

local REMOTE_FOLDER_NAME = "VFXRemotes"
local REMOTE_NAME = "PlayEffect"

local ALLOWED_EFFECTS: { [string]: boolean } = {
    AbilityImpact = true,
    AbilityCharge = true,
    LevelUp = true,
    DashTrail = true,
}

local MAX_POSITION_MAGNITUDE = 100000
local MAX_RADIUS = 250

local remote: RemoteEvent? = nil

local function getRemote(): RemoteEvent
    if remote and remote.Parent then
        return remote
    end
    local folder = ReplicatedStorage:FindFirstChild(REMOTE_FOLDER_NAME)
    if not folder then
        folder = Instance.new("Folder")
        folder.Name = REMOTE_FOLDER_NAME
        folder.Parent = ReplicatedStorage
    end
    local found = folder:FindFirstChild(REMOTE_NAME)
    if found and found:IsA("RemoteEvent") then
        remote = found
    else
        local event = Instance.new("RemoteEvent")
        event.Name = REMOTE_NAME
        event.Parent = folder
        remote = event
    end
    return remote :: RemoteEvent
end

local function validVector3(value: any): boolean
    return typeof(value) == "Vector3"
        and value.X == value.X
        and value.Y == value.Y
        and value.Z == value.Z
        and math.abs(value.X) <= MAX_POSITION_MAGNITUDE
        and math.abs(value.Y) <= MAX_POSITION_MAGNITUDE
        and math.abs(value.Z) <= MAX_POSITION_MAGNITUDE
end

function VFXService.Init()
    getRemote()
end

-- Payload is deliberately narrow. Add fields only when a real effect needs them.
function VFXService.Broadcast(
    effectId: string,
    position: Vector3,
    radius: number?,
    targetPlayer: Player?
)
    assert(ALLOWED_EFFECTS[effectId] == true, "Unregistered VFX effectId")
    assert(validVector3(position), "Invalid VFX position")
    local safeRadius = radius or 0
    assert(
        typeof(safeRadius) == "number" and safeRadius >= 0 and safeRadius <= MAX_RADIUS,
        "Invalid VFX radius"
    )

    local packet = {
        effectId = effectId,
        position = position,
        radius = safeRadius,
    }
    local event = getRemote()
    if targetPlayer then
        if targetPlayer.Parent == Players then
            event:FireClient(targetPlayer, packet)
        end
    else
        event:FireAllClients(packet)
    end
end

return VFXService
