# Camera Controller Specification

## Camera mode and player purpose
- Mode (follow / shoulder / first-person / lock-on / top-down / vehicle / other):
- Player problem it solves:
- Supported devices and preferred inputs:
- Default camera behavior to preserve:

## Existing ownership map
- Camera writers/modules:
- Current CameraType / CameraSubject / FOV:
- Render-step bindings and priorities:
- Input bindings and mouse behavior:
- UI/cutscene/vehicle/spectator integrations:
- Respawn/death flow:

## Mode contract
- Pivot/subject:
- Desired offset and zoom limits:
- Pitch/yaw limits:
- Smoothing and sensitivity:
- Obstruction/raycast policy:
- FOV/shake/recoil policy:
- Modal UI ownership:
- Entry/exit conditions:
- Cleanup and restore state:

## Comfort and accessibility
- Reduced-motion/shake options:
- Snap/roll/FOV limits:
- Touch drag and safe areas:
- Gamepad sensitivity/dead zones:
- Keyboard/mouse lock/focus loss:
- User settings integration:

## QA matrix
| Scenario | Keyboard/mouse | Touch | Gamepad | Result/evidence |
|---|---|---|---|---|
| Normal movement | | | | |
| Tight corridor/wall obstruction | | | | |
| Respawn/death | | | | |
| Menu/cutscene/vehicle transition | | | | |
| Target loss/streaming | | | | |
| Input switch mid-mode | | | | |

- Render-step/raycast measurements:
- Regressions:
- Files/instances changed:
- Tests run / NOT RUN / BLOCKED:
- Saved or published (never conflate):
