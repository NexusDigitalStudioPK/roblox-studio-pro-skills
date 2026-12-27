# Flipbook and audio production

## Flipbooks
- Confirm the atlas grid, occupied cells, frame order, padding and texture dimensions before import.
- Match the configured FlipbookLayout and FlipbookMode to the actual image.
- Use a supported FlipbookFramerate range and test Loop versus OneShot in Studio.
- Reject partially filled grids unless the intended layout explicitly supports the unused cells.
- Check transparency edges, premultiplication/halos, playback speed and particle lifetime together.
- Never claim a flipbook works based only on a generated PNG preview.

## Sound stacks
- Assign each layer a role: transient attack, body/impact, tail, ambience or spatial cue.
- Avoid frequency masking and clipping; test on laptop speakers and headphones.
- Keep audio cues distinct from critical voice/chat and accessibility cues.
- Verify ownership/permissions and moderation status of every sound asset.

References:
- https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter
- https://create.roblox.com/docs/audio/objects
