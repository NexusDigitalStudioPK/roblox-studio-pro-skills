# BloxBase Free Template Audit

> Complete this before copying any template into a real game. Only products explicitly marked FREE are in scope.

## Listing identity

- Product title:
- Listing URL:
- Capture date/time:
- Displayed price/status:
- Download format and included files:
- Source / license / attribution terms:
- Intended target experience:
- Disposable audit copy location:

## Source inspection

| Area | What was inspected | Finding | Pass / Fail / Unknown | Evidence |
|---|---|---|---|---|
| Scripts and modules | All scripts, obfuscation, dynamic loading | | | |
| Remotes | Client-to-server payloads, validation, rate limits | | | |
| Rewards/economy | Server ownership, duplicate grants, exploit surface | | | |
| DataStores | Schema, retries, migrations, session ownership | | | |
| Purchases | Marketplace calls, receipt handling, product IDs | | | |
| External dependencies | Packages, plugins, URLs, asset IDs | | | |
| Asset rights | Ownership, reuse, attribution, redistribution | | | |
| UI/input | Keyboard, touch, controller, safe areas | | | |
| Performance | Instances, loops, particles, memory | | | |
| Compatibility | Current Roblox APIs and existing project architecture | | | |

## Security and behavior tests

- [ ] No obfuscated or unexplained code.
- [ ] No hard-coded secrets, tokens or credentials.
- [ ] No unapproved HTTP/external calls.
- [ ] No client-authoritative currency, rewards, damage or purchases.
- [ ] Remote payloads are typed, bounded, validated and rate-limited.
- [ ] Duplicate requests do not duplicate rewards or purchases.
- [ ] Persistence failures are visible and recover safely.
- [ ] Player removal and server shutdown are handled.
- [ ] Cross-device behavior is tested.
- [ ] No unexpected assets, scripts, plugins or hidden instances remain.

## Decision

- Reuse / adapt / reject:
- Exact components worth adapting:
- Components to replace:
- Required security fixes:
- Required architecture changes:
- Rights/attribution unresolved:
- User approval required for:
- Confirmed cost: $0 / 0 Robux
- Auditor:
- Audit status: PASS / FAIL / BLOCKED / NOT RUN

Never import directly into the production place. A passing audit is not permission to publish or overwrite the user's project.
