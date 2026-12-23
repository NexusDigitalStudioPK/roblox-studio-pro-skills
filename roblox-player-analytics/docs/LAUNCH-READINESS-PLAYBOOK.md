# Roblox Experience Launch Readiness Playbook

## Purpose

Turn a game concept or prototype into a measured, safe launch. This is a decision framework, not a promise of visits, Home placement, CCU or revenue. Start with the current project and its actual constraints.

## 1. Evidence packet

Before recommending launch:
- Confirm the correct experience, universe and start place IDs.
- Inspect current playable build, target devices, core loop, onboarding, saving, moderation and server authority.
- Record owner goals, audience, team capacity, update cadence and hard budget.
- Separate observed facts, owner-provided data, public metadata, research and hypotheses.
- Capture current Creator Analytics baselines where available; record date range, timezone, cohort, source and metric definitions.
- If no analytics exist, define instrumentation and a private test cohort before claiming a baseline.

## 2. Minimum launch gates

### Player experience
- A new player can understand the fantasy and first objective without external explanation.
- First meaningful action is reachable quickly, with a skippable or recoverable tutorial.
- Core loop repeats with variation and a clear short-term goal.
- Failure is understandable and recoverable.
- Session end offers a natural next goal, not coercive pressure.

### Reliability and fairness
- Server validates currency, inventory, rewards, combat, purchases and progression.
- Data saving handles retries, throttling, shutdown and duplicate requests.
- Remotes validate type, bounds, ownership, state and rate.
- No free-model scripts, hidden backdoors, unlicensed assets or unresolved severe errors.
- Private-server and multi-client tests cover key flows.
- Mobile controls, UI scale, text readability and low-end performance are checked.

### Storefront and expectations
- Title, icon, thumbnails, description and genre accurately represent the playable experience.
- First screenshot/thumbnail communicates the core fantasy at small size.
- No fake urgency, fake player counts, misleading rewards or unsupported claims.
- Content maturity and questionnaire answers reflect actual content.
- Monetization is transparent and optional; the free game remains satisfying.

## 3. Soft launch sequence

1. **Internal test:** developer plus a small trusted group; log defects and confusing moments.
2. **Closed cohort:** test with players who resemble the intended audience; ask neutral questions.
3. **Fix critical issues:** prioritize blockers, crashes, data loss, exploit paths, onboarding confusion and device failures.
4. **Limited public release:** only after owner approval; observe a predeclared measurement window.
5. **Expand carefully:** broaden exposure only when the experience remains stable and cohorts support the decision.

Never publish or change live monetization without explicit owner approval.

## 4. Measurement plan

Choose one primary launch question at a time:
- Do qualified visitors understand the experience page? Measure impressions and click-through with source/cohort context.
- Do new players reach the core action? Measure tutorial/core-action funnel steps.
- Do they return? Use the platform's current retention definitions and valid cohorts.
- Does a session feel worthwhile? Inspect playtime and meaningful completion, not duration alone.
- Does co-play help? Compare intentional social sessions with solo cohorts while accounting for acquisition differences.
- Are purchases healthy? Review payer conversion, spend distribution, refunds/support and nonpayer experience.

Do not combine all-source and recommendation-source cohorts. Do not infer private retention or revenue from public player counts.

## 5. Launch decision

Use a simple gate:
- **Hold:** critical data, security, crash, moderation or severe onboarding issue.
- **Limited test:** core loop works, but one or more measurable risks remain.
- **Expand:** no critical blocker and evidence supports broader exposure.
- **Rollback:** a release causes material regressions; revert the smallest safe change and preserve evidence.

## 6. Agent execution packet

Return:
- Build and place identifiers verified.
- Evidence inventory and baseline.
- Critical/major/minor launch blockers with reproduction steps.
- Device and multiplayer test matrix.
- Storefront review and maturity/compliance notes.
- Instrumentation plan and metric definitions.
- Proposed launch stage, owner approvals needed and rollback plan.
- Cost statement; default budget remains $0 / 0 Robux.

## 7. Prohibited shortcuts

No fake visits, bots, click farms, review manipulation, misleading thumbnails, exploit-based growth, unauthorized publishing, paid services under a $0 budget, or claims that a launch guarantees a target CCU.

## Official starting points

- Creator Analytics: https://create.roblox.com/docs/production/analytics
- Publish experiences: https://create.roblox.com/docs/production/publishing/publish-experiences-and-places
- Experience guidelines: https://create.roblox.com/docs/production/promotion/experience-guidelines
