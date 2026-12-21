# Player Communication and Safety Review

## Feature inventory
| Surface | Author | Audience | Replies possible? | Frequency | Classification |
|---|---|---|---|---|---|
| | | | | | Chat / non-chat UGC / preset phrase / developer text |

## Platform classification
- Does it allow back-and-forth messages in under 60 seconds?
- Chat System Guidelines checked on:
- Current TextChatService / PlatformIntegratedChat behavior verified:
- Direct-chat or age/privacy eligibility requirements:
- Why each surface belongs to its selected category:

## TextChatService path
- Existing TextChatService configuration:
- TextChannels and TextSources:
- DirectChatRequester and requester identity:
- CanUserChatAsync / CanUsersChatAsync / CanUsersDirectChatAsync checks:
- Custom UI integration:
- Platform message-content access limitations:
- Teardown/cleanup:

## Non-chat player-text path
- Authenticated author source:
- TextService:FilterStringAsync context:
- Broadcast or recipient-specific TextFilterResult method:
- Server-side rate limit:
- Filter failure behavior (must not show raw input):
- Persistence and re-filtering/audience changes:
- Plain-text rendering and size bounds:

## Privacy and moderation
- Data collected:
- Raw text retained? Why and where:
- Logging/telemetry redaction:
- Report/block/mute paths:
- Staff permissions and audit:
- Opt-in/decline/leave behavior:

## Threat and test matrix
| Case | Expected safe behavior | Test evidence |
|---|---|---|
| Ineligible direct-message pair | No channel / no delivery | |
| Filter call failure | Raw text is not displayed | |
| Rapid public text edits | Server rate limit blocks excess | |
| Author leaves during filtering | No stale unsafe display | |
| User tries client-supplied author ID | Server derives identity | |
| Custom radio/phone free-form message | Routed through TextChatService | |
| Group/role changes | Channel access and cleanup update | |
| Admin message without role | Denied and privacy-safe | |

## Delivery and limitations
- Exact paths/instances changed:
- Studio test modes/players:
- Tests run / NOT RUN / BLOCKED:
- Policy/rollout items requiring re-verification:
- Rollback/checkpoint:
- Saved or published (never conflate):
