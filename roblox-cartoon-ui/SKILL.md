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


## Research and platform baseline

Use the repository's central [research library](../research/README.md) and [skill research matrix](../research/SKILL-RESEARCH-MATRIX.md) as the shared evidence index. Re-check current Creator Hub documentation before using changing APIs or platform policy; source notes explain scope and limitations. Do not treat general game research as a guaranteed Roblox outcome. This specialist's relevant official references:
- Studio MCP: https://create.roblox.com/docs/studio/mcp; Luau typing: https://create.roblox.com/docs/luau/type-checking; security boundary: https://create.roblox.com/docs/scripting/security/client-server-boundary; DataStore: https://create.roblox.com/docs/cloud-services/data-stores/best-practices
- Onboarding/FTUE: https://create.roblox.com/docs/production/game-design/onboarding; experiments: https://create.roblox.com/docs/production/experiments; data and security architecture: https://create.roblox.com/docs/scripting/security/security-tactics
- Luau/Animator API must be checked in current Creator Hub: https://create.roblox.com/docs/reference/engine/classes/Animator; performance profiling: https://create.roblox.com/docs/performance-optimization/microprofiler
- Roblox performance optimization: https://create.roblox.com/docs/performance-optimization; streaming semantics: https://create.roblox.com/docs/workspace/streaming; use project-specific mesh and memory budgets, not invented universal triangle limits.
- Onboarding/FTUE: https://create.roblox.com/docs/production/game-design/onboarding; cross-platform input: https://create.roblox.com/docs/input; gamepad input: https://create.roblox.com/docs/input/gamepad
- Security tactics: https://create.roblox.com/docs/scripting/security/security-tactics; client-server boundary: https://create.roblox.com/docs/scripting/security/client-server-boundary; server authority: https://create.roblox.com/docs/projects/server-authority; physics ownership: https://create.roblox.com/docs/physics/network-ownership
- MicroProfiler: https://create.roblox.com/docs/performance-optimization/microprofiler; performance optimization: https://create.roblox.com/docs/performance-optimization; Reduced Motion and accessibility must be checked against current API docs.

Apply only the principles relevant to the inspected game. Label observed facts, owner-provided evidence, research findings, hypotheses and unknowns separately. Never invent API names, asset IDs, performance wins, analytics or test results. Repository tests do not substitute for Roblox Studio runtime verification.

## Window and modal management

For multi-window interfaces, use one owner/controller for registration, opening, closing, focus and z-order. The optional `scripts/UIWindowManager.luau` module manages a dedicated ScreenGui per registered window, raises the active ScreenGui using DisplayOrder, tracks open order, restores gamepad selection and closes the top eligible window on Escape. It does not create, destroy or replace user-owned GUIs.

- Register only windows whose instance paths and ownership have been inspected.
- Keep one authoritative source for open/closed state; do not maintain duplicate booleans in several controllers.
- Distinguish modal from non-modal behavior. Modal backdrops must block interaction with underlying content; closing a modal must restore valid focus.
- Preserve input focus for TextBoxes and restore gamepad selection after close, respawn or controller switches.
- Use UIScale/constraints and anchor-based layout for responsive sizing. Respect safe areas and touch controls.
- Close on Escape/Back only when the window's policy allows it; do not hijack system or text-entry input.
- Use reduced-motion-aware transitions and cancel active tweens on close or destruction.
- Never clear or replace an entire ScreenGui to implement a window stack.

See `../templates/UI-WINDOW-SYSTEM-SPEC.md` for the state model and test matrix.

## Adaptive UI verification checklist

For every screen, record supported aspect ratios/orientations, safe-area behavior, preferred input, text-size setting, localization expansion, console focus path and VR status. Do not claim a device or mode is supported based only on a desktop screenshot.

- **Safe areas:** use the current `ScreenGui.ScreenInsets` behavior for important/interactive content. Use `None` only for content intentionally allowed behind cutouts/core UI (typically backgrounds). Test Roblox top bar, mobile camera notches and console TV-safe areas.
- **Text sizing:** observe the player's preferred text-size setting. Avoid relying on `TextScaled` alone because the property does not respond to PreferredTextSize. Use wrapping/AutomaticSize and sensible constraints; verify long source and translated copy without clipping.
- **Localization and RTL:** route all UI through stable keys and the localization pipeline. Test long-string expansion, placeholder order, mixed-direction digits/punctuation, right-to-left reading order, mirrored navigation where appropriate, and a missing-translation fallback. Keep player-entered text in the communications/filtering flow rather than treating it as static copy.
- **Console:** test 10-foot readability, TV-safe areas, sequential navigation, visible selection, short paths to frequent actions, and Back/Close behavior. Ensure every essential control is reachable without a mouse.
- **VR:** if the experience supports VR, test comfortable distance/scale, controller targeting, focus/input and motion comfort in a real headset session. If headset access is unavailable, mark VR as NOT RUN and do not infer support from desktop layout.
- **Mixed input:** test transitions among touch, keyboard/mouse and gamepad without duplicate actions or lost focus.

### UI definition of done
A screen is done only when its data source and server-owned actions are identified; loading/empty/error/disabled/success states exist; keyboard, touch and gamepad paths work where supported; safe-area/text-size/localization checks pass; console/VR status is explicit; and read-back plus target-device evidence is recorded. Add screenshots for meaningful before/after changes only when captured from the actual target environment and labeled with device/build.

Current platform references: [ScreenGui safe areas](https://create.roblox.com/docs/reference/engine/classes/ScreenGui), [adaptive design](https://create.roblox.com/docs/production/publishing/adaptive-design), [console guidelines](https://create.roblox.com/docs/production/publishing/console-guidelines), [preferred text size](https://create.roblox.com/docs/reference/engine/classes/GuiService), [Studio testing modes and VR](https://create.roblox.com/docs/studio/testing-modes), [localization](https://create.roblox.com/docs/production/localization).



## Required task contract and example

Inputs: target screen and interaction, input devices, minimum viewport/text scaling, supported locales/RTL needs, safe-area constraints and current navigation ownership. Deliver layout states, focus/input behavior, text keys, empty/loading/error states, and a device/localization test matrix. Definition of done covers safe areas, text scaling, keyboard/mouse, touch and gamepad; console/VR are tested only when available and otherwise marked NOT RUN.

**Example prompt:** “Make the inventory panel fit phone safe areas and large text without changing its data behavior.”

Expected result: inspect the actual UI and event flow, make a bounded layout change, verify listed viewport/input states in an available simulator or Studio session, and report the exact states not tested. A screenshot/mock alone is not runtime verification.

## How we work

Every change follows: **Baseline → Generate → Inspect → Critique → Patch → Verify**.
- **Baseline:** inspect the actual place, scripts/instances, behavior and console output before editing.
- **Generate:** smallest reversible change addressing the verified problem.
- **Inspect:** read back changed source/hierarchy; check duplicates, invalid references, unsafe ownership, cleanup gaps.
- **Critique:** separate observation, research, hypothesis, unknown. Flag security, performance, accessibility defects.
- **Patch:** repair only the observed defect; preserve architecture, budget and player data.
- **Verify:** rerun normal, invalid, interruption, rejoin/respawn and device/performance cases where relevant.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-cartoon-ui`, found the exact failing path and verified the repair with evidence."
- **Incorrect:** "This should improve the feature" without inspection, test evidence or a Studio change.
- **Correct:** client requests an allowlisted action; server owns the consequential outcome.
- **Incorrect:** client calculates damage, currency, rewards, purchases or match outcomes.

### Failure recovery
- Studio/capability unavailable → mark **BLOCKED** with exact paths and missing capability.
- Baseline unknown → capture it instead of inventing measurements.
- Three failed repair passes → stop; report the remaining defect and next safe action.

### Minimum evidence
Completion report: target place, inspected paths, exact changes, validation, playtest evidence, unrun checks,
data/purchase/security impact, save/publish state and remaining risks. Repository validation ≠ live Studio change.

## Subskill: Shop and Inventory UI â€” roblox-cartoon-ui subskill

## Parent skill
roblox-cartoon-ui

## Mission
Store, backpack and equipment screens with clear affordances.

## When to load
When players buy, equip or manage items.

## Relationship to parent
This is a focused sub-specialization of **roblox-cartoon-ui**. Load it only when the task falls squarely within the focus above; otherwise load the parent skill and let it route deeper.

## Closed-loop implementation loop
Follow the parent skill's six-step evidence loop: **Baseline â†’ Generate â†’ Inspect â†’ Critique â†’ Patch â†’ Verify**. Every change in this subskill must be inspected, tested and reported with exact paths and evidence.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-cartoon-ui` and this `shop-and-inventory-ui` focus, then verified the change with evidence."
- **Incorrect:** Making a subskill change without inspecting the parent place or recording test results.

### Failure recovery
- If Studio or a capability is unavailable, mark the change **BLOCKED** with exact paths and the missing capability.
- If the baseline is unknown, capture it instead of inventing measurements.
- After three failed repair passes, stop and report the remaining defect and next safe action.

## Execution contract
Read root `../AGENT_EXECUTION_CONTRACT.md` before any Studio mutation. Discover active tools, inspect the exact source, make scoped reversible edits, read back changes, test, save a checkpoint and report evidence. No live destructive migration, publishing or policy bypass without explicit approval.

## Server authority
Server owns damage, currency, XP, inventory, ownership, progression, rewards, trades and purchase grants. Clients request intent and render presentation; they do not decide outcomes.

## Subskill: Stylized HUD Design â€” roblox-cartoon-ui subskill

## Parent skill
roblox-cartoon-ui

## Mission
Readable, colorful HUDs matched to a cartoon art palette with original icons.

## When to load
When a game needs characterful UI that fits a cartoon style.

## Relationship to parent
This is a focused sub-specialization of **roblox-cartoon-ui**. Load it only when the task falls squarely within the focus above; otherwise load the parent skill and let it route deeper.

## Closed-loop implementation loop
Follow the parent skill's six-step evidence loop: **Baseline â†’ Generate â†’ Inspect â†’ Critique â†’ Patch â†’ Verify**. Every change in this subskill must be inspected, tested and reported with exact paths and evidence.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-cartoon-ui` and this `stylized-hud-design` focus, then verified the change with evidence."
- **Incorrect:** Making a subskill change without inspecting the parent place or recording test results.

### Failure recovery
- If Studio or a capability is unavailable, mark the change **BLOCKED** with exact paths and the missing capability.
- If the baseline is unknown, capture it instead of inventing measurements.
- After three failed repair passes, stop and report the remaining defect and next safe action.

## Execution contract
Read root `../AGENT_EXECUTION_CONTRACT.md` before any Studio mutation. Discover active tools, inspect the exact source, make scoped reversible edits, read back changes, test, save a checkpoint and report evidence. No live destructive migration, publishing or policy bypass without explicit approval.

## Server authority
Server owns damage, currency, XP, inventory, ownership, progression, rewards, trades and purchase grants. Clients request intent and render presentation; they do not decide outcomes.

