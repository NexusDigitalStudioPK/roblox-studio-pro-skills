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
