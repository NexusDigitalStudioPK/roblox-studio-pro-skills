# Monetization & Economy Health Playbook

## Purpose

Evaluate whether an in-game economy and monetization model are understandable, fair, stable and aligned with the game's actual value. This is a design and analytics playbook—not financial, legal or platform-policy certification.

## 1. Inspect before changing

Map:
- Earnable currencies and sinks.
- Progression costs, reward rates and time-to-goal.
- Randomized rewards, if any, including disclosures and eligibility.
- Game passes, developer products, subscriptions and bundles.
- Purchase prompts, confirmation, delivery, retry and refund/support paths.
- Server-side purchase receipt processing and idempotency.
- Free-player progression and competitive balance.

Do not edit live prices, products, receipts, entitlements or player balances without explicit approval and a rollback/data plan.

## 2. Economy model

For each currency, define:
- Sources: which validated player actions create currency?
- Sinks: what removes it, and what player value is received?
- Storage/caps: what happens at limits?
- Inflation: how does supply change over time?
- Segmentation: new, active, returning, high-skill and non-paying players.
- Exploit surface: can a client duplicate rewards, replay claims or spoof amounts?

Use measured earning rates where available. Mark assumed rates as HYPOTHESIS. Never present a sample JSON economy as the user's actual economy.

## 3. Pacing diagnostics

Calculate time-to-afford from observed eligible earnings and costs, segmented by realistic play patterns. Inspect:
- Early first purchase of an earned upgrade.
- Whether new players can make a meaningful choice.
- Whether costs rise faster than the value/variety earned.
- Whether one strategy dominates all others.
- Whether idle farming or repeatable exploits distort the economy.
- Whether monetized boosts invalidate earned progression.

Use median and distribution views when possible; averages can hide extreme grinders or spenders. Run sensitivity scenarios, but label them as simulations.

## 4. Ethical monetization review

- Make paid value clear before purchase.
- Avoid deceptive countdowns, misleading bundles or obscured recurring charges.
- Do not imply a purchase is required for basic enjoyment or fair competition.
- Preserve a satisfying non-paying path.
- Avoid pressure targeting children or exploiting impulsive behavior.
- Review randomized paid items against current Roblox rules and regional requirements; do not assume a disclosure or mechanic is compliant without checking current policy.
- No fake discounts, fake scarcity, fake player demand or fabricated social proof.

## 5. Technical correctness

- Server owns price, product ID mapping, receipt validation, grant logic and entitlement state.
- Process receipts idempotently; duplicate delivery must not duplicate the reward.
- Never grant a purchase because a client says payment succeeded.
- Handle retries, transient failures, player disconnects and shutdown safely.
- Log product and grant identifiers without exposing sensitive player data.
- Test with Roblox-supported purchase testing workflows; never simulate a real paid transaction by altering production balances.

## 6. Metrics and guardrails

Track only metrics available and correctly defined:
- Offer impressions and eligible audience.
- Purchase conversion and revenue distribution.
- Refunds/support issues where available.
- Progression completion and time-to-goal.
- Nonpayer progression and session quality.
- Retention/cohort effects and player complaints.

Guardrails: crashes, purchase delivery failures, unfair competitive advantage, nonpayer progression collapse, excessive grind and player trust signals.

## 7. Agent output

Deliver economy flow map, verified inputs vs assumptions, pacing calculations, exploit review, monetization fairness findings, recommended small test, metrics, guardrails, approvals and rollback. If prices or earnings are unknown, request the specific export or instrument the missing event rather than fabricate a recommendation.

## Official starting points

- Monetization: https://create.roblox.com/docs/production/monetization
- Developer products: https://create.roblox.com/docs/production/monetization/developer-products
- Passes: https://create.roblox.com/docs/production/monetization/passes
