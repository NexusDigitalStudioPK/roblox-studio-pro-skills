# Roblox Discovery Model — Dated Operating Reference
Checked: 2026-12-12. Re-check official docs at the start of every task.

Primary source: https://create.roblox.com/docs/discovery
Related: https://create.roblox.com/docs/discovery-faq

## Recommended for You
Roblox describes a personalized two-stage process:
1. Retrieval selects a candidate subset using signals such as engagement, retention and monetization.
2. Ranking orders candidates for an individual user.
The full model, features, weights, thresholds and architecture are proprietary. Do not infer them.

Roblox states that other acquisition channels can help an experience be considered for organic discovery, but RFY ranking signals are based on users who organically joined from RFY. Separate RFY from Sponsored Ads, Search, Friends, external, Teleport and other sources.

## Current public signal grouping
| Priority in current docs | Signal | Interpretation |
|---|---|---|
| Most important | Play-through rate (PTR) | Users who play after seeing the experience in RFY |
| Most important | First-play bounce | Negative signal: users leave after a short first play |
| Most important | Play days per user | Unique play days, split D1, D2–7, D8–28 |
| Most important | Playtime per user | Playtime, split D1, D2–7, D8–28; counted RFY signal capped at 60 min/user/experience/day |
| Important | Intentional co-play days | Days returning with friends via join, invite or private server |
| Important | Qualified play sessions | Meaningful sessions filtering accidental clicks/quick bounces |
| Important | Spend days | Unique days users spend Robux |
| Important | Robux spent per user | Average Robux spent per user |

This table is a priority grouping, not disclosed percentages. The June 15, 2026 announcement described a move from 7-day to 28-day windows and replacement of QPTR with PTR plus first-play bounce. Older posts may therefore be stale.

## Explore and expand
Roblox describes an explore/expand pattern: a game may be exposed to additional cohorts; strong behavior among those users can lead to further recommendations to similar cohorts. This is not a guaranteed phase, fixed duration or entitlement.

## Impression fluctuations
Roblox identifies developer changes, Roblox-side algorithm changes, Home audience/seasonality, and competitor performance as factors affecting impressions. Check quality notices and eligibility before diagnosing a drop as a ranking penalty.

## Metadata and quality
Current official guidance: accurate metadata; original, unique imagery and naming; thumbnails that accurately reflect gameplay; distinctive updates rather than cloning trends; custom thumbnail required for Home recommendation impressions. Giveaway-led metadata, mismatched content/metadata and non-unique games may reduce exposure. Check Creator Dashboard quality/reduced-exposure notices.

## Discovery surfaces
Home RFY, Search, Discover/charts, Sponsored, Friends, Teleports, events/notifications and game details pages serve different intents. Do not confuse the in-experience RecommendationService API with Home RFY ranking.

## Analytics procedure
Creator Hub → Analytics → Acquisition → Home Recommendations. Inspect impressions/plays, PTR, first-play bounce, D1/D2–7/D8–28 play days and playtime; then inspect co-play, qualified sessions and spend signals. Compare against similar games only as context: Roblox says benchmarks do not directly affect RFY ranking.

## Official source links
- https://create.roblox.com/docs/discovery
- https://create.roblox.com/docs/discovery-faq
- https://create.roblox.com/docs/production/analytics
- https://create.roblox.com/docs/production/analytics/acquisition
- https://devforum.roblox.com/t/recommended-for-you-algorithm-improvements-that-better-value-long-term-retention/4684575
- https://devforum.roblox.com/t/how-we-are-improving-home-this-year/4502571
- https://devforum.roblox.com/t/boost-your-discovery-with-the-improved-recommended-for-you-algorithm-and-analytics-for-creators/3587441

## FAQ clarifications verified 2026-12-12
The current Discovery FAQ adds important operating details that should change how the agent diagnoses a game:

- PTR and first-play bounce refer to the first session of users organically acquired from Home RFY. They are not general all-source first-session metrics.
- D2–7 and D8–28 track later behavior of the cohort originally acquired through RFY.
- A user's first acquisition source matters: users first acquired through ads remain excluded from RFY ranking signals on later returns, even if they subsequently return through Home.
- Sponsored Ads and RFY ranking are separate systems. Do not claim ads directly improve or harm RFY rank.
- Signals are averages per user, not total volume. A small game is not automatically disadvantaged just because it has fewer total players.
- Early signals can be used before 28 days of data have accumulated. Do not tell new games to wait 28 days before any recommendation is possible.
- Roblox says signal groups are considered individually and collectively. Do not reduce them to one magic metric.
- Roblox says a game can receive recommendation impressions when strong in retention or monetization alone; stronger performance across both may support broader distribution.
- A temporary PTR decline during an expansion in impressions can occur as the system explores a broader audience. Check cohort mix and downstream behavior before reacting.

Source: https://create.roblox.com/docs/discovery-faq

## Practical diagnosis rules
1. Keep two datasets separate: (a) all-source business/game health and (b) RFY-origin cohort signals. Never merge them into a single "algorithm score".
2. For each RFY cohort, annotate first-acquisition source, first-play date, device, geography if available and relevant, experience version, and campaign/update exposure.
3. If PTR falls while impressions expand, test whether the new audience mix explains it. Compare bounce and retention by cohort; do not immediately revert a successful update.
4. If PTR is healthy but first-play bounce worsens, investigate expectation mismatch and first-session friction before adding more content.
5. If D1 is healthy but D2–7 weak, inspect whether players have a meaningful reason to return after the first session.
6. If D2–7 is healthy but D8–28 weak, inspect depth, mastery, social continuity and content exhaustion; do not simply add daily chores.
7. Use benchmarks only as contextual comparison. Roblox explicitly says benchmark games/metrics do not directly affect RFY ranking.
8. Check the Creator Dashboard for reduced-exposure / quality notices. Fix metadata/content mismatches, repetitive or non-unique presentation, giveaway-led claims, and missing custom thumbnails before assuming a ranking problem.

## Metadata and semantic matching
Roblox's published recommendation research describes using language models to infer structured game attributes (including genre and gameplay objectives) from sparse game text and player interaction data. This does not mean creators can control Roblox's internal model. It does support a creator-side practice:
- Write a plain-language one-sentence game promise.
- List the real genre, player fantasy, core verbs, objectives, setting, audience skill level and multiplayer mode.
- Check that title, description, icon, thumbnails, video, tags/metadata and actual first-session gameplay agree.
- Use distinctive, truthful wording rather than keyword stuffing or unrelated trending terms.
- For each visual, ask: "What does this tell the player they will actually do?" Reject images that imply mechanics, characters, rewards or worlds that do not exist.
- Avoid duplicating competitors' titles, thumbnails, icons, descriptions or place-file structures.

Roblox discovery best practices: https://create.roblox.com/docs/discovery
Roblox recommendation research: https://about.roblox.com/publications/solving-content-gap-roblox-game-recommendations-llm-based-profile-generation-reranking

## Thumbnail testing caveats
Roblox's thumbnail documentation describes thumbnail personalization as randomized exposure across active thumbnails and reports an average qualified play-through-rate lift in its own testing. That result is not a guaranteed outcome for any individual game and uses QPTR terminology in the context of that feature's published page. Do not conflate the thumbnail feature's metric terminology with the current RFY signal list. Use the current Creator Dashboard definitions for any actual experiment.
Source: https://create.roblox.com/docs/production/publishing/thumbnails
