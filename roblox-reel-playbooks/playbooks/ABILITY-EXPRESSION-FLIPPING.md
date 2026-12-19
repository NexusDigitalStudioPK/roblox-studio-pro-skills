# Ability Expression & Contextual Flipping

## Source and evidence boundary

- Reel: https://www.instagram.com/reel/DhHDkkkhv8A/
- Account: @eternalmangaoff (Eternal)
- Caption: introduces "Zentho Flipping" as an advanced power-system mechanic and asks whether an ability's potential is determined by its power or by the wielder's creativity.
- Retrieval limitation: the caption and comments were accessible; the full video mechanics and implementation were not. The exact meaning, inputs, states, timing, limits and rules of "Zentho Flipping" are UNKNOWN.
- This playbook does **not** claim to recreate Eternal's proprietary mechanic. It translates the supported design principle into an original, configurable Roblox gameplay pattern.

## Design objective

Make a small set of understandable abilities support meaningful player expression through context, timing, sequencing and world interaction—not merely larger damage numbers.

A contextual flip is an intentional, readable transformation of an ability's *function* or *role* under a valid condition. Examples below are original design patterns, not descriptions of the Reel:

- A forward projectile can be redirected into a temporary guard or placed as a delayed trap.
- A mobility dash can become a short-range counter-step when activated during a clearly telegraphed attack.
- A pull effect can become a push when the player meets a specific timing or positioning condition.
- A defensive barrier can be reoriented to protect an ally or redirect a bounded projectile.
- An elemental mark can change the next ability's behavior when the player deliberately sequences the two.

Do not add all variants by default. Choose one core ability and one contextual transformation that fit the actual game's fantasy and combat pace.

## Player-facing rules

Every flip must answer these questions:

1. **What changes?** State the original and transformed behavior in plain language.
2. **What triggers it?** A timing window, input sequence, target state, surface, direction, resource, or another observable condition.
3. **How does the player learn it?** Teach through a safe, short encounter and clear visual/audio/UI feedback.
4. **How can opponents respond?** Telegraph the transformation and preserve counterplay; avoid unavoidable chain-locks.
5. **What does it cost?** Use a meaningful trade-off such as cooldown, resource, range, startup, vulnerability or opportunity cost. Avoid arbitrary complexity.
6. **What is the failure state?** Define what happens on a mistimed, invalid, interrupted or unavailable flip.
7. **How is mastery earned?** Reward successful decision-making, not spam, macros, hidden requirements or pay-to-win upgrades.

Keep the base ability useful without the flip. A player should not feel that the normal version is a deliberately crippled tutorial state.

## Choose one mechanic pattern

| Pattern | Trigger | Transformation | Main risk to balance |
|---|---|---|---|
| Timing reversal | Activate inside a readable counter window | Offense becomes counter/deflect | Too generous a window makes defense automatic |
| Directional redirect | Aim or movement direction at a defined phase | Projectile/force changes direction | Can create unavoidable reflected damage |
| State conversion | Ability meets a permitted world/target state | Control, movement or area behavior changes | Hard-to-read state interactions |
| Sequence synergy | Ability B follows A within a bounded window | Second ability gains a new utility | Infinite loops and dominant combo routes |
| Environment interaction | Valid surface/zone/material condition | Ability gains traversal, cover or area utility | Map-specific exploits and inconsistent rules |

Choose the simplest pattern that creates an interesting decision. Do not combine several patterns before one is fun and testable.

## Ability contract additions

Extend the existing ability contract with:

- Base behavior and transformed behavior.
- Exact trigger predicate, evaluated authoritatively where it affects gameplay.
- Trigger window start/end and clock source.
- Allowed player, target and world states.
- Whether the flip consumes or modifies the base cooldown/resource.
- Transformation limits (once per activation, per target, per combo, or per cooldown).
- Telegraph and feedback for success, failure and cooldown.
- Counterplay and recovery opportunity.
- Analytics events for attempt, success, failure reason and outcome.
- Accessibility alternative for timing-sensitive input.

Keep all values configurable and game-specific. Do not invent numeric timing, damage or cooldown values from the Reel.

## Implementation architecture

1. **Inspect first:** reuse the current ability registry, combat service, state machine, input abstraction, animation controller, VFX dispatcher, UI and persistence layer. Do not add a parallel ability framework.
2. **Represent variants explicitly:** use a stable allowlisted variant ID such as `Base`, `Redirect`, or `Counter`. The server maps IDs to known definitions; never accept arbitrary client-supplied damage, cooldown, range, asset path or code.
3. **Client input:** send the requested ability ID, approved variant request (if appropriate), and only minimal bounded aim/input data. Client may predict anticipation cosmetics, but not successful transformation or hit results.
4. **Server validation:** verify character state, ability ownership/equipment, cooldown/resource, rate limits, trigger window, target/world conditions, range, line of sight, team rules and per-activation limits.
5. **Resolve once:** pass the validated result through the existing combat resolver. Deduplicate target hits and prevent repeated flips from one activation unless explicitly designed.
6. **Presentation:** broadcast a small allowlisted result to clients. Play the matching animation/VFX/UI state only after server validation; client-only anticipation must be cancelled on rejection.
7. **Cleanup:** cancel windows and transient state on death, stun, unequip, respawn, round end and PlayerRemoving. Disconnect listeners and clean temporary hitboxes/effects.
8. **Persistence:** do not store temporary combat state. Persist unlocks/mastery only through the existing data layer and only if the game already has an appropriate progression model.

Roblox's official client-server guidance says the server is the source of truth for game state and that all client-supplied remote data must be validated. See the official references below.

## Security and fairness checklist

- Client never chooses damage, target eligibility, cooldown completion, resource balance, hit confirmation or reward.
- Validate payload type, size, allowed IDs, vector magnitude, timestamps and rate limits.
- Use server-owned timing for competitive trigger windows; do not trust client timestamps.
- Recompute range, target state, line of sight and team eligibility on the server.
- Prevent replaying a successful flip request or reusing one activation token.
- Ensure failed/late requests do not leave the player stuck in a transformed state.
- Never allow client-provided asset IDs, instance paths, script text or arbitrary remote action names.
- Preserve counterplay; do not add unavoidable stun chains or infinite resource/cooldown loops.

## Progression and mastery

Prefer horizontal mastery over raw power inflation:

- Unlock a second *choice* or tactical use after the player understands the base ability.
- Teach the transformation in a low-risk encounter before testing it under pressure.
- Award mastery for varied valid uses (e.g. successful redirect, defensive save, environment interaction), with anti-repeat rules.
- Avoid rewarding repeated self-damage, friendly-fire, idle farming or trivial target loops.
- Keep mastery rewards cosmetic or side-grade where possible. Do not sell exclusive combat advantage.
- Show the player a short explanation of why an attempt succeeded or failed.
- Avoid hidden probability or opaque "skill scores"; show understandable conditions.

## Onboarding and readability

- First show the base ability and its normal result.
- Then demonstrate the transformation with a visible cue and a safe practice target.
- Use one clear icon/state label and a short success/failure cue.
- Provide an alternate input path for mobile/controller and players who cannot reliably perform a tight timing action.
- Telegraph enemy versions consistently; do not rely on color alone.
- Let players inspect the ability's base and transformed behavior from the ability UI.

## Instrumentation

If analytics is available and appropriate, record privacy-safe aggregate events:

- `AbilityFlipAttempt`: ability ID, variant ID, context category, device category.
- `AbilityFlipResolved`: success/failure and controlled failure reason.
- `AbilityFlipOutcome`: hit/deflect/mobility/save objective result, as relevant.
- `AbilityFlipMastery`: meaningful mastery milestone.

Do not send free-form chat, personal data or unnecessary player identifiers. Avoid event spam; aggregate and sample where appropriate. Compare usage and outcome by device/cohort and ensure the transformation does not make the base ability obsolete.

## Acceptance tests

| Test | Expected result |
|---|---|
| Base ability without flip | Remains useful and behaves as specified |
| Valid contextual trigger | One transformation resolves |
| Trigger just before/after valid window | Correctly accepts/rejects at boundaries |
| Invalid variant ID or malformed payload | Rejected safely |
| Cooldown/resource unavailable | No transformation or unintended resource loss |
| Target out of range / invalid state / blocked | No unauthorized effect |
| Repeated request / replay | No duplicate resolution |
| Simultaneous targets | Per-activation hit limits are respected |
| Death, stun, unequip or respawn during window | State and connections clean up |
| Mobile/controller input | Transformation is discoverable and usable |
| Opponent counterplay | Telegraph and recovery are sufficient |
| Low-end device / reduced motion | Gameplay remains identical; cosmetics scale down |

## Agent execution prompt

Use this after inspecting the actual place and replacing placeholders with observed facts:

```text
Improve the existing ability system with one original contextual ability
transformation inspired by the design principle in the supplied Reel. Do not
claim to reproduce the Reel's exact "Zentho Flipping" rules; those details were
not available from the caption.

First inspect the existing game, ability registry, combat resolver, state
machine, remotes, input, animations, VFX, UI, progression and save architecture.
Read AGENT_EXECUTION_CONTRACT.md and the relevant specialist skills. Reuse
existing systems; do not create duplicate managers or remotes.

Select ONE ability and ONE transformation that fit the game's current fantasy.
Document base behavior, trigger predicate/window, transformed behavior, cost,
failure state, opponent counterplay, mastery rule and acceptance tests before
coding. Mark unknown game-design values; do not invent damage or cooldowns.

Implement one vertical slice. The server validates the trigger, player/target
state, range, cooldown/resource, rate limits and per-activation limits. The
client handles input and cosmetics only; it cannot choose damage or confirm
hits. Add clear telegraphing, success/failure feedback, mobile/controller
support and cleanup on interruption/respawn.

Checkpoint before edits. Test normal use, trigger boundaries, invalid requests,
replay/spam, target eligibility, interruption, respawn, multiplayer and device
input. Inspect console output and repair observed defects. Save but do not
publish. Report exact paths changed, tests actually run, and $0 cost.
```

## Official Roblox references

- Remote events and callbacks: https://create.roblox.com/docs/scripting/events/remote
- Securing the client-server boundary: https://create.roblox.com/docs/scripting/security/client-server-boundary
- Server authority model: https://create.roblox.com/docs/projects/server-authority

These platform docs govern implementation and security. They do not document Eternal's fictional Zentho system.
