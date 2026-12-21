# Chest Interaction Test Matrix

| Case | Expected server behavior | Expected client behavior | Status / evidence |
|---|---|---|---|
| Valid open | One claim and one reward | Reveal matches confirmed reward | |
| Prompt spam | Rate-limited/idempotent | No repeated reveal | |
| Simultaneous players | Follow shared/per-player policy | Correct visibility per policy | |
| Invalid distance/dead player | Reject interaction | No success cue | |
| Missing key/insufficient funds | No grant; no unintended charge | Honest failure response | |
| Inventory full | Follow overflow policy | No false item success | |
| Persistence failure | Safe retry/rollback policy | No false success UI | |
| Player leaves mid-open | Claim remains consistent | Local effects clean up | |
| Animation interrupted | Reward truth unaffected | Fallback completes/cleans | |
| Marker missing | Server state remains authoritative | No stuck light/preview | |
| Chest streams out/in | State persists/replicates | No duplicate claim | |
| Late join | Correct chest state | No replayed reward | |
| Low quality/mobile | Same claim result | Readable reduced effects | |
| Reopen/reset | Follows chest policy | Correct reset/replay | |
