# Content Maturity Rating Audit & Legitimate Free Correction

## Goal
Help the owner understand an unexpectedly high content maturity rating and correct it only when the experience or questionnaire is genuinely misrepresented. This workflow costs $0.

Official references (re-check current guidance before acting):
- https://create.roblox.com/docs/production/promotion/experience-guidelines
- https://create.roblox.com/docs/en-us/projects/configure-experiences
- https://create.roblox.com/docs/safety
- https://www.roblox.com/support

## Non-negotiable
- Do not buy or recommend the 50,000 Robux fast review or any paid review intermediary.
- Never lie on the Maturity & Compliance Questionnaire, hide content during review, temporarily disable content and restore it later, or bypass moderation.
- Never promise a lower rating or guaranteed review time.
- The rating must reflect the most mature content players can actually encounter, including rare, optional, random, teleported, user-generated and dynamically generated content.

## Audit procedure
1. Record the current displayed label, descriptors, questionnaire answers/status, moderation notices and every published place.
2. Inventory every reachable area and path: spawn, onboarding, maps, rounds, bosses, shops, secrets, cutscenes, NPC dialogue, teleports, portals, random events, admin commands, UI, text, audio, images, meshes, animations and player-generated/dynamic content.
3. Check the content dimensions Roblox currently asks about. Use the current questionnaire and official guidance; do not rely on an old checklist as a substitute.
4. For each finding record location/trigger, what players see/hear/do, frequency, severity, creator- vs player-generated status, evidence and the relevant questionnaire category.
5. Compare each answer to actual player exposure. If uncertain, do not guess a lower category; consult official guidance or Roblox Support.

## Genuine correction
- Back up the project and document the current version.
- If content itself warrants the rating, decide whether to keep it and accept the accurate label or genuinely remove/replace/reduce it for product reasons.
- Make minimal, reversible changes; preserve unrelated gameplay, progression, saving, UI and multiplayer systems.
- Re-test all routes, including hidden/rare/dynamic content and every published place.
- Only then update the questionnaire to match the actual experience and submit through the normal free Creator Hub flow if available.
- Record the actual result and any moderation feedback. If the label remains inconsistent, send an evidence-backed request through official Roblox Support.

## Required deliverables
- `CONTENT_MATURITY_AUDIT.md`
- `MATURITY_QUESTIONNAIRE_MAP.md`
- `RATING_CORRECTION_PLAN.md`
- `CONTENT_CHANGELOG.md`
- `MATURITY_RETEST_REPORT.md`
- `ROLLBACK.md`

## Done when
All published places and accessible content paths have been audited; questionnaire answers match real exposure; any edits are tested and reversible; owner approves submissions; and the report states the observed rating without guaranteeing a reduction.
