--!strict
-- Demo only: in-memory territory points reset when the server shuts down.
-- This script deliberately does not create a DataStore or write live player data.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local remotes = ReplicatedStorage:WaitForChild("Remotes")
local requestCapture = remotes:WaitForChild("RequestCapture") :: RemoteEvent
local shared = ReplicatedStorage:WaitForChild("Shared")
local captureValidation = require(shared:WaitForChild("CaptureValidation"))

local capturePoint = workspace:FindFirstChild("CentralCapturePoint")
if not capturePoint then
    local createdPoint = Instance.new("Part")
    createdPoint.Name = "CentralCapturePoint"
    createdPoint.Anchored = true
    createdPoint.Size = Vector3.new(8, 1, 8)
    createdPoint.Position = Vector3.new(0, 2, 0)
    createdPoint.Color = Color3.fromRGB(65, 130, 220)
    createdPoint.Parent = workspace
    capturePoint = createdPoint
end

assert(capturePoint:IsA("BasePart"), "CentralCapturePoint must be a BasePart")

local lastRequestAt: { [number]: number } = {}
local requestInterval = 1.25
local maxDistance = 14

local function onCaptureRequest(player: Player, untrustedZoneId: unknown)
    if not captureValidation.isValidZoneId(untrustedZoneId) then
        return
    end

    local now = os.clock()
    local previous = lastRequestAt[player.UserId] or 0
    if now - previous < requestInterval then
        return
    end

    local character = player.Character
    if not character then
        return
    end

    local root = character:FindFirstChild("HumanoidRootPart")
    if not root or not root:IsA("BasePart") then
        return
    end

    -- Never accept position, distance, reward amount or target instance from the client.
    if (root.Position - capturePoint.Position).Magnitude > maxDistance then
        return
    end

    lastRequestAt[player.UserId] = now
    local currentPoints = player:GetAttribute("TerritoryPoints")
    if typeof(currentPoints) ~= "number" then
        currentPoints = 0
    end

    player:SetAttribute("TerritoryPoints", currentPoints + 1)
end

requestCapture.OnServerEvent:Connect(onCaptureRequest)

Players.PlayerRemoving:Connect(function(player: Player)
    lastRequestAt[player.UserId] = nil
end)
