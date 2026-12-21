# Effect Verification Report Template

Record only what was actually tested. Mark untested items as NOT TESTED.

- Effect / feature:
- Studio instance (`studio_id`), place name and place ID:
- Date and tester:
- Build / checkpoint version:

## Functional checks

| Scenario | Expected | Observed | Evidence |
|---|---|---|---|
| Normal trigger |  |  |  |
| Invalid / malformed request |  |  |  |
| Spam / rate limit |  |  |  |
| Interruption / respawn |  |  |  |
| Player leave mid-effect |  |  |  |

## Presentation checks

- Timing sync with gameplay and SFX:
- Reduced-motion behavior:
- Low-tier / mobile behavior:
- Accessibility (contrast, flashing, camera motion):

## Performance

- Measurement method:
- Before / after:
- Budget limits (particles, lights, lifetime):

## Cleanup proof

- Maximum lifetime:
- Method used to verify removal:
- Remaining instances after cleanup:

## Console output

```text
(paste warnings/errors)
```

## Data and economy safety

- Server authority preserved:
- Persistence / purchase impact:
- Rollback path:

## Result

- Saved place version:
- Published (requires approval): yes / no
- Remaining issues / blockers:
- Cost: $0 / 0 Robux unless an owner-approved expense is listed here:
