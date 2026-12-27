# Vertical-slice implementation

Use a vertical slice when the request spans multiple systems or the experience is new.

1. **Player outcome:** write one sentence describing what the player can do and what success looks like.
2. **Starting state:** inspect spawn, character, current UI, gameplay state, data profile and available assets.
3. **Smallest playable path:** connect one real input → server-validated action → authoritative state change → visible feedback → next goal.
4. **Exact ownership:** name the client presentation, server rule, persistence field and remote contract for each changed behavior.
5. **Acceptance cases:** normal use, invalid request, duplicate request, death/respawn, leave/rejoin and target-device path.
6. **Checkpoint:** save a recoverable version before expanding scope.
7. **Expansion gate:** add variants/content only after the slice passes in Studio.

Keep the first slice narrow enough to test. Do not create a generic framework, a parallel data layer or a full content catalog before one complete player path works.
