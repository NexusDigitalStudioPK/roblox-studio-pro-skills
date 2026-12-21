---
name: roblox-cartoon-ui
description: >
  Designs and implements Roblox HUDs, shops, inventories, quest panels, settings, modals, and
  interactive UI with responsive layouts, accessible input states, gamepad focus, live data wiring,
  and Studio playtest verification.
---

# Roblox Cartoon & Game UI

Read `../AGENT_EXECUTION_CONTRACT.md`. When asked to build UI, inspect the existing PlayerGui/StarterGui/StarterPlayerScripts, UI modules, remotes, player stats, and design language; then implement the requested interface rather than returning only a mockup.

## Workflow

1. Inspect current UI hierarchy, shared components/theme, gameplay data source, and all scripts/remotes used by the screen.
2. Capture current appearance and determine whether a new screen, an extension, or a small improvement is best.
3. Define responsive hierarchy, states, exact data binding, accessibility behavior, and gamepad navigation.
4. Reuse existing theme/components where possible. Do not disable or destroy other ScreenGuis by name heuristics.
5. Create required ModuleScripts/LocalScripts through Studio's script editing interface (for example `multi_edit`); never assign `Script.Source` from ordinary runtime Luau.
6. Wire data through existing values/remotes. UI can request server actions but never decide currency, ownership, purchase success, or reward eligibility.
7. Test touch, desktop, and gamepad if supported. Verify focus, safe areas, scaling, scrolling, selected/disabled/loading/empty/error states, and console output.

## Interaction requirements

- Use `Activated` for cross-input button actions.
- Support clear default, hover (where applicable), pressed, selected/equipped, disabled/locked, loading, empty, and error states.
- Respect `GuiService.ReducedMotionEnabled`.
- Maintain readable contrast and dynamic text size; don't rely on color alone.
- Use genuine icons or in-game visual assets. Never ship `rbxassetid://0`, placeholder IDs, sample product prices, or fabricated item data.
- Make the UI adapt to actual stat names and currency formats in the project.

## Script templates

- `scripts/CartoonUIFactory.luau`
- `scripts/build_aaa_player_hud.luau`
- `scripts/build_shop_ui_template.luau`
- `scripts/audit_ui.luau`
- `references/cartoon-ui-components.md`

Treat builders as templates; inspect their changes and adapt them before running.


## Extended UI craft and verification standards (reviewed from the supplied source pack)

### Seven interaction states
Every interactive control must have clear:
1. Default.
2. Hover (where pointer input exists).
3. Pressed.
4. Selected/equipped/focused.
5. Disabled/locked with an explanation.
6. Empty/no-content.
7. Loading/pending (and error feedback where data fails).

Use GuiButton.Activated for touch/mouse/gamepad activation. Do not rely on color alone for state. Maintain readable contrast; a 4.5:1 text/background contrast target is a useful accessibility guideline, with outlines or typography adjustments where needed. Verify with the actual game palette rather than assuming one preset.

### Stylized UI craft
A reusable UI factory may create a card/window, shadow backing, header ribbon, tactile cap button, close badge, progress bar and model preview. Keep hierarchy, padding, type scale and component states consistent. Do not require cartoon styling if the game's established visual language is different.

### ViewportFrame safety
For a 3D preview, clone only the intended model into a dedicated WorldModel owned by that preview. When refreshing, remove only the previous preview container created by the skill; never call ClearAllChildren on a user-owned ViewportFrame unless its entire content is known to be disposable.

### Gamepad focus
When opening a modal, remember GuiService.SelectedObject, move focus to its first meaningful CTA/item when gamepad is enabled, and restore previous focus on close. Ensure Close/Back behavior works and focus does not get lost when the selected item becomes hidden or removed.

### Multi-device verification matrix
- Small phone around 375×667: no clipped headers, buttons clear of movement/jump controls, scrolling and safe-area handling work.
- Desktop around 1920×1080: panels respect UISizeConstraint/MaxSize and do not stretch awkwardly.
- Gamepad: D-pad/stick can reach every control, selection is visible, and Back/Close restores focus.
Treat these as representative test cases, not a claim that all devices or viewports have been tested.
## Acceptance checks

- Every interactive control has the seven interaction states, including disabled with an explanation.
- Modal gamepad focus enters the modal and is restored on close.
- The UI never decides currency, ownership, purchase success or reward eligibility.
- Touch (375x667), desktop (1920x1080) and gamepad are verified, or explicitly marked untested.
- No `rbxassetid://0`, placeholder prices or fabricated item data is shipped.

## Peer skills

- `../roblox-localization/SKILL.md` — routed specialist dependency.
- `../roblox-player-communications/SKILL.md` — routed specialist dependency.
- `../roblox-input-systems/SKILL.md` — routed specialist dependency.

## Starter templates

- `../AGENT_EXECUTION_CONTRACT.md` — required execution, safety and completion contract.

## Sources

- Roblox UI documentation: https://create.roblox.com/docs/ui
