-- Studio edit-time builder. Set APPLY_CHANGES=true only after inspecting StarterGui.
local APPLY_CHANGES = false
local GUI_NAME = "NexusStarterHUD"

if not APPLY_CHANGES then
    print("[HUD BUILDER] Dry run. Review target hierarchy, then set APPLY_CHANGES=true to create.")
    return
end

local StarterGui = game:GetService("StarterGui")
if StarterGui:FindFirstChild(GUI_NAME) then
    warn("[HUD BUILDER] GUI already exists; refusing to replace it:", GUI_NAME)
    return
end

local gui = Instance.new("ScreenGui")
gui.Name = GUI_NAME
gui.ResetOnSpawn = false
gui.IgnoreGuiInset = false
gui.DisplayOrder = 10
gui.ZIndexBehavior = Enum.ZIndexBehavior.Sibling

local root = Instance.new("Frame")
root.Name = "VitalsCluster"
root.AnchorPoint = Vector2.new(0, 1)
root.Position = UDim2.new(0, 20, 1, -20)
root.Size = UDim2.fromOffset(300, 82)
root.BackgroundColor3 = Color3.fromRGB(18, 21, 29)
root.BackgroundTransparency = 0.12
root.BorderSizePixel = 0
root.Parent = gui
local corner = Instance.new("UICorner")
corner.CornerRadius = UDim.new(0, 12)
corner.Parent = root
local sizeConstraint = Instance.new("UISizeConstraint")
sizeConstraint.MinSize = Vector2.new(240, 72)
sizeConstraint.MaxSize = Vector2.new(360, 96)
sizeConstraint.Parent = root

local function makeBar(name: string, top: number, height: number, fillColor: Color3)
    local track = Instance.new("Frame")
    track.Name = name .. "Track"
    track.Position = UDim2.fromOffset(12, top)
    track.Size = UDim2.new(1, -24, 0, height)
    track.BackgroundColor3 = Color3.fromRGB(8, 10, 14)
    track.BorderSizePixel = 0
    track.Parent = root
    local trackCorner = Instance.new("UICorner")
    trackCorner.CornerRadius = UDim.new(0, 6)
    trackCorner.Parent = track
    local fill = Instance.new("Frame")
    fill.Name = "Fill"
    fill.Size = UDim2.fromScale(1, 1)
    fill.BackgroundColor3 = fillColor
    fill.BorderSizePixel = 0
    fill.Parent = track
    local fillCorner = Instance.new("UICorner")
    fillCorner.CornerRadius = UDim.new(0, 6)
    fillCorner.Parent = fill
    return track
end

local hpTrack = makeBar("Health", 12, 20, Color3.fromRGB(65, 210, 110))
local hpLabel = Instance.new("TextLabel")
hpLabel.Name = "HealthLabel"
hpLabel.Size = UDim2.fromScale(1, 1)
hpLabel.BackgroundTransparency = 1
hpLabel.Font = Enum.Font.GothamBold
hpLabel.TextColor3 = Color3.new(1, 1, 1)
hpLabel.TextSize = 13
hpLabel.Text = "Health"
hpLabel.Parent = hpTrack

local currency = Instance.new("TextLabel")
currency.Name = "CurrencyLabel"
currency.Position = UDim2.fromOffset(12, 46)
currency.Size = UDim2.new(1, -24, 0, 22)
currency.BackgroundTransparency = 1
currency.Font = Enum.Font.GothamBold
currency.TextColor3 = Color3.fromRGB(255, 220, 110)
currency.TextSize = 15
currency.TextXAlignment = Enum.TextXAlignment.Left
currency.Text = "—"
currency.Parent = root

gui.Parent = StarterGui
print(
    "[HUD BUILDER] Created",
    gui:GetFullName(),
    "| Install HUDController.client.luau separately using the Studio script editor."
)
