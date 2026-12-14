# Roblox Animation and Rigging Pipeline

## Rig inspection
Record rig type (R6/R15/custom/prop), hierarchy, Motor6Ds/Bones, Animator, existing tracks, animation ownership and target device. Never add duplicate Animator instances or overwrite joints without inspecting how the current game uses them.

## Blender
- Use Blender for mesh, weight-paint, rig, and animation tasks where appropriate.
- Keep the original .blend source and explicit export paths.
- Export only intended objects; do not clear the user's scene or apply transforms automatically.
- Verify scale/orientation and skeleton in a test import before finalizing.

## Studio animation
- Use Animation Editor/Animator and exact existing rig names.
- Do not ship placeholder IDs such as rbxassetid://0; only use verified published assets.
- For tests, use an existing Animator and a non-zero animation ID, with timeout and cleanup.

## Cutscene lifecycle
Save and restore CameraType, CameraSubject and FieldOfView; movement values including UseJumpPower/JumpPower/JumpHeight; and any input/UI state changed. Ensure cleanup occurs after completion, skip, respawn, errors and player departure. Never leave Scriptable camera or frozen movement active.

## Templates
- scripts/build_keyframe_sequence.luau: opt-in KeyframeSequence template; does not publish an animation.
- scripts/CutscenePlayer.luau: client-side module with cleanup.
- scripts/stress_test_anim.luau: smoke test requiring a real, verified asset ID.
- scripts/blender_rig_export.py: selected-only, explicit-path exporter.
