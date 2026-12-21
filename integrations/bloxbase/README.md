# BloxBase Research Integration

## Purpose

Provide a repeatable read-only workflow for BloxBase's public Roblox trend pages, game profiles and free template catalogue. The integration is implemented as a specialist skill plus standardized research/audit templates.

## What is confirmed from the public site

The homepage currently describes:
- Roblox game discovery/trend lists and displayed player counts/statistics;
- game profile pages;
- free and paid downloadable Roblox Studio templates;
- a free-template catalogue that includes examples such as a codes system, spin wheel and gamepass pads.

Sources:
- https://bloxbase.net/
- https://bloxbase.net/trends
- https://bloxbase.net/rising

## What is not confirmed

The public pages inspected do not document a supported developer API, API keys, webhooks, SDK, MCP server, official export endpoint or write interface. This repository therefore does not claim API-level integration and must not invent one. The approved integration path is public-page research using an available browser/search tool, with manual evidence capture and source links.

## Read-only workflow

1. Open public trend pages and capture the exact URL and timestamp.
2. Record the chart/list boundary and visible fields; do not combine different dates or chart types as one ranking.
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
