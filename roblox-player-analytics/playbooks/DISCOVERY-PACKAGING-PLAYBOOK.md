# Playbook: Discovery Packaging and Audience Fit

## Purpose

Improve the match between an experience's real player value and the promise made by its title, icon, thumbnails, video, and description. The goal is qualified plays from players likely to enjoy the actual game, not clicks at any cost.

## Required evidence

Before recommending a packaging change:
- Confirm the experience URL, universe/place identity, owner context, genre, target audience, core loop, and current version.
- Inspect the live experience page and every visible creative asset. Record the exact asset, capture date, implied promise, and whether gameplay delivers that promise.
- Obtain Creator Analytics data when available. Separate Home Recommendations / RFY, Search, Sponsored Ads, Friends, external, Teleport, and other sources using current dashboard names.
- Verify the current definitions of impressions, plays, play-through rate (PTR), first-play bounce, and any relevant eligibility/quality notice in official Creator Hub documentation. Record the date checked.
- Request owner exports/screenshots for private data. Never infer private PTR, impression counts, or conversion from public page views.

## Audit sequence

1. **Promise:** write one sentence describing who the game is for and what players actually do.
2. **Title:** check clarity, genre/player-intent fit, distinctiveness, readability, and whether it overstates the experience. Avoid keyword stuffing.
3. **Icon:** inspect at small size. One focal subject, clear silhouette, controlled contrast, legible shape, recognizable game identity.
4. **Thumbnails/video:** prioritize real gameplay or truthful representations of the actual experience. One creative should communicate one meaningful player benefit. Check mobile crop, subject readability, action clarity, and consistency with the game.
5. **Description:** state the core loop, meaningful differentiator, current features, and social requirements honestly. Remove stale features, empty superlatives, and unsupported guarantees.
6. **Expectation match:** compare each creative's implied promise with the opening gameplay. A high-click/low-quality cohort may be a promise mismatch, not a reason to make a more sensational image.
7. **Eligibility and policy:** re-check Roblox current rules for metadata, thumbnails, video, age/content, and recommendation eligibility. Never evade review or hide material gameplay.

## Diagnosis matrix

| Evidence pattern | Hypothesis to test | Next evidence |
|---|---|---|
| Low RFY PTR; strong post-join experience health | Packaging, audience, or promise mismatch | RFY creative variants, source cohorts, first-session experience |
| Strong PTR; high first-play bounce | The creative attracts players but the opening fails to deliver | Load/spawn funnel, novice observation, mobile controls |
| PTR changes with a major impression expansion | Audience mix changed | Source and cohort composition, downstream retention |
| Public page looks polished but actual loop is unclear | Packaging is not grounded in core play | Fresh gameplay capture and first-minute walkthrough |
| Search performs differently from RFY | Different player intent and query fit | Search terms where available, title/description match |

These are diagnostic hypotheses, not ranking formulas. Do not invent signal weights or fixed pass thresholds.

## Experiment design

For each variant record:
- Creative ID and exact change (one major variable at a time).
- Target audience/player intent and acquisition source.
- Hypothesis, primary metric, guardrails, control/treatment if valid.
- Version, start/end dates, impressions/sample, and relevant release/campaign annotations.
- Decision rule written before reading the result.

Use randomized experiments only where assignment and sample are valid. Otherwise use a staged rollout or qualitative feedback and disclose weaker causal inference. Do not call a winner from a tiny sample.

## Guardrails

- Never use misleading gameplay, fake multiplayer scenes, fabricated rewards, false scarcity, or copied competitor art.
- Do not promise a particular PTR, Home placement, CCU, virality, or revenue.
- Keep creative accessibility in mind: contrast, legible focal point, and mobile crop.
- If the asset cannot be edited in Studio, clearly state the free owner action needed in Creator Dashboard.

## Deliverable

Return a creative audit table (asset, promise, evidence, issue, proposed change, risk), one prioritized test card, required owner/Studio actions, and what remains unknown.
