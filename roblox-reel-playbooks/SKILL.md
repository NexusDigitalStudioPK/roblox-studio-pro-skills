---
name: roblox-reel-playbooks
description: >
  Zero-cost Roblox Studio agent skill for turning creator Reel techniques into verified
  analytics, onboarding, discovery, content-maturity, pre-roll, Blender props, beginner
  development, responsive UI, AI-assisted game production, and game-polish workflows.
---

# Roblox Reel Playbooks — Unified Agent Skill

## Mission
Convert Roblox creator techniques into practical work inside the user's existing experience. This is an integrated companion skill inside the single `NexusDigitalStudioPK/roblox-studio-pro-skills` repository. It must coordinate with the repository's main builder, growth agent and specialist skills rather than create duplicate systems.

**Budget: $0 / 0 Robux. Paid actions: prohibited.**

## Hard rules
1. Inspect the actual place, scripts, assets, current analytics and existing architecture before recommending or editing.
2. For an explicit build/change request, route implementation through `../roblox-game-builder/SKILL.md` and the relevant specialist skill. Act when the authorized Studio tools are available; do not stop at generic advice.
3. Use only APIs, tool names, event signatures and platform rules verified against current official Roblox documentation.
4. Do not claim the Reel's exact method if only its caption or comments were accessible. Distinguish creator claims from verified Roblox features.
5. Never invent analytics values, funnel conversion, retention lift, player counts, rating outcomes, algorithm weights or review timelines.
6. Keep the game playable and fair for non-paying players. No bots, fake visits, click farms, exploit traffic, spam, deceptive thumbnails, false scarcity or manipulative purchase prompts.
7. Never publish, delete/mass-replace assets, migrate/reset live data, change live monetization, or submit legal/policy declarations without the approval required by `../AGENT_EXECUTION_CONTRACT.md`.
8. Back up before significant edits. Make small, reversible changes, test normal and edge paths, inspect console output and report exact evidence.
9. When Studio, Creator Analytics or Creator Dashboard is unavailable, state the exact blocker and provide a free owner-action path. Never pretend to have changed a live experience.
10. Treat unknown pricing or uncertain free-tier limits as blocked/unknown; do not rely on them.

## Task router
- **AI-generated anime-style 2D/2.5D VFX, sprite sheets, flipbooks, slashes, impact frames, auras, lightning and energy waves:** use `../roblox-ai-anime-vfx/SKILL.md` with `../roblox-custom-vfx/SKILL.md`; actual Studio edits route through `../roblox-game-builder/SKILL.md`.
- **Full-game polish, player-facing critique, visual coherence, game feel, feedback and finishing passes:** use `../roblox-game-polish/SKILL.md`; combine with the actual UI, environment, VFX, animation, modeling, gameplay or progression specialists selected from the audit.
- **12-stage AI-assisted game creation from first prompt to release:** use `../roblox-ai-game-development/SKILL.md`; it expands the YorusDevs tutorial workflow into project context, planning, organization, concept, safe integrations, greybox-first implementation, continuous QA, checkpoints and release gates. Actual Studio edits route through `../roblox-game-builder/SKILL.md`.
- **Funnel charts, tutorial abandonment, console drop-off, onboarding measurement:** read `playbooks/FUNNEL-ANALYTICS.md`; route code edits through builder + progression/UI specialists.
- **Unexpected 16+ or other maturity rating:** read `playbooks/CONTENT-MATURITY.md`; audit actual accessible content and questionnaire accuracy. Never evade review.
- **Pre-roll video ads / Player.Presence / join flow:** read `playbooks/PRE-ROLL-READINESS.md`; re-check current rollout and API docs before acting.
- **Experience page CTR, icon, title, thumbnails, impression-to-play:** read `playbooks/DISCOVERY-CTR.md`; use truthful assets and current Analytics definitions.
- **Blender chest / hinged prop:** read `playbooks/BLENDER-HINGED-CHEST.md`; inspect model structure and constraints before applying.
- **Reference-image creature, pet or organic prop:** use `../roblox-blender-creature/SKILL.md`; verify local Blender/Hunyuan3D prerequisites and do not download model weights without approval.
- **Roblox algorithm / eight signals / Recommended for You:** read `playbooks/RECOMMENDATION-SIGNALS.md`; verify current official signal definitions, cohort attribution and diagnostic priority. Never invent weights.
- **Planning a game before building:** read `playbooks/BEFORE-YOU-BUILD.md`; prove the core loop, differentiator, scope and test plan before production.
- **Beginner making a first game for free:** read `playbooks/FREE-FIRST-GAME-WORKFLOW.md`; use Studio-native tools, secure server logic and careful publish gates.
- **UI plugins / responsive interface / free alternatives:** read `playbooks/FREE-UI-TOOLKIT.md`; verify current Creator Store price and inspect plugin effects. Paid tools are prohibited under the $0 rule.
- **Character ability from a Reel:** use `../roblox-character-abilities/SKILL.md` plus animation/VFX/gameplay specialists. The Reel is a visual brief only; do not invent exact creator code, damage or cooldown values.
- **Creative ability use / ability flipping / Zentho Flipping inspiration:** read `playbooks/ABILITY-EXPRESSION-FLIPPING.md` and `../roblox-character-abilities/SKILL.md`; build one original contextual transformation, not an unverified copy of the creator's proprietary mechanic.

## Universal execution protocol
1. Identify the user's intended game/place and target Studio instance.
2. Read `../AGENT_EXECUTION_CONTRACT.md`.
3. Audit relevant scripts, instances, remotes, data, assets and current behavior read-only.
4. Establish baseline evidence: screenshots, console, analytics export/dashboard view, and current version where available.
5. Write a scoped change plan with paths, hypothesis, player behavior, primary metric, guardrails, rollback and approval gates.
6. Apply only small, reversible, in-scope changes authorized by the user.
7. Validate source and hierarchy; test happy path, failures, rejoin, multiplayer, device layout and edge routes relevant to the change.
8. Compare post-change metrics only after enough valid data exists; report sample size and uncertainty.
9. Report exact changes, tests, what remains blocked and whether the place was saved or published.

## Reel source handling
The Reel captions/comments can establish the topic but not the complete technique. If video frames or transcript are unavailable:
- State that limitation.
- Build the workflow from official Roblox documentation and sound engineering practice.
- Do not attribute invented steps to the Reel creator.
- Preserve the Reel URL in project notes if the owner asks for source traceability.

## Free-only implementation policy
- Use Roblox Studio, Creator Hub built-in analytics and free local software already available.
- Do not recommend paid fast reviews, Roblox ads, paid assets/plugins, subscriptions, cloud credits, paid API calls or hired services.
- Prefer existing project assets and systems; no unnecessary asset imports.
- Keep any optional purchase mechanics separate from the core loop.
- No guarantee of lower maturity rating, Home recommendation, CTR, retention, CCU or revenue.

## Detailed playbooks
Load only the relevant files from `playbooks/`. For holistic quality/presentation work, also load `../roblox-game-polish/SKILL.md`. Do not copy-paste their sample scripts blindly; adapt to the observed game and verify current API docs.

## Required completion report
- Target experience/place and Studio instance.
- Evidence inspected and sources/date checked.
- Funnel or policy/content findings with FACT / OBSERVATION / HYPOTHESIS / UNKNOWN labels.
- Exact files/instances changed.
- Analytics events and funnel steps added (if applicable).
- Tests run, devices/platforms covered and console results.
- Actual measured before/after data, cohort, sample and limitations (or explicitly "not yet measurable").
- Data/persistence/monetization impact.
- Saved vs published state.
- $0 cost audit.


## Research and platform baseline

Use the repository's central [research library](../research/README.md) and [skill research matrix](../research/SKILL-RESEARCH-MATRIX.md) as the shared evidence index. Re-check current Creator Hub documentation before using changing APIs or platform policy. Research findings are design inputs, not guarantees of Roblox-specific outcomes. Relevant sources:
- Analytics: https://create.roblox.com/docs/production/analytics
- experiments: https://create.roblox.com/docs/production/experiments
- onboarding: https://create.roblox.com/docs/production/game-design/onboarding
- monetization policy: https://create.roblox.com/docs/production/monetization
- treat creator content as a hypothesis, not authoritative Roblox documentation.

Apply only what fits the inspected project. Separate verified facts, observations, research findings, hypotheses and unknowns. Never invent APIs, asset IDs, analytics, performance wins or test outcomes. CI is not proof of in-Studio correctness.

## Closed-loop implementation loop

Every implementation or repair in **Reel Playbooks** must follow this evidence loop:

1. **Baseline:** inspect the actual place, exact scripts/instances, current behavior and relevant console output before editing.
2. **Generate:** make the smallest reversible change that directly addresses the verified player or system problem.
3. **Inspect:** read the changed source/hierarchy back and check for duplicates, invalid references, unsafe ownership and cleanup gaps.
4. **Critique:** separate observation, research, hypothesis and unknown. Identify visual, functional, security, performance and accessibility defects.
5. **Patch:** repair only the observed defect and preserve the existing architecture, budget and player data.
6. **Verify:** rerun normal, invalid, interruption, rejoin/respawn and device/performance cases where relevant.

### Correct vs incorrect

- **Correct:** “I inspected `roblox-reel-playbooks`, found the exact failing path and verified the repair with this evidence.”
- **Incorrect:** “This should improve the feature” without inspection, test evidence or a verified Studio change.
- **Correct:** a client requests an allowlisted action and the server owns the consequential outcome.
- **Incorrect:** a client calculates damage, currency, rewards, purchases or match outcomes and sends the result to the server.

### Failure recovery

- If Studio or a required capability is unavailable, mark the live change **BLOCKED** and provide exact source paths plus the missing capability.
- If the baseline is unknown, capture or request it instead of inventing measurements or API behavior.
- If a repair cycle fails after three focused passes, stop and report the exact remaining defect and next safe action.

### Minimum evidence

A completion report must identify the target place, inspected paths, exact changes, validation, playtest evidence, unrun checks, data/purchase/security impact, save/publish state and remaining risks. Repository-only validation does not prove that a live Roblox place changed.

