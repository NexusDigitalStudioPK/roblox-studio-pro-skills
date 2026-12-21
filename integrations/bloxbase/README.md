# BloxBase Research Integration

## Purpose

Provide a repeatable read-only workflow for BloxBase's public Roblox trend pages, game profiles and free template catalogue. The integration is implemented as a specialist skill plus standardized research/audit templates.

## What is confirmed from the public site

The inspected public pages currently expose:
- a trends list with current playing, 7-day change, likes, age, visits and genre labels;
- a Rising page with fastest-growing, best-new-games and Up-and-Coming sections; its page states that weekly growth requires two weeks of saved statistics and the page is updated hourly;
- game profiles with live player count, average/peak players, likes, visits, favorites, hourly player history and chart presence/duration;
- free and paid downloadable Roblox Studio templates; the shop marks a codes system, spin wheel and gamepass pads as free and Bid for X as paid at the time inspected.

Sources:
- https://bloxbase.net/
- https://bloxbase.net/trends
- https://bloxbase.net/rising

## What is not confirmed

The public pages inspected do not document a supported developer API, API keys, webhooks, SDK, MCP server, official export endpoint or write interface. This repository therefore does not claim API-level integration and must not invent one. The approved integration path is public-page research using an available browser/search tool, with manual evidence capture and source links.

## Read-only workflow

1. Open public trend pages and capture the exact URL and timestamp.
2. Record the chart/list boundary, capture time, time window and visible fields. Keep current playing separate from average/peak, weekly delta separate from current count, and fastest-growing separate from best-new-games/Up-and-Coming. The site states some historical comparisons need two weeks of saved data.
3. Open each shortlisted game profile and verify its Roblox experience identity.
4. Recheck relevant Roblox pages/Creator Analytics. BloxBase observations are competitor research, not first-party game analytics.
5. Audit only listings explicitly marked free. Download into a disposable workspace; inspect all scripts, remotes, marketplace calls, persistence, permissions, dependencies and rights before any reuse.
6. Transfer no assets or code into the user's live project until the user approves the exact scope.
7. Store the snapshot in the BloxBase Trend Research template and template review in the BloxBase Template Audit template.

## Safety and budget

- $0 / 0 Robux: no paid templates, VIP access, coaching or external services.
- Do not log in, bypass access controls or scrape private data.
- Do not copy another game's code, art, branding or proprietary content.
- Do not use competitor player counts as a retention, revenue or algorithm guarantee.
- Do not publish, purchase, upload or change a live game as part of research.

## Upgrade path

If BloxBase publishes official API documentation, review the terms, authentication, scope, rate limits, data rights and privacy model first. Implement an API client only in a separate PR with tests, error handling, caching, schema validation and an explicit user-approved credential flow.
