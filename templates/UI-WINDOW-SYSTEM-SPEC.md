# UI Window System Specification

## Window inventory
| Window ID | ScreenGui path | Root frame | Modal? | Exclusive group | Open trigger | Close rule |
|---|---|---|---|---|---|---|

## State model
- Closed:
- Opening:
- Open:
- Closing:
- Loading / empty / error:
- Focus owner:
- Stack / active window:

## Architecture
- Single window registry/controller:
- Dedicated ScreenGui per managed window:
- DisplayOrder / z-order policy:
- Modal backdrop and input-blocking:
- Close button / Escape / gamepad Back:
- Focus capture and restore:
- Respawn / teleport cleanup:
- Data source and server request contract:

## Responsive and accessibility rules
- Phone/safe areas:
- Tablet:
- Desktop:
- Gamepad:
- Touch:
- Reduced motion:
- TextBox focus:
- Selection visibility / contrast:

## Implementation boundaries
- Existing UI components to reuse:
- Exact scripts/instances to edit:
- New instances required:
- Ownership and teardown:
- Never replace or clear unrelated ScreenGuis.

## Verification matrix
| Scenario | Input/device | Expected behavior | Evidence |
|---|---|---|---|
| Open one window | | | |
| Open second window | | | |
| Close top / Escape | | | |
| Modal blocks underlying click | | | |
| Gamepad focus enters and restores | | | |
| TextBox focus is preserved | | | |
| Respawn / leave / reopen | | | |
| Small viewport and safe areas | | | |
| Reduced motion | | | |

## Acceptance
- [ ] One source of truth for open state.
- [ ] No duplicate input listeners or controllers.
- [ ] Correct modal and z-order behavior.
- [ ] Focus never disappears after open/close.
- [ ] Existing screens remain intact.
- [ ] Tests and NOT RUN items are reported.
