# Spell Ability Beat Sheet

## Ability identity

- Ability ID / version:
- Fantasy / element:
- Player role:
- Target type:
- Intended combat problem:
- Primary gameplay payoff:
- Counterplay:
- Resource / cooldown:
- Existing ability/combat services reused:

## Beat and timing contract

| Beat | Start / duration | Player-visible cue | Audio cue | Gameplay authority | Can cancel/interrupt? | Failure/skip behavior |
|---|---|---|---|---|---|---|
| Input / intent | | | | Server validates request | | |
| Windup | | | | | | |
| Charge / commit | | | | Server owns charge rules | | |
| Release | | | | Server-approved launch | | |
| Travel / telegraph | | | | Server projectile/target resolver | | |
| Hit / miss confirm | | | | Server only | | |
| Target reaction | | | | Confirmed hit result | | |
| World impact | | | | | | |
| Persistent zone | | | | Server zone manager | | |
| Recovery | | | | Server cooldown/state | | |

## Gameplay numbers

- Cast time:
- Charge levels/curve:
- Interruptibility:
- Movement/turning constraints:
- Resource cost:
- Cooldown:
- Range:
- Projectile speed/travel:
- Hit shape/radius:
- Damage/status:
- Zone lifetime/tick interval:
- Recovery:
- Target immunity/boss exceptions:

## Presentation contract

- Caster animation markers (presentation only):
- Release sound:
- Travel sound:
- Impact sound:
- Target animation/reaction set:
- Main silhouette:
- Impact VFX:
- World response:
- Optional damage-number behavior:
- Reduced-motion/reduced-clutter behavior:

## Validation

- Unique CastId/ImpactId:
- Duplicate request handling:
- Latency/prediction policy:
- Server rejection feedback:
- Cancel and cleanup:
- QA evidence:
