--!strict
-- Opt-in, narrowly scoped lighting preset example.
-- This changes only the listed Lighting properties after a baseline is printed.
-- Review the game's artistic direction and set APPLY_CHANGES=true manually.
local APPLY_CHANGES = false

local Lighting = game:GetService("Lighting")
local TARGET = {
    Brightness = 2,
    ClockTime = 14,
    ExposureCompensation = 0,
    Ambient = Color3.fromRGB(110, 110, 125),
    OutdoorAmbient = Color3.fromRGB(135, 135, 150),
}

print(
    "[EnvironmentPolish] Baseline:",
    "Brightness",
    Lighting.Brightness,
    "ClockTime",
    Lighting.ClockTime,
    "Exposure",
    Lighting.ExposureCompensation,
    "Ambient",
    Lighting.Ambient,
    "OutdoorAmbient",
    Lighting.OutdoorAmbient
)

if APPLY_CHANGES then
    Lighting.Brightness = TARGET.Brightness
    Lighting.ClockTime = TARGET.ClockTime
    Lighting.ExposureCompensation = TARGET.ExposureCompensation
    Lighting.Ambient = TARGET.Ambient
    Lighting.OutdoorAmbient = TARGET.OutdoorAmbient
    print(
        "[EnvironmentPolish] Applied example values. Review in all map regions and revert if style/readability regresses."
    )
else
    print(
        "[EnvironmentPolish] Dry run only. Set APPLY_CHANGES=true after approval and baseline capture."
    )
end
