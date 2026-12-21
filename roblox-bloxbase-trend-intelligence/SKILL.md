---
name: roblox-bloxbase-trend-intelligence
description: >
  Uses BloxBase public Roblox trend pages, game profiles and free template listings as
  structured market-research inputs; validates signals against Roblox sources, converts
  observations into original game hypotheses, and audits free templates before adoption.
---

# Roblox BloxBase Trend Intelligence

## Mission

Read the shared execution rules in ../AGENT_EXECUTION_CONTRACT.md before acting.

Use BloxBase as a research and discovery input for Roblox development—not as an oracle, an official Roblox analytics API, or a substitute for the creator's own game telemetry. Produce a dated, source-linked market brief that helps the team choose what to prototype, which loops to inspect, and whether a free starter template is worth auditing.

BloxBase currently presents public trending-game discovery, game pages/statistics, and free/paid Roblox Studio templates. Its public homepage describes trend data as live and highlights smaller games on Roblox's Up-and-Coming and Top Trending charts. The visible catalogue includes free templates and paid products. The public site does not document a developer API in the sources inspected for this skill. Therefore, use its public website through an approved browser/research tool; do not invent endpoints, SDKs, authentication scopes, or automated write access.

**Budget contract: $0 and 0 Robux.** Only inspect or use listings explicitly marked free. Never buy a template, subscription, course, asset, coaching, or VIP access. If a workflow cannot be completed without a paid feature, stop and provide a free alternative.

## When to load

- The user asks what Roblox genres, small games, mechanics or experiences are trending.
- The team needs competitor/game-page research before selecting a prototype.
- The user wants to compare a BloxBase free template with their own implementation.
- A growth, discovery, retention or vertical-slice decision needs a current market snapshot.

## Data boundaries and trust model

1. Treat BloxBase as a third-party editorial/product site. Its trend labels, player counts, like ratios, genres, release ages and template descriptions are observations from the page at a specific capture time—not guaranteed Roblox-wide truth.
2. Record capture timestamp, timezone, exact page URL, game/place identifier where shown, displayed metrics and the page's own labels. Never silently mix snapshots from different dates.
3. Cross-check each shortlisted experience against its Roblox experience page and any accessible Creator Hub/Roblox chart context. Record disagreements instead of choosing whichever number looks better.
4. Distinguish FACT (directly visible or official), OBSERVATION (pattern across a bounded sample), HYPOTHESIS (possible reason for performance), and UNKNOWN (not exposed).
5. Do not infer revenue, conversion, retention, session length, acquisition source, recommendation algorithm behavior, or causal growth from a player count or like ratio.
6. Never scrape behind authentication, defeat access controls, reuse private account data, or automate sign-in. If a page requires login, ask the user to open it or provide an authorized export.
7. Do not copy game assets, code, branding, thumbnails, descriptions, proprietary mechanics or paid template content. Extract design principles and build an original implementation.

## BloxBase research workflow

### 1. Capture a comparable sample

- Open the public trend listing at https://bloxbase.net/trends and its linked game pages.
- Record capture date/time, selected chart/list, visible filter or sample boundary, and number of entries inspected.
- Prefer a consistent sample window (for example, top 20 visible entries) over cherry-picking one viral outlier.
- For each entry capture: title, Roblox game URL/ID, genre label, current playing, average players, peak players, 7-day change (including blank/unavailable), like ratio, age, visits, favorites, chart position/presence, hours on chart where available, and any New badge.
- On game profile pages, capture the time window for each statistic. BloxBase currently describes player counts as live from Roblox, player history as saved hourly, and visits/day as derived from hourly total-visit snapshots. Preserve those measurement definitions and UTC labels.
- On the Rising page, distinguish fastest-growing (requires two weeks of saved weekly statistics), best-new-games (made within the last 60 days and ranked by weekly average players), and the Up-and-Coming chart snapshot. Do not treat them as the same ranking.
- If the site is unavailable, record the failure and do not invent a replacement snapshot.

### 2. Validate and normalize

- Resolve each game to its Roblox experience page. Confirm title and identity; avoid conflating similarly named games.
- Preserve raw displayed values and normalized values separately. Mark missing, stale, rounded or ambiguous fields.
- Deduplicate multiple places/entries belonging to the same experience.
- Do not compare unlike chart positions as if they were a single universal ranking.
- Repeat snapshots later before claiming momentum. A single capture is a point-in-time list, not a trend line. If the 7-day delta or fastest-growing section is blank because history is insufficient, record it as unavailable rather than filling it with an estimate.

### 3. Explain patterns without pretending causality

Group the sample by genre, core loop, social format, session structure, update cadence and visible presentation. Inspect representative games as a player where practical. Record observable mechanics, not assumed backend systems.

For each pattern write:
- Evidence: games and captured fields that support it.
- Counterexamples: games in the sample that do not fit.
- Hypothesis: a testable player-value explanation.
- Prototype: the smallest original mechanic or presentation test.
- Metric: the creator's own measurable success metric and guardrail.
- Cost: confirm the plan remains $0 / 0 Robux.

### 4. Evaluate BloxBase templates safely

- Open only products marked Free. A product marked paid is out of scope even if it looks useful.
- Confirm what files are actually included and whether the download is a place file, source project or partial asset.
- Inspect the entire place in a disposable copy before transferring anything into the real project.
- Audit scripts, remotes, marketplace calls, DataStores, external dependencies, hidden instances, permissions, asset ownership and obfuscated code.
- Verify server authority for rewards, currency, purchases and progression. Check duplicate-claim handling, persistence failure and cross-device behavior.
- Check source/license/attribution terms shown by the provider. If rights or redistribution terms are unclear, do not copy or redistribute.
- Rebuild only the useful pattern inside the existing architecture. Do not replace the user's game or overwrite assets.
- Never import a template directly into a production place before review and explicit approval.

### 5. Turn research into a decision

Use ../templates/BLOXBASE-TREND-RESEARCH.md and ../templates/BLOXBASE-TEMPLATE-AUDIT.md. Deliver:
- timestamped source snapshot;
- shortlist with reasons and counterexamples;
- observed loop/presentation patterns;
- hypotheses ranked by evidence and implementation cost;
- free-only template audit (or explicit "none suitable");
- one small prototype recommendation with metric, guardrail and rollback;
- limitations and unknowns.

## Integration contract

BloxBase integration in this repository means a repeatable, read-only research adapter and templates. It is not a claim that BloxBase exposes a supported API, webhook, MCP server, downloadable analytics feed or direct Roblox Studio connector. Do not create fake API clients. If BloxBase later publishes official API documentation, add a separately reviewed adapter only after checking authentication, terms, rate limits, data rights and user consent.

For live-game analytics, use Roblox Creator Dashboard/Analytics and the Player Analytics specialist; BloxBase competitor observations cannot replace first-party experience telemetry. For game implementation, route through the Game Builder and relevant specialists.

## Workflow

1. Read the Agent Execution Contract and the creator's confirmed $0 preferences.
2. Define the decision being made and the comparison sample before browsing.
3. Capture BloxBase pages with dates and direct URLs; validate game identity on Roblox.
4. Fill the trend snapshot and label FACT / OBSERVATION / HYPOTHESIS / UNKNOWN.
5. If evaluating a template, audit a disposable copy and complete the template audit before reuse.
6. Convert only one evidence-backed hypothesis into a reversible prototype plan.
7. Route actual Studio changes to Game Builder and QA; do not claim a game was changed from research alone.

## Acceptance

- Every metric has a source URL and capture timestamp.
- The sample boundary and missing data are explicit.
- No player-count snapshot is described as retention, revenue or causal growth.
- Paid BloxBase products and paid third-party tools are excluded.
- No undocumented API or automated account access is claimed.
- Any template proposed for use has passed source, security, rights and compatibility review.
- No live game edits, imports or publishing are claimed unless actually performed and verified.

## Research and platform baseline

- Shared research library: ../research/README.md and ../research/SKILL-RESEARCH-MATRIX.md.

- BloxBase public home: https://bloxbase.net/
- BloxBase trends: https://bloxbase.net/trends
- BloxBase game directory: https://bloxbase.net/rising
- BloxBase shop (free/paid template labels): https://bloxbase.net/shop
- BloxBase game profiles expose live players, average/peak players, likes, visits, favorites, hourly player history and chart presence; capture each profile's stated window and last-update time.
- Roblox analytics: https://create.roblox.com/docs/production/analytics
- Roblox analytics event types: https://create.roblox.com/docs/production/analytics/event-types
- Roblox discovery: https://create.roblox.com/docs/production/promotion/discovery
- Roblox third-party app policy: https://en.help.roblox.com/hc/en-us/articles/37924211313044-Creator-Third-Party-App-Policy

Re-check live pages before each decision. Research is a dated snapshot, not a forecast or a guarantee of discovery, retention, concurrent users or revenue.
