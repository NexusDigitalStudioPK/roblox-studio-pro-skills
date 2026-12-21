# Player Data / Profile Schema Change Plan

## Existing data architecture
- Profile/DataStore library: [Observed name and version]
- Data owner / service path: [Observed]
- Current schema version: [Observed]
- Load / save / session-lock behavior: [Observed]
- Retry / shutdown handling: [Observed]
- Safe test universe: [Verify separately from production]

## Proposed change
- Player-facing reason: [Fill in]
- Fields added / changed / removed: [Fill in]
- Default values: [Fill in]
- Version bump: [Old to new]
- Backward compatibility: [How older profiles load]
- Forward compatibility: [How newer profiles are protected]
- Idempotency key / transaction ID: [If rewards or receipts]
- Existing save system reused: [Exact path]

## Migration rules
1. Migrate only after a profile is loaded and locked by the existing data layer.
2. Keep transformations deterministic and safe to rerun.
3. Do not yield inside a DataStore UpdateAsync transform.
4. Never overwrite unknown fields or replace a profile with partial defaults.
5. Preserve legacy data unless a reviewed migration explicitly handles it.
6. Do not test destructive changes against production DataStores.
7. Account for throttling, retries, player departure, shutdown and partial failure.

## Test matrix
| Profile state | Expected result | Evidence |
|---|---|---|
| Fresh profile | [Fill in] | [Fill in] |
| Current profile | [Fill in] | [Fill in] |
| Older supported schema | [Fill in] | [Fill in] |
| Missing optional field | [Fill in] | [Fill in] |
| Duplicate migration / retry | Same final state; no duplicate reward | [Fill in] |
| Save throttled / failed | [Fill in] | [Fill in] |
| Player leaves during operation | [Fill in] | [Fill in] |
| Server shutdown | [Fill in] | [Fill in] |

## Rollback and release
- Rollback compatibility: [Can old code read new schema?]
- Feature flag / staged rollout: [Fill in]
- Data backup / recovery: [Existing approved process]
- Migration stop condition: [Fill in]
- Production approval: [Required / not required; evidence]
- Live migration performed: [No by default; record exact approval if yes]
