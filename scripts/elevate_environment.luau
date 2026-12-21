-- Opt-in environment preset. Safe default is a dry run.
-- Set BOTH flags true only after inspecting the current look and approving global Lighting edits.
local PRESET = "StylizedDay" -- StylizedDay | DungeonNight | SciFiNeon
local APPLY_PRESET = false
local CONFIRM_GLOBAL_LIGHTING_CHANGE = false
local ADD_AMBIENT_DUST = false
local DUST_CENTER_PART_NAME = "AmbientLifeAnchor"

local presets = {
    StylizedDay = {
        ClockTime = 14.5,
        Brightness = 2.2,
        Ambient = Color3.fromRGB(130, 138, 152),
        OutdoorAmbient = Color3.fromRGB(150, 158, 172),
    },
    DungeonNight = {
        ClockTime = 2.0,
        Brightness = 1.2,
        Ambient = Color3.fromRGB(28, 32, 46),
        OutdoorAmbient = Color3.fromRGB(38, 44, 64),
    },
    SciFiNeon = {
        ClockTime = 20.5,
        Brightness = 1.6,
        Ambient = Color3.fromRGB(45, 52, 82),
        OutdoorAmbient = Color3.fromRGB(65, 75, 110),
    },
}

local config = presets[PRESET]
assert(config, "[ENVIRONMENT] Unknown preset: " .. PRESET)
print("[ENVIRONMENT PREVIEW] Preset:", PRESET, "| Apply:", APPLY_PRESET)

if APPLY_PRESET and CONFIRM_GLOBAL_LIGHTING_CHANGE then
    local lighting = game:GetService("Lighting")
    lighting.ClockTime = config.ClockTime
    lighting.Brightness = config.Brightness
    lighting.Ambient = config.Ambient
    lighting.OutdoorAmbient = config.OutdoorAmbient
    print("[ENVIRONMENT] Explicitly applied selected global Lighting values.")
else
    print("[ENVIRONMENT] Dry run only. No Lighting properties changed.")
end

if ADD_AMBIENT_DUST then
    assert(
        APPLY_PRESET and CONFIRM_GLOBAL_LIGHTING_CHANGE,
        "[ENVIRONMENT] Dust requires both explicit apply confirmations."
    )
    local anchor = workspace:FindFirstChild(DUST_CENTER_PART_NAME, true)
    assert(
        anchor and anchor:IsA("BasePart"),
        "[ENVIRONMENT] Create/review an existing BasePart named "
            .. DUST_CENTER_PART_NAME
            .. " at the intended location."
    )
    if anchor:FindFirstChild("SkillAmbientDust") then
        warn("[ENVIRONMENT] Dust emitter already exists; skipping duplicate.")
    else
        local emitter = Instance.new("ParticleEmitter")
        emitter.Name = "SkillAmbientDust"
        emitter.Rate = 8
        emitter.Lifetime = NumberRange.new(4, 7)
        emitter.Speed = NumberRange.new(0.4, 1.2)
        emitter.LightEmission = 0.25
        emitter.Size = NumberSequence.new(0.08)
        emitter.Parent = anchor
        print("[ENVIRONMENT] Added dust to approved anchor:", anchor:GetFullName())
    end
end
