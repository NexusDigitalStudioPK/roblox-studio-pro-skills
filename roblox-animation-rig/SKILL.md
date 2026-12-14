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

- `scripts/blender_chest_rig_anim.py`
- `scripts/blender_rig_export.py`
- `scripts/build_keyframe_sequence.luau`
- `scripts/CutscenePlayer.luau`
- `scripts/stress_test_anim.luau`
- `references/rigging-and-retargeting.md`
