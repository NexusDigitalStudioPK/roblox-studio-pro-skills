--!strict
-- ModuleScript: ServerScriptService/Modules/TextChatBridge
-- Reviewed starter template for TextChatService channels and safe TextService filtering.

local TextService = game:GetService("TextService")
local TextChatService = game:GetService("TextChatService")
local Players = game:GetService("Players")

local RATE_LIMIT_SECONDS = 60
local lastSubmissions: { [number]: number } = {}

local TextChatBridge = {}

function TextChatBridge.filterTextForPlayer(
    text: string,
    authorUserId: number,
    recipientPlayer: Player
): string?
    if #text == 0 or #text > 200 then
        return nil
    end

    local now = os.clock()
    local lastTime = lastSubmissions[authorUserId] or 0
    if now - lastTime < RATE_LIMIT_SECONDS then
        warn(("[TextChatBridge] Rate limit exceeded for UserId %d"):format(authorUserId))
        return nil
    end
    lastSubmissions[authorUserId] = now

    local filterResult: TextFilterResult? = nil
    local success, err = pcall(function()
        filterResult =
            TextService:FilterStringAsync(text, authorUserId, Enum.TextFilterContext.PublicText)
    end)

    if not success or not filterResult then
        warn(("[TextChatBridge] FilterStringAsync failed: %s"):format(tostring(err)))
        return nil
    end

    local filteredText: string? = nil
    local getSuccess, getErr = pcall(function()
        filteredText = filterResult:GetChatForUserAsync(recipientPlayer.UserId)
    end)

    if not getSuccess or not filteredText then
        warn(("[TextChatBridge] GetChatForUserAsync failed: %s"):format(tostring(getErr)))
        return nil
    end

    return filteredText
end

function TextChatBridge.createDirectChannel(channelName: string, requester: Player): TextChannel?
    local channel = Instance.new("TextChannel")
    channel.Name = channelName
    channel.Parent = TextChatService:FindFirstChild("TextChannels") or TextChatService

    local success = pcall(function()
        channel:SetDirectChatRequester(requester)
    end)

    if not success then
        warn(
            ("[TextChatBridge] Could not set direct chat requester for channel %s"):format(
                channelName
            )
        )
    end

    return channel
end

Players.PlayerRemoving:Connect(function(player)
    lastSubmissions[player.UserId] = nil
end)

return TextChatBridge
