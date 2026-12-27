# DataStore read-modify-write boundary

This is a minimal example for an isolated test store. It is not a complete profile/session-locking system. Production code should reuse the project's existing profile library and schema migration.

```lua
local DataStoreService = game:GetService("DataStoreService")
local testStore = DataStoreService:GetDataStore("PlayerProfile_Test_v1")

local function addCoins(userId: number, amount: number): (boolean, string?)
    if amount <= 0 or amount > 10000 then
        return false, "amount_out_of_range"
    end

    local key = "u_" .. tostring(userId)
    local ok, result = pcall(function()
        return testStore:UpdateAsync(key, function(oldValue)
            local data = if type(oldValue) == "table" then oldValue else {}
            local coins = if type(data.Coins) == "number" then data.Coins else 0
            data.Coins = coins + amount
            data.SchemaVersion = 1
            return data
        end)
    end)

    if not ok then
        warn("Profile update failed:", result)
        return false, "datastore_error"
    end
    return true, nil
end
```

Do not use this example against production data. It omits session locking, receipt/claim idempotency, retry scheduling, shutdown coordination, migration rollback and concurrency ownership. The callback may be retried; do not place external side effects inside UpdateAsync.

Official guidance: https://create.roblox.com/docs/cloud-services/data-stores/best-practices
