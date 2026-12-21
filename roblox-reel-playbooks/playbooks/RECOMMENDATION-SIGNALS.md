# Roblox Recommended for You: Eight Signals, Correctly Interpreted

## Purpose
Use Roblox's published Recommended for You (RFY) signals to improve player value, not to game an unknown ranking formula. The list and relative priority can change; re-check the live docs before every strategy. Source checked 2026-12-19:
- https://create.roblox.com/docs/discovery
- https://create.roblox.com/docs/discovery-faq

## The eight published signals

Roblox currently describes these signals, in priority groups:

**Most important**
1. **Play-through rate (PTR):** whether a user plays after seeing the experience in the RFY sort on Home.
2. **First-play bounce rate:** whether a user leaves after a short first play session. Roblox shows short-session buckets (including under 60 seconds and 61–180 seconds).
3. **Play days per user:** unique days users engage, shown across D1, D2–7 and D8–28.
4. **Playtime per user:** time spent, shown across D1, D2–7 and D8–28; Roblox documents a per-user daily cap for this metric.

**Important**
5. **Intentional co-play days per user:** days users return to play with friends through supported join, invite or private-server behavior.
6. **Qualified play sessions per user:** meaningful sessions from users who clicked and played through Home recommendations; intended to filter accidental clicks and quick bounces.
7. **Spend days per user:** unique days users spend Robux in the experience.
8. **Robux spent per user:** average Robux spent by the relevant cohort.

These are not eight equal weights, and there is no public numeric formula. Do not invent percentages, thresholds, secret multipliers or a guaranteed sequence.

## Attribution rules that must not be broken
- The RFY ranking signals are based on users who organically join from the Recommended for You sort on Home.
- Do not mix all-source averages with RFY-only metrics.
- Ads, search, friends, external links, curation and other acquisition sources may help Roblox consider a game in retrieval, but their engagement is not simply added to RFY ranking signals.
- PTR and first-play bounce refer to the first session from RFY. Longer-window metrics track subsequent behavior of the originally acquired RFY cohort, even if those users return through another surface.
- New games do not need to wait 28 days for all signals: first-session and D1 signals become available earlier; D2–7 and D8–28 accumulate later.
- Metrics are averages per user, not raw total player counts. A small game is not automatically disadvantaged because it has fewer total users.
- Benchmark groups are comparison aids, not direct ranking inputs.
- Impressions also vary with platform changes, Home traffic/seasonality and competitor performance.

## Diagnostic decision tree
- **Low PTR, healthy post-join behavior:** investigate title/icon/thumbnail accuracy, audience targeting and expectation setting. Test creative only; do not rewrite gameplay blindly.
- **Healthy PTR, high first-play bounce:** reproduce first 1–3 minutes. Inspect loading, controls, spawn, tutorial clarity, performance, time-to-first-fun and promise mismatch.
- **Good D1, weak D2–7:** inspect repeatable loop variety, next goals, progression pacing, social value and content depth.
- **Good D2–7, weak D8–28:** inspect mastery, long-term goals, meaningful updates, social bonds and endgame depth; genre and game structure matter.
- **Weak intentional co-play:** only add co-op/social systems if they fit the core fantasy. Make joining friends and playing together genuinely useful, not forced.
- **Good retention, weak spend:** audit offer relevance, value clarity and fairness. Spending is not the first fix for a game whose core loop is not enjoyable.
- **Impressions change while signals are stable:** inspect seasonality, Home traffic, competition, platform changes and exposure/eligibility notices before changing the game.

## Agent procedure
1. Capture the Home Recommendations dashboard, date range, acquisition source, cohort and metric definitions.
2. Record baseline values and sample sizes. Never fill missing values with guesses.
3. Compare against Roblox's own relevant benchmark group only as diagnostic context.
4. Choose the highest-priority weak signal and trace the player journey that produces it.
5. Write one falsifiable hypothesis, a scoped change, primary metric, guardrail, sample rationale and rollback.
6. Implement through `../../roblox-game-builder/SKILL.md` and the relevant specialist skill only when requested/authorized.
7. Compare equivalent RFY cohorts after enough data accumulates. Mark tiny samples inconclusive.
8. Report measured results, uncertainty and non-game factors.

## Prohibited
No algorithm hacks, fake players, bots, click farms, fake giveaways, misleading metadata, pay-to-win pressure, arbitrary daily rewards or fabricated engagement. Never promise Home placement, virality, CCU or revenue.

## Done when
The report identifies which signal is actually weak for the correct RFY cohort, proposes a player-value improvement and includes a valid measurement plan.
