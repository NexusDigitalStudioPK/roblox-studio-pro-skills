# Feature Implementation Plan

## Request and target
- User request: [Verbatim or faithful summary]
- Target experience / place: [Verify name and ID]
- Studio instance ID: [Exact runtime value or BLOCKED]
- Requested player behavior: [Observable outcome]
- Constraints: [$0 / 0 Robux, style, device, scope]

## Evidence-led inspection
| Area | Exact path / system inspected | Existing behavior | Evidence / unknown |
|---|---|---|---|
| DataModel / target instances | [Fill in] | [Fill in] | [Fill in] |
| Server scripts / modules | [Fill in] | [Fill in] | [Fill in] |
| Client scripts / UI | [Fill in] | [Fill in] | [Fill in] |
| Remotes / validation | [Fill in] | [Fill in] | [Fill in] |
| Data / profile / receipts | [Fill in] | [Fill in] | [Fill in] |
| Assets / animation / audio | [Fill in] | [Fill in] | [Fill in] |
| Analytics / baseline | [Fill in] | [Fill in] | [Fill in] |

## Problem and scope
- Player problem: [Fill in]
- Root cause: FACT / OBSERVATION / HYPOTHESIS / UNKNOWN
- Smallest compatible solution: [Fill in]
- Out of scope: [Fill in]
- Dependencies / specialist skills: [Fill in]

## Planned edits
| Order | Exact file / instance path | Operation | Why | Reversible? |
|---|---|---|---|---|
| 1 | [Fill in] | [Add / scoped edit] | [Fill in] | [Yes / No] |
| 2 | [Fill in] | [Fill in] | [Fill in] | [Fill in] |

## Architecture and safety
- Server-authoritative state: [Fill in]
- Client-only presentation: [Fill in]
- Remote contracts: [Link REMOTE-CONTRACT.md]
- Profile/data changes: [Link DATA-SCHEMA-MIGRATION.md]
- Idempotency / duplicate event behavior: [Fill in]
- Permission / range / cooldown / rate limits: [Fill in]
- Existing services reused: [Fill in]
- Asset provenance: [Link ASSET-PROVENANCE-REGISTER.csv]

## Acceptance criteria
- [ ] User-visible behavior is precisely stated.
- [ ] Existing features and saved player data remain intact.
- [ ] Invalid, stale, duplicate and malformed requests reject safely.
- [ ] No duplicate services, remotes, screens or save systems are introduced.
- [ ] Relevant desktop / mobile / gamepad paths are checked.
- [ ] Source and resulting hierarchy are inspected.
- [ ] Happy path, failure path and rejoin path are tested as relevant.
- [ ] Console output contains no new unexplained errors.
- [ ] Changes have a rollback path.
- [ ] Contract-gated approval is obtained when required.

## Test and rollback
- Test matrix: [Link QA-TEST-MATRIX.csv]
- Playtest plan: [Link PLAYTEST-SESSION.md]
- Baseline checkpoint: [Git SHA and/or saved place version]
- Rollback operation: [Exact path and steps]
- Approval gates: [List; do not infer approval]

## Completion status
[NOT STARTED / IN PROGRESS / BLOCKED / VERIFIED]
