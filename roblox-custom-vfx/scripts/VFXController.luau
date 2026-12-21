--!strict
-- Client ModuleScript: local-only cosmetic renderer.
-- Replace these simple placeholder recipes with the project's authored assets.
-- This module never changes damage, hitboxes, rewards, or replicated gameplay state.

local Debris = game:GetService("Debris")
local TweenService = game:GetService("TweenService")
local Workspace = game:GetService("Workspace")

local VFXController = {}
local MAX_ACTIVE_EFFECTS = 40
local DEFAULT_LIFETIME = 1.4
local activeCount = 0

local function makeFolder(): Folder
    local folder = Workspace:FindFirstChild("ClientTransientVFX")
    if folder and folder:IsA("Folder") then
        return folder
    end
    local created = Instance.new("Folder")
    created.Name = "ClientTransientVFX"
    created.Parent = Workspace
    return created
end

local function spawnRing(position: Vector3, radius: number)
    if activeCount >= MAX_ACTIVE_EFFECTS then
        return
    end
    activeCount += 1
    local part = Instance.new("Part")
    part.Name = "LocalVFX_ImpactRing"
    part.Shape = Enum.PartType.Cylinder
    part.Size = Vector3.new(0.12, 1, 1)
    part.CFrame = CFrame.new(position) * CFrame.Angles(0, 0, math.rad(90))
    part.Anchored = true
    part.CanCollide = false
    part.CanTouch = false
    part.CanQuery = false
    part.CastShadow = false
    part.Material = Enum.Material.Neon
    part.Color = Color3.fromRGB(255, 190, 225)
    part.Transparency = 0.18
    part.Parent = makeFolder()

    local diameter = math.clamp(radius * 2, 3, 60)
    local tween = TweenService:Create(
        part,
        TweenInfo.new(0.42, Enum.EasingStyle.Quad, Enum.EasingDirection.Out),
        {
            Size = Vector3.new(0.12, diameter, diameter),
            Transparency = 1,
        }
    )
    tween:Play()
    task.delay(DEFAULT_LIFETIME, function()
        activeCount = math.max(0, activeCount - 1)
    end)
    Debris:AddItem(part, DEFAULT_LIFETIME)
end

local function spawnCharge(position: Vector3)
    if activeCount >= MAX_ACTIVE_EFFECTS then
        return
    end
    activeCount += 1
    local orb = Instance.new("Part")
    orb.Name = "LocalVFX_Charge"
    orb.Shape = Enum.PartType.Ball
    orb.Size = Vector3.one * 0.5
    orb.Position = position
    orb.Anchored = true
    orb.CanCollide = false
    orb.CanTouch = false
    orb.CanQuery = false
    orb.CastShadow = false
    orb.Material = Enum.Material.Neon
    orb.Color = Color3.fromRGB(185, 150, 255)
    orb.Parent = makeFolder()
    local tween = TweenService:Create(
        orb,
        TweenInfo.new(0.55, Enum.EasingStyle.Quad, Enum.EasingDirection.Out),
        {
            Size = Vector3.one * 4,
            Transparency = 1,
        }
    )
    tween:Play()
    task.delay(DEFAULT_LIFETIME, function()
        activeCount = math.max(0, activeCount - 1)
    end)
    Debris:AddItem(orb, DEFAULT_LIFETIME)
end

function VFXController.Play(packet: any)
    if typeof(packet) ~= "table" then
        return
    end
    if typeof(packet.effectId) ~= "string" or typeof(packet.position) ~= "Vector3" then
        return
    end
    if packet.effectId == "AbilityImpact" then
        local radius = typeof(packet.radius) == "number" and math.clamp(packet.radius, 0, 30) or 6
        spawnRing(packet.position, radius)
    elseif
        packet.effectId == "AbilityCharge"
        or packet.effectId == "LevelUp"
        or packet.effectId == "DashTrail"
    then
        spawnCharge(packet.position)
    end
end

return VFXController
