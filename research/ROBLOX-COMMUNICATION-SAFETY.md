# Roblox Communication Safety — Platform Evidence Note

**Research snapshot: 2026-12-20.** These rules are platform requirements and can change. Re-open the official Creator Hub references immediately before implementation.

## Key distinction: chat versus other user-generated text

Roblox's current [Chat System Guidelines](https://create.roblox.com/docs/chat/guidelines) define chat by the behavior the feature enables: back-and-forth communication in under 60 seconds. This is broader than a conventional chat window. The current examples include bubbles, direct/team messages, custom chat interfaces, radios, phones, messaging UIs and admin tools that let players message one another.

The guidance requires all such player-to-player chat to go through TextChatService. It says not to circumvent TextChatService, filtering or age-based limits, and requires direct-chat TextChannels to use SetDirectChatRequester(). A renamed UI or a small/private audience does not change the underlying feature into something else.

The same guidance distinguishes non-chat player-editable text that other players can see—such as signs, bulletin boards, pet names and name fields. Those surfaces must use the required per-player one-minute rate limit and text filtering. Fixed preset phrases for gameplay coordination and developer-authored one-way announcements are separately described as not chat when they genuinely fit those definitions.

Primary source:
- [Chat system guidelines](https://create.roblox.com/docs/chat/guidelines)

## TextChatService

[TextChatService](https://create.roblox.com/docs/reference/engine/classes/TextChatService) is Roblox's service for the live text-chat system, including privacy, eligibility, filtering, moderation and permissions. The current API exposes permission/eligibility checks such as CanUserChatAsync, CanUsersChatAsync and CanUsersDirectChatAsync; use the exact current signatures and server/client capability restrictions from the API reference.

For custom direct chat:
- [TextChannel:SetDirectChatRequester](https://create.roblox.com/docs/reference/engine/classes/TextChannel) sets the player whose direct-message permissions gate delivery.
- The current TextChannel reference states that when DirectChatRequester is set, messages are delivered only where the relevant direct-chat permission allows it.
- The API documentation notes server-script requirements for SetDirectChatRequester; do not call it from an unsupported context.
- [In-experience text chat](https://create.roblox.com/docs/chat/in-experience-text-chat) explains the platform-integrated chat model. When platform-integrated chat is enabled, custom chat must use native systems and message content may not be accessible to game code.

Do not implement a custom RemoteEvent-based chat backend as a workaround for the native chat system. Do not store or inspect message content when the platform integration does not expose it.

## Non-chat editable text

[TextService](https://create.roblox.com/docs/reference/engine/classes/TextService) provides FilterStringAsync() and returns a TextFilterResult. The correct display method depends on audience:
- [TextFilterResult:GetNonChatStringForBroadcastAsync](https://create.roblox.com/docs/reference/engine/classes/TextFilterResult) for non-chat text intended for all users.
- [TextFilterResult:GetNonChatStringForUserAsync](https://create.roblox.com/docs/reference/engine/classes/TextFilterResult) for non-chat text intended for a specific user.

These are non-chat methods. They do not replace TextChatService for chat. Filtering calls yield and can fail; wrap them in protected calls and do not display the original unfiltered string on error. Do not use deprecated chat-filtering methods.

## Engineering decision table

| Feature behavior | Platform path |
|---|---|
| Back-and-forth player messages in under 60 seconds | TextChatService |
| Custom radio/phone/team/direct messaging UI | TextChatService |
| Admin interface that sends messages to players | TextChatService for the messaging path |
| Player-authored sign/pet name visible to others | Non-chat TextService filtering and required one-minute per-player rate limit |
| Fixed preset phrase with no free-form reply | Verify it fits the current preset-phrase guidance; keep content fixed |
| Developer-authored one-way system notice | Developer-authored UI/notice path; do not expose free-form reply |

## Safety implementation checklist

1. Inventory and classify each text surface by authorship, audience, reply behavior and persistence.
2. Use TextChatService for every chat surface.
3. Use direct-chat requester/eligibility APIs as documented.
4. Use TextService and audience-appropriate TextFilterResult methods for non-chat editable player text.
5. Enforce the public-text rate limit server-side and add stronger abuse controls where needed.
6. Do not show raw input when filtering fails.
7. Do not trust client author IDs, group roles, audience lists or permission claims.
8. Keep private messages private, avoid raw-content telemetry, and use supported moderation/reporting paths.
9. Test permission changes, leaves, disconnects, group teardown, filter failure and cross-server display.
10. Maintain a written surface inventory so new UI fields cannot silently become unreviewed chat.

## Evidence limits

- Creator Hub guidance defines the platform classification and APIs; it is not a legal opinion.
- A static repository check can identify obvious custom chat code but cannot prove platform review outcomes or the current rollout state of PlatformIntegratedChat.
- API capabilities and service behavior may differ across rollout and contexts; verify the live API before implementation.
- Do not claim a custom moderation system is equivalent to Roblox platform moderation.

## Sources

- https://create.roblox.com/docs/chat/guidelines
- https://create.roblox.com/docs/chat/in-experience-text-chat
- https://create.roblox.com/docs/reference/engine/classes/TextChatService
- https://create.roblox.com/docs/reference/engine/classes/TextChannel
- https://create.roblox.com/docs/reference/engine/classes/TextService
- https://create.roblox.com/docs/reference/engine/classes/TextFilterResult
