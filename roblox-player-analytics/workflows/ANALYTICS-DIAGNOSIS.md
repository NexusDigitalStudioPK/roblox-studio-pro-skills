# Workflow: Creator Analytics Diagnosis

## Validate data
Record universe ID, owner context, export date, timezone, date range, comparison period, acquisition source, cohort definition, metric definition, sample size, missing days, duplicates, event delays, outliers, releases, campaigns, outages, seasonality and platform measurement changes.

## Keep sources separate
At minimum distinguish Home Recommendations/RFY, Search, Sponsored Ads, Friends, Charts/Discover, Teleport, external/unattributed and other Home surfaces. Use current dashboard labels.

## Diagnose
- PTR: check impressions-to-plays, audience mix, title/icon/thumbnail changes, promise accuracy and eligibility.
- First-play bounce: inspect load time, spawn, objective clarity, mobile controls, first meaningful action, tutorial friction and promise mismatch.
- Play days: inspect D1, D2–7 and D8–28 goals, progression, meaningful return reasons and content depth.
- Playtime: same windows; do not assume longer is always better. Check forced waits and grind.
- Intentional co-play: meaningful friend value, join/invite/private-server friction, optional group goals.
- Qualified sessions: meaningful repeat play; do not inflate counts with artificial resets or spam loops.
- Spend days/Robux: offer relevance, transparent value, optionality, nonpayer quality, complaints and refunds.

## Pattern table
| Pattern | Hypotheses | Evidence needed |
|---|---|---|
| Low PTR; strong post-join engagement | Packaging/audience mismatch | RFY impressions, plays, variants, cohort |
| Strong PTR; high first-play bounce | Loading/onboarding/first action | Funnel, device split, novice tests |
| D1 weak | First-session payoff/friction | Onboarding funnel, first 10 minutes |
| D1 good; D2–7 weak | Repetition/progression/return goal | Cohort progression and activity |
| D2–7 good; D8–28 weak | Depth/mastery/social/content cadence | D8–28 and completion data |
| Retention good; co-play weak | Social value/join friction | Co-play metrics and usability |
| Retention good; monetization weak | Offer fit/value clarity | Conversion, spend days, ARPPU |
| Impressions fall; signals stable | Seasonality/competition/platform/quality | Announcements, eligibility, sources |

Benchmarks are context, not direct RFY ranking inputs according to Roblox. Verify comparability.

## Report each issue
Symptom; metric/source/cohort; baseline/date; comparison; confidence; likely causes; disconfirming evidence; recommended test; primary outcome; guardrail.