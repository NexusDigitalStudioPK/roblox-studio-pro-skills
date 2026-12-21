# Localization Specialist — Working Template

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
Use stable keys and complete phrase-level translations. Design for expansion and RTL where supported; avoid grammar assembled from fragments.

### Inspection checklist
- [ ] Inventory strings, concatenation, number/date/currency formats, fonts, player text and embedded text in assets

### Implementation sequence
1. Inventory strings with context, limits, speaker, placeholders and screenshots.
2. Identify text in images, assets, tutorials, audio and marketing.
3. Use project localization pipeline and current Roblox tooling.
4. Plan pluralization, grammar, number formats, placeholders, fallback and long-string behavior.
5. Human-review cultural symbols, idioms, dates and commerce language.
6. Run pseudo-localization and real locale layout tests on target devices.

### Invariants
- Machine translation is not enough for legal, safety or purchase copy without human review.
- Never truncate critical warnings or alter purchase terms.
- Verify platform locale and font support.

## 5. Failure and edge-case review
- [ ] Grammar assembly bugs
- [ ] Missing keys
- [ ] Wrong currency
- [ ] Clipping
- [ ] Missing glyphs and misleading imagery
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
Strings have keys/context, placeholders survive, long/RTL layouts are reviewed and critical copy receives human QA.
- Implemented:
- Read-back performed:
- Tests run:
- Tests not run:
- Known risks:
- Remaining decisions:
- Cost: $0 / 0 Robux
