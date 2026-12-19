# Playbook: Fair Monetization and Offer Integrity

## Purpose

Evaluate optional monetization that is understandable, policy-aware, technically correct, and fair to non-paying players. Monetization should capture value from a game players already enjoy, not manufacture frustration to force spending.

## Evidence and policy preflight

1. Inspect the actual shop, products, passes, subscriptions, developer products, prompts, prices, descriptions, rewards, and purchase callbacks.
2. Check current Roblox Creator Hub documentation and applicable policies for the feature and audience. Record checked date and exact source.
3. Separate actual owner-provided analytics from public information and hypotheses. Do not infer private conversion, revenue, refund, or spend data.
4. Inspect whether advertised benefits match the actual delivered item. Verify product IDs through the project's configured source; never invent them.
5. Confirm server-side purchase receipt handling and idempotency before suggesting product changes.

## Offer audit

For every offer record:
- Product type and configured product ID (do not expose secret credentials).
- Displayed title, contents, price/currency, duration, limits, and value.
- Where and when the offer appears.
- Whether the player can decline without penalty.
- Whether the offer is cosmetic, convenience, expansion, or power-affecting.
- Gameplay/economy balance impact and effect on solo/non-paying players.
- Age/audience suitability, policy issues, misleading text, and purchase-flow clarity.

## Fairness gate

Reject or redesign:
- Pay-to-win advantages that make the core game unfair.
- Fake discounts, false scarcity, deceptive countdowns, hidden contents, or unclear recurring charges.
- Purchase prompts placed before players understand the game or immediately after frustrating failure.
- Paid-only access to essential controls, core learning, or basic progression.
- Reward claims that are not guaranteed by the actual product implementation.
- Client-authoritative purchase grants or duplicate receipt rewards.

Prefer optional cosmetics, expressive customization, convenience that does not invalidate fair play, and clearly described expansion content. A non-paying player must retain a satisfying core experience.

## Technical integrity

- Server validates ownership and grants entitlements from trusted receipt/pass checks.
- Process developer product receipts idempotently; retries must not double-grant.
- Do not trust client-reported purchase success, price, item, or reward.
- Preserve current data/profile framework and version any schema change.
- Test successful purchase in an approved test context, cancellation, pending/failed state, retry, rejoin, duplicate receipt, and entitlement persistence.
- Never spend Robux, change live product configuration, or publish monetization changes without explicit approval.

## Measurement

Choose metrics appropriate to the offer and current Analytics definitions: offer views, purchase attempts, completed purchases, spend days, Robux spent per user, refunds/complaints where available, and nonpayer retention/engagement guardrails. Separate source cohorts and device segments. Do not optimize conversion alone.

For any test define primary metric, guardrails, sample/duration rationale, control/treatment, decision rule, and stop condition before rollout. Small samples are directional. An increase in spending alongside worse complaints, retention, or fairness is not a win.

## Deliverable

Provide offer inventory, technical trust audit, fairness/policy risks, nonpayer impact, prioritized fixes, metrics and guardrails, test plan, approval gates, and a $0-cost audit. Do not claim legal or policy approval; cite the current official rules checked for the task.
