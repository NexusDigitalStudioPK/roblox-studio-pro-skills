--!strict
-- ModuleScript: ServerScriptService/Modules/MemoryStoreQueue
-- Reviewed starter template for MemoryStore cross-server queueing and TeleportService recovery.

local MemoryStoreService = game:GetService("MemoryStoreService")
local TeleportService = game:GetService("TeleportService")
local Players = game:GetService("Players")

local QUEUE_NAME = "GlobalMatchmakingQueue_v1"
local VISIBILITY_TIMEOUT = 30 -- seconds
local EXPIRATION = 600 -- seconds

export type QueueItem = {
    UserId: number,
    PartySize: number,
    Rating: number,
    Timestamp: number,
}

local MemoryStoreQueue = {}
local queue = MemoryStoreService:GetQueue(QUEUE_NAME)

function MemoryStoreQueue.enqueue(
    player: Player,
    partySize: number?,
    rating: number?
): (boolean, string?)
    local item: QueueItem = {
        UserId = player.UserId,
        PartySize = partySize or 1,
        Rating = rating or 1000,
        Timestamp = os.time(),
    }

    local success, err = pcall(function()
        queue:AddAsync(item, EXPIRATION, item.Rating)
    end)

    if success then
        return true, nil
    else
        return false, tostring(err)
    end
end

function MemoryStoreQueue.dequeueBatch(batchSize: number): { QueueItem }
    local items: { QueueItem } = {}
    local success, result = pcall(function()
        return queue:ReadAsync(batchSize, false, VISIBILITY_TIMEOUT)
    end)

    if success and result then
        for _, entry in ipairs(result) do
            table.insert(items, entry)
        end
    end

    return items
end

function MemoryStoreQueue.teleportMatch(
    players: { Player },
    targetPlaceId: number
): (boolean, string?)
    if #players == 0 then
        return false, "No players provided for teleport"
    end

    local options = Instance.new("TeleportOptions")
    options.ShouldReserveServer = true

    local success, err = pcall(function()
        TeleportService:TeleportPartyAsync(targetPlaceId, players, options)
    end)

    if success then
        return true, nil
    else
        return false, tostring(err)
    end
end

return MemoryStoreQueue
