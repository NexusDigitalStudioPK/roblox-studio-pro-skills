# Economy and purchase design

## Economy
- Enumerate every currency source and sink.
- Calculate earning time from actual observed rates or a clearly labelled synthetic scenario.
- Simulate casual/typical/high-engagement cases only when inputs are known.
- Check inflation, exploit paths, duplicate grants and non-paying progression viability.

## Roblox purchases
- Developer products are repeatable purchases; grant through server-side MarketplaceService.ProcessReceipt and deduplicate by receipt.
- Game passes are permanent entitlements with a distinct ownership-check flow.
- Do not trust PromptProductPurchaseFinished as a grant confirmation.
- Verify current paid-random-item restrictions, odds disclosure and player-specific policy requirements.
- Keep product IDs out of examples unless supplied and verified for the target experience.

Official references:
- https://create.roblox.com/docs/production/monetization/developer-products
- https://create.roblox.com/docs/production/monetization/passes
- https://create.roblox.com/docs/production/monetization/paid-random-items
