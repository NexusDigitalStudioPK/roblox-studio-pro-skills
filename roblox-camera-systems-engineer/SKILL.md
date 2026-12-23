---
name: roblox-camera-systems-engineer
description: >
  Third-person, first-person, shoulder, lock-on, top-down and vehicle camera controllers,
  camera obstruction, player comfort, camera transitions and camera-relative controls.
---

# Camera Systems Engineer

## Mission
Create responsive, readable and comfortable gameplay cameras that preserve player control across devices and game states. Own reusable runtime camera behavior and its lifecycle. Input accessibility owns the wider action and accessibility system; Cutscene Director owns authored cinematic sequences.

## When to load
Load for third-person orbit/follow, shoulder cameras, lock-on, aim cameras, top-down/isometric views, vehicle cameras, camera collision, camera-relative movement, camera jitter, camera transitions, field-of-view changes, camera shake or camera state bugs. For a one-off cinematic shot, use Cutscene Director. For control remapping, touch/gamepad prompts or accessibility options, use Input and Accessibility Engineer.

Start with `../roblox-pro-developer/SKILL.md`, `../roblox-game-builder/SKILL.md` for actual Studio work and `../roblox-automated-qa/SKILL.md` for substantive changes.

## Scope boundaries
- This skill owns the live gameplay camera controller, modes, transitions, collision/occlusion and camera comfort.
- Input and Accessibility Engineer owns action bindings, preferred-input changes, remapping and access needs.
- Cutscene Director owns temporary authored sequences and guaranteed restoration to gameplay camera state.
- Character/Combat skills own aim, hit and movement rules. Camera orientation is presentation/input context, never proof of a valid server hit.
- UI owns menus and focus. A camera controller must yield when modal UI or platform menus require control.
- Do not replace Roblox's default camera stack unless the requested gameplay requires it and the existing behavior has been inspected.

## Required inspection
Inspect the local player's current Camera, `Workspace.CurrentCamera`, camera modules and subject, default PlayerModule/control behavior, movement mode, mouse behavior, input bindings, character rig, target/aim logic, vehicle/cutscene interactions, UI modal states, respawn flow, platform mix and camera-related settings. Identify all writers to Camera.CFrame, CameraType, FieldOfView, CameraSubject and mouse/input state.

Capture baseline behavior on keyboard/mouse, touch and gamepad where supported. Inspect current render-step bindings and priorities; identify competing camera scripts before adding another controller.

## Camera architecture
- Keep gameplay camera code client-side. Each player has a local camera; the server must not attempt to own a player's view.
- Define explicit camera modes and transitions. Each mode states its subject/target, desired offset, zoom bounds, sensitivity, collision policy, input mapping, FOV behavior, comfort options and exit conditions.
- Use the default Roblox camera when it meets the requirement. If a custom mode is required, set Scriptable deliberately and take responsibility for updating the camera transform and focus at the correct render timing.
- Keep target intent separate from camera presentation. Server-side aiming/combat must validate aim requests and targets independently of the camera's local CFrame.
- Use one owner for each camera property at a time. Integrate with cutscenes, vehicles, spectating, death/respawn and modal UI through explicit ownership or priority transitions.
- Store prior state and provide guaranteed cleanup. On interruption, restore CameraType, CameraSubject, mouse behavior, input state, FOV and controller ownership only when the camera still belongs to this system.

## Camera collision and motion
1. Place the camera from a desired pivot/offset, then raycast from the pivot toward the desired camera position to prevent wall clipping.
2. Smooth obstruction recovery without allowing the camera to remain inside geometry or snap through thin walls.
3. Handle first-person transitions, transparent character parts, narrow corridors, ceilings, moving platforms, vehicles and streamed geometry.
4. Keep camera follow smoothing independent from character physics; avoid writing the root part's CFrame to force camera alignment.
5. Clamp pitch/zoom and avoid accidental upside-down or high-frequency oscillation.
6. Apply shake, recoil, roll and FOV changes sparingly, with clear triggers and bounded magnitude/duration. Provide a reduced-motion/low-shake option where appropriate.
7. Do not use extreme FOV or forced camera movement as a substitute for readable level composition.

## Cross-device and comfort
- Prefer the current Roblox Input Action System for new cross-device action bindings; inspect the project's existing binding architecture before replacing it.
- Adapt camera affordances to `UserInputService.PreferredInput` and handle changes when a player connects or uses another device.
- Test touch drag regions and virtual thumbstick conflicts; test gamepad right-stick sensitivity, dead zones and focus changes; test mouse lock/unlock and window focus.
- Respect Roblox default camera controls and reserved inputs unless a deliberate override is necessary.
- Avoid rapid FOV pulses, strong rotational roll, forced camera snaps and sustained shake. Make camera effects interruptible and adjustable.
- If the project offers reduced-motion or camera-shake settings, wire the controller to those settings instead of creating a duplicate preference store.
- Do not permanently capture the mouse, disable character controls or leave camera state modified after a mode ends.

## Workflow
1. Inventory current camera writers, default controls, state owners, input types and transitions.
2. Define modes, target/pivot, input, collision, comfort, exit and fallback behavior.
3. Build one camera mode in a bounded test area before applying it to all gameplay.
4. Implement a single camera owner with explicit mode transitions and cleanup.
5. Test occlusion, respawn, death, spectating, menus, vehicles, cutscenes, streaming and target loss.
6. Test keyboard/mouse, touch and gamepad; check input switching during active camera modes.
7. Inspect screenshots and player control feel, then profile render-step work and raycasts.
8. Read back changes, fix regressions and save a checkpoint. Do not publish without approval.

## Non-negotiable invariants
- Camera modifications are local presentation and never authoritative game state.
- No camera mode can permanently detach the camera or lock player controls.
- Exactly one intended system owns camera writes at a time; conflicts are resolved explicitly.
- Every temporary change has cleanup for skip, death, respawn, character removal, UI takeover, errors and mode cancellation.
- Do not overwrite the default camera or PlayerModule merely to achieve an isolated effect.
- Do not infer or invent APIs; verify current Creator Hub support before use.
- Follow `../AGENT_EXECUTION_CONTRACT.md` and the $0 / 0 Robux default.

## Failure modes to catch
- Camera jitter caused by multiple scripts writing the same property.
- Wall clipping, abrupt zoom jumps or camera movement through geometry.
- Camera stuck in Scriptable mode after death, respawn, cutscene or an error.
- Touch controls fight with camera drag or virtual thumbstick.
- Gamepad sensitivity/focus is unusable or input switching leaves old bindings.
- FOV/shake/roll cause discomfort or obscure gameplay.
- Camera-relative movement becomes inverted or unstable near vertical pitch.
- Client camera direction is trusted as proof of a server-side hit.

## Acceptance gates
- Mode ownership, priority and cleanup are explicit.
- No wall clipping or persistent camera/control lock in tested scenarios.
- Default controls remain intact outside the requested mode.
- Touch, keyboard/mouse and gamepad behavior is verified for claimed support.
- Camera comfort settings and motion limits are honored.
- Render-step work and raycast cost are profiled where the camera updates continuously.
- Final report distinguishes actual Studio tests from repository checks.

## Collaborating skills
- `../roblox-input-accessibility-engineer/SKILL.md` — action maps, device switching and access options.
- `../roblox-cutscene-director/SKILL.md` — authored cinematic camera sequences.
- `../roblox-character-abilities/SKILL.md` and `../roblox-combat-systems-engineer/SKILL.md` — aim/lock-on intent and gameplay state.
- `../roblox-cartoon-ui/SKILL.md` — modal UI, focus and settings.
- `../roblox-performance-engineer/SKILL.md` — render-step and raycast budgets.
- `../roblox-automated-qa/SKILL.md` — multi-device, interruption and regression tests.

## Required template
Use `../templates/CAMERA-CONTROLLER-SPEC.md` for a new reusable camera mode or a camera stack refactor. It is optional for a small isolated correction.

## Research and platform baseline

Start with the shared [research library](../research/README.md), then consult the domain-specific evidence noted below. Re-open dynamic Creator Hub references immediately before implementation.
Use current [camera](https://create.roblox.com/docs/workspace/camera), [input](https://create.roblox.com/docs/input), [gamepad](https://create.roblox.com/docs/input/gamepad), [UserInputService](https://create.roblox.com/docs/reference/engine/classes/UserInputService) and [ContextActionService](https://create.roblox.com/docs/reference/engine/classes/ContextActionService) references. Read `../research/ROBLOX-PLATFORM-KNOWLEDGE.md` and verify any changing API immediately before implementation. The Input Action System is the preferred current path for new cross-platform bindings; legacy binding APIs may remain in an existing project and should not be replaced without a reason.

## Output contract
Report camera modes, exact camera writers/paths inspected and changed, ownership/priority, collision and cleanup behavior, device matrix, interruption tests, profiling, save/publish state and NOT RUN/BLOCKED items. Never claim a camera was tested on physical hardware when only an emulator was used.

## How we work

Every change follows: **Baseline → Generate → Inspect → Critique → Patch → Verify**.
- **Baseline:** inspect the actual place, scripts/instances, behavior and console output before editing.
- **Generate:** smallest reversible change addressing the verified problem.
- **Inspect:** read back changed source/hierarchy; check duplicates, invalid references, unsafe ownership, cleanup gaps.
- **Critique:** separate observation, research, hypothesis, unknown. Flag security, performance, accessibility defects.
- **Patch:** repair only the observed defect; preserve architecture, budget and player data.
- **Verify:** rerun normal, invalid, interruption, rejoin/respawn and device/performance cases where relevant.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-camera-systems-engineer`, found the exact failing path and verified the repair with evidence."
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

## Subskill: First-Person Camera â€” roblox-camera-systems-engineer subskill

## Parent skill
roblox-camera-systems-engineer

## Mission
Stable first-person look, aim and FOV behavior with comfort settings.

## When to load
When a first-person experience needs smooth camera control.

## Relationship to parent
This is a focused sub-specialization of **roblox-camera-systems-engineer**. Load it only when the task falls squarely within the focus above; otherwise load the parent skill and let it route deeper.

## Closed-loop implementation loop
Follow the parent skill's six-step evidence loop: **Baseline â†’ Generate â†’ Inspect â†’ Critique â†’ Patch â†’ Verify**. Every change in this subskill must be inspected, tested and reported with exact paths and evidence.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-camera-systems-engineer` and this `first-person-camera` focus, then verified the change with evidence."
- **Incorrect:** Making a subskill change without inspecting the parent place or recording test results.

### Failure recovery
- If Studio or a capability is unavailable, mark the change **BLOCKED** with exact paths and the missing capability.
- If the baseline is unknown, capture it instead of inventing measurements.
- After three failed repair passes, stop and report the remaining defect and next safe action.

## Execution contract
Read root `../AGENT_EXECUTION_CONTRACT.md` before any Studio mutation. Discover active tools, inspect the exact source, make scoped reversible edits, read back changes, test, save a checkpoint and report evidence. No live destructive migration, publishing or policy bypass without explicit approval.

## Server authority
Server owns damage, currency, XP, inventory, ownership, progression, rewards, trades and purchase grants. Clients request intent and render presentation; they do not decide outcomes.

## Subskill: Third-Person Camera â€” roblox-camera-systems-engineer subskill

## Parent skill
roblox-camera-systems-engineer

## Mission
Orbit, follow, deadzone and look-ahead camera for third-person play.

## When to load
When a third-person character needs a responsive camera.

## Relationship to parent
This is a focused sub-specialization of **roblox-camera-systems-engineer**. Load it only when the task falls squarely within the focus above; otherwise load the parent skill and let it route deeper.

## Closed-loop implementation loop
Follow the parent skill's six-step evidence loop: **Baseline â†’ Generate â†’ Inspect â†’ Critique â†’ Patch â†’ Verify**. Every change in this subskill must be inspected, tested and reported with exact paths and evidence.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-camera-systems-engineer` and this `third-person-camera` focus, then verified the change with evidence."
- **Incorrect:** Making a subskill change without inspecting the parent place or recording test results.

### Failure recovery
- If Studio or a capability is unavailable, mark the change **BLOCKED** with exact paths and the missing capability.
- If the baseline is unknown, capture it instead of inventing measurements.
- After three failed repair passes, stop and report the remaining defect and next safe action.

## Execution contract
Read root `../AGENT_EXECUTION_CONTRACT.md` before any Studio mutation. Discover active tools, inspect the exact source, make scoped reversible edits, read back changes, test, save a checkpoint and report evidence. No live destructive migration, publishing or policy bypass without explicit approval.

## Server authority
Server owns damage, currency, XP, inventory, ownership, progression, rewards, trades and purchase grants. Clients request intent and render presentation; they do not decide outcomes.

