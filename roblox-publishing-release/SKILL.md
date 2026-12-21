---
name: roblox-publishing-release
description: >
  Prepares and checks Roblox releases: versioning and changelogs, saved
  checkpoint vs published place, private test places, staged rollout and
  audience, store metadata and assets, Developer Products and Game Passes,
  analytics instrumentation, rollback and post-launch monitoring. Use when
  publishing an experience or preparing a store page.
---

# Roblox Publishing & Release

Read `../AGENT_EXECUTION_CONTRACT.md` first. Publishing is an approval-gated action: never publish without explicit user approval.

## Release checklist

1. **Freeze scope.** Confirm the change set, tested features and known issues. No unfinished migration in a release.
2. **Version.** Assign a version and update the changelog with user-visible changes, fixes and data/schema notes.
3. **Save vs publish.** Save a place checkpoint first; publishing updates the live experience. State clearly which happened.
4. **Pre-flight tests.** Run the test plan from `../roblox-testing-qa/SKILL.md`: server/client, multiplayer, device, persistence and economy.
5. **Private staging.** Test in a separate test place/universe when the change touches DataStores, purchases or live player data.
6. **Rollout.** Use Roblox's audience/restricted rollout controls when available; keep the previous version ready to restore.
7. **Store page.** Title, description, icon and thumbnails must accurately represent the game. No fake player counts, misleading thumbnails or unearned badges.
8. **Monetization.** Verify every Game Pass and Developer Product ID exists, matches the configured price, and that receipts are processed idempotently on the server. Never fabricate product IDs.
9. **Analytics.** Instrument events with a stable schema (event name, version, funnel step) and respect privacy. Do not log private player text.
10. **Publish** only after explicit approval, then monitor errors, funnel, and retention for a defined window.

## Rollback plan

- Record the last known-good version and what it contained.
- Know how to restore a saved place version and how to revert configuration changes (products, prices, flags).
- For data migrations, keep backward compatibility so a rollback does not corrupt saved profiles.
- Have a kill-switch or feature flag for risky gameplay changes.

## Store-page honesty

- Screenshots and thumbnails show real gameplay.
- The description promises only what is implemented.
- Genre and tags are accurate.
- No guaranteed growth, CCU or revenue claims.

## Purchase safety

```lua
-- ServerScriptService/ReceiptHandler (example, adapt)
local MarketplaceService = game:GetService("MarketplaceService")
local DataStoreService = game:GetService("DataStoreService")

MarketplaceService.ProcessReceipt = function(receipt)
	-- 1. Look up the product ID in a server allowlist.
	-- 2. Validate the player exists and the product maps to an item.
	-- 3. Record receipt.PurchaseId idempotently (DataStore UpdateAsync) BEFORE granting.
	-- 4. Grant exactly once.
	-- Return Enum.ProductPurchaseDecision.PurchaseGranted or NotProcessedYet.
	return Enum.ProductPurchaseDecision.NotProcessedYet
end
```

Never grant on the client, never trust a client "purchase succeeded" remote, and always make receipt handling retry-safe.

## Post-release monitoring

- Console/server error rates.
- Funnel events and guardrail metrics.
- Session length, retention cohorts, and economy health.
- Player reports and support issues.
- Revert if a guardrail breaks.

## Acceptance checks

- The release version, changelog and tested feature list are recorded.
- Save and publish are clearly distinguished, and publish happened only with approval.
- A staging test covered persistence and purchases when relevant.
- Product/pass IDs and prices are verified, and receipts are idempotent.
- A rollback plan and post-release monitoring window exist.
- Store metadata is accurate and contains no fabricated claims.

## Peer skills

- `../roblox-data-persistence/SKILL.md` — routed specialist dependency.
- `../roblox-growth-intelligence-agent/SKILL.md` — routed specialist dependency.
- `../roblox-testing-qa/SKILL.md` — routed specialist dependency.

## Starter templates

- `../AGENT_EXECUTION_CONTRACT.md` — required execution, safety and completion contract.

## Sources

- Roblox Studio documentation: https://create.roblox.com/docs/studio
- Roblox monetization documentation: https://create.roblox.com/docs/production/monetization
- Roblox analytics documentation: https://create.roblox.com/docs/production/analytics
