-- Studio edit-time shop shell builder. Does not add products or purchase behavior.
local APPLY_CHANGES = false
local GUI_NAME = "NexusShopShell"

if not APPLY_CHANGES then
    print("[SHOP BUILDER] Dry run. Set APPLY_CHANGES=true only after inspecting StarterGui.")
    return
end

local StarterGui = game:GetService("StarterGui")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local modules = ReplicatedStorage:FindFirstChild("Modules")
local factoryModule = modules and modules:FindFirstChild("CartoonUIFactory")
assert(
    factoryModule and factoryModule:IsA("ModuleScript"),
    "Install reviewed CartoonUIFactory ModuleScript in ReplicatedStorage/Modules first."
)
if StarterGui:FindFirstChild(GUI_NAME) then
    warn("[SHOP BUILDER] Existing GUI found; refusing to replace it:", GUI_NAME)
    return
end

local Factory = require(factoryModule)
local theme = {
    Surface = Color3.fromRGB(24, 28, 38),
    Outline = Color3.fromRGB(85, 100, 125),
    Text = Color3.fromRGB(245, 247, 252),
    Primary = Color3.fromRGB(65, 125, 235),
}
local gui = Instance.new("ScreenGui")
gui.Name = GUI_NAME
gui.ResetOnSpawn = false
gui.DisplayOrder = 20
gui.Parent = StarterGui

local panel = Factory.CreatePanel(
    gui,
    "ShopPanel",
    UDim2.fromScale(0.72, 0.72),
    UDim2.fromScale(0.14, 0.14),
    theme
)
local title = Instance.new("TextLabel")
title.Name = "Title"
title.Size = UDim2.new(1, -80, 0, 44)
title.Position = UDim2.fromOffset(20, 12)
title.BackgroundTransparency = 1
title.Text = "SHOP"
title.TextColor3 = theme.Text
title.Font = Enum.Font.GothamBlack
title.TextSize = 24
title.TextXAlignment = Enum.TextXAlignment.Left
title.Parent = panel

local close = Factory.CreateButton(panel, "CloseButton", "Close", UDim2.fromOffset(80, 36), theme)
close.Position = UDim2.new(1, -100, 0, 14)
close.Activated:Connect(function()
    panel.Visible = false
end)

local body = Instance.new("TextLabel")
body.Name = "InventoryNotConfigured"
body.Size = UDim2.new(1, -40, 1, -90)
body.Position = UDim2.fromOffset(20, 70)
body.BackgroundTransparency = 1
body.Text =
    "Shop catalogue is not connected yet. Populate this UI from the game's real server-owned item definitions."
body.TextWrapped = true
body.TextColor3 = theme.Text
body.Font = Enum.Font.Gotham
body.TextSize = 17
body.Parent = panel

print(
    "[SHOP BUILDER] Created empty shop shell. No product IDs, prices, purchase prompts, or rewards were fabricated."
)
