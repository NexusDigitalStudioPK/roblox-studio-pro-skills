--!strict
-- Pure validation helper so CI can type-check the decision logic without Roblox runtime stubs.

local ALLOWED_ZONE_IDS: { [string]: boolean } = {
    central = true,
}

local function isValidZoneId(value: unknown): boolean
    return typeof(value) == "string" and ALLOWED_ZONE_IDS[value] == true
end

return {
    isValidZoneId = isValidZoneId,
}
