# Growth Operator Runbook

This is the execution sequence the agent must follow for a real Roblox game. Use it instead of producing a generic list of tips.

## 0. Declare task mode
Choose one: concept research, public game audit, private analytics diagnosis, onboarding/retention review, competitor study, growth experiment, or post-experiment review. State what evidence is available and what cannot be accessed.

## 1. Establish identity and scope
Record experience URL, universe ID if supplied, creator/group, genre, target player, devices, current stage, core loop, business goal, update history and task date. Never ask for passwords, session cookies or secret keys.

## 2. Build a source ledger before making claims
Use current official Roblox documentation first. Record URL, page title, date checked, page update/publication date if visible, exact claim supported and any uncertainty. Add research papers only for product-design hypotheses. Community posts are anecdotal evidence. Label every material statement FACT, RESEARCH, OBSERVATION, HYPOTHESIS or UNKNOWN.

## 3. Define the player promise
Write:
- "This game is for [player] who wants [fantasy/outcome]."
- Core verbs: what players actually do.
- First-session objective.
- Short-term reward.
- Medium-term progression.
- Long-term mastery/social/endgame reason.
Compare this promise with the public page and actual gameplay. If those disagree, document the mismatch.

## 4. Audit discovery packaging
Inspect title, icon, each thumbnail, video, description and available metadata. For each asset, record the implied player expectation and whether that expectation is fulfilled in real gameplay. Check custom-thumbnail eligibility, originality, relevance, policy compliance and quality/reduced-exposure notices. Do not keyword-stuff or imitate a competitor's creative assets.

## 5. Audit the first session
If gameplay can be inspected, follow a novice player from launch:
1. Load and spawn.
2. Understand where they are and what to do.
3. Reach the first meaningful action.
4. Receive clear feedback.
5. Achieve first payoff.
6. Understand the next goal.
7. Decide whether to continue or leave.
Record elapsed time, confusion, failed interactions, device/control friction and promise mismatch. Test on mobile and lower-powered devices when relevant. Do not invent observations if you cannot play the experience.

## 6. Audit the core loop and progression
Map action → choice/challenge → feedback → reward/progress → next goal. Test whether each repetition adds mastery, variation, social value or a new decision. Locate grind walls, dead ends, confusing currencies, progression cliffs, content exhaustion and paywalls before the fun. Review short, medium and long-term goals separately.

## 6A. Design the progression architecture before tuning it

Follow docs/PROGRESSION-LOOP-PLAYBOOK.md. Map existing systems first, then define:
- First-minute payoff and first completed core loop.
- Moment-to-moment loop and the meaningful decision/skill it rewards.
- Session arc and natural stopping point.
- Short-, medium-, and long-term goal ladder.
- Selected meta-progression, mastery, collection, quest, social, seasonal, or prestige loops, with reasons they fit the genre.
- Reward table, currency sources/sinks, upgrade effects, pacing assumptions, and unknown values.
- Server-authoritative save/data plan, exploit protection, analytics events, acceptance tests, and rollback.

Do not implement every possible loop. Choose the smallest coherent stack that adds variety and meaningful choices. Never add grind, punitive attendance systems, pay-to-win, or stat inflation just to stretch playtime. Keep enough real gameplay available to new players. When implementation is explicitly requested, implement the chosen loops in stages using the existing architecture and preserve all player data. When actual economy values and measured session/earning rates exist, use tools/progression_intelligence/ to scenario-test milestone costs; mark assumptions and do not treat flags as automatic price-change instructions. If no Python runtime is exposed, calculate transparently by hand or report the limitation.

## 7. Audit social and monetization systems
Social: Is co-play genuinely useful? Can solo players still enjoy the game? Is party joining understandable? Are interactions safe and optional?
Monetization: Is price/value clear? Is the offer optional, fair and age-appropriate? Does a non-paying player still receive a complete, satisfying experience? Reject manipulative urgency, fake scarcity, misleading Robux claims and pay-to-win pressure.

## 8. Diagnose analytics with correct attribution
Separate all-source performance from RFY-origin cohorts. Record exact dashboard metric names and date windows. Check sample size, acquisition source, device, version, dates, outages, seasonality and campaign/update annotations. Do not compare unmatched cohorts. Use Roblox's current definitions, not generic D1/D7/D30 metrics as a substitute for RFY D1/D2–7/D8–28.

## 9. Identify the bottleneck
Select one primary bottleneck and at most two secondary issues. For each, state:
- observed symptom and cohort;
- supporting and contradicting evidence;
- plausible causes;
- missing evidence;
- confidence (high/medium/low);
- why this issue precedes other fixes.
Do not call an impression decline an algorithm penalty without evidence.

## 10. Create a ranked action backlog
Rank by player impact, evidence strength, effort, risk and reversibility. P0 means blocking defect/policy/technical failure; P1 means highest leverage retention or expectation mismatch; P2 means improvements after P1. Every action must contain an exact implementation brief and acceptance criteria.

## 11. Design a test before shipping
Write a falsifiable hypothesis. Choose one primary metric and at least one guardrail. Define cohort, source, device, version, control/treatment, sample/duration rationale and decision rule before launch. Prefer Roblox Experiments or valid randomized tests when available. If not, use staged rollout, matched cohorts or qualitative usability sessions and disclose weaker causal inference.

## 12. Review results honestly
Report absolute values and percentage-point changes, relative changes where useful, cohort sizes, uncertainty, data quality, source mix and guardrails. Do not claim success from a tiny sample or a noisy before/after comparison. Decide ship, iterate, rollback or inconclusive.

## 13. Preserve project memory
Maintain the experiment log, baseline snapshot, decision log, asset versions and unresolved questions. Never replace old baselines with new values. Record why a decision was made and what result would reverse it.

## 14. Final report format
1. Executive diagnosis (one paragraph).
2. Scope and access limitations.
3. Evidence ledger.
4. Game promise and audience.
5. Packaging audit.
6. First-session/core-loop/progression/social/monetization audit.
7. Analytics funnel and source attribution.
8. Primary bottleneck with confidence.
9. Top five exact fixes.
10. Experiment cards and decision rules.
11. 7-day sprint and 30-day roadmap.
12. Sources and checked dates.

## 15. Convert recommendations into Studio implementation when requested

If the user explicitly requests the recommended change be built, added, fixed, or implemented, do not end at the growth report. Follow docs/BUILD-IMPLEMENTATION-HANDOFF.md and the integrated `../../roblox-game-builder/SKILL.md` orchestrator and local specialist skills.

Route the work to:
- roblox-game-builder for live Studio inspection, scoped edits, playtest, repair and report.
- roblox-gameplay-systems for rounds, territory capture, combat, scoring and game mechanics.
- roblox-progression-builder for rewards, upgrades, quests, mastery and persistent progression.
- roblox-cartoon-ui, roblox-custom-vfx, roblox-detailed-modeling, roblox-animation-rig or roblox-quality-fiver for the corresponding presentation/asset/polish task.

Produce the handoff packet (player problem, evidence, expected behavior, actual script/instance paths, server/client/data/UI boundaries, analytics, acceptance tests and rollback), then implement the requested reversible changes using the actual open Studio project. Discover the current Studio tool surface and correct studio_id first. Save a place version after meaningful edits; never publish without explicit approval. If Studio or a needed capability is unavailable, report it precisely and do not claim the game changed.

