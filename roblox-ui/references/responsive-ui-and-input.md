```lua
-- LocalScript: one action bound across keyboard/gamepad; touch button optional.
local ContextActionService = game:GetService("ContextActionService")

local ACTION_NAME = "ToggleInventory"

local function onInventoryAction(
    _actionName: string,
    inputState: Enum.UserInputState,
    _inputObject: InputObject
): Enum.ContextActionResult
    if inputState == Enum.UserInputState.Begin then
        -- Call the existing UI controller; do not perform purchases here.
        print("Inventory requested")
    end
    return Enum.ContextActionResult.Sink
end

ContextActionService:BindAction(
    ACTION_NAME,
    onInventoryAction,
    true,
    Enum.KeyCode.I,
    Enum.KeyCode.ButtonY
)

-- On screen/controller teardown:
-- ContextActionService:UnbindAction(ACTION_NAME)
```

- Prefer GuiButton.Activated for buttons that must work across mouse, touch and gamepad.
- Use UIListLayout/UIGridLayout, UIPadding, UIAspectRatioConstraint and UISizeConstraint rather than fixed pixel coordinates.
- Verify ScreenGui inset/safe-area behavior and navigation selection in the actual viewport.
- Unbind actions and disconnect signals when the UI controller is destroyed.
- Do not use a client click as proof of purchase or inventory ownership.

Official API: https://create.roblox.com/docs/reference/engine/classes/ContextActionService
