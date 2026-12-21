---
name: roblox-input-systems
description: >
  Implements cross-platform Roblox input: ContextActionService and
  UserInputService bindings, action priorities, gamepad deadzones, mobile touch
  controls, input buffering, rebinding with conflict checks and focus handling.
  Use for controller support, a rebind menu, drifting sticks, dropped presses
  or touch buttons that overlap movement.
---

# Roblox Input Systems

Read `../AGENT_EXECUTION_CONTRACT.md` first. Inspect the existing input abstraction before adding a second one.

## Inspect

1. Find existing `ContextActionService`, `UserInputService`, `PlayerScripts` controllers and GUI button handlers.
2. List current actions, keys, gamepad buttons, touch buttons and their priorities.
3. Check `GuiService.SelectedObject`, focus neighbors and modal behavior.
4. Determine target platforms from the project settings and the request.

Do not create a parallel input manager when the game already has one; extend the existing bindings.

## Design rules

- Bind **actions**, not raw keys. Gameplay code asks "was the ability action pressed", not "was E pressed".
- Use `ContextActionService:BindActionAtPriority` for gameplay so UI can sink input first. Set `createTouchButton` deliberately, with correct position and no overlap with the thumbstick/jump.
- Use `UserInputService.InputBegan`/`InputChanged` for continuous input (camera, aim, deadzone), not for one-shot actions that CAS can own.
- Respect `gameProcessedEvent`: do not act when the user is typing in a TextBox or interacting with UI.
- Apply a radial deadzone to thumbsticks (about 0.15–0.25, normalized), and treat the remaining magnitude as analog.
- Buffer one-shot presses for a short window (about 0.1–0.2 s) instead of dropping them during animation.
- Prevent double-firing from touch + gamepad + keyboard simultaneously.
- Unbind when the controller/UI closes, and restore previous bindings.
- Rebind menus must detect conflicts, reserve quit/back keys, and persist only allowlisted keys.

## Example: deadzone and buffered action

```lua
-- StarterPlayerScripts/InputController (example, adapt to the project)
local ContextActionService = game:GetService("ContextActionService")
local UserInputService = game:GetService("UserInputService")

local DEADZONE = 0.2
local BUFFER_SECONDS = 0.15

local move = Vector2.zero
local bufferedAction: string? = nil
local bufferExpires = 0

UserInputService.InputChanged:Connect(function(input, gameProcessed)
	if gameProcessed then
		return
	end
	if input.KeyCode == Enum.KeyCode.Thumbstick1 then
		local raw = Vector2.new(input.Position.X, input.Position.Y)
		local magnitude = math.min(raw.Magnitude, 1)
		if magnitude > DEADZONE then
			local scaled = (magnitude - DEADZONE) / (1 - DEADZONE)
			move = raw.Unit * scaled
		else
			move = Vector2.zero
		end
	end
end)

local function consumeAction(_name: string, state: Enum.UserInputState): Enum.ContextActionResult
	if state == Enum.UserInputState.Begin then
		bufferedAction = _name
		bufferExpires = os.clock() + BUFFER_SECONDS
	end
	return Enum.ContextActionResult.Sink
end

ContextActionService:BindActionAtPriority("Dodge", consumeAction, true, 2000, Enum.KeyCode.ButtonB, Enum.KeyCode.LeftShift)

-- Gameplay reads the buffer:
function consumeBuffered(actionName: string): boolean
	if bufferedAction == actionName and os.clock() <= bufferExpires then
		bufferedAction = nil
		return true
	end
	return false
end
```

## Platform parity

- **Keyboard/mouse:** show key hints, support WASD and arrows where sensible, handle focus in TextBoxes.
- **Gamepad:** every menu is reachable, focus is visible, Back closes a modal and restores focus.
- **Mobile:** touch targets at least 44–48 px, safe-area aware, never overlapping movement/jump, and hidden when a modal is open.
- **Rebinding:** per-action, with conflict detection, reset to default and persistence through the game's data layer.

## Acceptance checks

- Gameplay binds actions, not keys, through the existing input abstraction.
- `gameProcessedEvent` is respected, and input does not fire while typing.
- Thumbstick deadzone and buffering are implemented and tuned.
- Keyboard, gamepad and touch are each tested or marked NOT TESTED.
- Bindings are cleaned up on close/respawn, and rebinding detects conflicts.

## Peer skills

- `../roblox-cartoon-ui/SKILL.md` — routed specialist dependency.
- `../roblox-character-abilities/SKILL.md` — routed specialist dependency.
- `../roblox-testing-qa/SKILL.md` — routed specialist dependency.

## Starter templates

- `../scripts/InputController.luau` — cross-platform action binding and buffered input starter.

## Sources

- Roblox input documentation: https://create.roblox.com/docs/input
- Roblox UI documentation: https://create.roblox.com/docs/ui
