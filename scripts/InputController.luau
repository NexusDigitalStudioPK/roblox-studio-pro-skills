--!strict
-- LocalScript: StarterPlayer/StarterPlayerScripts/InputController
-- Reviewed starter for cross-platform actions: deadzone, buffering and cleanup.
-- Adapt to the project's existing input abstraction; do not run two controllers.
local ContextActionService = game:GetService("ContextActionService")
local UserInputService = game:GetService("UserInputService")

local DEADZONE = 0.2
local BUFFER_SECONDS = 0.15
local PRIORITY = 2000

local InputController = {}

local moveVector = Vector2.zero
local bufferedAction: string? = nil
local bufferExpires = 0
local connections: { RBXScriptConnection } = {}
local boundActions: { string } = {}

local function onThumbstick(
    _name: string,
    _state: Enum.UserInputState,
    input: InputObject
): Enum.ContextActionResult
    local raw = Vector2.new(input.Position.X, input.Position.Y)
    local magnitude = math.min(raw.Magnitude, 1)
    if magnitude > DEADZONE then
        moveVector = raw.Unit * ((magnitude - DEADZONE) / (1 - DEADZONE))
    else
        moveVector = Vector2.zero
    end
    return Enum.ContextActionResult.Pass
end

local function onAction(actionName: string, state: Enum.UserInputState): Enum.ContextActionResult
    if state == Enum.UserInputState.Begin then
        bufferedAction = actionName
        bufferExpires = os.clock() + BUFFER_SECONDS
    end
    return Enum.ContextActionResult.Sink
end

function InputController.bind(
    actionName: string,
    keyboard: Enum.KeyCode,
    gamepad: Enum.KeyCode?,
    touch: boolean
)
    ContextActionService:BindActionAtPriority(
        actionName,
        onAction,
        touch,
        PRIORITY,
        keyboard,
        gamepad
    )
    table.insert(boundActions, actionName)
end

function InputController.getMoveVector(): Vector2
    return moveVector
end

function InputController.consumeBuffered(actionName: string): boolean
    if bufferedAction == actionName and os.clock() <= bufferExpires then
        bufferedAction = nil
        return true
    end
    return false
end

function InputController.start()
    table.insert(
        connections,
        UserInputService.InputChanged:Connect(function(input, gameProcessed)
            if gameProcessed then
                return
            end
            if input.KeyCode == Enum.KeyCode.Thumbstick1 then
                onThumbstick("thumbstick", input.UserInputState, input)
            end
        end)
    )
end

function InputController.stop()
    for _, connection in connections do
        connection:Disconnect()
    end
    table.clear(connections)
    for _, actionName in boundActions do
        ContextActionService:UnbindAction(actionName)
    end
    table.clear(boundActions)
    moveVector = Vector2.zero
    bufferedAction = nil
end

return InputController
