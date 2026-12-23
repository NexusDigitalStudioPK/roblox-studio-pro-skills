# Roblox Progression Loop Playbook

## Mission

Design and, when explicitly requested, implement a coherent progression architecture that makes the actual gameplay more satisfying over time. The goal is player mastery, meaningful choices, discovery, identity, and fresh challenges—not maximum grind, compulsive logins, inflated numbers, or artificial frustration.

Roblox Creator Hub guidance supports clear short-, medium-, and long-term goals; progression that extends content without gating the fun; balanced difficulty; and measuring where players stop progressing. This document translates those principles into an implementation workflow. It is a design framework, not a claim about secret recommendation weights or a guaranteed retention formula.

## 1. Inspect before inventing

Before proposing loops or changing code, inspect the actual experience:
- Genre, audience, player fantasy, unique hook, core verbs, round/session length, multiplayer structure, device support, and current stage.
- Existing gameplay loop, tutorial/onboarding, currency sources and sinks, XP/level system, upgrades, inventory, cosmetics, quests, achievements, badges, rebirth/prestige, shops, events, saves, analytics, and UI.
- Existing scripts, modules, remotes, attributes, tags, DataStores/profile layer, and current player data schema.
- What already works, what is incomplete, what is duplicated, and what could break or erase player data.

Do not assume a generic simulator, clicker, arena, or RPG template fits the game. Do not add a new currency, second XP system, duplicate quest framework, or parallel save system until the existing architecture has been inspected.

Produce a current-state map and mark evidence as FACT, OBSERVATION, HYPOTHESIS, or UNKNOWN. Do not invent playtest results, player counts, reward rates, session lengths, or analytics.

## 2. Build a layered progression architecture

Design the fewest loops that create a complete journey. A strong default is one compelling core loop, one session-goal layer, one persistent meta-progression layer, and one identity/mastery layer. Add social, collection, narrative, seasonal, or prestige systems only when they naturally fit the game's fantasy and can be maintained.

### Layer A — First-minute onboarding and first payoff

The new player should:
1. Understand the fantasy and the next action immediately.
2. Reach the real core activity without a long tutorial or forced menu tour.
3. Complete or make obvious progress on a first meaningful action.
4. Receive immediate, truthful feedback and a modest first reward.
5. See one achievable next goal and one preview of a longer-term aspiration.

Use contextual prompts and teach by doing. Do not dump every system, currency, menu, quest, shop, or upgrade on a newcomer. Make the first payoff an actual result of playing, not fake progress. For the existing arena/territory project, evaluate JOIN ARENA → first territory loop → reward → first upgrade or cosmetic goal against the real scripts and economy; do not force this pattern onto unrelated games.

### Layer B — Core gameplay loop (moment-to-moment)

Express the loop as:

**Player action → meaningful decision or challenge → readable feedback → earned reward/progress → new choice or variation → repeat.**

Every repetition should provide at least one of:
- Skill expression or mastery.
- A new tactical or creative decision.
- A changed challenge, opponent, environment, or risk/reward choice.
- Visible progress toward a meaningful unlock.
- Social cooperation, rivalry, or a memorable shared moment.

If the loop is only "perform the same low-effort action, watch a number rise, repeat," improve the gameplay decision before adding more currencies or multipliers. Rewards should reinforce the fantasy, not replace the fun.

### Layer C — Session arc

Give a player a satisfying arc inside a normal session:
- A clear entry objective.
- A few achievable milestones or optional challenges.
- A visible payoff, result, or choice at the end of a round/run/session.
- A clear next action: try a different strategy, improve a build, pursue a challenge, explore another area, or play with others.

Allow players to stop at a natural endpoint without losing earned progress. Never rely on an unfinished countdown or fear of loss to keep them online.

### Layer D — Short-, medium-, and long-term goals

Use three complementary horizons:
- **Short term:** achievable during one normal session; teaches systems and gives frequent, modest accomplishment.
- **Medium term:** a multi-session project such as a quest chain, collection set, build specialization, rank tier, area unlock, or mastery challenge.
- **Long term:** a meaningful aspiration such as full mastery, a rare cosmetic earned through skill, a complete collection, a chapter/region finale, high-level challenge, or an optional prestige tier.

Show the next few steps in plain language. Explain requirements and rewards. Give players multiple viable goals so one blocked task does not halt all progress. Do not set timing targets until the actual session-length distribution and reward rates are known.

### Layer E — Persistent meta-progression

Choose genre-appropriate systems, for example:
- Unlocking new areas, modes, tools, abilities, loadouts, characters, pets, vehicles, or crafting options.
- Improving a build through meaningful trade-offs and sidegrades.
- Collection/catalog completion with transparent acquisition paths.
- Quest chains, chapters, discovery milestones, or exploration records.
- Skill ranks, personal records, badges, titles, mastery tracks, or cosmetic achievements.
- Optional prestige/rebirth after a satisfying arc, only when reset and retained benefits are transparent and the post-reset experience is genuinely different or more expressive.

Do not add all of these at once. Prefer horizontal breadth and meaningful choices over endless vertical stat inflation.

### Layer F — Social progression (only when genre-fit)

Consider cooperative objectives, parties, teams, guilds/clans, shared projects, tournaments, leaderboards, friendly rivalry, spectating, or player-created showcases only when social play strengthens the core fantasy.

Protect solo viability. Avoid forced invites, spam prompts, reward coercion, unsafe trading, and systems that let stronger players permanently dominate new players. Use fair matchmaking or bracketed competition where appropriate.

### Layer G — Rotating content and live operations (optional)

Daily/weekly quests, rotating challenges, seasonal tracks, community goals, and events can provide variety, but they are not substitutes for a fun core game. Keep them achievable, clearly explained, and forgiving. Avoid punitive streak loss, excessive FOMO, fake scarcity, or content schedules the creator cannot realistically maintain. Do not implement a calendar system unless the game has a reliable time source, timezone policy, reset logic, and server-authoritative claims.

## 3. Select loops by genre, not by trend

Use the following as starting patterns, not a checklist to implement wholesale:

| Game type | Core loop | Supporting progression that may fit |
|---|---|---|
| Arena / territory / PvP | Enter match → contest/capture/outplay → round result → rewards → next tactical choice | Skill ranks, sidegrade loadouts, cosmetic mastery, territory or map challenges, team goals |
| Obby / platformer | Attempt obstacle → learn timing/route → checkpoint/finish → improve record | World/level unlocks, medals, time trials, optional hard routes, trails/cosmetics |
| Simulator / tycoon | Perform productive action → earn resources → choose investment → automate/unlock | Branching upgrades, new production chains/areas, collections, optional prestige |
| RPG / adventure | Explore → quest/story beat → encounter/puzzle → reward/choice → new region/ability | Quest arcs, build specializations, equipment decisions, exploration collection, mastery |
| Collection / pets | Explore/play → obtain or earn an item → discover uses/sets → complete collection goals | Catalog, set bonuses that do not break balance, cosmetic showcases, transparent crafting/trading where safe |
| Survival / crafting | Gather → make a risk/reward decision → craft/build → survive/extract → improve capability | Blueprint discovery, base projects, biome unlocks, skill mastery, cooperative goals |

A hybrid game should use the pattern that matches what players actually do most often. State why each selected loop fits and why tempting alternatives were excluded.

## 4. Make rewards and upgrades meaningful

For every reward, define:
- Source: exactly which verified player action grants it.
- Purpose: what decision, capability, identity, or content it enables.
- Frequency: how often a normal player can earn it, derived from observed rules/data.
- Value: how the player understands its usefulness.
- Sink: where the resource is spent, if it is currency.
- Duplication/claim safety: how repeat events, reconnects, and retries behave.
- Free path: how non-paying players can earn comparable gameplay capability or participate fully.

Upgrade quality checks:
- Each upgrade should have a visible, understandable effect.
- Prefer a small set of distinct choices over many meaningless +1% steps.
- Show cost, exact benefit, prerequisites, and whether the effect is permanent, temporary, additive, or multiplicative.
- Avoid mandatory upgrades that turn earlier content into a tedious stat check.
- Prevent one dominant build from invalidating all alternatives; test trade-offs and counterplay.
- Ensure new players can still compete and enjoy core content.
- Never tune difficulty or grind artificially to sell a shortcut.

Build a complete economy map before changing values: all currency sources, sinks, costs, multipliers, grants, refunds, starter balances, caps, reset rules, and purchase paths. Model time-to-earn only from observed reward rates and actual game rules. Mark unknowns rather than guessing.

A cost curve such as cost(level) = baseCost × growthFactor^level is only a mathematical option, not a default. Derive parameters from the actual economy, test how the curve behaves at early/mid/late levels, and watch for exponential runaway. Prefer configurable balance values over scattered hard-coded constants.

## 5. Keep monetization separate from fun and fairness

Progression must be satisfying without Robux. Paid products, if the owner later chooses to configure them, should be optional and clearly described. Prefer cosmetics, expression, convenience that does not create unfair competitive advantage, and content bundles that do not remove the core game from non-payers.

Never:
- Paywall the core loop, essential controls, or basic ability to compete.
- Create frustration, resource scarcity, or grind specifically to push purchases.
- Sell undisclosed randomized outcomes or misleading odds.
- Use fake discounts, fake scarcity, forced prompts, deceptive multipliers, or confusing currencies.
- Make non-paying progression intentionally miserable.

The developer's tool/asset/marketing budget remains **$0 / 0 Robux**. Do not recommend or call paid development services, assets, plugins, ads, or APIs. This does not require adding paid products to the game.

## 6. Implement securely and preserve player data

Before coding, document the existing architecture and propose the smallest compatible plan. Then:
- Keep currency, XP, level checks, quest completion, upgrade purchases, unlocks, rebirth, and reward grants server-authoritative.
- Treat all client requests as untrusted. Validate range, ownership, prerequisites, cooldowns, distance, state, and rate limits on the server.
- Deduct currency and grant the purchased upgrade as one safe, retry-resistant transaction using the existing persistence architecture.
- Make reward grants idempotent with unique claim/milestone IDs so duplicate RemoteEvents, retries, respawns, or reconnects cannot pay twice.
- Reuse the current DataStore/profile system. Do not create a competing save system or reset live data.
- Version the save schema and write a backward-compatible migration plan before changing persistent fields.
- Handle DataStore throttling/failure, player departure, server shutdown, partial saves, and rejoin recovery according to the existing persistence design.
- Keep secrets and privileged logic out of replicated client scripts.
- Keep UI responsive and readable on mobile, PC, and console as supported.
- Avoid creating duplicate services, RemoteEvents, UI, listeners, or update loops. Inspect and extend existing systems.

For significant changes, implement in small reversible steps. Do not publish or make destructive data changes without explicit owner permission.

## 7. Instrument the progression journey

Track where players start, succeed, stall, or abandon progression. Use the current Roblox analytics APIs and Creator Hub features only after verifying exact method signatures and requirements.

Potential semantic milestones (use only where relevant):
- FirstCoreAction
- FirstCoreLoopCompleted
- FirstRewardGranted
- FirstUpgradePurchased
- FirstMilestoneUnlocked
- QuestStarted
- QuestCompleted
- AreaUnlocked
- MasteryMilestoneReached
- PrestigeCompleted
- ProgressionBlocked (record a reason category, never personal data)

Log important state changes from the authoritative server after validation. Do not log every frame or spam events. Make one-time milestones idempotent. Keep gameplay funnels distinct from purchase funnels.

Roblox Creator Hub Journey Events can represent branching paths, including onboarding, open-world/quest progression, and different shop journeys. Where configured, follow the official workflow and use server-side LogJourneyEvent() only after validating the player action. Match the published journey/node names exactly. Do not assume an event is visible in Creator Dashboard until verified.

## 8. Balance using evidence and experiments

Before changing pacing, capture a baseline:
- Player distribution by level, rank, upgrade, area, collection, or quest stage.
- Time and number of meaningful actions to first reward, first upgrade, and each milestone.
- Reward sources and currency sinks.
- Quest start/completion and abandonment rates.
- Where players stall, fail, leave, or choose alternate paths.
- New versus returning players, platform/device, acquisition source, and cohort where available.

Design one test at a time:
- Hypothesis and exact variable changed.
- Target player segment and acquisition source.
- Primary progression outcome.
- Player-experience guardrail (early exits, failed attempts, complaints, competitive balance, economy inflation, or performance).
- Sample size, duration, version, and limitations.
- Decision rule: keep, iterate, rollback, or inconclusive.

Do not equate longer session time, more clicks, more currency earned, or more purchases with better progression by themselves. Use player feedback and satisfaction alongside available retention and progression measures. Do not call a tiny sample a win.

## 9. Required progression design deliverable

Before implementation, produce:
1. Current progression architecture map (existing vs missing).
2. One-sentence core loop and the player decision that makes it fun.
3. First-session path and first meaningful payoff.
4. Short-, medium-, and long-term goal ladder.
5. Selected supporting loops, with a clear reason each fits this genre.
6. Progression/reward table: milestone, required action, reward, expected frequency, unlock, and source of evidence.
7. Economy map: sources, sinks, costs, curves, caps, and unknowns.
8. Save/data schema impact, server-authority and exploit-risk notes.
9. Analytics/event plan and a test/rollback plan.
10. Small implementation phases with acceptance criteria.

If the user explicitly asks to add or implement progression, do not stop at generic advice. Inspect the place, choose the strongest genre-fit loops, create the design, implement compatible systems in staged increments, and test them when the available Studio tools permit. If Studio access, permissions, required services, or owner authorization are missing, report the exact blocker and supply the ready-to-run implementation brief/code only when supported by evidence.

## 10. Acceptance checklist

A progression implementation is not done until:
- A new player can reach the core fun quickly without a tutorial wall.
- The next goal is clear at every major stage.
- Rewards have visible meaning and trustworthy sources.
- Short, medium, and long goals coexist without forcing daily attendance.
- At least one loop offers mastery or meaningful choice, not just number inflation.
- New and non-paying players can enjoy and compete in the core experience.
- Progress survives rejoin and is not duplicated by retries.
- Client exploits cannot create currency, XP, purchases, or unlocks.
- Progression is understandable on target devices.
- Key milestones can be measured, and failure/rollback behavior has been tested.
- No live player data was reset and no unapproved live changes were made.

## 11. Ready-to-use agent execution directive

When asked to add progression loops to the current game, follow this instruction:

> Inspect the current Roblox Studio project before editing. Map every existing core loop, currency source/sink, XP/level path, upgrade, quest, unlock, inventory, rebirth, save system, and analytics event. Do not add duplicates or assume genre. Identify the game's strongest player fantasy and design a layered progression architecture with (1) an immediate first-session payoff, (2) a satisfying repeatable core loop, (3) session goals, (4) short/medium/long-term goals, and (5) only the best-fitting mastery, collection, quest, social, or prestige loops. Prioritize meaningful player choices and new gameplay over grind and stat inflation. Present the exact loop map, reward/economy table, save/security plan, instrumentation, and staged implementation plan. Then implement the best-fit loops in small reversible steps using the existing architecture and free Roblox Studio capabilities, provided the owner has authorized implementation. Server-validate every reward, currency change, purchase, quest, and unlock; preserve existing player data; test rejoin, duplicate requests, failure cases, PC/mobile UI, and normal gameplay. Do not add fake scarcity, punitive streaks, pay-to-win, paid assets/tools, paid ads, or unsupported systems. Report precisely what was changed and tested, and never claim retention or CCU improvements without real evidence.

## 12. Official Roblox references

Checked 2026-12-12. Re-check these official pages before implementation because API signatures, analytics definitions, and platform rules can change:
- Recommended strategies (core loop, player goals, progression without gating the fun, reusable systems, and early playtesting): https://create.roblox.com/docs/get-started/strategies
- Retention (core loop, first-session experience, progression pacing, and level distribution): https://create.roblox.com/docs/production/analytics/retention
- Introduction to quest design (objective, quantity, reward, quest chains, achievements, dailies, and short/mid/long goal horizons): https://create.roblox.com/docs/production/game-design/introduction-to-quest-design
- Journey Events (branching progression journeys; configure matching stages/nodes and log validated server-side milestones): https://create.roblox.com/docs/production/analytics/journey-events
- Get started with analytics (use evidence, incremental changes, and experiments rather than guesswork): https://create.roblox.com/docs/production/analytics/get-started
- Monetization foundations (transparent value, reward previews, manageable season-pass timeframes): https://create.roblox.com/docs/production/game-design/monetization-foundations

**Metric caution:** Roblox documentation surfaces multiple analytics contexts and definitions. Do not substitute a generic retention page's D1/D7/D30 cohort labels for the distinct For You / recommendation-origin metrics and D1, D2–7, D8–28 windows documented in the current Discovery model. Check the exact dashboard report, cohort, acquisition source, and date range before interpreting results.


## 13. Production architecture contract

Use the smallest architecture compatible with the existing game. Do not introduce this structure as a mandatory rewrite; it is a boundary map to help the agent extend the current code safely.

### Canonical state and definitions
- One canonical player profile/save layer owns currency, XP, level/rank, quest state, claimed milestone IDs, unlock ownership, equipped selection, and schema version. Reuse the project's current profile system.
- Store static progression definitions separately from per-player state. Definitions should have stable IDs and explicit prerequisites, objective/event type, quantity, reward, availability policy, and version.
- Runtime player state should hold only what is needed to restore and evaluate progress. Never save transient UI state or unbounded client-provided tables.
- Avoid generating a separate currency, XP, quest or save system merely because the current one is imperfect. Audit its contract and extend it where safe.

### Authoritative progression event pipeline
Use this sequence when it fits the game's architecture:

1. A gameplay action occurs.
2. The server validates the action, player state, permissions, distance/timing where relevant, and rate limits.
3. The server commits the gameplay outcome.
4. A typed domain event is emitted, such as TerritoryCaptured, RoundCompleted, ObjectiveCompleted, or ItemCrafted. Use only events that exist in the actual game.
5. The progression evaluator checks eligible milestones/quest objectives against server-owned definitions.
6. An idempotent reward transaction checks that the claim ID has not already been granted, updates currency/unlock state safely, and records the claim.
7. Existing persistence marks the profile dirty and saves through its current queue/retry/session-lock rules.
8. The client receives a presentation update; clients display progress but never decide whether the reward is earned.
9. Analytics records the validated milestone at the correct configured journey node.

If a step fails, define whether the action can be retried, rolled back, or queued. Never grant a reward twice because an event fired twice or a save response timed out.

### DataStore and failure discipline
- Read the actual persistence implementation and any third-party library documentation before changing save behavior.
- Keep related values that must change atomically together where the existing profile design allows it.
- Use UpdateAsync for read-modify-write operations that can race across servers; understand that its transform callback cannot yield.
- Follow the existing per-key request ordering and retry strategy. Use bounded retries with backoff/jitter only where compatible with the current library.
- Consider session locking where concurrent sessions could overwrite newer progress. Do not add a second lock mechanism if the profile library already owns this concern.
- Test unknown write outcomes, player leaving mid-claim, reconnects, server shutdown, throttling, failed loads, and duplicate requests.
- Never run a destructive migration or overwrite live player data to make a schema cleaner. Version the schema and supply a reversible, backward-compatible migration plan.

### Quest, challenge, and achievement quality
A good quest should surface gameplay the player may not discover naturally, teach a feature, add a new decision, or provide a meaningful mastery target. It should not simply multiply repetitive chores.

For each objective define:
- Stable ID and player-readable objective.
- Server-verifiable event and valid target/filter.
- Quantity and progress rule, including whether progress persists across sessions.
- Prerequisites and whether alternate routes exist.
- Reward and why it is proportionate to effort.
- Repeatability, cooldown/reset policy, and timezone source if a reset is required.
- Failure, expiry, cancellation, and duplicate-claim behavior.
- Accessibility and solo feasibility.

Quest-generation rules:
- Use a varied objective grammar: discover, complete, defend, cooperate, experiment, master, collect, and improve—only verbs supported by the game.
- Avoid asking a player to grief, spam, idle, lose intentionally, target a specific player, or perform an action that is outside their control.
- Do not require purchases, external accounts, off-platform actions, paid assets, or excessive party size.
- Avoid rotating the same objective with only a larger quantity. Vary the decision or context, not just the number.
- Dailies should be completable in a normal session and should never punish absence. Long-term achievements should reward meaningful skill, exploration, creativity or contribution.
- If a goal can become impossible due to server population, map rotation, matchmaking, time-limited access, or group availability, add an alternate route or do not use it as a required progression gate.

### Progression pacing and economy simulation

Use the repository's optional simulator when the actual economy can be described using measured or explicitly hypothesized inputs.

From the repository root:
    python -m tools.progression_intelligence.cli templates/progression-economy.example.json --output reports/progression-simulation.json

The template contains synthetic placeholders. Replace every value before using the tool for an actual game. For each player scenario, provide:
- Optional starting balance plus average earned currency per active hour, derived from observed gameplay reward sources.
- Recurring currency spent per active hour, measured from actual recurring sinks.
- Average session length and sessions per week from the available evidence.
- Ordered milestone costs within each progression track.
- Evidence classification and source/date/version note.
- Optional guardrails chosen from the game's playtest goals, not copied as universal industry benchmarks.

Review the casual, typical, and highly engaged scenarios separately when data supports them. A milestone that is affordable for a highly active player but inaccessible for a casual player may need an alternate route, different reward cadence, or a clearer optional status—not automatically a price cut. A negative net currency flow or a large time jump is a diagnostic flag to investigate, not an instruction to alter balance blindly.

The simulator calculates only arithmetic time-to-afford under supplied averages. It does not model variance, skill, player choice, trading, inflation from dynamic markets, or whether the game is enjoyable. If no terminal/Python runtime is available (for example, a Studio-only agent), do not pretend to run it; provide the equivalent transparent manual calculation and identify missing inputs.

### Progression quality gates and regression tests
Before calling a system complete, test:
- Fresh profile, returning profile, and legacy profile with missing/new fields.
- First-time and repeat completion of every claimable milestone.
- Two rapid requests, duplicate remote fire, reconnect, and simultaneous claim attempts.
- Player leaving or server shutting down during a reward/save.
- DataStore unavailable, throttled, or returning an unknown write outcome.
- Invalid, oversized, malformed, stale, or unauthorized client payload.
- Out-of-order events and progression that arrives before a prerequisite.
- Quest expiry/reset boundary including UTC/timezone behavior if timed content exists.
- Mobile, desktop, console (if supported), screen-reader/readability considerations, and low-end device performance.
- New player can still access enough core fun; no mandatory progression gate demands Robux or an unavailable feature.

Use mocks or a safe test universe for failure simulation. Do not change live production data to test resets or corruption cases.

### Arena / territory game reference architecture

Use this only as a candidate design for the current arena/territory project; verify that the underlying mechanics and scripts actually exist before implementing any system.

| Horizon | Candidate player journey | Design requirement |
|---|---|---|
| First minute | Join arena → first successful territory action → clear reward feedback → choose/preview first upgrade or cosmetic goal | Immediate clarity; no tutorial wall; first goal uses actual economy |
| First few sessions | Learn different ways to capture, defend, contest, or recover; complete a short optional challenge | Reward skill and tactics, not AFK or repeated button spam |
| Medium term | Unlock cosmetic identity, mastery titles, map/territory challenges, or balanced sidegrade choices | Each path has a distinct reason to play; no pay-to-win |
| Long term | Rank/mastery seasons, advanced fair challenges, team milestones, collection completion, or prestige only if it adds a new layer | Reward skill and contribution; don't reset earned identity or punish absence |

Candidate arena loop stack:
- Core loop: enter → contest territory → make tactical decisions → receive authoritative result → progress toward a new choice.
- Session loop: match objective → meaningful round result → earned reward → next challenge/build choice.
- Mastery loop: skill-based challenges based on diverse legitimate playstyles, with readable criteria and cosmetic/identity rewards.
- Meta loop: optional sidegrade/loadout choices or map/territory goals if the current game has sufficient variety to support them.
- Social loop: fair team/party goals only if they do not make solo players second-class.
- Collection loop: cosmetic catalog or earned visual milestones if the current economy and asset capacity support them.

Do not add all candidate loops automatically. Prototype one additional layer at a time. Preserve matchmaking fairness, beginner viability, existing upgrade balance, and the creator's ability to maintain the content.

## 14. Agent review rubric

Before implementation, review every proposed loop against:
- **Fantasy fit:** does it strengthen the promise the game already makes?
- **Player agency:** does it create a meaningful choice or skill expression?
- **Novelty:** does it change decisions or experiences, rather than rename a competitor's mechanic?
- **Clarity:** can a new player understand the goal and reward?
- **Fairness:** can solo, new, low-skill, and non-paying players still enjoy the game?
- **Sustainability:** can the creator maintain the content at zero budget?
- **Technical risk:** can it reuse current state, persistence, UI, and networking safely?
- **Measurability:** is there an observable event and a player-experience guardrail?

Reject or redesign any loop that fails fantasy fit, fairness, sustainability, or safe implementation. A weighted score may help compare alternatives, but scores are a decision aid—not validated predictors of retention.

## 15. Additional official Roblox references

Checked 2026-12-12. Re-check before coding because platform APIs and dashboards change:
- Balance virtual economies: https://create.roblox.com/docs/production/game-design/balance-virtual-economies
- Experiments: https://create.roblox.com/docs/production/experiments
- Analytics and incremental experimentation: https://create.roblox.com/docs/production/game-design/analytics-essentials
- Secure the client-server boundary: https://create.roblox.com/docs/scripting/security/client-server-boundary
- Data store best practices: https://create.roblox.com/docs/cloud-services/data-stores/best-practices
- Introduction to quest design: https://create.roblox.com/docs/production/game-design/introduction-to-quest-design
- Journey Events: https://create.roblox.com/docs/production/analytics/journey-events
