---
name: roblox-animation-rig
description: >
  Builds character rigs, animation systems, camera sequences and synchronized
  cinematic audio for Roblox experiences.
---
# Animation, Camera & Cinematics Engineer

## Use when
Read `../AGENT_EXECUTION_CONTRACT.md` before any Studio mutation; shared execution, safety and approval rules live there.
Creating or repairing rigs, animation clips, retargeting, emotes, camera modes, cutscenes, animation events, spatial audio or cinematic timing.

## Inspect first
- Character rig type, joints/bones, Animator location and current animation controller.
- Existing camera scripts, input locks, sound hierarchy, animation priorities and cleanup behavior.
- Whether the sequence can be interrupted by death, respawn, player input, teleport or character removal.

## Workflow
1. Define the intended pose/action beats and the actual rig/retargeting constraints.
2. Create or adapt the animation using the current Roblox Animation Editor/import path.
3. Load and play through the character's Animator; set priority and loop behavior deliberately.
4. Use animation markers for synchronized local effects/audio, not as proof that server gameplay outcomes occurred.
5. For cutscenes, save and restore camera type, subject, FOV and player controls on every exit path.
6. Spatialize audio through supported Sound objects/attachments and test distance, volume and accessibility.
7. Test interruption, respawn, missing Animator, failed asset load and device performance.

## Roblox-specific pitfalls
- Do not assume an animation uploaded to one rig will deform another rig correctly; verify retargeting and joint mapping.
- Do not create multiple competing camera controllers. One owner should control the camera during a mode/sequence.
- Restore camera and input state in cleanup even when the sequence errors or is cancelled.
- Use current Roblox audio objects/effects; do not rely on deprecated legacy assumptions without checking current docs.
- Animation markers are timing signals. Damage, purchases and rewards remain server-authoritative.

## Acceptance tests
- Correct rig, joints, timing, priority and replication behavior.
- Camera returns to the exact prior control mode after completion/cancellation.
- Sound cues align with the intended action and remain understandable at low volume.
- Death, respawn, leave and interrupted playback do not strand camera/input state.
- Mobile, gamepad and keyboard controls remain usable.

## References
- `references/animation-and-retargeting.md` — rig checks, markers and Animator pattern.
- `references/camera-cutscene-lifecycle.md` — interruption-safe camera ownership.
- `references/spatial-audio.md` — Sound, attachment and mix guidance.
- https://create.roblox.com/docs/reference/engine/classes/Animator
- https://create.roblox.com/docs/animation
- https://create.roblox.com/docs/audio
