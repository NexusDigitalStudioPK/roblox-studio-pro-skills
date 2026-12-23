# Social & Cooperation Design Playbook

## Purpose

Create optional, meaningful reasons to play with others when social interaction fits the core fantasy. Do not add shallow social features solely to chase engagement.

## 1. Genre-fit test

Before proposing parties, trading, guilds, co-op or competitive systems, answer:
- Does another player create a new decision, role, challenge or shared story?
- Can the core game still be enjoyed solo?
- What happens when party members have different skill/progression levels?
- Can players opt out of voice/chat or public interaction?
- Does the feature create harassment, griefing, queue or economy risks?

If social play does not improve the core loop, do not add it.

## 2. Choose a narrow social loop

Possible patterns:
- Cooperative role complement: players contribute different useful abilities.
- Shared objective: group progress requires coordination, not just standing nearby.
- Friendly competition: short rounds with clear rules and fair matchmaking.
- Party continuity: re-queue or continue together with explicit consent.
- Player expression: showcase builds, cosmetics or creations without pay-to-win.
- Mentorship: experienced players can guide new players without farming them.

Select one pattern and one measurable behavior. Do not build a large guild/trading system before validating a smaller loop.

## 3. Fairness and safety

- Use platform-approved social and communication systems.
- Respect privacy settings, age-appropriate access and parental controls.
- Never expose private contact details or encourage moving minors off-platform.
- Provide mute, block, report and leave paths where applicable.
- Prevent party leaders from silently forcing purchases, teleports or irreversible choices.
- Avoid systems that reward harassment, spam invites, forced co-play or griefing.
- Trading needs server-authoritative ownership, confirmation, rate limits and clear cancellation.

## 4. Matchmaking and progression

- Avoid making new players dependent on high-level players to access basic progression.
- Normalize or cap power differences in competitive contexts where appropriate.
- Prevent boosting, alt farming, win trading and reward duplication.
- Explain party eligibility and queue rules before players commit.
- Provide a solo fallback if matchmaking is unavailable.

## 5. Instrumentation

Measure meaningful participation, not raw invite spam:
- Party formed and accepted.
- Shared objective started/completed.
- Cooperative role contribution.
- Voluntary re-queue/continue together.
- Report/block/leave and matchmaking failure guardrails.

Use privacy-minimizing event payloads. Do not log chat content or unnecessary personal identifiers. Segment by device, cohort and solo/party entry where data quality permits.

## 6. Test plan

Test:
- Solo path remains complete.
- Party invite accept/decline/expiry.
- Leader leaves or disconnects.
- Member joins late or respawns.
- Mixed progression/skill levels.
- Mobile/controller navigation.
- Exploit attempts against rewards and ownership.
- Abuse/report/mute/block/leave flows.
- Matchmaking timeout and fallback.

## 7. Agent report

State the chosen social pattern, why it fits the game, solo fallback, safety/privacy considerations, authoritative server flow, metrics, guardrails, test results and unresolved risks. Do not claim social features improve retention until valid cohort evidence supports it.

## Official starting points

- Community standards: https://www.roblox.com/info/community-guidelines
- Safety: https://corp.roblox.com/safety
- Analytics: https://create.roblox.com/docs/production/analytics
