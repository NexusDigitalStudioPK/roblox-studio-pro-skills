# Skill Quality and Research Standard

This document defines how the skill library is reviewed and improved. It is a repository maintenance standard, not a claim that every skill is perfect or that a review runs continuously in the background.

## Quality bar for every specialist
A useful skill must be more than a role title or generic checklist. It must tell an agent when to activate, what it owns, what it must inspect, how to implement, what not to change, how to validate, which specialists to involve and how to report uncertainty.

Review each skill against these criteria:
1. **Activation precision:** clear triggers and explicit non-triggers; avoid loading several specialists for the same responsibility.
2. **Ownership boundaries:** what the skill owns, what collaborating skills own and where shared systems must be reused.
3. **Inspection quality:** exact project facts, paths, configuration, dependencies, risks and baseline evidence to collect before editing.
4. **Platform correctness:** current official Roblox APIs and limits; no invented classes, methods, rollout states or universal budgets.
5. **Actionability:** ordered workflow with implementation details, decisions, edge cases and fallback behavior.
6. **Safety and authority:** client/server boundary, permissions, player data, asset provenance, zero-budget default and explicit approval boundaries.
7. **Failure coverage:** realistic defects, concurrency, respawn/disconnect, streaming and cross-device cases where relevant.
8. **Acceptance quality:** observable pass conditions and tests, not vague language such as "works well" or "high quality".
9. **Research quality:** primary official sources for platform behavior; peer-reviewed work for general theory; source date, scope and limitation.
10. **Operational integration:** router, catalog, dependencies, packs, templates, tests and subset builder remain synchronized.
11. **Truthfulness:** repository tests, Studio playtests, physical-device checks, live analytics and published outcomes are distinguished.

## Research protocol
For each material platform/API change:
1. Search current Creator Hub documentation and open the relevant reference page.
2. Capture the source URL and access/snapshot date.
3. Separate API facts from game-design hypotheses and academic evidence.
4. Read primary research or a reliable abstract/record; do not turn an abstract into detailed claims about results.
5. Record limitations and identify what the source does not support.
6. Convert recommendations into tests specific to the target game's architecture and devices.
7. Update the relevant specialist, research note, matrix, router and validation fixtures together.

Official Roblox documentation outranks older third-party examples for platform behavior. Peer-reviewed research supports hypotheses, not guaranteed Roblox retention, discovery, revenue or performance outcomes. Community videos and Reels are inspiration unless independently verified.

## Change/review cycle
- **Trigger a review** after a relevant Creator Hub API/policy change, a real bug or failed test, a new Studio capability, a major architecture change, or a skill-routing collision.
- **Make a focused patch:** avoid rewriting unrelated skill files. Keep previous behavior unless a reviewed change requires it.
- **Run the full repository gates:** skill/catalog validation, pack/subset tests, unit tests, JSON/config checks and workflow CI.
- **Run Studio verification** for any claim about live game behavior. If Studio is not connected, mark it BLOCKED and do not imply it was performed.
- **Review the patch itself:** inspect changed manifests and router links, test generated subsets and check that source citations still support the text.
- **Record the reason and evidence** in CHANGELOG. Do not claim a skill is "perfect"; state the review scope and remaining unknowns.

## New-skill admission gate
Create a new skill only when:
- the responsibility has distinct activation triggers and ownership;
- existing skills cannot cover it with a small, clear extension;
- it has enough platform-specific or research depth to justify a separate manifest;
- dependencies can be expressed without cycles or loading the entire library;
- a focused task pack and tests can route it correctly.

Otherwise improve the existing specialist and its router entry rather than multiplying similar roles.

## Automated validation boundary
The repository validator checks manifest identity, section coverage, catalog/pack consistency, template references and routing. These checks catch structural omissions; they do **not** judge correctness, originality, fun, safety under every game architecture or runtime success. Human review and Studio evidence remain required.


## High-risk platform surface review

Whenever a skill touches player communications, player persistence, cross-server coordination, purchases or user-generated content, require a platform-specific review:
- Classify authorship, audience, durability, privacy and authority before choosing an API.
- Prefer current first-party service APIs over hand-built substitutes for platform safety features.
- Model asynchronous failure, duplicate delivery, unknown write outcomes, stale ownership and cleanup.
- Fail closed when permissions, filtering, profile ownership or destination authority cannot be verified.
- Add tests for policy boundaries and service failures, not merely the happy path.
