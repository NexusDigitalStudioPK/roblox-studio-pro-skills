# Build and Release Engineer — Working Template

> Optional worksheet. Fill observed facts; do not invent measurements or treat this template as permission to edit or publish.

## 1. Request and ownership
- Project / experience:
- Target place / environment:
- Request owner:
- Implementer:
- Related specialists:
- Budget: $0 / 0 Robux unless owner changes it
- Approval boundaries:

## 2. Current state — evidence only
| Item | Observed value | Evidence / path | Evidence label | Unknowns |
|---|---|---|---|---|
| Current behavior | | | | |
| Existing implementation | | | | |
| Dependencies | | | | |
| Target devices / player load | | | | |

## 3. Goal and acceptance
- Player-facing outcome:
- In scope:
- Out of scope:
- Acceptance checks:
- Regression risks:

## 4. Domain design
Keep builds reproducible and least-privileged. Separate validation artifacts from publishing. Pin tools, name target places and preserve rollback checkpoints.

### Inspection checklist
- [ ] Inspect project mappings, source-of-truth, generated files, branch model, workflow permissions, secrets, tool versions, artifacts and release process

### Implementation sequence
1. Identify canonical source versus generated Studio content.
2. Validate project mappings and ambiguous instance paths.
3. Add formatting, lint, type, test, schema and link checks.
4. Build a deterministic artifact and record commit, toolchain, target place and evidence.
5. Define staged rollout, owner approval, rollback artifact and data compatibility.
6. Build from a clean checkout and inspect the artifact.

### Invariants
- CI must not publish or mutate live places by default.
- Never commit secrets, cookies or player data.
- Use least privilege and pin third-party tools/actions.

## 5. Failure and edge-case review
- [ ] Wrong place target
- [ ] Source drift
- [ ] Supply-chain changes
- [ ] Leaked secrets
- [ ] Non-reproducible assets and incompatible rollback
- [ ] Duplicate request / repeated execution
- [ ] Disconnect, rejoin or respawn where relevant
- [ ] Invalid, stale or missing data
- [ ] Device, latency or scale edge case
- [ ] Cleanup, rollback and recovery behavior

## 6. Verification record
| Check | Expected | Actual | Evidence | Status |
|---|---|---|---|---|
| Static/schema validation | | | | NOT RUN |
| Normal flow | | | | NOT RUN |
| Negative/abuse flow | | | | NOT RUN |
| Multiplayer/rejoin | | | | NOT RUN |
| Target device/performance | | | | NOT RUN |
| Regression | | | | NOT RUN |

Use PASS, FAIL, BLOCKED or NOT RUN. Explain BLOCKED. Repository tests do not substitute for Studio playtests.

## 7. Rollout and rollback
- Changed paths / instances:
- Data compatibility impact:
- Feature flag / staged rollout:
- Rollback trigger:
- Rollback steps:
- Owner approval required:
- Save state:
- Publish state: NOT PUBLISHED unless authorized

## 8. Completion report
Clean build reproduces; checks pass; target is explicit; approval gates and compatible rollback are documented.
- Implemented:
- Read-back performed:
- Tests run:
- Tests not run:
- Known risks:
- Remaining decisions:
- Cost: $0 / 0 Robux
