# Spatial audio implementation notes

- Prefer current Roblox Sound objects and supported audio effects; verify current Creator Hub guidance before adopting older SoundGroup/Sound assumptions.
- Parent spatial sounds to a BasePart or Attachment when the sound should originate from a world location.
- Use rolloff settings appropriate to the size of the space; compare indoor/outdoor and crowded scenes.
- Separate transient, body and tail layers only when each contributes a distinct cue.
- Leave headroom; inspect peak level and avoid clipping after all layers are mixed.
- Provide a way to reduce or mute nonessential audio and avoid relying on sound alone for critical gameplay feedback.
- Clean up temporary sounds after playback and prevent duplicate event connections.

References:
- https://create.roblox.com/docs/audio/objects
- https://create.roblox.com/docs/audio/effects
