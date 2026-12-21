-- Read-only UI audit. Never enables, disables, deletes, or resizes a GUI.
local Players = game:GetService("Players")
local player = Players.LocalPlayer
local root = if player then player:FindFirstChildOfClass("PlayerGui") else nil
root = root or game:GetService("StarterGui")

local screens, buttons, tinyTargets, longLabels = 0, 0, 0, 0
for _, item in ipairs(root:GetDescendants()) do
    if item:IsA("ScreenGui") then
        screens += 1
    end
    if item:IsA("TextButton") or item:IsA("ImageButton") then
        buttons += 1
        if item.AbsoluteSize.X > 0 and (item.AbsoluteSize.X < 32 or item.AbsoluteSize.Y < 32) then
            tinyTargets += 1
            warn("[UI REVIEW] Small interactive target:", item:GetFullName(), item.AbsoluteSize)
        end
    end
    if item:IsA("TextLabel") or item:IsA("TextButton") or item:IsA("TextBox") then
        if item.Text and #item.Text > 80 then
            longLabels += 1
            warn("[UI REVIEW] Long text; verify wrapping/truncation:", item:GetFullName())
        end
    end
end

print(
    string.format(
        "[READ-ONLY UI AUDIT] Root=%s | ScreenGuis=%d Buttons=%d SmallTargets=%d LongTexts=%d",
        root:GetFullName(),
        screens,
        buttons,
        tinyTargets,
        longLabels
    )
)
