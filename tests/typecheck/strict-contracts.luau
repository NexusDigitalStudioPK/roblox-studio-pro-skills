--!strict
-- Pure Luau contract fixture for luau-analyze in CI (no Roblox runtime globals required).

export type CaptureRequest = {
    zoneId: string,
}

local ALLOWED_ZONE_IDS: { [string]: boolean } = {
    central = true,
}

local function isValidCaptureRequest(value: unknown): boolean
    if typeof(value) ~= "table" then
        return false
    end

    local request = value :: { [string]: unknown }
    local zoneId = request.zoneId
    return typeof(zoneId) == "string" and ALLOWED_ZONE_IDS[zoneId] == true
end

return {
    isValidCaptureRequest = isValidCaptureRequest,
}
