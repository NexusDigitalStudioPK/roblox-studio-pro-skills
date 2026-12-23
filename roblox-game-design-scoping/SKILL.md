---
name: roblox-game-design-scoping
description: >
  Core loop design, smallest playable version, scope cuts, and playtest questions.
  Used before building starts to define what to build and what to leave out.
---

# Roblox Game Design & Scoping

## Mission

Define the smallest playable version of a Roblox experience before implementation starts. Design the core loop, first-session path, progression hooks, and explicit scope cuts. Prevent overbuilding by answering: what is the game, what does the player do minute-to-minute, and what can be cut without breaking the promise.

## When to load

- Before any implementation starts on a new game or major feature.
- When scope is expanding beyond a testable core loop.
- When playtest feedback says the game is confusing, bloated, or lacks direction.
- When deciding what NOT to build.

## Required inspection

Read `../AGENT_EXECUTION_CONTRACT.md`, current README/PROJECT_STATE.md if present, and any existing briefs or design docs. Inspect the actual Studio place if one exists to confirm what is already built versus what is only planned. Label facts VERIFIED, OBSERVED, OWNER-PROVIDED, RESEARCH, HYPOTHESIS or UNKNOWN.

## Domain architecture

### Core loop definition

A core loop is the repeated player action pattern that occupies most of playtime:
- **Action:** what the player does (click, aim, build, trade, place, etc.)
- **Decision/challenge:** what the player must figure out or overcome
- **Feedback:** immediate readable result (sound, visual, stat change, progression)
- **Reward/progression:** what the player keeps or earns
- **Renewed motivation:** what makes the player do it again

If you cannot state the loop in one sentence, the game does not have one yet.

### First-session path

The first five minutes must answer:
1. Where am I?
2. What do I do first?
3. Is it responsive?
4. Did I succeed or fail, and why?
5. What is my next goal?

If a new player cannot answer all five without verbal coaching, the first session is not scoped correctly.

### Scope cuts

Every feature addition must answer: what does this replace, deprioritize, or delay? Maintain a cut list with:
- Feature
- Reason for cutting (not core, too expensive, unproven fun, duplicates existing system)
- Estimated effort saved
- Conditions under which it could return post-launch

## Workflow

1. **Define the player fantasy** in one sentence: who the player is and what fantasy they fulfill.
2. **Define the core loop** as player actions, not feature labels.
3. **Map the first-session path** and verify it reaches a first payoff within minutes.
4. **List short/medium/long-term goals** only after the core loop is playtested.
5. **Create the cut list** with explicit reasons and return conditions.
6. **Write playtest questions** that validate the loop, not the graphics.
7. **Hand off** to Game Builder with exact scope, cut list, and playtest criteria.

## Test matrix

| Test | Setup | Expected |
|---|---|---|
| Core loop stated | Game design reviewed | One sentence, player actions only |
| First session | Fresh player joins | Reaches first payoff without coaching |
| Cut list populated | Features reviewed | Each cut has reason and return condition |
| Playtest questions | Questions drafted | Answers validate loop, not visuals |
| Scope budget | Features vs effort | No feature without effort estimate |

## Collaborating skills

- `roblox-game-builder/SKILL.md` — implements the scoped design in Studio.
- `roblox-progression-builder/SKILL.md` — owns core/session loops and progression hooks.
- `roblox-gameplay-systems/SKILL.md` — owns rounds, combat, territory and game mechanics.

## Required template

Use `../templates/PROJECT-BRIEF.md` and `../templates/CORE-LOOP.md` for the design artifact. Templates are optional aids, never a substitute for implementation.

## Platform references

- [Onboarding/FTUE](https://create.roblox.com/docs/production/game-design/onboarding)
- [Game design fundamentals](https://create.roblox.com/docs/production/game-design)

## Research and platform baseline

Use the repository's central [research library](../research/README.md), [peer-reviewed design research](../research/GAME-DESIGN-RESEARCH.md) and [specialist research matrix](../research/SKILL-RESEARCH-MATRIX.md). Apply research as a testable hypothesis, not a guaranteed Roblox result. This skill defines design scope only; repository validation does not prove a live Studio result.

## Execution contract

Read root `AGENT_EXECUTION_CONTRACT.md` before any Studio mutation. This is a design/scoping skill; it produces briefs, cut lists and playtest questions, not live-place edits. Implementation is delegated to Game Builder and relevant specialists.

## Server authority

This skill defines design scope, not server behavior. Server owns damage, currency, XP, inventory, ownership, progression, rewards, trades and purchase grants.

---

## Subskill: Core Loop Design — roblox-game-design-scoping subskill

**Focus:** Define the repeated player action pattern (action → challenge → feedback → reward → renewed motivation).

**When to load:** Before building any core mechanic or when the loop feels unfocused.

## Architecture

### Loop anatomy
- **Action:** the player's repeated physical input
- **Challenge:** what opposes or complicates the action
- **Feedback:** immediate sensory/result confirmation
- **Reward:** what persists or progresses
- **Renewal:** what triggers the next iteration

### Anti-patterns to catch
- "Menus and inventory" as the core loop (these are support, not play)
- "Building" without a constraint or objective
- Loops that require content volume before first fun

## Test matrix

| Test | Setup | Expected |
|---|---|---|
| Loop stated | Design reviewed | One sentence, actions not features |
| Repeatable | Loop played 3x | Still engaging on third iteration |
| First payoff | First loop completion | Clear, meaningful reward |

---

## Subskill: Scope & Cuts — roblox-game-design-scoping subskill

**Focus:** Decide what NOT to build and maintain a cut list with return conditions.

**When to load:** Scope is expanding, features are duplicating, or playtime exceeds a testable core.

## Architecture

### Cut list fields
- Feature name
- Reason for cutting (not core, too expensive, unproven, duplicates existing)
- Estimated effort saved
- Return conditions (post-launch criteria)

### Evaluation questions
- Does this feature exist in the first 5 minutes?
- Does removing it break the core loop?
- Can it be added post-launch without breaking saves?
- Is there a cheaper way to get the same player value?

## Test matrix

| Test | Setup | Expected |
|---|---|---|
| Every feature scored | All planned features listed | Each has cut/keep decision |
| Cut reason explicit | Every cut has text | No "maybe later" without criteria |
| Return condition | Each cut has trigger | Measurable post-launch condition |
