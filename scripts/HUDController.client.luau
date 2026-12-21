-- LocalScript: StarterGui/NexusStarterHUD/HUDController
-- Install this source with the Studio script editor / multi_edit, not by assigning LocalScript.Source at runtime.
local Players = game:GetService("Players")
local TweenService = game:GetService("TweenService")
local player = Players.LocalPlayer
local gui = script.Parent
local root = gui:WaitForChild("VitalsCluster")
local healthTrack = root:WaitForChild("HealthTrack")
local healthFill = healthTrack:WaitForChild("Fill")
local healthLabel = healthTrack:WaitForChild("HealthLabel")
local currencyLabel = root:WaitForChild("CurrencyLabel")

local CURRENCY_STAT_NAME = "Coins" -- change only after inspecting the game's real stat name
local healthTween: Tween? = nil

local function bindCharacter(character: Model)
    local humanoid = character:WaitForChild("Humanoid", 10)
    if not humanoid or not humanoid:IsA("Humanoid") then
        return
    end
    local function update()
        local maxHealth = math.max(1, humanoid.MaxHealth)
        local ratio = math.clamp(humanoid.Health / maxHealth, 0, 1)
        healthLabel.Text =
            string.format("%d / %d", math.ceil(humanoid.Health), math.ceil(maxHealth))
        if healthTween then
            healthTween:Cancel()
        end
        healthTween = TweenService:Create(healthFill, TweenInfo.new(0.15), {
            Size = UDim2.fromScale(ratio, 1),
        })
        healthTween:Play()
    end
    humanoid.HealthChanged:Connect(update)
    humanoid:GetPropertyChangedSignal("MaxHealth"):Connect(update)
    update()
end

local function bindCurrency()
    local leaderstats = player:FindFirstChild("leaderstats")
    if not leaderstats then
        currencyLabel.Text = "—"
        return
    end
    local stat = leaderstats:FindFirstChild(CURRENCY_STAT_NAME)
    if not stat or not (stat:IsA("IntValue") or stat:IsA("NumberValue")) then
        currencyLabel.Text = "—"
        return
    end
    local function update()
        currencyLabel.Text = string.format("%s: %s", CURRENCY_STAT_NAME, tostring(stat.Value))
    end
    stat.Changed:Connect(update)
    update()
end

if player.Character then
    task.spawn(bindCharacter, player.Character)
end
player.CharacterAdded:Connect(bindCharacter)
player.ChildAdded:Connect(function(child)
    if child.Name == "leaderstats" then
        bindCurrency()
    end
end)
bindCurrency()
