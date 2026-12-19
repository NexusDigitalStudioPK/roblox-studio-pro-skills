--!strict
-- Client sends only the requested allowlisted zone key. The server decides validity and reward.

local ContextActionService = game:GetService("ContextActionService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local requestCapture = ReplicatedStorage
    :WaitForChild("Remotes")
    :WaitForChild("RequestCapture") :: RemoteEvent

local ACTION_NAME = "RequestCentralCapture"

local function requestCentralCapture(
    _actionName: string,
    inputState: Enum.UserInputState,
    _inputObject: InputObject
): Enum.ContextActionResult
    if inputState == Enum.UserInputState.Begin then
        requestCapture:FireServer("central")
    end
    return Enum.ContextActionResult.Sink
end

ContextActionService:BindAction(
    ACTION_NAME,
    requestCentralCapture,
    true,
    Enum.KeyCode.E,
    Enum.KeyCode.ButtonX
)
ContextActionService:SetTitle(ACTION_NAME, "Capture")
