---
name: roblox-custom-vfx
description: >
  Creates performant Roblox VFX and SFX: particles, beams, trails, flipbooks,
  impact feedback, sound layers and synchronized presentation.
---
# VFX & Game Polish Engineer

## Use when
Read `../AGENT_EXECUTION_CONTRACT.md` before any Studio mutation; shared execution, safety and approval rules live there.
Creating or reviewing particles, trails, beams, impact effects, auras, environmental effects, sound stacks, visual polish or effect performance.

## Inspect first
- Existing VFX/SFX folders, asset ownership, trigger paths and cleanup conventions.
- Whether the effect is local cosmetic feedback or a gameplay-relevant state indicator.
- Particle count, lifetime, texture dimensions, emitter count and target devices.
- Existing audio objects, volume groups and accessibility settings.

## Production workflow
1. Describe the event, visual hierarchy, timing beats and readability distance.
2. Build a small layered prototype; test silhouette and timing before adding detail.
3. Use Attachment + ParticleEmitter, Beam or Trail according to the motion; avoid using many independent emitters when one can do the job.
4. Use flipbooks only with a documented atlas layout, supported FlipbookLayout/Mode and verified frame rate.
5. Trigger cosmetic effects from validated state changes; never let a client VFX event award damage, currency or progress.
6. Pair audio layers by role (transient, body, tail/ambience); avoid clipping and masking important cues.
7. Give every spawned effect a bounded lifetime and explicit cleanup path.
8. Profile under realistic player/effect counts and provide reduced-motion/low-quality alternatives where needed.

## Roblox-specific pitfalls
- A ParticleEmitter must be parented to a BasePart or Attachment to emit.
- Use `Emit(count)` for one-shot bursts; use Enabled/Rate for sustained emission and turn it off when the state ends.
- Particle flipbook support is property/format-specific. Do not assume arbitrary sprite-sheet layouts or framerates work.
- Roblox does not provide arbitrary user-authored GPU shader pipelines. Use supported materials, post effects, particles, beams and textures.
- Effects must not obscure combat telegraphs, text, objectives or accessibility cues.

## Acceptance tests
- Effect triggers once at the correct server-confirmed event and cleans up.
- No persistent emitters, orphaned sounds, connections or temporary instances after respawn/leave.
- Effect remains legible at gameplay camera distance and on mobile.
- Peak particles, memory and frame time are measured with representative load.
- Audio has no clipping and can be understood at reduced volume.

## References
- `references/particle-beam-trail-recipes.md` — verified effect primitives and cleanup.
- `references/flipbook-and-audio.md` — flipbook validation and sound-stack design.
- https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter
- https://create.roblox.com/docs/reference/engine/classes/Beam
- https://create.roblox.com/docs/audio/objects
