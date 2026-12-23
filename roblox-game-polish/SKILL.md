---
name: roblox-game-polish
description: >
  Audits, prioritizes, and implements cohesive Roblox game polish across visual identity,
  environments, UI/UX, animation, VFX, audio presentation, interaction feedback, onboarding,
  accessibility, and performance. Use for full-game polish, critique, and finishing passes.
---

# Roblox Game Polish & Critique

Read `../AGENT_EXECUTION_CONTRACT.md` first. This skill is the holistic presentation and player-experience layer for an existing Roblox game. It complements rather than replaces `roblox-quality-fiver`, the UI/VFX/animation/modeling specialists, and the main builder.

## Mission

Make the experience feel intentional, readable, responsive, and finished. Polish is not a generic "make everything neon" pass, a pile of particles, or surface decoration that hides broken gameplay. Every change must improve a player-visible problem while preserving the game's identity, performance, accessibility, and existing architecture.

**Default budget: $0 / 0 Robux.** Use existing assets, built-in Studio capabilities, and free local tools only.

## When to use this skill

Use it when the user asks to:
- Polish, refine, elevate, professionalize, or finish an existing Roblox game.
- Critique/review a game from a player's perspective.
- Improve visual consistency, game feel, clarity, presentation, feedback, or perceived quality.
- Perform a broad quality pass across multiple systems.

For a narrow map/environment-only audit, also use `../roblox-quality-fiver/SKILL.md`. For a feature build, the main builder orchestrates implementation and loads only the specialists required by inspected findings.

## Evidence boundary for the source Reel

- Source: https://www.instagram.com/reel/DgOATybhng_/
- Creator: `@soysaucedev` (SoySauce Dev / SoySauceDevelopment).
- Caption observed on the post: **"Polish Your Game DONT BE LAZY #roblox #robloxdev #robloxstudio"**.
- Post date displayed: November 26, 2026.
- The logged-out Instagram player was covered by a sign-up/login overlay and the audio/transcript was unavailable. The post supports the broad theme of game polish and critique, but not a reliable frame-by-frame tutorial or a specific tool, script, effect, or implementation recipe.
- Do not attribute any particular UI, VFX, lighting, scripting, or asset technique to the creator unless it is independently visible and verified from an accessible source. The workflow below is this skill pack's original, practical interpretation of the broad message—not a claim to reproduce the Reel.

## Non-negotiable rules

1. **Inspect the actual experience.** Use the correct Studio instance and inspect the real DataModel, UI, scripts, assets, player paths, and runtime behavior before recommending edits.
2. **Preserve identity.** Respect the game's genre, fantasy, target audience, visual language, and established design. Do not impose a universal AAA, photorealistic, neon, or particle-heavy style.
3. **Solve player friction first.** Correct unclear objectives, broken feedback, unreadable UI, confusing interactions, visual noise, inconsistent transitions, and technical defects before adding decoration.
4. **Separate evidence from taste.** Label findings as FACT, OBSERVATION, HYPOTHESIS, or STYLE PREFERENCE. A deliberate minimalist style is not a defect.
5. **Use scoped changes.** Make small, reversible, coherent changes. Do not mass-edit materials, lighting, UI, geometry, audio, or scripts without inspecting dependencies and following approval gates.
6. **Route to specialists.** The builder coordinates UI, environment, VFX, animation, modeling, gameplay, and progression work. Do not create duplicate managers, remotes, UI systems, or data layers.
7. **Protect gameplay and security.** Visual effects never decide damage, rewards, ownership, purchases, or progression. Server-authoritative systems remain authoritative.
8. **Protect accessibility and performance.** Support touch, mouse/keyboard, and controller where relevant. Respect reduced-motion preferences, text readability, safe UI margins, and low-end-device budgets.
9. **No fake polish.** No fake analytics, bots, fake player counts, deceptive thumbnails, manipulative popups, unearned badges, or visual effects that misrepresent game state.
10. **Never claim an untested improvement.** Report exactly what was inspected, changed, validated, playtested, saved, and not tested.

## End-to-end workflow

### 1. Establish the target and baseline

- Confirm the intended experience, place, and `studio_id` using the execution contract.
- Determine whether the request is a critique-only review or an implementation request.
- Inspect the actual first-session path, core gameplay loop, respawn/rejoin flow, menus, HUD, shops, settings, and any high-traffic or high-risk scenes relevant to the game.
- Capture baseline screenshots/video where supported, note camera positions and test route, inspect console output, and record current performance indicators available in Studio.
- Use available owner analytics only when authorized and accessible. Do not infer retention, conversion, or player sentiment from a screenshot.

### 2. Audit the player experience in layers

Review relevant layers; do not force every category into every game.

| Layer | Inspect | Typical polish opportunities |
|---|---|---|
| First impression | Spawn view, camera framing, immediate objective, world readability | Clear focal point, obvious first action, clean spawn presentation |
| Visual identity | Palette, typography, shape language, materials, iconography, repetition | Consistent visual grammar, fewer competing accents, purposeful contrast |
| Environment | Composition, silhouettes, scale, landmarks, depth, lighting, navigation | Better sightlines, readable routes, meaningful focal areas, environmental storytelling |
| UI/UX | Hierarchy, labels, spacing, input affordances, responsiveness, state changes | Clear primary action, readable sizing, consistent panels, useful empty/error/loading states |
| Game feel | Movement response, camera transitions, timing, interruption and recovery | More legible feedback, smoother state changes, less input ambiguity |
| VFX | Telegraph, anticipation, impact, reward/reveal, fade and cleanup | Effects communicate the event, are synchronized, bounded, and not noisy |
| Audio presentation | SFX timing, mix, repetition, volume hierarchy, important cues | Distinct confirmation/error/impact cues; no clipping or constant competing sounds |
| Progress feedback | Hit confirmation, rewards, unlocks, quests, cooldowns, progress states | Immediate honest confirmation tied to the server-confirmed outcome |
| Accessibility | Contrast, text scale, color-only signals, reduced motion, input alternatives | Multiple ways to read important state and complete actions |
| Technical finish | Frame stability, memory/instance growth, streaming, load states, console errors | Remove redundant work, bound effects, clean connections, fix observed warnings/errors |

**Keep discovery-page work separate.** Experience icon/title/thumbnail and impression-to-play conversion belong to the discovery/CTR playbook. Do not change those as part of an in-game polish pass unless requested.

### 3. Turn observations into actionable findings

For each finding, record:

- **Finding:** one concrete, observable issue.
- **Evidence:** exact screen, instance path, script, interaction, device, or test route.
- **Player impact:** confusion, delay, missed information, discomfort, broken feedback, or performance risk.
- **Classification:** FACT / OBSERVATION / HYPOTHESIS / STYLE PREFERENCE.
- **Priority:** P0 (blocks safe/basic play), P1 (major friction or repeated failure), P2 (noticeable quality issue), P3 (optional refinement).
- **Confidence:** high / medium / low, with reason.
- **Recommended owner:** builder or the specific specialist skill.
- **Acceptance test:** what must visibly or functionally change for the issue to count as fixed.

Prioritize player impact, frequency, confidence, dependency, and effort. Do not fabricate a numeric "polish score" or present a subjective score as an objective quality measurement. If a checklist is scored for internal triage, disclose the rubric and never claim it predicts ratings, retention, CCU, or revenue.

### 4. Create a coherent polish pass

- Pick a single player journey or visual/interaction theme for the first pass.
- Define the current problem, intended player behavior, exact target paths, dependencies, guardrails, rollback, and acceptance criteria.
- Prefer a coherent vertical slice—for example, spawn → objective → interaction → feedback → reward—over unrelated decorative changes scattered across the game.
- Change one category at a time when the change could alter the look, feel, or behavior significantly.
- Keep existing feature ownership, data schemas, remote contracts, and persistence intact.
- If the user requested critique only, stop after the evidence-backed report; do not mutate the place.

### 5. Route implementation to the right specialist

| Finding / work | Specialist |
|---|---|
| Overall orchestration, safe live-place edits, playtesting | `../roblox-game-builder/SKILL.md` |
| Map, environment, Lighting, geometry, materials, collision and spatial quality | `../roblox-quality-fiver/SKILL.md` |
| HUD, menus, shop, inventory, settings, tutorial/interface responsiveness | `../roblox-cartoon-ui/SKILL.md` |
| Combat telegraphs, impacts, auras, trails, reveals, temporary effects | `../roblox-custom-vfx/SKILL.md` |
| Character/prop motion, rigging, retargeting, cutscenes and timing | `../roblox-animation-rig/SKILL.md` |
| Props, weapons, buildings, pets, vehicles, models and material detail | `../roblox-detailed-modeling/SKILL.md` |
| Core-loop clarity, onboarding, upgrades, rewards, quests and progression pacing | `../roblox-progression-builder/SKILL.md` |
| Combat, rounds, scoring, server-side event/state correctness | `../roblox-gameplay-systems/SKILL.md` |
| Character ability presentation and behavior | `../roblox-character-abilities/SKILL.md` |

Audio changes should reuse the game's current audio architecture and existing permitted assets. Do not invent asset IDs or assume paid/unknown-cost audio resources are free.

### 6. Validate the actual result

Use matched before/after conditions:
- Same target place, camera locations, graphics settings, route, and comparable device class.
- First-time player path as well as a returning-player path where relevant.
- Keyboard/mouse, touch, and controller paths supported by the experience.
- Normal, error, empty, cooldown, interruption, death/respawn, and rejoin states relevant to the changes.
- Multiplayer checks for replicated state and server/client presentation where relevant.
- Inspect screenshots, hierarchy, source, console, cleanup, and performance indicators available in the current Studio session.
- Verify text is not clipped, controls are not obscured by device safe areas, effects do not cover critical information, and audio cues do not overlap destructively.
- Check that temporary instances, connections, particles, sounds, and camera/input changes are cleaned up after use.
- Repair observed defects in no more than three focused passes per issue.

Do not report an untested platform/device as tested. Do not claim a framerate improvement without comparable measurements.

## Quality and design guardrails

- Use contrast and hierarchy rather than adding more UI.
- Use scale, silhouettes, landmarks, and lighting to guide attention; avoid hiding gameplay-critical geometry in darkness or bloom.
- Use particles/lights sparingly and cap lifetime, radius, count, and update work.
- Give effects a readable beginning, peak, and end; use a clear priority for gameplay-critical cues.
- Keep important status visible without relying only on color, sound, or animation.
- Keep decorative motion optional or reducible where possible.
- Prefer responsive constraints and layout components over fixed pixel assumptions.
- Do not fix an intentional art choice just because an automated scanner reports it.
- Avoid replacing an existing screen, global Lighting setup, map section, or asset collection wholesale.
- A visually polished surface must not conceal broken interactions, insecure remotes, unfair mechanics, or missing feedback.

## Agent execution prompt

Use this after identifying the real place and adapting it to inspected facts:

```text
Polish the existing Roblox experience as a cohesive player-experience pass.

Read AGENT_EXECUTION_CONTRACT.md and roblox-game-polish/SKILL.md. Identify
the intended Studio place and exact studio_id. Inspect the real game before
editing: spawn/first-session path, core loop, environment, UI, effects,
animations, audio cues, progression feedback, device layouts, cleanup and
console output. Capture a baseline under repeatable conditions.

First produce an evidence-backed audit. For each issue, provide its exact
screen/instance/script path, player impact, FACT/OBSERVATION/HYPOTHESIS/
STYLE PREFERENCE label, P0-P3 priority, confidence, owner specialist and
acceptance test. Do not invent a numeric quality score or copy an unverified
technique from the source Reel.

Choose the highest-impact, in-scope vertical slice and implement it through
the existing architecture. Reuse current UI, gameplay, VFX, animation,
modeling, audio and data systems. Route work to the specialist skills.
Do not create duplicate frameworks or perform broad global presets.

Preserve the game's art direction and $0 / 0 Robux budget. Keep gameplay
authoritative on the server. Maintain accessibility, mobile/controller
support and low-end performance. Use small reversible edits; checkpoint
before significant changes; obey approval gates for broad replacements,
data, economy and publishing.

Validate the exact changed paths. Playtest the relevant normal, edge,
respawn/rejoin, multiplayer and device paths. Compare the same camera
locations and test route before/after. Inspect screenshots, console and
cleanup; repair observed defects for up to three focused passes. Save but
do not publish unless the owner explicitly approves.

Report the target place, paths inspected/changed, evidence, tests actually
run, devices not tested, data/economy impact, cost ($0), remaining issues,
and saved-versus-published state. Never claim unmeasured visual, performance,
retention, CCU, discovery or revenue improvements.
```

## Required completion report

- **Target:** experience, place ID/name, Studio instance and edit/play state.
- **Audit scope:** player paths, views, devices and systems inspected.
- **Findings:** evidence, classification, player impact, priority and confidence.
- **Changed:** exact instance/script/asset paths and specialist responsible.
- **Validation:** screenshots, source/hierarchy checks, console and cleanup results.
- **Playtest:** routes, normal/edge cases, multiplayer and devices actually tested.
- **Performance/accessibility:** actual checks and limitations.
- **Data/economy/security:** impact or explicit no-change statement.
- **Saved/published:** distinguish saved place version from published release.
- **Remaining:** untested devices, unresolved findings and blockers.
- **Budget:** confirm $0 / 0 Robux and disclose any unavoidable owner action.


## Research and platform baseline

Use the repository's central [research library](../research/README.md) and [skill research matrix](../research/SKILL-RESEARCH-MATRIX.md) as the shared evidence index. Re-check current Creator Hub documentation before using changing APIs or platform policy. Research findings are design inputs, not guarantees of Roblox-specific outcomes. Relevant sources:
- Onboarding/FTUE: https://create.roblox.com/docs/production/game-design/onboarding
- MicroProfiler: https://create.roblox.com/docs/performance-optimization/microprofiler
- cross-platform input: https://create.roblox.com/docs/input

Apply only what fits the inspected project. Separate verified facts, observations, research findings, hypotheses and unknowns. Never invent APIs, asset IDs, analytics, performance wins or test outcomes. CI is not proof of in-Studio correctness.

## How we work

Every change follows: **Baseline → Generate → Inspect → Critique → Patch → Verify**.
- **Baseline:** inspect the actual place, scripts/instances, behavior and console output before editing.
- **Generate:** smallest reversible change addressing the verified problem.
- **Inspect:** read back changed source/hierarchy; check duplicates, invalid references, unsafe ownership, cleanup gaps.
- **Critique:** separate observation, research, hypothesis, unknown. Flag security, performance, accessibility defects.
- **Patch:** repair only the observed defect; preserve architecture, budget and player data.
- **Verify:** rerun normal, invalid, interruption, rejoin/respawn and device/performance cases where relevant.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-game-polish`, found the exact failing path and verified the repair with evidence."
- **Incorrect:** "This should improve the feature" without inspection, test evidence or a Studio change.
- **Correct:** client requests an allowlisted action; server owns the consequential outcome.
- **Incorrect:** client calculates damage, currency, rewards, purchases or match outcomes.

### Failure recovery
- Studio/capability unavailable → mark **BLOCKED** with exact paths and missing capability.
- Baseline unknown → capture it instead of inventing measurements.
- Three failed repair passes → stop; report the remaining defect and next safe action.

### Minimum evidence
Completion report: target place, inspected paths, exact changes, validation, playtest evidence, unrun checks,
data/purchase/security impact, save/publish state and remaining risks. Repository validation ≠ live Studio change.

## Subskill: Environment Polish â€” roblox-game-polish subskill

## Parent skill
roblox-game-polish

## Mission
Trim, decals, lighting fixes and small details that raise perceived quality.

## When to load
When a level feels flat or unfinished after the blockout.

## Relationship to parent
This is a focused sub-specialization of **roblox-game-polish**. Load it only when the task falls squarely within the focus above; otherwise load the parent skill and let it route deeper.

## Closed-loop implementation loop
Follow the parent skill's six-step evidence loop: **Baseline â†’ Generate â†’ Inspect â†’ Critique â†’ Patch â†’ Verify**. Every change in this subskill must be inspected, tested and reported with exact paths and evidence.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-game-polish` and this `environment-polish` focus, then verified the change with evidence."
- **Incorrect:** Making a subskill change without inspecting the parent place or recording test results.

### Failure recovery
- If Studio or a capability is unavailable, mark the change **BLOCKED** with exact paths and the missing capability.
- If the baseline is unknown, capture it instead of inventing measurements.
- After three failed repair passes, stop and report the remaining defect and next safe action.

## Execution contract
Read root `../AGENT_EXECUTION_CONTRACT.md` before any Studio mutation. Discover active tools, inspect the exact source, make scoped reversible edits, read back changes, test, save a checkpoint and report evidence. No live destructive migration, publishing or policy bypass without explicit approval.

## Server authority
Server owns damage, currency, XP, inventory, ownership, progression, rewards, trades and purchase grants. Clients request intent and render presentation; they do not decide outcomes.

## Subskill: Quality Fiver Audit â€” roblox-game-polish subskill

## Parent skill
roblox-game-polish

## Mission
Structured polish pass removing z-fighting, default plastic and flat lighting.

## When to load
When a place needs a full visual quality pass.

## Relationship to parent
This is a focused sub-specialization of **roblox-game-polish**. Load it only when the task falls squarely within the focus above; otherwise load the parent skill and let it route deeper.

## Closed-loop implementation loop
Follow the parent skill's six-step evidence loop: **Baseline â†’ Generate â†’ Inspect â†’ Critique â†’ Patch â†’ Verify**. Every change in this subskill must be inspected, tested and reported with exact paths and evidence.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-game-polish` and this `quality-fiver-audit` focus, then verified the change with evidence."
- **Incorrect:** Making a subskill change without inspecting the parent place or recording test results.

### Failure recovery
- If Studio or a capability is unavailable, mark the change **BLOCKED** with exact paths and the missing capability.
- If the baseline is unknown, capture it instead of inventing measurements.
- After three failed repair passes, stop and report the remaining defect and next safe action.

## Execution contract
Read root `../AGENT_EXECUTION_CONTRACT.md` before any Studio mutation. Discover active tools, inspect the exact source, make scoped reversible edits, read back changes, test, save a checkpoint and report evidence. No live destructive migration, publishing or policy bypass without explicit approval.

## Server authority
Server owns damage, currency, XP, inventory, ownership, progression, rewards, trades and purchase grants. Clients request intent and render presentation; they do not decide outcomes.

