# Spell Area-Denial and Target-Reaction QA

## Target reaction matrix

| Hit category | Light reaction | Heavy reaction | Status/immune behavior | Boss/elite override | Repeat-hit protection |
|---|---|---|---|---|---|
| Light impact | | | | | |
| Heavy impact | | | | | |
| Critical/interrupt | | | | | |
| Fire/burn | | | | | |
| Ice/freeze | | | | | |
| Shock/stagger | | | | | |
| Shield/armor | | | | | |

## Persistent zone specification

- Zone ID/version:
- Shape/radius/dimensions:
- Owner/caster rules:
- Lifetime:
- Tick interval:
- Maximum targets per query:
- Team/NPC/player filtering:
- Line-of-sight:
- Tick dedup key:
- Stacking policy (stack/refresh/replace/cap/coexist):
- Status application/cleanse/immunity:
- Telegraph and exit/counterplay:
- Server manager/source of truth:
- Visual cleanup policy:

## Test matrix

| Scenario | Expected gameplay result | Expected client presentation | Evidence | PASS / FAIL / NOT RUN |
|---|---|---|---|---|
| Single confirmed hit | One damage/status transaction | One impact and reaction | | |
| Projectile miss | No target damage/reaction | Miss/deflect cue only | | |
| Wall blocks projectile | No through-wall hit | Collision/deflect cue | | |
| Projectile speed changed | Timing follows actual collision | No stale animation-timed burst | | |
| Target immune | No forbidden status | Resist/blocked feedback | | |
| Repeated impacts | Dedup/priority rules hold | No flinch lock/VFX spam | | |
| Two players cast same spell | Independent CastIds/results | Each cast reads correctly | | |
| Zone overlaps same target | Stacking/cap policy followed | Bounded visual layers | | |
| Zone expires | No further ticks | Visual/audio cleanup | | |
| Caster dies/leaves | Ownership/cleanup rules hold | No orphaned assets unless designed | | |
| Respawn/round reset | Old casts invalidated | No stale cues replay | | |
| High latency | Server result authoritative | Prediction corrects gracefully | | |
| Mobile/low graphics | Gameplay cue readable | Reduced detail if needed | | |
| Reduced motion | No disorienting motion | Accessible alternative | | |

## Visual-noise and balance review

- Are damage numbers necessary, aggregated or suppressed?
- Can hit result be read with 4+ simultaneous casts?
- Does charge commitment justify damage, range, control and area duration?
- Is counterplay visible before unavoidable damage?
- Do sound/camera/VFX cues mask one another?
- Are boss interruptions and status durations capped?
- Has worst-case server query/zone-tick cost been measured?

## Sign-off

- Exact tested place/version:
- Devices/latency conditions:
- Server/client logs:
- Known edge cases:
- Status: PASS / FAIL / BLOCKED / NOT RUN
