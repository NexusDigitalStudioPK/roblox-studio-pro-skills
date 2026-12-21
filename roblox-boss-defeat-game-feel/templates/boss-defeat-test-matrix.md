# Boss Defeat Test Matrix

| Scenario | Setup | Expected authoritative result | Expected presentation | Evidence / status |
|---|---|---|---|---|
| Solo final hit | One player defeats boss | One Defeated transition, one reward | Full approved sequence | |
| Co-op damage | Two or more contributors | Same reward policy on server | Each client sees one sequence | |
| Simultaneous lethal hits | Concurrent damage requests | Atomic one-time transition | No duplicate death burst | |
| Duplicate defeat event | Replay same sequence ID | No additional reward | Client ignores duplicate | |
| Stale event | Old encounter/sequence ID | No state change | Client ignores stale cue | |
| Phase transition | Boss is changing phase | Correct phase/death arbitration | No false death cue | |
| Player respawn | Respawn during sequence | Reward remains server-owned | Camera/UI restored | |
| Player disconnect | Leave during sequence | No leaked state/connection | Remaining clients continue | |
| Reward retry | Simulate persistence/reward retry | Idempotent grant | UI reflects actual result | |
| Inventory full | Reward cannot be inserted | Existing overflow policy | Honest failure/overflow UI | |
| Reduced Motion | Enable preference | Same game outcome | No intense shake/zoom/flash | |
| Low graphics/mobile | Emulate device/quality | Same game outcome | Readable, capped VFX | |
| Boss reset/rematch | Start another encounter | New encounter identity | Sequence can play again | |
