---
name: roblox-animation-rig
description: >
  Builds and repairs character and prop rigs, R6/R15 animations, Blender FBX retargeting,
  Motor6D mechanisms, and scripted camera cutscenes. Includes interruption, respawn, and
  performance testing in Roblox Studio.
---

# Roblox Animation & Rigging

Read `../AGENT_EXECUTION_CONTRACT.md`. When asked for an animation or rig change, inspect the live rig, hierarchy, animation ownership, existing Animator/AnimationController, and camera/input lifecycle. Then implement and test in Studio when available.

## Workflow

1. Identify target rig type (R6, R15, custom, or rigid prop), skeleton hierarchy, existing Motor6Ds/bones, animation assets, and target device/performance.
2. Define a pose sheet or motion plan: anticipation → action → overshoot → recovery. Specify duration, frame rate, loop behavior, and root-motion ownership.
3. Use Blender for complex weight-paint/retarget/export work and Studio for Motor6D, KeyframeSequence, Animator, and camera integration.
4. Apply transforms, verify scale/orientation, normalize organic weights, and use rigid-part weights only for rigid props.
5. Load animations through an `Animator` (not deprecated `Humanoid:LoadAnimation`).
6. For cutscenes, preserve and restore camera type, subject, FOV, movement/jump settings, active UI/input state, and clean up on skip, error, death, respawn, and player departure.
7. Playtest full run, interruption/skip, rapid re-trigger, respawn, and device layouts. Inspect screenshots/video only where needed and check console errors.

## Hard rules

- Never change a live character rig's joints or collision settings before inspecting the animation controller and dependencies.
- Do not create duplicate Animator objects or stack unbounded animation tracks.
- Do not leave `CameraType.Scriptable`, frozen movement, stuck input, or orphaned post-processing effects.
- Keep animation asset IDs as explicit placeholders in templates; do not claim an animation is uploaded or playable until verified in the target experience.

## Templates

- `scripts/blender_rig_export.py`
- `scripts/build_keyframe_sequence.luau`
- `scripts/CutscenePlayer.luau`
- `scripts/stress_test_anim.luau`
- `references/rigging-and-retargeting.md`


## Extended rigging and animation workflow (reviewed from the supplied source pack)

### Four-beat pose sheet
Before keyframing, define:
1. Anticipation.
2. Action/peak.
3. Overshoot.
4. Recovery/settle.
For loops, start and end poses must match. Record FPS, duration, easing and root-motion ownership.

### Rigid props
For doors, chests, levers and traps, locate pivots at the real hinge. Split rigid pieces into separate named parts and use rigid weights/joints rather than organic deformation. A direct Studio Motor6D hinge can be appropriate, but setting Anchored/CanCollide or adding joints changes physics: inspect existing assemblies and constraints first and get approval for broad or risky changes.

### FBX/retargeting
Export only intended meshes/armature. Keep leaf bones off unless specifically required. Verify axis and scale with a test import. Exact Blender global scale depends on import pipeline; do not assume 0.01 or any universal value. Keep original .blend sources and inspect imported rig orientation, bone names, pivots and attachments.

### R6/R15/Mixamo
Inspect the actual rig hierarchy and animation ownership. Use a mapping reference as a starting point, not an automatic retarget truth. Always load through an Animator, not deprecated Humanoid:LoadAnimation. Use animation priorities deliberately and stop/fade superseded tracks to avoid stacked loops.

### Stress and cleanup gate
Test full playback, early interruption, rapid re-trigger, death/respawn and player departure. Cutscenes must restore CameraType, CameraSubject, FieldOfView, movement, input, UI and post-processing even when a callback errors or the player skips. Capture the result and inspect console output.
## Acceptance checks

- Animations load through an Animator, never deprecated `Humanoid:LoadAnimation`.
- Camera type, subject, FOV, movement, input and post-processing are restored after skip, error, death, respawn and departure.
- No duplicate Animator objects or unbounded stacked animation tracks remain.
- Animation asset IDs stay explicit placeholders until verified in the target experience.
- Stress tests cover full playback, early interruption, rapid re-trigger and respawn.

## Peer skills

- `../roblox-character-abilities/SKILL.md` — routed specialist dependency.
- `../roblox-custom-vfx/SKILL.md` — routed specialist dependency.
- `../roblox-detailed-modeling/SKILL.md` — routed specialist dependency.

## Starter templates

- `../AGENT_EXECUTION_CONTRACT.md` — required execution, safety and completion contract.

## Sources

- Roblox animation documentation: https://create.roblox.com/docs/animation
- Roblox AnimationController reference: https://create.roblox.com/docs/reference/engine/classes/AnimationController
