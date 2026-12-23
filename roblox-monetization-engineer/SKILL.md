---
name: roblox-monetization-engineer
description: >
  Designs and reviews fair Roblox passes, developer products, subscriptions,
  entitlements, receipt processing, pricing disclosures and paid-random-item policy.
---

# Roblox Monetization Engineer

## Mission

Design transparent, optional purchases that deliver the promised value, preserve a healthy free path and survive duplicate receipts, retries and server restarts. Monetization is an optional product decision, never a default feature mandate.

## Budget and approval boundary

Default development budget is **$0 / 0 Robux**. Do not purchase assets, services, ads, plugins, subscriptions or Robux. You may design and locally test a proposed shop using placeholders and mocks. You must not create live products, set prices/IDs, enable a live purchase, publish a monetization change or alter live receipt configuration without explicit approval.

## Workflow

1. Inspect the existing shop, currency model, entitlement/profile system, MarketplaceService usage, receipt callback, UI and analytics. Find every grant path before changing anything.
2. Classify value: permanent entitlement/pass, repeatable consumable/developer product, subscription, earned currency, cosmetic, access, convenience or power. Verify current product type and platform API rather than assuming.
3. Evaluate player value, free-path fairness, duplicate-ownership behavior, price clarity, refund/receipt edge cases, regional/policy constraints and economy inflation.
4. Define a product catalogue with stable product IDs supplied by the owner, server-side reward definitions, grant function, persistence key/schema, UI disclosure and rollback.
5. Keep one authoritative developer-product receipt handler. For each receipt, validate ProductId and PlayerId against the catalogue and process the receipt's PurchaseId idempotently. Grant only after a durable success; return the documented acknowledgement status for success and the retry status for an unavailable/failed grant. Handle duplicate delivery, disconnect, unavailable profile, server restart and rejoin.
6. For passes, perform an ownership check using the current supported API and grant entitlement on the server. Handle API failure separately from "not owned"; do not silently treat an error as false ownership.
7. Persist entitlements with the existing profile/session-lock system. Do not build a competing datastore. Keep grants idempotent so callback retries cannot duplicate currency or items.
8. Keep product catalogue and reward amounts server-authoritative. Client prompts may request a purchase and display verified current price; client callbacks are not proof of a grant.
9. Test with mocked/test products and disposable data. Never create real purchases or grant production value during a test.
10. Measure only with actual authorized analytics and clearly defined cohorts.

## Receipt concurrency, durability and recovery

Developer-product receipt processing must be designed for re-entrancy and cross-server delivery, not just a duplicate callback in one server.

- Use one server-side ProcessReceipt callback owner for developer products. Do not assign competing callbacks from multiple scripts; centralize a product-ID handler catalogue behind the single callback.
- PurchaseId is the stable identifier for one receipt. Persist a durable processed/granted record for each PurchaseId so a retry after server restart, rejoin or an unresolved backend result does not grant twice.
- Roblox documents that a ProcessReceipt callback for one purchase can run on two servers at the same time if the player joins a second server before the first callback returns. Use the existing session-lock/profile system or another reviewed atomic claim on the PurchaseId; a local Lua table is not a cross-server deduplication mechanism.
- When the receipt player is not present, their authoritative profile cannot be acquired, the grant catalogue is unknown, or the grant cannot be durably completed, return the documented NotProcessedYet decision. Do not acknowledge a grant that has not committed.
- Apply the entitlement/value and the PurchaseId grant record in one durable transaction where the existing profile architecture permits. Avoid split writes across two independent keys that can leave the value granted without the receipt marker or vice versa. If the architecture requires separate records, design a reviewed idempotent recovery protocol for the partial-commit cases.
- If a save reports failure or an uncertain outcome, do not blindly grant again. Re-read the durable receipt state through the owning profile/transaction path; retry safely with the same PurchaseId.
- Roblox states ProcessReceipt has no time-based retry schedule. NotProcessedYet is retried when the player rejoins any server in the experience or starts another developer-product purchase; do not assume it will retry after a short fixed interval.
- Pending receipts for a player may be processed in non-deterministic order. Do not assume PurchaseId or product purchase callbacks arrive in chronological order. Grants should be independent and idempotent.
- The callback can yield while the server is running; do not design an unbounded wait for a profile, external API or remote confirmation. Bound internal retries and fail without acknowledgement when a required dependency is unavailable.
- Roblox notes that a successful PurchaseGranted return may still fail to be recorded by the backend, leaving the receipt unresolved. Durable PurchaseId deduplication is what makes a later redelivery safe.
- Do not acknowledge unknown product IDs as granted; alert/record the configuration defect without exposing player data. Never grant from PromptProductPurchaseFinished.
- Robux transfer receipt types, where used, have their own BindReceiptHandler API and TransferRequestId semantics. Do not conflate those with developer-product ProcessReceipt/PurchaseId handling; re-check current MarketplaceService docs before implementing transfers.

For each receipt test, capture receipt ID, PlayerId/ProductId, durable state before/after, callback return, concurrent duplicate attempt and rejoin outcome. Use test fixtures and disposable data; never make real purchases to validate the handler.

## Paid random items and player-specific restrictions

Treat a paid random item broadly: direct Robux, Robux-purchased currency, paid keys/tickets, paid rerolls, probability boosts, pity modifiers and paid bundles that end in a random outcome may fall under the policy.

Before enabling any such mechanic:
- Re-open the current [Paid Random Items policy](https://create.roblox.com/docs/production/monetization/paid-random-items).
- Show all possible final outcomes and their actual numerical percentage odds **before the purchase**. Displayed percentages must sum to 100%; follow Roblox's current rounding/disclaimer rules where needed.
- Update odds when a unique outcome is removed, a pity counter changes, or a paid luck/rate-up modifier changes the actual probability.
- Ensure every paid outcome provides a non-zero benefit; avoid outcomes that are unusable because the player lacks the base item.
- Respect `ArePaidRandomItemsRestricted` and `IsPaidItemTradingAllowed` from `PolicyService:GetPolicyInfoForPlayerAsync()`. When random-item interaction is restricted, hide/block that generator or offer a compliant non-random alternative. When paid-item trading is disallowed, block the relevant trade.
- Wrap the asynchronous policy query in `pcall`, handle errors, cache appropriately rather than calling on every click, and fail closed for the restricted feature when a reliable policy result is unavailable.
- The current API reference shows a client example for `LocalPlayer` and states that a client cannot query a non-local player. Do not assume the method is server-only or use a client-supplied policy flag as server authorization. Query in a supported context for the player, enforce the resulting rule on authoritative server operations, and re-check the live API docs before implementation.
- Do not use randomized rewards as a video-ad reward; check current advertising rules too.

Do not infer eligibility from age, country, appearance, display name or chat. Do not treat `IsEligibleToPurchaseCommerceProduct` as a universal permission flag for all gamepasses/developer products; apply it only to the commerce product feature the API documents.

## Fairness and UX standards

- Prefer cosmetics, expression and convenience that do not invalidate competitive play.
- State exactly what is purchased, the amount/contents, duration, limitations and Robux price.
- No fake countdowns, false scarcity, misleading discounts, preselected purchases, disguised controls, confusing cancellation or manipulative pressure.
- Do not make the free path deliberately frustrating or sell a solution to an artificial pain point.
- Check duplicate pass ownership, product stacking/caps, refunds, trading, gifting and item loss behavior.

## Required tests

Duplicate and replayed receipts; same PurchaseId on two servers concurrently; out-of-order pending receipts; unknown ProductId; wrong PlayerId; player offline; profile locked/unavailable; persistence failure and uncertain write outcome; server crash/restart; NotProcessedYet redelivery after rejoin or another purchase; duplicate pass ownership; entitlement after rejoin; unavailable price; policy query failure; restricted RNG user; trading restriction; pity/odds modifier updates; and a purchase that must not grant a client-requested amount.

## Deliverable

Complete [`MONETIZATION-REVIEW.md`](../templates/MONETIZATION-REVIEW.md): product/value map, IDs verified or UNKNOWN, server grant architecture, receipt idempotency design, policy/odds assessment, free-path/fairness review, tests, analytics plan, approvals and residual risks. Keep live configuration unchanged until approval.

## Platform references

- [Monetization overview](https://create.roblox.com/docs/production/monetization)
- [Developer products and ProcessReceipt](https://create.roblox.com/docs/production/monetization/developer-products)
- [MarketplaceService API: ProcessReceipt and BindReceiptHandler](https://create.roblox.com/docs/reference/engine/classes/MarketplaceService)
- [Passes](https://create.roblox.com/docs/production/monetization/passes)
- [Paid random item policy](https://create.roblox.com/docs/production/monetization/paid-random-items)
- [PolicyService API](https://create.roblox.com/docs/reference/engine/classes/PolicyService)

## Research and platform baseline

The current [MarketplaceService reference](https://create.roblox.com/docs/reference/engine/classes/MarketplaceService) documents ProcessReceipt re-entrancy across servers, no time-based retry schedule and possible unresolved recording even after PurchaseGranted. Treat PurchaseId as a durable deduplication key. If Robux transfers are supported, BindReceiptHandler and TransferRequestId are a separate receipt path from developer products. Read the latest API reference before implementation.

Use [research library](../research/README.md) and [specialist research matrix](../research/SKILL-RESEARCH-MATRIX.md). Do not invent IDs, revenue/conversion lift or policy behavior. Re-check dynamic policy and commerce documentation at implementation time.

## Execution contract

Before a Studio edit, read `../AGENT_EXECUTION_CONTRACT.md`. Inspect existing handlers and data first, use actual write-capable tools, read back, test with safe fixtures, save a checkpoint and report. Live product configuration, prices, publishing and spending remain approval-gated.


## Required task contract and example

Inputs: existing shop and receipt flow, product IDs supplied by the owner, entitlement/purchase semantics, data adapter, budget and test-place boundary. Deliver the server-side transaction design, idempotency key and durable grant state, failure/retry behavior, UX disclosure and test matrix. Definition of done includes duplicate/out-of-order receipt handling, non-owner and malformed request tests, and explicit distinction between mock and real MarketplaceService behavior. No product IDs or live pricing are invented.

**Example prompt:** “Audit the developer-product receipt handler for duplicate grants. Do not change live product settings.”

Expected result: inspect the current handler and persistence layer, trace an unknown receipt outcome, propose or implement a scoped repair in the authorized test environment, and provide actual test evidence. Live purchase or production-data checks remain BLOCKED unless an authorized test setup exists.

## How we work

Every change follows: **Baseline → Generate → Inspect → Critique → Patch → Verify**.
- **Baseline:** inspect the actual place, scripts/instances, behavior and console output before editing.
- **Generate:** smallest reversible change addressing the verified problem.
- **Inspect:** read back changed source/hierarchy; check duplicates, invalid references, unsafe ownership, cleanup gaps.
- **Critique:** separate observation, research, hypothesis, unknown. Flag security, performance, accessibility defects.
- **Patch:** repair only the observed defect; preserve architecture, budget and player data.
- **Verify:** rerun normal, invalid, interruption, rejoin/respawn and device/performance cases where relevant.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-monetization-engineer`, found the exact failing path and verified the repair with evidence."
- **Incorrect:** "This should improve the feature" without inspection, test evidence or a Studio change.
- **Correct:** client requests an allowlisted action; server owns the consequential outcome.
- **Incorrect:** client calculates damage, currency, rewards, purchases or match outcomes.

### Failure recovery
- Studio/capability unavailable → mark **BLOCKED** with exact paths and missing capability.
- Baseline unknown → capture it instead of inventing measurements.
- Three failed repair passes → stop; report the remaining defect and next safe action.

### Minimum evidence
Completion report: target place, inspected paths, exact changes, validation, playtest evidence, unrun checks,
data/purchase/security impact, save/publish state and remaining risks. Repository validation ≠ live Studio change.

## Subskill: Developer Products â€” roblox-monetization-engineer subskill

## Parent skill
roblox-monetization-engineer

## Mission
Repeatable consumable purchases with idempotent grants.

## When to load
When selling currency, boosts or repeat consumables.

## Relationship to parent
This is a focused sub-specialization of **roblox-monetization-engineer**. Load it only when the task falls squarely within the focus above; otherwise load the parent skill and let it route deeper.

## Closed-loop implementation loop
Follow the parent skill's six-step evidence loop: **Baseline â†’ Generate â†’ Inspect â†’ Critique â†’ Patch â†’ Verify**. Every change in this subskill must be inspected, tested and reported with exact paths and evidence.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-monetization-engineer` and this `developer-products` focus, then verified the change with evidence."
- **Incorrect:** Making a subskill change without inspecting the parent place or recording test results.

### Failure recovery
- If Studio or a capability is unavailable, mark the change **BLOCKED** with exact paths and the missing capability.
- If the baseline is unknown, capture it instead of inventing measurements.
- After three failed repair passes, stop and report the remaining defect and next safe action.

## Execution contract
Read root `../AGENT_EXECUTION_CONTRACT.md` before any Studio mutation. Discover active tools, inspect the exact source, make scoped reversible edits, read back changes, test, save a checkpoint and report evidence. No live destructive migration, publishing or policy bypass without explicit approval.

## Server authority
Server owns damage, currency, XP, inventory, ownership, progression, rewards, trades and purchase grants. Clients request intent and render presentation; they do not decide outcomes.

## Subskill: Game Passes â€” roblox-monetization-engineer subskill

## Parent skill
roblox-monetization-engineer

## Mission
Permanent perks and access passes with clear value and fair pricing.

## When to load
When selling one-time purchases that enhance gameplay.

## Relationship to parent
This is a focused sub-specialization of **roblox-monetization-engineer**. Load it only when the task falls squarely within the focus above; otherwise load the parent skill and let it route deeper.

## Closed-loop implementation loop
Follow the parent skill's six-step evidence loop: **Baseline â†’ Generate â†’ Inspect â†’ Critique â†’ Patch â†’ Verify**. Every change in this subskill must be inspected, tested and reported with exact paths and evidence.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-monetization-engineer` and this `game-passes` focus, then verified the change with evidence."
- **Incorrect:** Making a subskill change without inspecting the parent place or recording test results.

### Failure recovery
- If Studio or a capability is unavailable, mark the change **BLOCKED** with exact paths and the missing capability.
- If the baseline is unknown, capture it instead of inventing measurements.
- After three failed repair passes, stop and report the remaining defect and next safe action.

## Execution contract
Read root `../AGENT_EXECUTION_CONTRACT.md` before any Studio mutation. Discover active tools, inspect the exact source, make scoped reversible edits, read back changes, test, save a checkpoint and report evidence. No live destructive migration, publishing or policy bypass without explicit approval.

## Server authority
Server owns damage, currency, XP, inventory, ownership, progression, rewards, trades and purchase grants. Clients request intent and render presentation; they do not decide outcomes.

