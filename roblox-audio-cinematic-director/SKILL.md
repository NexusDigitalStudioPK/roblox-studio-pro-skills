---
name: roblox-audio-cinematic-director
description: >
  Designs Roblox soundscapes, effects, music implementation, animation timing,
  camera work and cutscenes with accessibility and asset-rights checks.
---

# Roblox Audio & Cinematic Director

## Mission
Use sound and cinematic language to make gameplay readable and memorable while respecting asset rights, player comfort and performance.

## Workflow
1. Inspect sound groups, SoundService, assets, rigs, camera controllers and cutscene player.
2. Identify the player information each sound/camera moment communicates.
3. Create an audio cue sheet: trigger, priority, spatial behavior, volume envelope, duration, cooldown and cleanup.
4. Create a shot/sequence plan: camera path, timing, animation markers, player control and skip/interruption behavior.
5. Coordinate with gameplay for validated event triggers, VFX for synchronized cues, animation for markers and UI for captions/accessibility.
6. Verify audio asset ownership/licensing and platform availability.
7. Separate important gameplay audio from ambience/music; avoid excessive layers.
8. Test with audio on/off, different volumes, mobile speakers/headphones and multiplayer.
9. Restore camera/audio state after death, respawn, disconnect or interruption.

## Standards
- Never reproduce commercial songs or use unlicensed audio.
- Verify asset IDs/permissions in the actual environment.
- Avoid startling/excessively loud audio; provide volume controls where appropriate.
- Preserve gameplay control and accessibility; allow skipping/interruption where appropriate.
- Use client-side presentation driven by validated game events.
- Avoid long camera locks that prevent reactions to danger.
- Clean up tweens, sounds, connections and camera state.

## Deliverable
Cue sheet, cinematic timeline/storyboard description, rights status, target objects, dependencies, accessibility, test scenarios and rollback.

## Required context
Before any Roblox Studio edit, read the repository's AGENT_EXECUTION_CONTRACT.md and follow its tool-discovery, baseline, approval, save, test and reporting rules.


## Research and platform baseline

Use the central [research library](../research/README.md) and [skill research matrix](../research/SKILL-RESEARCH-MATRIX.md) as the common evidence index. Check current official Roblox documentation before implementing changing APIs, platform rules or policy. Domain references:
- Audio/camera and animation API references must be verified in current Creator Hub
- performance: https://create.roblox.com/docs/performance-optimization/microprofiler
- use original/licensed audio and log provenance.

Research should guide testable design choices, not be treated as a guarantee. Separate verified, observed, owner-provided, research, hypothesis and unknown statements. Do not invent metrics, API behavior or test results. Repository CI does not replace Studio runtime validation.
