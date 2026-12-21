# Remote Contract

> One contract per RemoteEvent / RemoteFunction or related request pathway. Match names and signatures to the existing project; never install this example blindly.

## Identity
- Remote name and exact path: [Observed]
- Class: [RemoteEvent / RemoteFunction]
- Direction: [Client to server / server to client / both]
- Owning server system: [Script / ModuleScript path]
- Owning client controller: [LocalScript / ModuleScript path]
- Purpose: [One action only]

## Request schema
| Field | Type | Required | Bounds / allowed values | Trusted source |
|---|---|---|---|---|
| [Fill in] | [Fill in] | [Yes / No] | [Fill in] | [Client input / server-derived] |

- Maximum payload size / collection length: [Define]
- Unexpected keys behavior: [Reject / ignore safely]
- Instance references: [Avoid client-selected arbitrary paths]
- Asset IDs / class names / code: [Never accept arbitrary values]

## Server validation
- [ ] Player is present and in expected state.
- [ ] Payload type and structure are validated.
- [ ] Numeric values are finite and bounded.
- [ ] Ownership / team / permission is checked.
- [ ] Distance / line of sight / target validity is checked when relevant.
- [ ] Cooldown and request rate are enforced server-side.
- [ ] Prerequisites and current state are verified.
- [ ] Outcome is calculated by the server.
- [ ] Duplicate / replay requests are idempotent.
- [ ] Errors reject safely and expose no secrets.

## Result contract
- Accepted response / event: [Define]
- Rejected reasons: [Define; do not disclose exploitable internals]
- Client display behavior: [Presentation only]
- Logging / analytics: [No secrets or sensitive player data]

## Abuse and race tests
| Scenario | Expected server response | Verified? / evidence |
|---|---|---|
| Valid request | [Fill in] | [Fill in] |
| Wrong type / missing field | Reject without state change | [Fill in] |
| Out-of-range / unauthorized | Reject | [Fill in] |
| Spam / cooldown | Throttle or reject | [Fill in] |
| Duplicate / replay | No duplicate reward/action | [Fill in] |
| Player leaves / state changes mid-request | Clean up / reject stale request | [Fill in] |

## Review
- Existing remote reused: [Yes / No; reason]
- New remote justified: [Yes / No; reason]
- Server outcome owner: [Exact path]
- Reviewer / date: [Fill in]
