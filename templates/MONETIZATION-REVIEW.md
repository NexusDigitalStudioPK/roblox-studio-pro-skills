# Roblox Monetization Review

- Experience/place/version:
- Review date/owner:
- Live monetization changes approved? NO by default
- Budget profile: $0 / 0 Robux by default
- Existing shop/receipt/profile systems inspected:

## Product catalogue

| Product key | Roblox product type | Product ID (owner-verified) | Price (verified/current) | Player value | Free alternative | One-time/repeatable |
|---|---|---|---|---|---|---|
| | | UNKNOWN | UNKNOWN | | | |

## Grant architecture

- Existing MarketplaceService receipt handler:
- ProcessReceipt owner/path (exactly one authoritative handler):
- Receipt identifier and idempotency record:
- ProductId/PlayerId validation:
- Server-side grant function:
- Persistent profile/data layer:
- Duplicate/retry/disconnect/restart behavior:
- Gamepass ownership check and API error handling:
- Rollback/compensation plan:

## Policy and randomized outcomes

- Paid random item present?:
- Direct or indirect Robux-funded path:
- All possible final outcomes:
- Actual odds displayed before purchase:
- Displayed odds total 100% (including rounding notice if required):
- Dynamic odds/pity/luck update:
- Non-zero benefit for each outcome:
- ArePaidRandomItemsRestricted handling:
- IsPaidItemTradingAllowed handling:
- PolicyService error/timeout fallback:
- Policy query context and local-player limitation verified:
- Commerce-product eligibility needed?:
- No player age/country inferred from appearance/chat:

## Fairness and UX

- Clear benefit and Robux cost:
- Cosmetic/convenience/power classification:
- Free progression remains viable:
- No fake countdown / false scarcity / misleading discount / pressure:
- Duplicate ownership / caps / stacking:
- Refund, loss, trading and gifting:
- Accessibility and purchase confirmation:

## Tests

| Scenario | Expected | Actual | Evidence | Status |
|---|---|---|---|---|
| Duplicate receipt | Exactly one grant | | | NOT RUN |
| Receipt retry after failure | Safe retry | | | NOT RUN |
| Unknown product/player | No grant | | | NOT RUN |
| Rejoin after grant | Entitlement persists once | | | NOT RUN |
| Policy restriction/error | Restricted mechanic disabled | | | NOT RUN |
| Paid-random odds change | Accurate odds shown before each purchase | | | NOT RUN |

## Approval and release

- Live product IDs/prices verified by owner:
- Approval scope:
- Test place:
- Publish approval:
- Rollback:
- Revenue/conversion claims supported by actual data?:
- Final status: PASS / PARTIAL / BLOCKED / NOT RUN
