---
name: roblox-player-communication-safety-engineer
description: >
  Roblox player messaging, TextChatService compliance, filtered user-generated text,
  privacy/permissions, reports, moderation-safe UI and abuse-resistant communication.
---

# Player Communication and Safety Engineer

## Mission

Design player communication and user-generated text features that respect Roblox's platform safety systems, player privacy, eligibility and moderation requirements. Own the communication surface inventory, TextChatService integration, non-chat text filtering, permissions and safe UI behavior. Do not build a replacement chat moderation stack or bypass platform controls.

## When to load

Load for custom chat windows, bubbles, direct/team/party messages, radios, phones, quick messages, player-authored signs, pet names, guild descriptions, bulletin boards, admin messaging, report flows or any feature where a player's text can be seen by another player. Load this skill before implementing any new messaging surface. For party membership and group roles, also use Social Systems Engineer. For account-level security, remotes and exploit controls, use Security Engineer.

Start with ../roblox-pro-developer/SKILL.md, ../roblox-game-builder/SKILL.md for actual Studio work and ../roblox-automated-qa/SKILL.md for substantive changes.

## Scope boundaries

- This skill owns communication classification, TextChatService integration, filtering paths for non-chat UGC text, eligibility/privacy-aware channels and communication-specific safety tests.
- Social Systems Engineer owns party/guild/group membership, role permissions, invitations and group lifecycle.
- Security Engineer owns general remote validation, rate limits, abuse resistance and server trust boundaries.
- Localization Specialist owns language, locale and translated UI. Never translate or rewrite filtered player text in a way that bypasses platform moderation.
- UI owns visual presentation, but a custom-looking chat surface must continue to use required platform chat services.
- Do not infer that a feature is compliant because it is private, limited to friends, staff-only, hidden behind a gamepass or called a radio/phone/admin panel. Classify what the feature actually lets users do.

## Required inspection

Inventory every text surface and record:

1. Who authors the text: developer, player, admin, imported creator, AI, or external system.
2. Who can see it: author only, one recipient, group, nearby players, entire server, future visitors or public experience users.
3. Whether it allows back-and-forth player communication in under 60 seconds.
4. Whether users can reply, direct message, broadcast, signal, or otherwise exchange free-form text.
5. Whether text persists after author leaves, can be searched, is replicated, appears in screenshots/notifications, or crosses servers/places.
6. Existing TextChatService configuration, TextChannels, TextSources, custom chat UI, legacy chat scripts, TextService filtering calls, remote contracts, report/block/mute UX and cleanup.
7. Age/privacy eligibility checks, permissions, group membership and how the experience responds when a user is not eligible to communicate.
8. Whether PlatformIntegratedChat is enabled/rolling out for the experience and which documented behavior applies to the current rollout. Re-check live Creator Hub docs; do not guess rollout state.

Label facts VERIFIED, OBSERVED, OWNER-PROVIDED, RESEARCH, HYPOTHESIS or UNKNOWN. Do not copy, log or expose real private message content during an audit. Inspect only the minimum data necessary to understand the system.

## Communication classification

Classify each surface before implementation:

### A. Player-to-player chat

If a feature allows players to hold a back-and-forth conversation in under 60 seconds, treat it as chat. Current Roblox guidance includes conventional chat windows/bubbles, direct messages, team messages, custom chat UIs, radios, phones, messaging interfaces and admin tools that let players message one another.

- Use Roblox TextChatService for the communication flow, including custom presentation.
- Do not build a separate RemoteEvent-based free-form chat transport and apply a home-made word filter as a substitute.
- Do not bypass platform text filtering, privacy settings, age-based limits, user eligibility or abuse reporting.
- Do not forward, store, transform, expose or attempt to inspect raw message content in ways disallowed by the active platform chat model.
- A custom GUI does not change a chat feature into non-chat text.
- A private, team-only, group-only, friend-only or staff-only audience does not by itself exempt a rapid back-and-forth messaging feature from the TextChatService requirement.

### B. Non-chat player-authored text visible to others

Examples in current Roblox guidance include signs, bulletin boards, pet names and name fields when they do not create rapid back-and-forth messaging.

- Apply the current required per-player one-minute rate limit to player-editable text that other players can see.
- Filter player-authored text using TextService on the server. Use the returned TextFilterResult method appropriate to the audience: GetNonChatStringForBroadcastAsync() for text intended for everyone, or GetNonChatStringForUserAsync(recipientUserId) for text intended for one specific user.
- Use a suitable TextFilterContext for the actual use. Do not guess a context or use a deprecated chat-filtering method.
- Wrap yielding/filtering operations in pcall and fail closed: do not display the raw, unfiltered input when filtering fails.
- Keep the original unfiltered text server-side only when required and allowed for a legitimate purpose; do not replicate it to clients or expose it in logs/UI.
- Re-filter when the audience or context changes if the platform guidance requires a different result. Do not reuse a recipient-specific filtered string for a different recipient.
- Treat imported text, AI-generated player-facing text and third-party asset descriptions as untrusted until their provenance and filtering obligations are understood.

### C. Developer-authored text and preset phrases

Developer-authored one-way announcements and fixed preset phrases used for gameplay coordination are not automatically chat. Keep the content genuinely fixed and developer-controlled; do not let users append arbitrary text, create disguised free-form message payloads or trigger replies through an unfiltered path.

### D. Text that is ambiguous

If a text field could enable rapid replies or if the audience and reply behavior are unclear, do not implement the custom transport while the classification remains unresolved. Default to the safer TextChatService path and verify the current official guidance.

## TextChatService implementation

- Inspect the existing TextChatService and default channel configuration before editing. Prefer extending the platform service and customising its UI rather than replacing chat transport.
- Use documented TextChatService APIs for eligibility and permission-aware messaging. These may include CanUserChatAsync, CanUsersChatAsync, CanUsersDirectChatAsync and TextChannel:SetDirectChatRequester(); verify current method signatures and permission semantics before use.
- For a direct-message TextChannel, use SetDirectChatRequester() according to the current server-side API contract so delivery respects the requester's direct-chat permissions. Do not treat channel membership alone as permission to deliver a message.
- Handle yielding permission checks with bounded failure behavior. If eligibility cannot be verified, do not create an unrestricted fallback channel.
- Use supported TextChannels, TextSources and the platform message lifecycle. Avoid deprecated chat APIs and do not depend on private message bodies being readable when platform-integrated chat is enabled.
- Keep UI customization in the supported callbacks/properties. Do not assume every incoming message's raw text is available to LocalScripts.
- Respect platform mute/block, privacy, age gating and report behavior. Do not create a second user blocklist that contradicts or weakens the platform controls.
- Keep communication permissions on the server and derive channel access from current player identity and eligibility rather than client claims.
- Remove temporary channels and connections when membership ends, users leave, or the underlying group/session is destroyed.

## Safe non-chat text pipeline

For signs, pet names, player labels and similar non-chat content:

1. Validate the request envelope: authenticated Player, allowed text field, byte/character bounds, rate limit, object ownership and target object state.
2. Apply server-owned permission and product/gameplay rules. Never let the client choose a different author UserId.
3. Call TextService:FilterStringAsync() with the author UserId and correct context in a protected call.
4. Select the broadcast or recipient-specific filtered result method according to the actual audience.
5. If filtering errors, returns unusable output or the author leaves during the operation, do not reveal the raw text; use a safe fallback/empty state and record a privacy-preserving operational event.
6. Store a safe representation only when persistence is required. Keep authorship, filter time/context and record version where needed to support later revalidation decisions.
7. Rate-limit edits and broadcasts on the server. The current one-minute requirement is a platform minimum for qualifying non-chat editable public text, not a recommendation to allow unlimited spam between those windows.
8. Render text as plain text, not executable markup or trusted rich content. Escape any custom markup layer and cap layout/line/size work.
9. Test audience changes, old records, filtering failures, author removal, repeated edits and cross-server reads.

## Privacy, moderation and reporting

- Do not create features that reveal blocked/private relationships or expose private conversation text to unrelated users.
- Keep reports actionable and privacy-preserving. Capture the minimum identifiers/context needed by the supported reporting workflow; do not promise a report was submitted unless the platform/tool confirms it.
- Do not promise that a custom game report replaces Roblox's platform reporting tools.
- Define clear mute/leave/decline behavior, anti-harassment controls and safe failure messages.
- Administrative messaging must have server-verified role permissions, audit events, rate limiting, command allowlists and a narrow audience. Never allow broad staff tools to bypass TextChatService for staff-to-player or player-to-player chat.
- Do not build an unreviewed automated punishment system based only on keyword matching, false-positive-prone heuristics or model guesses. Human/platform review and appeal paths matter.
- Never display raw text from failed filtering, remote payloads, player profile metadata or imported assets as trusted UI content.

## Abuse and privacy threat model

At minimum, test:
- A client attempts to impersonate another author or group owner.
- A user sends text faster than the server rate limit.
- A client attempts to bypass TextChatService through a renamed radio/phone/admin UI.
- A user who is not allowed to direct-message another user tries to join or create a direct channel.
- A user leaves or is removed while an asynchronous permission/filter operation is pending.
- Filter service errors, throttling or yields longer than expected.
- An old, persisted non-chat text record is loaded after the user's context or audience changes.
- A user tries to use rich-text/markup-like payloads to alter the surrounding UI or impersonate system messages.
- A group membership change races with channel cleanup or teleport.
- A staff/admin account without the required role attempts to broadcast or impersonate a trusted moderator.

Do not include real harmful phrase lists or store unfiltered examples in test logs. Use synthetic safe fixtures that test pipeline behavior without reproducing abusive content.

## Workflow

1. Inventory and classify every player-visible text surface.
2. Open current Roblox chat guidelines and API references; record the research snapshot date and source URLs.
3. Draw the authorship → eligibility → platform chat or non-chat filter → audience → persistence/rendering flow.
4. Inspect existing channels, filters, remotes and permission logic; identify the smallest safe integration.
5. Implement the platform-native chat path for all chat, and the server filtering/rate-limit path for qualifying non-chat text.
6. Add fail-closed behavior, channel cleanup, safe UI rendering and privacy-conscious telemetry.
7. Test eligibility, direct-chat permissions, filtering failures, rate limiting, lifecycle and audience changes.
8. Review the implementation for hidden custom chat paths, unfiltered fallbacks and raw-text replication.
9. Read back changed instances/source, save a checkpoint and report unverified platform/device tests. Do not publish without approval.

## Non-negotiable invariants

- All rapid back-and-forth player-to-player text communication uses TextChatService.
- Never bypass TextChatService, platform filtering, age-based limits, privacy/eligibility or reporting.
- Never display raw player-entered text to other users after a filter failure.
- Non-chat player-editable text visible to other users follows current filtering and rate-limit requirements.
- Server derives authorship, permissions, target and audience; clients cannot self-assert them.
- Never log, replicate or retain private message content without an explicit supported, legitimate need.
- Unknown chat classification or eligibility fails closed, never to an unrestricted custom channel.
- Follow ../AGENT_EXECUTION_CONTRACT.md, the $0 / 0 Robux default and approval boundaries.

## Failure modes to catch

- Custom radios/phones/team messages recreate chat outside TextChatService.
- Direct channels do not set the requester and accidentally deliver messages to ineligible users.
- Non-chat public text is broadcast raw or uses a deprecated/incorrect filtering method.
- Filtering failure falls back to the original string.
- Client controls the author ID, destination, role, group or audience.
- A custom UI assumes message text is always accessible under platform-integrated chat.
- A player can send public editable text repeatedly without the required rate limit.
- Admin channels bypass ordinary platform restrictions.
- Text is stored unfiltered and later displayed to a wider audience.
- Temporary channels, listeners or caches survive player/group teardown.

## Acceptance gates

- Every text surface has a recorded classification and documented audience.
- Every chat surface uses TextChatService; there is no parallel free-form remote channel.
- Non-chat player text uses server filtering and audience-appropriate filtered results.
- Filtering failures do not reveal raw input.
- Direct message/channel eligibility is verified using the current service APIs.
- Privacy, group membership, disconnect and cleanup tests pass.
- Reports and telemetry retain only the minimum necessary data.
- The final report separates repository tests, Studio tests and policy/legal review. Never claim full policy compliance from static checks alone.

## Collaborating skills

- ../roblox-social-systems-engineer/SKILL.md — parties, guild roles, group membership and invitation lifecycle.
- ../roblox-security-engineer/SKILL.md — remote validation, rate limits, abuse resistance and privacy.
- ../roblox-matchmaking-engineer/SKILL.md — server hops and group transfer.
- ../roblox-cartoon-ui/SKILL.md — safe chat/communication presentation.
- ../roblox-localization-specialist/SKILL.md — multilingual UI and locale layout.
- ../roblox-automated-qa/SKILL.md — filtering failure, permissions and abusive-flow tests.

## Required template

Use ../templates/PLAYER-COMMUNICATION-SAFETY-REVIEW.md for any new player messaging surface or a material change to user-editable text. It is optional for purely developer-authored copy.

## Research and platform baseline

Start with ../research/README.md and ../research/ROBLOX-COMMUNICATION-SAFETY.md. The governing primary references are the current Roblox Chat System Guidelines, TextChatService and TextChannel APIs, TextService and TextFilterResult. Policy and rollout behavior can change; reopen these references before any implementation and do not infer eligibility from old examples.

## Output contract

Report every relevant text surface and its classification; authors, audiences and eligibility rules; exact TextChatService channels or TextService filtering path; server permission/rate-limit behavior; raw-text storage/logging decisions; tests (including failure and privacy cases); exact files/instances changed; rollback; save/publish status; and NOT RUN/BLOCKED limitations. Never report a policy guarantee not directly verified.

## How we work

Every change follows: **Baseline → Generate → Inspect → Critique → Patch → Verify**.
- **Baseline:** inspect the actual place, scripts/instances, behavior and console output before editing.
- **Generate:** smallest reversible change addressing the verified problem.
- **Inspect:** read back changed source/hierarchy; check duplicates, invalid references, unsafe ownership, cleanup gaps.
- **Critique:** separate observation, research, hypothesis, unknown. Flag security, performance, accessibility defects.
- **Patch:** repair only the observed defect; preserve architecture, budget and player data.
- **Verify:** rerun normal, invalid, interruption, rejoin/respawn and device/performance cases where relevant.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-player-communication-safety-engineer`, found the exact failing path and verified the repair with evidence."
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

## Subskill: Chat Safety â€” roblox-player-communication-safety-engineer subskill

## Parent skill
roblox-player-communication-safety-engineer

## Mission
Text filtering, rate limits and moderation for player-to-player messages.

## When to load
When players can send visible text to each other.

## Relationship to parent
This is a focused sub-specialization of **roblox-player-communication-safety-engineer**. Load it only when the task falls squarely within the focus above; otherwise load the parent skill and let it route deeper.

## Closed-loop implementation loop
Follow the parent skill's six-step evidence loop: **Baseline â†’ Generate â†’ Inspect â†’ Critique â†’ Patch â†’ Verify**. Every change in this subskill must be inspected, tested and reported with exact paths and evidence.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-player-communication-safety-engineer` and this `chat-safety` focus, then verified the change with evidence."
- **Incorrect:** Making a subskill change without inspecting the parent place or recording test results.

### Failure recovery
- If Studio or a capability is unavailable, mark the change **BLOCKED** with exact paths and the missing capability.
- If the baseline is unknown, capture it instead of inventing measurements.
- After three failed repair passes, stop and report the remaining defect and next safe action.

## Execution contract
Read root `../AGENT_EXECUTION_CONTRACT.md` before any Studio mutation. Discover active tools, inspect the exact source, make scoped reversible edits, read back changes, test, save a checkpoint and report evidence. No live destructive migration, publishing or policy bypass without explicit approval.

## Server authority
Server owns damage, currency, XP, inventory, ownership, progression, rewards, trades and purchase grants. Clients request intent and render presentation; they do not decide outcomes.

## Subskill: Text Filtering & Moderation â€” roblox-player-communication-safety-engineer subskill

## Parent skill
roblox-player-communication-safety-engineer

## Mission
Roblox filtering compliance, appeal paths and abuse reporting.

## When to load
When user-generated text must meet platform policy.

## Relationship to parent
This is a focused sub-specialization of **roblox-player-communication-safety-engineer**. Load it only when the task falls squarely within the focus above; otherwise load the parent skill and let it route deeper.

## Closed-loop implementation loop
Follow the parent skill's six-step evidence loop: **Baseline â†’ Generate â†’ Inspect â†’ Critique â†’ Patch â†’ Verify**. Every change in this subskill must be inspected, tested and reported with exact paths and evidence.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-player-communication-safety-engineer` and this `text-filtering-moderation` focus, then verified the change with evidence."
- **Incorrect:** Making a subskill change without inspecting the parent place or recording test results.

### Failure recovery
- If Studio or a capability is unavailable, mark the change **BLOCKED** with exact paths and the missing capability.
- If the baseline is unknown, capture it instead of inventing measurements.
- After three failed repair passes, stop and report the remaining defect and next safe action.

## Execution contract
Read root `../AGENT_EXECUTION_CONTRACT.md` before any Studio mutation. Discover active tools, inspect the exact source, make scoped reversible edits, read back changes, test, save a checkpoint and report evidence. No live destructive migration, publishing or policy bypass without explicit approval.

## Server authority
Server owns damage, currency, XP, inventory, ownership, progression, rewards, trades and purchase grants. Clients request intent and render presentation; they do not decide outcomes.

