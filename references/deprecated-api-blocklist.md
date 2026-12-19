# Roblox API Blocklist and Preferred Replacements

Agents must check the current Creator Hub API reference before introducing an API that may be deprecated. This list records common legacy patterns and safe migration direction; it is not permission to mechanically replace code without understanding its behavior.

| Avoid in new code | Prefer | Notes |
|---|---|---|
| `wait(seconds)` | `task.wait(seconds)` | Use explicit waits sparingly; prefer events/signals when possible. |
| `spawn(callback)` | `task.spawn(callback)` | Use task scheduling and retain cancellation/cleanup ownership. |
| `delay(seconds, callback)` | `task.delay(seconds, callback)` | Keep delayed work cancellable or guard it against stale state. |
| `BodyVelocity` | `LinearVelocity` or `BasePart.AssemblyLinearVelocity` | Choose based on whether continuous force/constraint behavior or a one-time velocity change is intended. |
| `BodyGyro` | `AlignOrientation` | Configure attachments, responsiveness and torque limits intentionally. |
| `BodyPosition` | `AlignPosition` | Preserve mass/force behavior and validate network ownership. |
| `Humanoid:LoadAnimation()` | `Animator:LoadAnimation()` | Ensure the Animator is created on the server and replicated before client use. |
| `AnimationController:LoadAnimation()` | `Animator:LoadAnimation()` | Same Animator rule applies to non-Humanoid rigs. |
| Legacy `Chat` service / `Players:Chat()` / legacy chat callbacks | `TextChatService` and `TextChannel` APIs | Follow Roblox's migration guide; do not bypass text filtering/moderation. |

## Review checklist

- Do not use APIs marked Deprecated in current Creator Hub reference for new code.
- Do not replace BodyMover classes mechanically; inspect the force, attachment, ownership and movement behavior first.
- For animation replication, create/retain the Animator from the server and use the replicated Animator on clients.
- For chat, use platform-managed TextChatService filtering and permission behavior.
- Search existing scripts for legacy calls during an audit and report each finding with exact path and migration risk.

## Official references

- https://create.roblox.com/docs/reference/engine/classes/BodyVelocity
- https://create.roblox.com/docs/reference/engine/classes/Animator
- https://create.roblox.com/docs/chat/in-experience-text-chat
- https://create.roblox.com/docs/reference/engine/classes/Chat
- https://create.roblox.com/docs/studio/mcp
