---
name: roblox-character-abilities
description: >
  Designs, implements, animates, and tests complete Roblox character ability systems:
  melee combos, sword skills, dashes, projectiles, area attacks, hitboxes, cooldowns,
  animation state machines, combat UI, and cinematic client-side VFX. Use when a user
  asks to add character skills/abilities or recreate an ability showcase in an existing game.
---

# Roblox Character Abilities & Combat Skills

This is an implementation skill, not an idea-only guide. When the user asks to add, build, recreate, or improve an ability, inspect the actual Roblox place and implement the feature through the connected Studio tools. Read `../AGENT_EXECUTION_CONTRACT.md` first and obey it. The main orchestrator is `../roblox-game-builder/SKILL.md`.

## Purpose and reference interpretation

This skill is inspired by the workflow demonstrated in the supplied Instagram Reel by @kyr.odev, titled on-screen "Part 2 of making abilities skill in my roblox (Claude + ForgeGUI MCP)". The inspected clip shows a Roblox avatar performing a sword/melee attack sequence with a crouched wind-up, forward lunge/slash, recovery, and idle; short-lived red slash VFX, violet lightning-style energy, foot-level particles, and an orange energy streak are visible. The creator's caption references Roblox Studio, Claude, and ForgeGUI MCP.

The Reel does **not** expose readable source code, exact ability names, prompts, remote names, keybinds, damage values, cooldowns, or a verified ForgeGUI panel configuration. Treat the visual sequence as a reference, not as proof of a particular implementation. Never claim to have reproduced the creator's private code or exact tool setup. Recreate the intended quality and behavior using the current game's architecture and tools actually available.

## Skill routing and dependencies

Load these specialist skills when the feature crosses their domains:

- `../roblox-gameplay-systems/SKILL.md` — server-authoritative combat, hit validation, damage, teams, stun, invulnerability, and state transitions.
- `../roblox-animation-rig/SKILL.md` — R6/R15/custom rig inspection, animation authoring, priorities, blending, interruption, and respawn.
- `../roblox-custom-vfx/SKILL.md` — trails, slash arcs, particles, lightning, impacts, telegraphs, cleanup, reduced motion, and quality tiers.
- `../roblox-detailed-modeling/SKILL.md` — swords, weapons, attachments, meshes, and props.
- `../roblox-cartoon-ui/SKILL.md` — ability bar, cooldown indicators, mobile buttons, targeting feedback, and accessibility.
- `../roblox-quality-fiver/SKILL.md` — visual/performance audit and final polish.

Do not load or rewrite unrelated systems. Reuse the existing combat framework, input binding, animation controller, weapon/equipment model, remote conventions, profile/data layer, UI framework, and VFX dispatcher.

## Required execution sequence

1. **Confirm target.** Discover Studio instances using the actual available MCP tools. Select the intended place and exact `studio_id`; verify place name/ID and edit/play state.
2. **Inspect before designing.** Search the DataModel and read the relevant scripts. Identify rig type, character controller, weapon model, Animator, animation assets, combat service, damage pipeline, remotes, cooldown/state handling, input framework, UI, VFX service, team rules, persistence, and current bugs. Capture baseline screenshots and console output.
3. **Define an ability contract.** Write a compact spec for each ability: player fantasy, input, eligible states, startup, active window, recovery, cooldown, range/shape, target rules, server result, client presentation, cancellation, and acceptance tests. Mark unknowns rather than inventing values.
4. **Map exact implementation paths.** Identify the existing modules and instances to extend. Avoid duplicate combat managers, remotes, Animator objects, input listeners, or cooldown stores.
5. **Checkpoint and scope.** Save a new place version before significant edits. Keep changes additive, reversible, and limited to the requested feature. Do not publish.
6. **Implement in layers.** Build the server-authoritative ability flow first, then animation, client VFX, UI/input, and optional sound/camera feedback. Use existing patterns and the exact available Studio script-editing tools.
7. **Validate.** Inspect source and hierarchy for syntax errors, duplicate instances, bad paths, unbounded connections, insecure remotes, missing cleanup, and asset placeholders.
8. **Playtest.** Exercise normal use, cooldown rejection, invalid targets, interruption, respawn, simultaneous requests, mobile/desktop input, and low-quality/reduced-motion presentation. Use multiple clients when available.
9. **Repair.** Fix observed issues in up to three focused passes per issue. Re-run the affected tests.
10. **Report.** State exact paths changed, scenarios tested, evidence captured, console findings, save status, and anything blocked. Distinguish saved from published.

If Studio is unavailable, continue by producing complete, correctly located skill/repository files or source templates, but mark live-place implementation and playtesting as BLOCKED. Never claim a feature was installed or tested when it was not.

## Ability system architecture

Use the existing game architecture. If no compatible ability framework exists, propose a small modular system and implement only the necessary pieces after inspection.

A typical separation is:

- **Ability definitions (shared configuration):** stable ability ID, display name, input mapping, animation key, VFX key, cooldown duration, startup/active/recovery timings, allowed character states, and bounded targeting parameters. Shared configuration must not contain secrets or authoritative rewards.
- **Client input/controller:** detects keyboard, controller, or mobile input; checks local presentation state for responsiveness; sends only an allowlisted ability ID and minimal aim/direction data. It does not decide hits, damage, cooldown completion, or rewards.
- **Server ability service:** validates player, character, alive/equipped state, ability ownership, state eligibility, cooldown, request rate, payload type/range, and server-computed target constraints. It owns activation timestamps, hit resolution, damage, status effects, and cooldown truth.
- **Combat resolver:** reuses the game's existing damage and team/friendly-fire logic. It applies damage only after server-side validation and handles invulnerability, shields, parries, line of sight, and hit deduplication if the game uses them.
- **Client presentation controller:** plays approved animations and local cosmetic VFX in response to validated server messages or carefully predicted non-authoritative anticipation. It cannot grant outcomes.
- **UI layer:** displays availability/cooldown from authoritative state updates, with local interpolation only for the visual countdown.

Do not introduce this architecture wholesale if the project already has equivalent services. Adapt to the actual codebase.

## Ability lifecycle and state machine

Use an explicit lifecycle to prevent overlapping or stuck actions:

`Idle → Windup → Active → Recovery → Cooldown → Idle`

Include interruption transitions where relevant:

- `Windup → Cancelled` if stunned, dead, unequipped, interrupted, or invalidated.
- `Active → Interrupted` if the game rules allow a hit-stun/parry/death interruption.
- `Recovery → Cancelled` on death/respawn or character replacement.
- On respawn, clear transient state and disconnect old character-bound connections.

Define invariants:
- One activation cannot resolve the same target more than the intended number of times.
- Cooldown begins at the designed authoritative point (activation start, active completion, or recovery end); choose deliberately and keep UI consistent.
- Rejected requests do not consume a cooldown unless the game design explicitly says they should.
- An ability cannot remain active after its character is removed.
- Every temporary connection, animation track, hitbox, and effect has a cleanup owner.
- Repeated requests cannot create parallel copies of one action unless combo rules explicitly permit it.

## Combat and remote security

The client is untrusted. The server must own damage and all consequential outcomes.

For every activation, validate as appropriate:

- Player and character exist; Humanoid is alive and the character is in the expected state.
- Ability ID exists in a server allowlist and is unlocked/equipped if the game has ownership rules.
- Payload is a bounded, typed structure. Clamp or reject invalid vectors, values, and timestamps.
- Server-side cooldown and per-player rate limit pass.
- Target is alive, valid, within server-computed range, not self unless allowed, and eligible under team/friendly-fire rules.
- Line of sight, facing angle, vertical difference, arena boundaries, and invulnerability are checked where the game requires them.
- The hit is resolved only once per activation/target unless multi-hit behavior is intentional and rate-limited.
- Remote payloads never include arbitrary Instance paths, class names, script text, asset IDs to load, damage values chosen by the client, or requested server actions.

Never trust client-side hitbox overlap or client-reported damage. Client prediction may show a brief wind-up or cosmetic swing, but authoritative hit confirmation and damage remain server-side. Avoid exposing server-only modules or secrets through replicated containers.

## Designing a readable sword/melee ability

Use the following as a reusable design pattern, not a mandatory copy of the Reel:

### Four-beat animation

1. **Anticipation / wind-up:** lower stance, weapon draw-back, torso rotation, weight shift, and a clear readable pause. Telegraph duration must match the actual server timing.
2. **Action / peak:** forward lunge or step, torso/arm rotation, weapon arc, and a sharply timed active hit window.
3. **Overshoot / impact:** follow-through pose, hit-stop-like visual emphasis only if supported safely, impact spark or slash arc, and optional target reaction.
4. **Recovery / settle:** controlled return to guard/idle; restore movement and input at a defined time.

Use an Animator and animation tracks with deliberate priorities and fades. Do not use deprecated `Humanoid:LoadAnimation`. Inspect R6/R15/custom rig hierarchy before authoring. Do not assume an R6 pose will work on R15. Avoid duplicate Animator instances and stacked tracks. If no verified animation asset exists, author a procedural/placeholder motion only if it fits the current rig and clearly label it; do not invent a valid asset ID or claim an animation was uploaded.

### Combo design

For a multi-hit combo:
- Define explicit stages and allowed input buffer windows.
- Accept buffered input only during the intended window and only after server validation.
- Prevent duplicate stage advancement from rapid or repeated remote calls.
- Define whether misses, blocks, parries, stun, unequip, or movement cancel the chain.
- Ensure combo state resets on timeout, death, respawn, and character replacement.
- Keep damage/hit timing tied to animation markers or a server-owned timing schedule; do not let a client choose the hit frame.

### Hitbox options

Choose based on the existing game and weapon geometry:
- Short-lived server-side overlap query for a swing arc.
- Server-computed cone/box/sphere using bounded dimensions and facing direction.
- Existing hitbox framework if present.

Avoid persistent invisible hitbox parts when a transient query is sufficient. If physical hitbox instances are required, make them non-colliding, non-touching, non-querying except for the intended query mode, scoped to the activation, and destroyed reliably. Filter the attacker, allies, dead characters, accessories, and duplicate body parts. Use a per-activation target set to prevent multi-part duplicate hits.

## VFX recipe: slash, energy, impact

A strong ability uses a readable three-beat visual language:

- **Telegraph:** brief, restrained accent that signals direction/area without obscuring the character.
- **Peak:** one clear primary shape (weapon trail or slash arc), one supporting accent (sparks, lightning, or glow), and an impact cue only when the server confirms a hit.
- **Fade:** rapid controlled fade and guaranteed cleanup; no permanent aura unless it is a separate designed status effect.

Reference-inspired visual options:
- Red/orange slash trail attached to named weapon attachments during the active swing window.
- Violet electric arcs as a short-lived charge or impact accent.
- Small white/grey footfall puff for a dash or lunge.
- A thin orange energy streak for a projectile-style variant, with bounded lifetime and server-validated impact.
- Dark environment with saturated accent color can create contrast, but do not change global Lighting merely to imitate the Reel.

These are optional creative directions, not claims about the exact underlying effects in the Reel. Prefer Trails, Beams, ParticleEmitters, attachments, and local cosmetic parts already used by the project. Do not add arbitrary asset IDs. Use existing assets or built-in primitives when possible.

Follow `../roblox-custom-vfx/SKILL.md`:
- Server validates the gameplay result before broadcasting a small allowlisted VFX event.
- Clients render transient effects only.
- Bound particle rate/count, light range, radius, lifetime, remote payload size, and concurrent effects.
- Use Debris or a bounded pool and prove cleanup after the maximum lifetime.
- Respect reduced-motion settings and low-end/mobile quality tiers.
- Avoid prolonged camera shake, full-screen white flashes, and excessive bloom.

## Input and ability UI

Reuse the game's existing input abstraction. Support the platforms the game actually targets:

- Keyboard/mouse: configurable key or existing action binding.
- Controller: mapped action with clear button glyphs where available.
- Mobile: touch button with safe-area-aware placement, large tap target, and no overlap with movement/jump controls.

UI states should include ready, wind-up/active, cooldown, locked/unowned, unavailable, and interrupted where relevant. Show a readable cooldown sweep/countdown without making the client authoritative. Include clear icons/text labels, contrast, and non-color-only status cues. Avoid adding a new ability bar if the game already has one.

## Performance and quality budgets

- Avoid per-frame server loops for each player when event-driven timing or bounded scheduled tasks suffice.
- Avoid repeated full Workspace descendant scans during combat.
- Use short-lived queries and cache stable references where safe.
- Bound active VFX per player and per server; throttle or downgrade effects at high load.
- Disconnect character/player connections on death, respawn, unequip, and PlayerRemoving.
- Avoid expensive shadows, dynamic lights, and many transparent overlapping particles on mobile.
- Profile in the actual place; do not claim a frame-rate improvement without measurement.

## Acceptance test matrix

Run the tests supported by the connected Studio tools. Record which were actually run.

| Scenario | Expected result |
|---|---|
| Valid activation | One ability lifecycle starts; correct animation and UI feedback appear |
| Valid hit | Server validates target and applies the intended effect once |
| Out of range / blocked line of sight | No damage; no false hit confirmation |
| Cooldown spam | Server rejects repeats; no duplicate tracks, hitboxes, or VFX floods |
| Malformed/unknown ability ID | Rejected safely; no error or state change |
| Dead / stunned / unequipped character | Activation rejected or interrupted according to rules |
| Simultaneous target overlap | Each target resolves at most the intended hit count |
| Combo buffer boundary | Only valid buffered inputs advance the combo |
| Respawn during wind-up/active/recovery | Old state and connections clean up; new character can use ability |
| Player leaves during effect | Connections and transient objects clean up |
| Mobile/controller input | Correct action triggers without UI/input overlap |
| Reduced motion / low quality | Effects are reduced or skipped without changing gameplay outcomes |
| Multiplayer exploit attempt | Client cannot set damage, range, cooldown, target, or rewards |

Capture before/after screenshots or video when available, and inspect server/client output for errors and warnings.

## Free-budget and asset policy

Default to the repository's $0 / 0 Robux policy. Do not use paid animation packs, paid plugins, paid VFX assets, subscriptions, or unknown-cost generation/upload features. Use existing project assets, built-in Studio tools, and free original procedural effects. Do not copy a creator's private assets or code. If a requested asset requires payment, stop and provide a free implementation path.

## Prompt-to-implementation workflow for Claude + Studio MCP

When the user describes an ability in natural language or supplies a visual reference:

1. Translate it into a written ability contract and ask only for genuinely essential missing design choices.
2. Inspect the live game and discover the current Studio MCP tool names/schemas. Never assume ForgeGUI MCP is installed or invent its commands.
3. If ForgeGUI MCP is present, use only the tools actually exposed in the current session. Otherwise use the available official Roblox Studio MCP and supported script-editing tools.
4. Ask the coding agent to implement a vertical slice: one input → one server-validated activation → one animation → one hit-resolution path → one VFX sequence → one UI cooldown state.
5. Test that slice end-to-end before adding combo stages, variants, upgrades, or more effects.
6. Keep generated code in the project's established folders and naming conventions. Read every generated script before installing it; review for insecure remotes, destructive operations, placeholders, unbounded loops, and duplicate systems.
7. Use a focused prompt with actual discovered instance paths and requirements, not vague commands such as "make it cool".
8. After implementation, inspect the actual game in Play mode and repair what is visibly or functionally wrong.

### Agent task prompt template

Use this only after replacing bracketed values with facts observed in the place:

```text
Implement [ABILITY NAME] in the existing Roblox experience.

First inspect the current place, character rig, combat/damage pipeline, remotes,
input framework, animation controller, VFX system, and ability UI. Preserve the
existing architecture and unrelated features. Read the Roblox Agent Execution
Contract and use the current Studio instance ID and actual available MCP tools.

Ability contract:
- Player fantasy: [OBSERVED/USER-SPECIFIED]
- Input: [EXISTING BINDING OR APPROVED NEW BINDING]
- Rig: [VERIFIED R6/R15/CUSTOM]
- Lifecycle: anticipation → active attack → follow-through → recovery
- Animation: [EXISTING VERIFIED ASSET OR IMPLEMENTATION PLAN]
- Hit shape/range: [BOUNDED SERVER-COMPUTED VALUES]
- Damage/status: [GAME-DESIGN VALUE, SERVER-OWNED]
- Cooldown: [GAME-DESIGN VALUE, SERVER-OWNED]
- VFX: [ALLOWLISTED TRAIL/SLASH/PARTICLE EFFECTS]
- UI: [EXISTING ABILITY BAR / MOBILE INPUT]
- Cancellation: death, stun, unequip, respawn, and other existing combat rules

Implement one vertical slice first. The client may request an ability and render
cosmetics; the server validates activation, cooldown, target, and hit result.
Never trust client damage or client hit reports. Reuse existing systems; do not
create duplicate remotes, combat managers, Animator objects, or save systems.

Inspect and test normal activation, cooldown spam, invalid targets, interruption,
respawn, multiplayer validation, mobile input, reduced motion, and VFX cleanup.
Repair observed defects. Save a checkpoint; do not publish. Report exact changed
paths, tests actually run, console findings, and anything not verified.
```

## Completion report

Use the shared execution contract's report format. In addition, state:

- Ability IDs and lifecycle states implemented.
- Exact server/client responsibilities and remote payload allowlist.
- Rig type and animation assets verified (or placeholders still present).
- Hitbox/query method and anti-duplicate-hit behavior.
- VFX IDs/archetypes, quality caps, reduced-motion behavior, and cleanup proof.
- Input methods and UI states supported.
- Test matrix rows actually completed and any not tested.
- Whether the feature was saved or published (publishing requires explicit approval).


## Contextual ability expression and flipping

When the design brief is about a power system where creativity matters more than raw damage, load `../roblox-reel-playbooks/playbooks/ABILITY-EXPRESSION-FLIPPING.md`. This playbook is inspired by the caption of Eternal's "Zentho Flipping" Reel, but the exact mechanic was not accessible; never claim the original rules are known or copied.

Implement one original contextual transformation at a time:
- Define base and transformed behavior, exact trigger condition/window, cost, failure state, counterplay and mastery rule.
- Reuse the existing ability registry, state machine, combat resolver, input, animation, VFX, UI and persistence systems.
- Let the server validate timing, player/target/world state, cooldown/resource, range, line of sight, team rules, rate limits and per-activation limits.
- The client may request an allowlisted variant and render anticipation/cosmetics; it cannot select damage, target eligibility, cooldown truth or hit results.
- Add readable telegraphs, success/failure feedback, mobile/controller access, and cleanup on interruption/respawn.
- Prefer tactical side-grades and mastery of varied use over damage inflation or pay-to-win upgrades.
- Test trigger-window boundaries, malformed/replayed requests, invalid targets, interruption, multiplayer and device input.


## Research and platform baseline

Use the repository's central [research library](../research/README.md) and [skill research matrix](../research/SKILL-RESEARCH-MATRIX.md) as the shared evidence index. Re-check current Creator Hub documentation before using changing APIs or platform policy; source notes explain scope and limitations. Do not treat general game research as a guaranteed Roblox outcome. This specialist's relevant official references:
- Studio MCP: https://create.roblox.com/docs/studio/mcp; Luau typing: https://create.roblox.com/docs/luau/type-checking; security boundary: https://create.roblox.com/docs/scripting/security/client-server-boundary; DataStore: https://create.roblox.com/docs/cloud-services/data-stores/best-practices
- Onboarding/FTUE: https://create.roblox.com/docs/production/game-design/onboarding; experiments: https://create.roblox.com/docs/production/experiments; data and security architecture: https://create.roblox.com/docs/scripting/security/security-tactics
- Luau/Animator API must be checked in current Creator Hub: https://create.roblox.com/docs/reference/engine/classes/Animator; performance profiling: https://create.roblox.com/docs/performance-optimization/microprofiler
- Roblox performance optimization: https://create.roblox.com/docs/performance-optimization; streaming semantics: https://create.roblox.com/docs/workspace/streaming; use project-specific mesh and memory budgets, not invented universal triangle limits.
- Onboarding/FTUE: https://create.roblox.com/docs/production/game-design/onboarding; cross-platform input: https://create.roblox.com/docs/input; gamepad input: https://create.roblox.com/docs/input/gamepad
- Security tactics: https://create.roblox.com/docs/scripting/security/security-tactics; client-server boundary: https://create.roblox.com/docs/scripting/security/client-server-boundary; server authority: https://create.roblox.com/docs/projects/server-authority; physics ownership: https://create.roblox.com/docs/physics/network-ownership
- MicroProfiler: https://create.roblox.com/docs/performance-optimization/microprofiler; performance optimization: https://create.roblox.com/docs/performance-optimization; Reduced Motion and accessibility must be checked against current API docs.

Apply only the principles relevant to the inspected game. Label observed facts, owner-provided evidence, research findings, hypotheses and unknowns separately. Never invent API names, asset IDs, performance wins, analytics or test results. Repository tests do not substitute for Roblox Studio runtime verification.

## How we work

Every change follows: **Baseline → Generate → Inspect → Critique → Patch → Verify**.
- **Baseline:** inspect the actual place, scripts/instances, behavior and console output before editing.
- **Generate:** smallest reversible change addressing the verified problem.
- **Inspect:** read back changed source/hierarchy; check duplicates, invalid references, unsafe ownership, cleanup gaps.
- **Critique:** separate observation, research, hypothesis, unknown. Flag security, performance, accessibility defects.
- **Patch:** repair only the observed defect; preserve architecture, budget and player data.
- **Verify:** rerun normal, invalid, interruption, rejoin/respawn and device/performance cases where relevant.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-character-abilities`, found the exact failing path and verified the repair with evidence."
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

## Subskill: Ability Combo Systems â€” roblox-character-abilities subskill

## Parent skill
roblox-character-abilities

## Mission
Chained attacks, cooldowns and combo timers with responsive input.

## When to load
When a character needs a skill or attack combo system.

## Relationship to parent
This is a focused sub-specialization of **roblox-character-abilities**. Load it only when the task falls squarely within the focus above; otherwise load the parent skill and let it route deeper.

## Closed-loop implementation loop
Follow the parent skill's six-step evidence loop: **Baseline â†’ Generate â†’ Inspect â†’ Critique â†’ Patch â†’ Verify**. Every change in this subskill must be inspected, tested and reported with exact paths and evidence.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-character-abilities` and this `ability-combo-systems` focus, then verified the change with evidence."
- **Incorrect:** Making a subskill change without inspecting the parent place or recording test results.

### Failure recovery
- If Studio or a capability is unavailable, mark the change **BLOCKED** with exact paths and the missing capability.
- If the baseline is unknown, capture it instead of inventing measurements.
- After three failed repair passes, stop and report the remaining defect and next safe action.

## Execution contract
Read root `../AGENT_EXECUTION_CONTRACT.md` before any Studio mutation. Discover active tools, inspect the exact source, make scoped reversible edits, read back changes, test, save a checkpoint and report evidence. No live destructive migration, publishing or policy bypass without explicit approval.

## Server authority
Server owns damage, currency, XP, inventory, ownership, progression, rewards, trades and purchase grants. Clients request intent and render presentation; they do not decide outcomes.

## Subskill: Hitbox & Projectile Logic â€” roblox-character-abilities subskill

## Parent skill
roblox-character-abilities

## Mission
Server-validated hitboxes, projectiles and damage application.

## When to load
When abilities must hit targets securely and predictably.

## Relationship to parent
This is a focused sub-specialization of **roblox-character-abilities**. Load it only when the task falls squarely within the focus above; otherwise load the parent skill and let it route deeper.

## Closed-loop implementation loop
Follow the parent skill's six-step evidence loop: **Baseline â†’ Generate â†’ Inspect â†’ Critique â†’ Patch â†’ Verify**. Every change in this subskill must be inspected, tested and reported with exact paths and evidence.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-character-abilities` and this `hitbox-projectile-logic` focus, then verified the change with evidence."
- **Incorrect:** Making a subskill change without inspecting the parent place or recording test results.

### Failure recovery
- If Studio or a capability is unavailable, mark the change **BLOCKED** with exact paths and the missing capability.
- If the baseline is unknown, capture it instead of inventing measurements.
- After three failed repair passes, stop and report the remaining defect and next safe action.

## Execution contract
Read root `../AGENT_EXECUTION_CONTRACT.md` before any Studio mutation. Discover active tools, inspect the exact source, make scoped reversible edits, read back changes, test, save a checkpoint and report evidence. No live destructive migration, publishing or policy bypass without explicit approval.

## Server authority
Server owns damage, currency, XP, inventory, ownership, progression, rewards, trades and purchase grants. Clients request intent and render presentation; they do not decide outcomes.

