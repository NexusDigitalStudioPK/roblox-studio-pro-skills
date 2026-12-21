---
name: roblox-player-communications
description: >
  Designs and implements player-to-player communication and player-authored text in Roblox.
  Use for chat, private/team channels, signs, bulletin boards, pet names, moderation and text permissions.
---

# Roblox Player Communications

Read `../AGENT_EXECUTION_CONTRACT.md` and inspect the live chat configuration, UI, remotes, text storage and moderation paths before editing.

## Classify the communication surface first

- Back-and-forth player conversation, including chat bubbles, direct messages and team chat, must use Roblox `TextChatService` and its platform moderation/permission behavior. Do not build a parallel chat transport or expose raw message text through custom remotes.
- Developer-authored, one-way notices and fixed preset phrases are not conversational text. Keep them controlled and non-replying.
- Player-editable text visible to others (signs, names, board entries) must be filtered before display and rate limited to at least one minute per player. Do not add replies or rapid updates that turn the surface into a chat workaround.
- Treat raw player text as sensitive transient input. Persist only the filtered form when persistence is needed, and retain author/context data only for a defined product purpose.

## Implementation procedure

1. Draw the author → client → server/platform → recipient path. Identify who can submit, view, edit, delete and report each surface.
2. Use `TextChatService` channels/commands for conversation. Create direct channels through the supported API and mark requester identity with `TextChannel:SetDirectChatRequester()` when applicable. Preserve platform block, age and permission restrictions.
3. For non-chat editable text, validate type, UTF-8/length bounds, ownership, target and cooldown on the server. Filter with `TextService:FilterStringAsync()` on the server and display an appropriate per-recipient filtered result. Fail closed when filtering errors; never fall back to raw text.
4. Keep custom callbacks non-yielding. Perform yielding work outside callback code. Bound request frequency and payload sizes; do not treat filtering as a substitute for rate limits.
5. Make moderation actions auditable and scoped. Support the platform's report/block controls; avoid exposing private moderation notes or raw text to unrelated users.
6. Test supported account/permission combinations, filtering failure, rapid edits, disconnects and persistence. Verify no raw text is rendered or logged unintentionally.

## Peer skills

- `../roblox-networking-security/SKILL.md` — remote validation and payload rate limits.
- `../roblox-localization/SKILL.md` — dynamic strings, translated UI and LocalizationTables.
- `../roblox-cartoon-ui/SKILL.md` — responsive text panels and contrast standards.

## Starter templates

- `../scripts/TextChatBridge.luau` — TextChatService channels and safe TextService filtering bridge.

## Acceptance checks

- All conversational paths route through `TextChatService`; no custom RemoteEvent relays user chat text.
- Editable public text is server-filtered, has a one-minute minimum per-player submission interval, and has no reply mechanism.
- Invalid, oversized, unauthorized and rate-limited requests have safe outcomes.
- Filter failures display no raw text, and moderation controls remain available.
- Existing chat UI and platform restrictions remain intact.

## Sources

- Roblox [Chat system guidelines](https://create.roblox.com/docs/chat/guidelines): conversational definition, TextChatService requirement, filtering and one-minute editable-text limit.
- Roblox [Text chat overview](https://create.roblox.com/docs/chat/in-experience-text-chat): channel flow, callbacks and platform filtering.
- Roblox [TextService reference](https://create.roblox.com/docs/reference/engine/classes/TextService): server filtering for player-written non-chat text.

These sources define platform requirements; they do not replace experience-specific moderation and privacy review.
