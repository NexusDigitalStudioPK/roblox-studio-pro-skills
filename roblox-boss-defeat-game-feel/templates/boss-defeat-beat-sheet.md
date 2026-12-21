# Boss Defeat Beat Sheet

## Encounter identity
- Experience / place:
- Boss ID / model path:
- Encounter ID:
- Rig type:
- Existing health/death/reward modules:
- Existing animation, camera, audio and VFX systems:

## Player problem
- What feels weak or confusing?
- Evidence (capture, player feedback, logs):
- Intended player emotion:
- What must the player understand immediately?

## Selected design levers
Choose 3–5; explain why:
- [ ] Distinct final-hit confirmation
- [ ] Boss anticipation/reaction
- [ ] Clear silhouette
- [ ] Impact punctuation
- [ ] Animation follow-through
- [ ] Camera emphasis
- [ ] Audio hierarchy / ducking
- [ ] Arena response
- [ ] Reward presentation
- [ ] Co-op recognition
- [ ] Fast return to play

## Beat and timing map
| Beat | Trigger / animation marker | Intended duration | Asset / script | Server or client | Cleanup |
|---|---|---:|---|---|---|
| Defeat commit | Server state transition | Immediate | | Server | |
| Final-hit accent | | | | Client cosmetic | |
| Reaction | | | | | |
| Death motion | | | | | |
| Reward confirmation | Authoritative reward result | | | Server result + client UI | |
| Return to play | | | | | |

## Authority contract
- Server-owned defeat transition:
- Idempotency key:
- Reward service:
- Assist/last-hit rules:
- Allowlisted cosmetic event payload:
- Duplicate/stale event handling:

## Accessibility and quality
- Reduced Motion variant:
- Low quality variant:
- Mobile framing:
- Audio controls:
- Maximum active effects / lifetime:

## Evidence
- Before capture:
- After capture:
- Solo test:
- Multi-client test:
- Reward duplicate test:
- Cleanup / camera restore test:
- Remaining blockers:
