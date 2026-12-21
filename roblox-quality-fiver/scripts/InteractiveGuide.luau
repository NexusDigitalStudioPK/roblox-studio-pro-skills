--!strict
-- Reusable, server-safe guide marker helper.
-- This creates a local visual marker only when called by a LocalScript.
-- Do not use it to reveal hidden information or replace accessible instructions.

local TweenService = game:GetService("TweenService")
local Debris = game:GetService("Debris")

local InteractiveGuide = {}

function InteractiveGuide.ShowMarker(position: Vector3, lifetime: number?)
    assert(typeof(position) == "Vector3", "position must be Vector3")
    local duration = math.clamp(lifetime or 2.5, 0.5, 8)
    local marker = Instance.new("Part")
    marker.Name = "LocalGuideMarker"
    marker.Shape = Enum.PartType.Ball
    marker.Size = Vector3.new(0.7, 0.7, 0.7)
    marker.Position = position + Vector3.new(0, 2.2, 0)
    marker.Anchored = true
    marker.CanCollide = false
    marker.CanTouch = false
    marker.CanQuery = false
    marker.CastShadow = false
    marker.Material = Enum.Material.Neon
    marker.Color = Color3.fromRGB(80, 180, 255)
    marker.Parent = workspace

    local tween = TweenService:Create(
        marker,
        TweenInfo.new(0.7, Enum.EasingStyle.Sine, Enum.EasingDirection.InOut, -1, true),
        {
            Position = marker.Position + Vector3.new(0, 0.65, 0),
        }
    )
    tween:Play()
    task.delay(duration, function()
        if marker.Parent then
            tween:Cancel()
            marker:Destroy()
        end
    end)
    Debris:AddItem(marker, duration + 0.2)
    return marker
end

return InteractiveGuide
