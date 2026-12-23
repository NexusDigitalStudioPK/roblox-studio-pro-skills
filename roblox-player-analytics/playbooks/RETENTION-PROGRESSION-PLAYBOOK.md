# Playbook: Retention and Progression Health

## Purpose

Build reasons to return because the game remains enjoyable, meaningful, social, and progressively deeper—not through artificial grind, forced attendance, or inflated playtime.

## Begin with current evidence

- Re-check current Roblox Analytics definitions and windows in official Creator Hub documentation; record date and exact labels.
- Separate all-source health from RFY-origin cohorts. Do not mix PTR/first-play bounce with all-source averages.
- Inspect D1, D2–7, and D8–28 play days and playtime where available, alongside intentional co-play and qualified sessions.
- Obtain actual completion, economy, progression, and session data from authorized owner exports. Public game pages do not expose private retention.
- Annotate updates, outages, acquisition campaigns, seasonality, device mix, and metric-definition changes.

## Map the progression ladder

For the actual game's genre, map:
1. **Moment-to-moment:** action, skill/choice, readable feedback, immediate consequence.
2. **Session arc:** a clear objective, meaningful variation, payoff, and natural stopping point.
3. **Short-term:** the next upgrade, quest step, collection item, map discovery, or skill.
4. **Medium-term:** a build choice, mastery tier, social/team objective, or content unlock.
5. **Long-term:** mastery, collection completion, strategic depth, narrative resolution, or an optional prestige layer.
6. **Social/seasonal:** include only where it naturally adds cooperative or competitive value and remains fair to solo players.

Do not add every system to every game. Choose the smallest coherent set that gives the player meaningful choices and reinforces the core loop.

## Diagnose retention patterns

| Pattern | Possible cause | Validate with |
|---|---|---|
| Weak D1 | First-session payoff/friction; promise mismatch | First-session journey and cohort |
| D1 healthy, D2–7 weak | Repetition, weak short-term goals, progression cliff | Return reasons, quest completion, economy sources/sinks |
| D2–7 healthy, D8–28 weak | Lack of depth, mastery, social bonds, or new content | Long-term cohort and content completion |
| Playtime rises but satisfaction falls | Forced waits, grind, AFK inflation, repetitive tasks | Qualitative feedback, session structure, reports |
| Co-play weak | Social value or joining friction may be absent | Intentional co-play and usability evidence |
| Players reach a wall at one upgrade | Cost curve or source/sink imbalance | Real earning rates and progression cohorts |

Patterns are hypotheses, not causal conclusions.

## Economy and pacing

For every currency, document sources, sinks, cap, earn rate, spend rate, purchase/source validation, and anti-exploit controls. Model milestones using actual observed session/earning inputs; label estimates as HYPOTHESIS. Check that the first useful upgrade arrives before the player has exhausted the core loop, but do not invent a universal minute or cost target.

Use a zero-dependency simulator only after reading its README. Never run synthetic examples as if they were real owner data. Server validates currency, XP, unlocks, rewards, quests, trades, and rebirth. Never trust a client to submit arbitrary progress.

## Return-value design

Useful return reasons include:
- A meaningful next challenge or quest objective.
- An unlocked strategic option or mastery skill.
- A fresh but understandable map/event variation.
- A friend's optional co-op goal or shared creative project.
- A collection completion step with transparent progress.
- A narrative or world change with real player value.

Avoid punitive streak loss, daily chores that feel mandatory, arbitrary timers that block the main loop, forced social invitations, manipulative FOMO, and paid shortcuts that dominate progression.

## Experimentation

Choose one primary cohort and outcome before changing progression. Guardrails should include session satisfaction proxies, reports/complaints, progression abandonment, nonpayer completion, economy inflation, exploit attempts, and relevant technical health. Use staged rollout or valid randomization where available. Record absolute values, sample size, uncertainty, and acquisition source. Do not call longer playtime a success without healthy player outcomes.

## Deliverable

Return a progression ladder map, evidence-backed bottleneck, source/sink table, proposed smallest loop stack, implementation handoff, primary metric, guardrails, acceptance tests, rollback, and unresolved data gaps.
