--!strict
-- ModuleScript: ServerScriptService/Modules/RemoteGuard
-- Reviewed starter for remote payload validation and per-player rate limiting.
-- It never changes game state by itself; callers still validate gameplay outcomes.
local Players = game:GetService("Players")

local MAX_STRING_LENGTH = 64

export type Guard = {
    allow: (player: Player) -> boolean,
    validateString: (value: any, maxLength: number?) -> string?,
    validateFiniteNumber: (value: any, min: number?, max: number?) -> number?,
    cleanup: (player: Player) -> (),
}

local RemoteGuard = {}

function RemoteGuard.new(requestsPerSecond: number): Guard
    assert(
        type(requestsPerSecond) == "number" and requestsPerSecond > 0,
        "requestsPerSecond must be positive"
    )
    local buckets: { [Player]: { tokens: number, updated: number } } = {}

    local function allow(player: Player): boolean
        local now = os.clock()
        local bucket = buckets[player]
        if not bucket then
            bucket = { tokens = requestsPerSecond, updated = now }
            buckets[player] = bucket
        end
        bucket.tokens =
            math.min(requestsPerSecond, bucket.tokens + (now - bucket.updated) * requestsPerSecond)
        bucket.updated = now
        if bucket.tokens < 1 then
            return false
        end
        bucket.tokens -= 1
        return true
    end

    local function validateString(value: any, maxLength: number?): string?
        local limit = maxLength or MAX_STRING_LENGTH
        if typeof(value) ~= "string" or #value == 0 or #value > limit then
            return nil
        end
        return value
    end

    local function validateFiniteNumber(value: any, min: number?, max: number?): number?
        if
            typeof(value) ~= "number"
            or value ~= value
            or value == math.huge
            or value == -math.huge
        then
            return nil
        end
        if (min and value < min) or (max and value > max) then
            return nil
        end
        return value
    end

    local function cleanup(player: Player)
        buckets[player] = nil
    end

    Players.PlayerRemoving:Connect(cleanup)
    return {
        allow = allow,
        validateString = validateString,
        validateFiniteNumber = validateFiniteNumber,
        cleanup = cleanup,
    }
end

return RemoteGuard
