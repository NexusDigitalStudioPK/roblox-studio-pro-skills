# Server security review

For every remote, trace from client call to the final state mutation. The server must validate:
- Argument types, finite numbers, string length and table shape.
- Player permission, team, ownership, alive/state and proximity.
- Cooldown, rate and duplicate/replay behavior.
- Server-known tool/item configuration and current match phase.
- Whether the action is still valid after yielding.

Do not accept client-provided damage, currency, rewards, target Instance, purchase success or arbitrary asset/module IDs.

Roblox's security guidance explicitly treats remotes, prompts and click detectors as untrusted triggers. Server-side rate limits are required where requests can cause costly or consequential work.

Official guidance: https://create.roblox.com/docs/scripting/security/client-server-boundary
