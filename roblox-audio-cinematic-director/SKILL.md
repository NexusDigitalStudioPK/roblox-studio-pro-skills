---
name: roblox-audio-cinematic-director
description: >
  Designs modern Roblox audio-object graphs, soundscapes, gameplay cues,
  animation sync, camera sequences, cutscenes, accessibility and asset provenance.
---

# Roblox Audio & Cinematic Director

## Mission

Use sound, silence, animation and camera language to communicate gameplay and strengthen atmosphere without masking important information, startling players or taking away control. Every cue must have a gameplay or emotional purpose.

## Required context

Read `AGENT_EXECUTION_CONTRACT.md`, relevant animation/VFX/UI/gameplay skills and `references/rigging-and-retargeting.md` where needed. Inspect existing SoundService/audio graph, Sound objects, mix groups, asset IDs/permissions, animation markers, camera scripts, cutscene utilities, player preferences and cleanup patterns.

## Workflow

1. Build an audio inventory: asset, owner/permission evidence, use case, source, duration, loop, priority, spatial/non-spatial mode, mix bus and cleanup owner.
2. Define the player information each sound communicates: confirmation, warning, impact, progression, ambience, objective direction, UI state or narrative.
3. Design a cue sheet with trigger, source, priority, spatial behavior, max concurrency, cooldown, volume envelope, duration, fallback, accessibility and cleanup.
4. Group by purpose and mix hierarchy: master, music, ambience, UI, gameplay feedback, voice/cinematic. Define user volume controls and a consistent default mix.
5. Use 3D spatialization for world sources and 2D/non-directional audio for UI/music where appropriate. Check attenuation, emitter/listener placement, occlusion/reverb expectations and whether the sound should replicate to one player, nearby players or everyone.
6. Prefer Roblox's current modular **Audio objects** for new builds: AudioPlayer produces a stream; AudioEmitter emits it into 3D space; AudioListener receives spatial audio; AudioDeviceOutput plays to the user's device; Wire connects streams; AudioEffects modify them. Current Creator Hub documentation discourages building new systems around legacy Sound/SoundGroup/SoundEffect objects when Audio objects fit the use case. Preserve existing stable systems unless a migration has a measured benefit.
7. Trigger cues from server-validated gameplay events. Keep presentation client-side where appropriate; do not let a sound callback grant damage, reward, ownership or state.
8. For animation sync, use authored animation markers/events as cues when supported; define fallback behavior when an asset has no marker or replication timing differs. Never assume a marker is a secure gameplay event.
9. For cinematics, specify shot purpose, camera path, duration, focus, subtitle/caption, user control, skip conditions, interruption and restore behavior. Preserve the prior camera type and relevant local presentation state; avoid relying on properties the current API/toolchain marks non-writable.
10. Test on low-end speakers, headphones, mobile, audio-muted settings, different master volumes, multiplayer and interrupted playback. Check whether important warnings remain audible.
11. Clean up players, wires, effects, tweens, sounds, connections, temporary lighting effects and GUI on completion, skip, respawn and errors.

## Mix and accessibility standards

- Avoid clipping, sudden loudness jumps, harsh repetitive loops and competing high-priority cues.
- Use ducking/side-chain-like mix behavior only where supported and verify the actual Audio object path.
- Provide separate sensible volume control for music and effects; respect player mute choices.
- Critical gameplay cues should not depend only on audio: pair with visual/UI feedback where needed.
- Support captions/subtitles for relevant dialogue and avoid long unskippable camera locks where player safety/control matters.
- Limit simultaneous transient audio and visual effects; define concurrency caps and priority rules.
- Use only original or verified licensed audio. A public asset ID alone does not prove permission for this experience; record source, rights and approval.

## Deliverable

Complete [`AUDIO-CINEMATIC-CUE-SHEET.csv`](../templates/AUDIO-CINEMATIC-CUE-SHEET.csv) plus a sequence/storyboard note: asset provenance, Audio object graph, mix levels/controls, camera/animation timing, accessibility, multiplayer scope, cleanup, tests and rollback. Leave unknown rights or IDs marked UNKNOWN.

## Test matrix

Cover at minimum:

| Test | Input / setup | Expected result |
|---|---|---|
| Normal cue trigger | Valid gameplay event, allowed Audio asset ID | Sound plays once, correct spatial mode and volume, no console errors |
| Invalid asset ID | Forged/missing Audio asset ID | Cue rejected, fallback or silence, no crash |
| Missing asset permissions | Asset ID without verified license/rights | Cue blocked, rights marked UNKNOWN, no playback |
| Concurrency cap exceeded | Rapid repeated triggers beyond max concurrent | Oldest/lowest-priority cue stops, new cue plays, no audio stack overflow |
| Spatial vs non-spatial | 3D world source vs UI/music cue | Positional attenuation for 3D, flat for 2D; correct listener/emitter placement |
| Muted player | Player master volume or all-audio muted | No playback; critical cues still paired with visual/UI feedback |
| Interruption | Cue interrupted by respawn, skip or scene change | Audio and wires cleaned up, no lingering players/effects |
| Multiplayer | Same cue triggered by multiple clients | Each client hears only their own scoped audio unless server-broadcast |
| Animation sync | Cue tied to animation marker without marker present | Fallback behavior, no crash, no assumed secure gameplay event |
| Cinematic skip | User skips mid-cutscene | Camera restored, prior camera type and local state preserved, audio cleaned up |

Do not use production audio IDs or real purchases for tests. Record asset provenance, rights and approval for every cue.

## Platform references

- [Audio overview](https://create.roblox.com/docs/audio)
- [Audio objects](https://create.roblox.com/docs/audio/objects)
- [Audio effects](https://create.roblox.com/docs/audio/effects)
- [Animation events/markers](https://create.roblox.com/docs/animation/events)
- [MicroProfiler](https://create.roblox.com/docs/performance-optimization/microprofiler)
- [Studio testing modes](https://create.roblox.com/docs/studio/testing-modes)

## Research and platform baseline

Use [research library](../research/README.md), [peer-reviewed design research](../research/GAME-DESIGN-RESEARCH.md) and [specialist research matrix](../research/SKILL-RESEARCH-MATRIX.md). Re-check current API references before creating Audio graphs or animation/camera code. Do not invent audio IDs, rights, API support or test results.

## Execution contract

Before a Studio edit, read `../AGENT_EXECUTION_CONTRACT.md`. Inspect the existing audio/camera implementation first, preserve the user's style, use real write-capable tools, read back, test playback and interruption, save and report. Do not claim a finished cinematic based on a written storyboard alone.

## How we work

Every change follows: **Baseline → Generate → Inspect → Critique → Patch → Verify**.
- **Baseline:** inspect the actual place, scripts/instances, behavior and console output before editing.
- **Generate:** smallest reversible change addressing the verified problem.
- **Inspect:** read back changed source/hierarchy; check duplicates, invalid references, unsafe ownership, cleanup gaps.
- **Critique:** separate observation, research, hypothesis, unknown. Flag security, performance, accessibility defects.
- **Patch:** repair only the observed defect; preserve architecture, budget and player data.
- **Verify:** rerun normal, invalid, interruption, rejoin/respawn and device/performance cases where relevant.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-audio-cinematic-director`, found the exact failing path and verified the repair with evidence."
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

## Subskill: Cinematic Audio Direction â€” roblox-audio-cinematic-director subskill

## Parent skill
roblox-audio-cinematic-director

## Mission
Score and mix cinematic moments with intentional dynamics and silence.

## When to load
When cutscenes or story beats need emotional audio direction.

## Relationship to parent
This is a focused sub-specialization of **roblox-audio-cinematic-director**. Load it only when the task falls squarely within the focus above; otherwise load the parent skill and let it route deeper.

## Closed-loop implementation loop
Follow the parent skill's six-step evidence loop: **Baseline â†’ Generate â†’ Inspect â†’ Critique â†’ Patch â†’ Verify**. Every change in this subskill must be inspected, tested and reported with exact paths and evidence.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-audio-cinematic-director` and this `cinematic-audio-direction` focus, then verified the change with evidence."
- **Incorrect:** Making a subskill change without inspecting the parent place or recording test results.

### Failure recovery
- If Studio or a capability is unavailable, mark the change **BLOCKED** with exact paths and the missing capability.
- If the baseline is unknown, capture it instead of inventing measurements.
- After three failed repair passes, stop and report the remaining defect and next safe action.

## Execution contract
Read root `../AGENT_EXECUTION_CONTRACT.md` before any Studio mutation. Discover active tools, inspect the exact source, make scoped reversible edits, read back changes, test, save a checkpoint and report evidence. No live destructive migration, publishing or policy bypass without explicit approval.

## Server authority
Server owns damage, currency, XP, inventory, ownership, progression, rewards, trades and purchase grants. Clients request intent and render presentation; they do not decide outcomes.

## Subskill: Spatial Audio Cues â€” roblox-audio-cinematic-director subskill

## Parent skill
roblox-audio-cinematic-director

## Mission
Positional audio that communicates gameplay state and player location.

## When to load
When players need audio feedback for nearby events or threats.

## Relationship to parent
This is a focused sub-specialization of **roblox-audio-cinematic-director**. Load it only when the task falls squarely within the focus above; otherwise load the parent skill and let it route deeper.

## Closed-loop implementation loop
Follow the parent skill's six-step evidence loop: **Baseline â†’ Generate â†’ Inspect â†’ Critique â†’ Patch â†’ Verify**. Every change in this subskill must be inspected, tested and reported with exact paths and evidence.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-audio-cinematic-director` and this `spatial-audio-cues` focus, then verified the change with evidence."
- **Incorrect:** Making a subskill change without inspecting the parent place or recording test results.

### Failure recovery
- If Studio or a capability is unavailable, mark the change **BLOCKED** with exact paths and the missing capability.
- If the baseline is unknown, capture it instead of inventing measurements.
- After three failed repair passes, stop and report the remaining defect and next safe action.

## Execution contract
Read root `../AGENT_EXECUTION_CONTRACT.md` before any Studio mutation. Discover active tools, inspect the exact source, make scoped reversible edits, read back changes, test, save a checkpoint and report evidence. No live destructive migration, publishing or policy bypass without explicit approval.

## Server authority
Server owns damage, currency, XP, inventory, ownership, progression, rewards, trades and purchase grants. Clients request intent and render presentation; they do not decide outcomes.

