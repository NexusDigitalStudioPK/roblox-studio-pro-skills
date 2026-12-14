# Cartoon UI Components and Integration

## Inspect, don't replace
Audit the current StarterGui/PlayerGui, screen order, shared theme, scaling, existing buttons, controller focus, and game data wiring. Extend existing UI where possible. Never disable every GUI by name pattern or destroy an existing screen to make room for a new one.

## Components
- Panel/card with consistent padding, corner radius, border, and hierarchy.
- Button with idle/hover/pressed/disabled/loading states.
- Progress bar with numeric label for accessibility.
- Empty/loading/error states for asynchronous data.
- Responsive layout using scale, constraints, safe-area awareness and scrolling.

## Cross-device interaction
- Use GuiButton.Activated for touch, mouse and gamepad.
- Support deterministic Selectable navigation and visible focus.
- Do not use color alone to communicate state.
- Respect reduced-motion preference; avoid mandatory pulsing and camera shake.
- Verify in actual supported device emulation and inspect clipped text/overlaps.

## Data and security
- UI reads real server-authoritative state. It may send a request, but the server validates and commits the action.
- Never invent the game's currency name, balances, item IDs, price, or purchase result.
- Developer Products use the server receipt flow and idempotent grant path; Game Pass ownership is checked using the supported server-side pattern.
- Do not assign LocalScript.Source from an ordinary runtime Luau command. Create/edit scripts using Studio's script editor or supported MCP edit operation.

## Templates
- scripts/CartoonUIFactory.luau: reusable panel and button constructors.
- scripts/build_aaa_player_hud.luau: opt-in HUD shell builder.
- scripts/HUDController.client.luau: separate client controller template.
- scripts/build_shop_ui_template.luau: opt-in empty shop shell; not a catalogue or purchase system.
- scripts/audit_ui.luau: read-only UI audit.


## Rich window and tactile button composition

The supplied source pack's factory demonstrates a card/window made from a shadow backing, framed panel, recessed content well, ribbon header, close badge, and cap-style button. The revised scripts/CartoonUIFactory.luau keeps these components while adding reduced-motion handling and safer preview ownership.

## ViewportFrame ownership

Refresh only the WorldModel and Camera created by the UI factory. Do not clear all descendants of a ViewportFrame; a user interface may contain other owned components or annotations. The current factory tags its own preview objects and removes only those on refresh.

## Interaction and accessibility

Use Activated for actual action, preserve/restore GuiService.SelectedObject when a modal opens/closes, and provide a visible focus style for gamepad. Reduced-motion users should not be forced through spring-scale/shake animations.
