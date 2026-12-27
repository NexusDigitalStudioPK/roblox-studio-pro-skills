---
name: roblox-ui
description: >
  Builds responsive, accessible Roblox interfaces and player-facing flows:
  HUDs, menus, shops, inventory, onboarding, input and localization.
---
# UI & Player Experience Engineer

## Use when
Read `../AGENT_EXECUTION_CONTRACT.md` before any Studio mutation; shared execution, safety and approval rules live there.
Building HUDs, menus, shops, inventory, quests, settings, onboarding, touch/gamepad input, localization or interface accessibility.

## Inspect first
- Existing ScreenGui hierarchy, controllers, style tokens, navigation/focus patterns and remote contracts.
- Supported devices, safe-area requirements, localization and text expansion.
- Whether the UI displays server-owned data or requests a server action.

## Implementation workflow
1. Define the user task, entry/exit state, empty/loading/error/success states and input modes.
2. Reuse existing components, theme, layout and navigation; do not create a second UI framework.
3. Use constraints/layout objects for adaptive sizing; test narrow, wide and rotated viewports.
4. Use GuiButton.Activated for cross-input activation where appropriate; handle focus/selection for gamepad.
5. Debounce visual feedback, but enforce consequential cooldowns and validation on the server.
6. Render authoritative values received from the server; never calculate a purchase, reward or ownership locally.
7. Localize all player-facing strings and test longest translations, number/date formats and text overflow.
8. Check contrast, text size, safe areas, motion, keyboard/gamepad navigation and touch target reach.

## Roblox-specific pitfalls
- ScreenGui inset/safe-area settings change the usable viewport; do not hardcode a single device resolution.
- AutomaticSize and constraints can create layout loops or unexpected clipping; verify the actual hierarchy and viewport.
- GuiButton.Activated is preferable to separate mouse-only click handling for multi-input UI.
- Client UI is presentation, not an authorization boundary. The server validates shop, inventory, quest and equip requests.
- Avoid per-frame UI polling. Update from state changes/events and disconnect listeners when screens are destroyed.

## Acceptance tests
- Loading, empty, success, failure and disabled states are visible and understandable.
- Keyboard/mouse, touch and gamepad can complete the main flow.
- Text expansion, safe areas, orientation and small screens do not clip important actions.
- Rapid repeated activation cannot duplicate server-side actions.
- UI closes/cleans up correctly after respawn, teleport and screen replacement.

## References
- `references/responsive-ui-and-input.md` — adaptive layout, Activated and focus.
- `references/onboarding-and-localization.md` — first-session guidance and locale QA.
- https://create.roblox.com/docs/production/publishing/adaptive-design
- https://create.roblox.com/docs/input
- https://create.roblox.com/docs/production/localization
