# Roblox Pre-Roll Ads Readiness & Join-Flow Safety

## Goal
Ensure the experience does not start gameplay, rounds, timers or tutorial progression before Roblox's ad/loading join flow has finished. This is a readiness playbook, not a claim that pre-roll ads are active for every player or experience.

Official references to re-check before use:
- https://create.roblox.com/docs/reference/engine/classes/Player
- https://create.roblox.com/docs/reference/engine/enums/PresenceType
- Roblox Creator Forum / Creator Hub announcements about pre-roll video ads (check the latest rollout notice).

## Safety rules
- Do not invent rollout dates, eligible devices, revenue shares or universal availability. Verify the current official announcement.
- Treat `Player.Presence` as read-only. Never try to set it.
- Do not block the loading UI or create a deadlock if presence state never reaches the expected value.
- Preserve join, teleport, reconnect, private-server and reserved-server behavior.
- $0 only: no ads spend, paid services or Robux.

## Audit
Find all code that starts a round, spawns players into active gameplay, starts a countdown, grants timed rewards, advances tutorials or opens interaction prompts immediately on PlayerAdded/CharacterAdded. Trace dependencies and current loading/teleport behavior.

## Implementation guidance
- Read the current Player API and enum docs first; verify exact property values and semantics before writing code.
- Gate only the gameplay systems that must wait. Keep safe loading, settings, accessibility and connection feedback available.
- Use a server-side state machine with explicit states such as Loading, Ready and Active; avoid scattered waits and duplicated gates.
- If the current API exposes a presence value indicating the player is connected/ready, wait for that state with a bounded timeout and a safe fallback. Do not invent enum names or use guessed string comparisons.
- Ensure a player leaving during the wait is cleaned up.
- Make round start idempotent so multiple readiness signals cannot start duplicate rounds.
- Do not delay players unnecessarily when the platform does not require it.

## Tests
Test standard join, fast join, reconnect, teleport, private/reserved server, character respawn, player leaves during wait, multiple players ready at different times, and timeout/fallback. Verify no premature round start and no stuck player.

## Done when
All gameplay start paths respect the verified readiness state; loading remains responsive; edge paths are tested; and the report records the exact API documentation checked and actual behavior.
