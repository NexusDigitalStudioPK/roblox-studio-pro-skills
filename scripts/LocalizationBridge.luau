--!strict
-- ModuleScript: ReplicatedStorage/Modules/LocalizationBridge
-- Reviewed starter template for dynamic LocalizationTable queries and locale boundaries.

local LocalizationService = game:GetService("LocalizationService")
local Players = game:GetService("Players")

local LocalizationBridge = {}
local tableCache: LocalizationTable? = nil

local function getTable(): LocalizationTable?
    if tableCache then
        return tableCache
    end
    local found = LocalizationService:FindFirstChildOfClass("LocalizationTable")
    if found then
        tableCache = found
    end
    return tableCache
end

function LocalizationBridge.translate(key: string, locale: string?, fallback: string?): string
    local locTable = getTable()
    if not locTable then
        return fallback or key
    end

    local targetLocale = locale or LocalizationService.RobloxLocaleId
    local success, result = pcall(function()
        return locTable:GetTranslator(targetLocale):Translate(game, key)
    end)

    if success and result and #result > 0 then
        return result
    else
        return fallback or key
    end
end

function LocalizationBridge.formatDynamic(
    key: string,
    args: { [string]: string },
    locale: string?
): string
    local base = LocalizationBridge.translate(key, locale, key)
    for k, v in pairs(args) do
        base = string.gsub(base, "{" .. k .. "}", v)
    end
    return base
end

function LocalizationBridge.getPlayerLocale(player: Player): string
    local success, locale = pcall(function()
        return LocalizationService:GetCountryCodeForPlayerAsync(player)
    end)
    if success and locale then
        return locale
    end
    return LocalizationService.RobloxLocaleId
end

return LocalizationBridge
