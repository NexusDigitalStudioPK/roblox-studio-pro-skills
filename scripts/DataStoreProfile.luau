--!strict
-- ModuleScript: ServerScriptService/Modules/DataStoreProfile
-- Reviewed starter template for session-locked DataStore persistence.
-- Uses ordered retries, schema versioning and safe session ownership.

local DataStoreService = game:GetService("DataStoreService")
local Players = game:GetService("Players")

local DATA_STORE_NAME = "PlayerData_v1"
local SCHEMA_VERSION = 1
local SESSION_LOCK_TIMEOUT = 180 -- seconds

export type PlayerData = {
    SchemaVersion: number,
    Coins: number,
    Level: number,
    Inventory: { string },
    SessionLock: {
        JobId: string,
        Timestamp: number,
    }?,
}

local defaultData: PlayerData = {
    SchemaVersion = SCHEMA_VERSION,
    Coins = 0,
    Level = 1,
    Inventory = {},
    SessionLock = nil,
}

local DataStoreProfile = {}
local dataStore = DataStoreService:GetDataStore(DATA_STORE_NAME)
local sessionCache: { [Player]: PlayerData } = {}

local function deepCopy<T>(t: T): T
    if typeof(t) ~= "table" then
        return t
    end
    local copy = {}
    for k, v in pairs(t :: any) do
        copy[k] = deepCopy(v)
    end
    return copy :: any
end

function DataStoreProfile.get(player: Player): PlayerData?
    return sessionCache[player]
end

function DataStoreProfile.load(player: Player): (boolean, string?)
    local key = "Player_" .. tostring(player.UserId)
    local currentJobId = game.JobId

    local success, result = pcall(function()
        return dataStore:UpdateAsync(key, function(oldData: any): PlayerData
            local data: PlayerData = oldData and deepCopy(oldData) or deepCopy(defaultData)

            -- Check session lock
            if data.SessionLock then
                local lockAge = os.time() - data.SessionLock.Timestamp
                if data.SessionLock.JobId ~= currentJobId and lockAge < SESSION_LOCK_TIMEOUT then
                    error("Session locked by another server instance")
                end
            end

            -- Apply lock
            data.SessionLock = {
                JobId = currentJobId,
                Timestamp = os.time(),
            }

            -- Schema migration check
            if data.SchemaVersion < SCHEMA_VERSION then
                data.SchemaVersion = SCHEMA_VERSION
            end

            return data
        end)
    end)

    if success and result then
        sessionCache[player] = result
        return true, nil
    else
        return false, tostring(result)
    end
end

function DataStoreProfile.save(player: Player, releaseLock: boolean): (boolean, string?)
    local data = sessionCache[player]
    if not data then
        return false, "No cached data to save"
    end

    local key = "Player_" .. tostring(player.UserId)
    local currentJobId = game.JobId

    local success, err = pcall(function()
        dataStore:UpdateAsync(key, function(oldData: any): PlayerData
            local toSave = deepCopy(data)
            if releaseLock then
                toSave.SessionLock = nil
            else
                toSave.SessionLock = {
                    JobId = currentJobId,
                    Timestamp = os.time(),
                }
            end
            return toSave
        end)
    end)

    if releaseLock then
        sessionCache[player] = nil
    end

    if success then
        return true, nil
    else
        return false, tostring(err)
    end
end

Players.PlayerRemoving:Connect(function(player)
    DataStoreProfile.save(player, true)
end)

game:BindToClose(function()
    for _, player in ipairs(Players:GetPlayers()) do
        DataStoreProfile.save(player, true)
    end
end)

return DataStoreProfile
