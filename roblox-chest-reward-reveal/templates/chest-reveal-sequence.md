# Chest Reveal Sequence Worksheet

## Chest / rarity
- Chest ID:
- Chest policy:
- Existing rarity tiers:
- Reward table source:
- Server reward response schema:

## Visual direction
- Palette:
- Hero silhouette:
- Inner light:
- Particle type:
- Reward preview:
- Audio style:
- Low quality fallback:
- Reduced Motion fallback:

## Marker map
| Marker | Mechanical / visual action | Audio | VFX | Server dependency |
|---|---|---|---|---|
| LatchRelease | | | | None |
| LidPeak | | | | None |
| RevealStart | | | | Confirmed claim / safe pending state |
| RewardRise | | | | Exact selected reward |
| RevealComplete | | | | Confirmed grant before success UI |

## Timing
Record authored animation lengths and marker positions. Avoid independent task.wait chains.
- Animation asset / track:
- Marker positions:
- Maximum reveal lifetime:
- Missing-marker fallback:
- Interruption behavior:

## Truth and safety
- Reward selection occurs on server:
- Grant idempotency key:
- Cost deduction/rollback:
- Inventory-full behavior:
- Persistence failure behavior:
- Client cosmetic packet allowlist:
