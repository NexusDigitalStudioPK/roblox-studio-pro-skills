# Playbook: First-Session Activation

## Purpose

Help a new player understand the game, perform a meaningful action, receive feedback, experience a first payoff, and recognize a next goal without coercive tutorial friction. Time-to-first-fun is game-specific; do not impose a universal 60-second pass threshold.

## Map the first session

Observe the actual novice path:
1. Join, loading, spawn, camera, and character readiness.
2. Orientation: what the player sees first and how the objective is communicated.
3. First meaningful action: the first action that expresses the real core loop.
4. Feedback: clear state change, sound/visual feedback, progress or outcome.
5. First payoff: reward, unlock, successful objective, discovery, or mastery moment.
6. Next goal: a clear optional next step that continues the loop.
7. Exit/return reason: a natural stopping point and a truthful reason to return.

Record elapsed time, control/device, confusion, failed interactions, backtracking, unexpected waits, player questions, and where the player abandons or succeeds. Do not invent observations when gameplay was not accessible.

## Inspect before designing

Read the actual spawn, onboarding, UI, input, gameplay, reward, and persistence systems. Identify the existing tutorial state and completion flags before changing anything. Reuse the game's real objective, economy, and data layer. A tutorial must not grant a reward that the server has not validated.

## Design principles

- Teach by doing: one contextual prompt at the moment an action becomes possible.
- Keep the first instruction concrete, short, visible, and tied to an actual control.
- Demonstrate the result immediately; do not make the player read a long manual.
- Use progressive disclosure: introduce only the next essential concept.
- Make prompts dismissible where appropriate and never trap the player in a tutorial.
- Support keyboard/mouse, touch, gamepad, and screen-size constraints where those platforms are supported.
- Keep camera, movement, and gameplay agency with the player.
- Explain failure/retry states and how to recover.
- Preserve solo enjoyment. Do not force friend invites or social actions just to complete onboarding.

## Measurement plan

Use existing Creator Analytics funnels or supported analytics events after checking current official API/docs:
- Spawn/ready (cohort entry).
- Tutorial/prompt shown (diagnostic only).
- First meaningful action completed.
- First payoff achieved.
- Next-goal interaction or session continuation.
- Tutorial dismissed, skipped, or abandoned.

Log milestones after server-confirmed actions when the milestone is gameplay-critical. Avoid event spam and client-asserted rewards. Keep event names consistent and document versioning. Segment by acquisition source and device where data supports it.

Primary outcomes may include current first-play bounce, funnel completion, time-to-first-meaningful-action, or a game-specific first-payoff rate. Choose one primary outcome before implementation. Guardrails include crashes/load time, tutorial exits, confused feedback, D1 return, and accessibility regressions.

## Test protocol

Use novice testers where possible (ideally several people unfamiliar with the game). Do not describe a small usability sample as population evidence. Test:
- Fresh player / clean profile.
- Returning player with tutorial already completed.
- Player who skips or closes the guide.
- Respawn, death, disconnect, and rejoin.
- Touch/gamepad/keyboard paths as relevant.
- Slow loading and missing/late assets.
- Multiplayer interaction if the first loop depends on others.

## Implementation constraints

Route code through the integrated builder and relevant progression/UI/gameplay skills. Inspect current tutorial/data architecture; no competing profile or DataStore. Keep changes additive and reversible. Server owns rewards and progression; client prompts only present instructions. Get approval for broad replacement or live data migration.

## Deliverable

Provide a first-session journey map, observed friction points with evidence labels, one prioritized change brief, analytics event plan, acceptance tests, rollback, and explicit unknowns.
