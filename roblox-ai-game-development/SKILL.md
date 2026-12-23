---
name: roblox-ai-game-development
description: >
  Plans and builds Roblox experiences with an AI-assisted, milestone-driven workflow:
  select and configure the agent, establish project context, write a strong game brief,
  organize files, create concept references, connect approved tools, greybox the core
  loop, inspect and test every change, checkpoint versions, publish only with approval,
  and iterate from evidence. Use when starting a Roblox game with AI or restructuring
  an AI-assisted game-development workflow.
---

# Roblox AI Game Development — 12-Stage Production Skill

## Mission

Turn an idea into a playable, testable, safely published Roblox experience through a repeatable AI-assisted workflow. The agent is an implementation partner, not an unchecked code generator: it must inspect the actual project, make scoped changes, test them, preserve data, and report evidence.

This skill adapts the 12-stage workflow in YorusDevs' public tutorial, [FULL AI GUIDE to make a ROBLOX game or ANY GAME (no experience needed)](https://youtu.be/1ooI4ouMFbs), into an original Roblox Studio execution playbook. The source's chapter sequence is preserved; implementation details below are repository-specific engineering guidance, not claims that the creator used these exact scripts or settings.

**Default budget: $0 / 0 Robux.** Do not use paid AI plans, plugins, assets, API credits, hosted services, ads, or external generation endpoints. If a tool has unclear cost, mark it UNKNOWN and do not depend on it.

## Non-negotiable rules

1. Read `../AGENT_EXECUTION_CONTRACT.md` before editing a live place.
2. For implementation, use `../roblox-game-builder/SKILL.md` as the execution orchestrator. Do not create a competing builder pipeline.
3. Preserve the existing game's identity, architecture, player data, remotes, profile/DataStore system, and working features.
4. Do not fabricate code execution, test results, API behavior, metrics, or assets.
5. Never put secrets, API keys, access tokens, or private credentials in Luau, ReplicatedStorage, client code, Git, screenshots, or prompts sent to untrusted services.
6. Never publish, spend Robux/money, migrate/reset live data, or make broad destructive edits without the approval required by the execution contract.
7. Build the smallest playable core loop before detailed art, VFX, monetization, or content volume.
8. Server-authoritative validation is mandatory for currency, damage, inventory, rewards, purchases, progression, and other valuable state.
9. Use original concepts and properly licensed assets. A reference Reel is inspiration, not permission to copy protected art, code, audio, branding, or a creator's proprietary assets.
10. No guarantee of virality, Home placement, retention, CCU, revenue, or a particular launch outcome.

## When to load this skill

- Starting a new Roblox experience with an AI agent.
- Turning a rough idea into a structured, buildable game brief.
- Setting up an AI coding workflow for Roblox Studio.
- Reworking a chaotic AI-generated project into a maintainable structure.
- Establishing a repeatable build → test → checkpoint → iterate process.

For an existing feature request, start with `../roblox-game-builder/SKILL.md` and load this skill only if the user also needs the end-to-end production workflow.

## The 12-stage workflow

### Stage 1 — Pick the AI and verify its capabilities

Choose from tools the user already has access to. Prefer the connected ChatGPT/Claude-style agent and official Roblox Studio MCP when available. Do not assume an agent can see the place, run Studio, edit files, browse documentation, or execute Luau merely because it can write code.

Before work, verify:
- Which agent/model is actually available.
- Whether it can read the repository and attached files.
- Whether Roblox Studio MCP is connected and which operations are exposed.
- Whether it can inspect scripts, hierarchy, output/console, screenshots, and play mode.
- Whether any external tool has a fee, usage cap, or credential requirement.

If Studio MCP is absent, continue with repository-level planning and source files, but label live-place implementation and playtesting BLOCKED. Never claim an in-Studio edit happened.

### Stage 2 — Give the AI usable project context

The agent must read the relevant project files before suggesting edits:
- `AGENT_EXECUTION_CONTRACT.md`
- Existing builder and specialist skills.
- README, architecture notes, folder tree, and project-specific instructions.
- Relevant scripts, remotes, UI, assets, attributes, tags, and persistence code in the live place.

Start from `../templates/PROJECT-BRIEF.md` and `../templates/CORE-LOOP.md`; keep them concise and update them from verified project evidence. Create or maintain a concise project brief containing:
- Game name, genre, fantasy, target audience, and platform/device targets.
- One-sentence player promise and primary differentiator.
- Core loop, session length target, progression, and social structure.
- Current implementation status and known bugs.
- Art direction, accessibility needs, and performance constraints.
- Budget, tools already installed, and explicit exclusions.

Separate FACT, OBSERVATION, HYPOTHESIS, and UNKNOWN. Do not make the user repeat details already present in the project or conversation.

### Stage 3 — Write the game prompt as a production brief

Do not ask an AI to "make a full Roblox game" in one unbounded instruction. First produce a brief with:

1. Player fantasy and audience.
2. Core loop in player actions, not feature labels.
3. First-session path and first meaningful win.
4. Three to five differentiators that can be demonstrated in play.
5. Progression, rewards, economy sinks/sources, and fair monetization boundaries.
6. Multiplayer/social requirements and server authority.
7. Required screens, world spaces, assets, audio, and accessibility.
8. Performance/device constraints.
9. MVP scope, explicit non-goals, milestones, and acceptance tests.
10. Budget and approval gates.

Use `../templates/FEATURE-IMPLEMENTATION-PLAN.md` for each implementation milestone and `../templates/RELEASE-READINESS.md` before a release review.

Use this prompt scaffold:

> You are the implementation agent for my existing Roblox experience. First inspect the actual place, repository, scripts, data layer, UI, remotes, assets, and current behavior. Do not assume names or replace systems. Convert this brief into a small milestone plan with exact instance/file paths, dependencies, acceptance criteria, test cases, risks, and rollback. Implement only the first approved milestone, using the existing architecture. Keep server authority for valuable state. Use only tools/assets/services within the stated budget. Validate the source, playtest in Studio, inspect output, repair observed defects, save a checkpoint, and report exactly what changed and what remains unverified. Do not publish without explicit approval.

The brief is a starting contract, not permission to skip inspection or approval.

### Stage 4 — Organize the project before generating content

Inspect the existing hierarchy and repository first. Preserve established conventions. For a new project, propose a clear, minimal structure rather than generating dozens of empty folders.

Typical responsibilities (adapt only after inspecting the actual project):
- `ReplicatedStorage`: shared modules, approved remotes, shared configuration and client-visible assets.
- `ServerScriptService`: server-only gameplay, validation, persistence adapters and services.
- `ServerStorage`: server-only templates and assets.
- `StarterPlayer`: client controllers and input/presentation code.
- `StarterGui`: player-facing interface.
- `Workspace`: placed world and runtime objects, not a dumping ground for source code.
- Repository: documentation, source templates, tests, art references and version history.

Define naming, module boundaries, dependency direction, remote contracts, configuration ownership, and where each system lives. Avoid giant monolithic scripts, duplicate services, circular requires, magic values, and unnecessary abstractions. Do not reorganize a working project wholesale just to match this example.

### Stage 5 — Create concept art and visual direction

Translate the brief into a compact visual bible:
- Silhouette and shape language.
- Palette, materials, lighting mood, environment landmarks.
- Character, enemy, prop, UI and icon direction.
- Camera framing and readability at mobile scale.
- VFX/audio principles and accessibility alternatives.

Use sketches, text descriptions, simple blockouts, or existing free local tools. Keep references separate from production assets. Track source, creator, license, and whether an asset is original, user-supplied, Roblox-provided, or third-party. Do not assume an AI-generated image is automatically a usable 3D model or a Roblox-ready asset.

Do not spend time polishing concept art before the core loop has passed a greybox test.

### Stage 6 — Configure APIs, keys, and integrations safely

List every required integration and classify it:
- Built-in Roblox service or Studio capability.
- Official connected MCP/tool.
- Local software already installed.
- Optional external service (normally excluded under the $0 rule).

For each integration, record purpose, required permissions, cost, data sent, failure mode, and whether it is actually available. Use least privilege. Store secrets only in an appropriate secret manager or server-side environment; never in client-visible code or the repository. Rotate any key accidentally exposed.

Do not invent API endpoints, tool names, permissions, or environment variable names. Verify current official documentation before implementing integrations. If the integration is not required for the MVP, defer it.

### Stage 7 — Connect the programs and verify the toolchain

Connect only the tools needed for the next milestone:
- Roblox Studio MCP for inspecting/editing/testing the live place.
- GitHub or local version control for source/checkpoints.
- Blender or other local tools only when needed and already available.
- Existing asset pipeline and approved free tools.

Discover the actual tool schemas at runtime; never guess tool names or parameters. Verify the correct Studio instance, place name and place ID before every work session. Confirm that a test edit can be read back. Keep a fallback path if an integration disconnects.

Do not install a new tool, download large model weights, sign up for a paid service, or grant broad permissions without explicit approval.

### Stage 8 — Greybox the core loop first

Build the smallest playable version with simple Parts, primitive geometry, placeholder UI and temporary sounds. Do not begin with high-detail meshes or a large map.

The greybox must prove:
- The player understands the first objective.
- The primary action is responsive and repeatable.
- Success/failure is clear.
- Rewards and progression are understandable.
- The loop can be repeated without softlocks or exploits.
- Multiplayer interactions behave correctly if multiplayer is core.

Use a short first-session test:
1. Spawn safely.
2. Understand the objective without verbal coaching.
3. Perform the core action.
4. Receive clear feedback and a legitimate reward.
5. Reach the first meaningful upgrade/unlock.
6. Understand what to do next.

Instrument only meaningful events with consistent names and no sensitive player data. Define a primary metric and guardrails before claiming a design improvement. If the loop is not fun or understandable, revise the design before adding content.

### Stage 9 — Check the AI's work continuously

Treat every generated change as untrusted until inspected. For each milestone:
1. Read the diff and all changed source.
2. Check exact instance paths, duplicate scripts/remotes, require paths, and event signatures.
3. Validate types, nil handling, boundaries, state transitions and cleanup.
4. Check client/server trust boundaries and rate limits.
5. Verify DataStore/profile compatibility and idempotency.
6. Run source/static checks available in the repository.
7. Playtest the actual place and inspect screenshots plus server/client console output.
8. Exercise failure, rejoin, multiplayer, mobile and exploit-related paths where relevant.
9. Repair observed defects in focused passes; do not mask errors or silence warnings without cause.

A successful code write is not a successful feature. Record which tests were run and which could not be run.

### Stage 10 — Save versions and maintain rollback

Use Git commits/branches and Roblox place versions as separate safeguards. Before a substantial change:
- Record the starting commit/place version.
- Save a checkpoint.
- Keep the change small and reviewable.
- Note changed files/instances and any data schema implications.
- Preserve a rollback path.

Never overwrite the only copy of user work. Never use a destructive migration as a test. Do not rely on an uncommitted Studio state as a backup. Do not publish as part of a checkpoint.

### Stage 11 — Publish safely

Publishing is a separate, approval-gated action. Before asking for approval, provide:
- Exact target experience/place and destination.
- Changes included and known limitations.
- Validation and playtest evidence.
- Data/persistence and monetization impact.
- Any required configuration or permissions.
- Rollback plan.

Do not publish, release, change live products/prices, or migrate production data without explicit user approval. If approval is absent, save the place version and stop before publishing. Never claim a game is live unless the publishing operation actually succeeded.

### Stage 12 — Level up from evidence

After the MVP works:
- Review actual player behavior and available Creator Analytics.
- Identify the largest evidenced friction point.
- Prioritize one change by impact, confidence, effort and risk.
- Route implementation to the existing specialist skills.
- Run a controlled before/after comparison with appropriate cohorts and guardrails.
- Expand content only when the current loop is stable.

Use these existing specialists rather than duplicating them:
- Game implementation: `../roblox-game-builder/SKILL.md`
- Game planning, discovery, retention and analytics: `../roblox-growth-intelligence-agent/SKILL.md`
- Core loops, onboarding and progression: `../roblox-progression-builder/SKILL.md`
- Gameplay and server systems: `../roblox-gameplay-systems/SKILL.md`
- Modeling and props: `../roblox-detailed-modeling/SKILL.md`
- UI: `../roblox-cartoon-ui/SKILL.md`
- VFX/SFX: `../roblox-custom-vfx/SKILL.md`
- Rigging and animation: `../roblox-animation-rig/SKILL.md`
- Quality/environment audit: `../roblox-quality-fiver/SKILL.md`
- Full-experience polish: `../roblox-game-polish/SKILL.md`

Do not scale scope to chase vanity metrics. Never claim improved retention, discovery, CCU or revenue without valid measured evidence.

## Required milestone output

For every milestone, return:
- **Goal:** player-facing behavior being delivered.
- **Inspected:** exact Studio place, paths, scripts, systems and baseline.
- **Plan:** smallest ordered change set and dependencies.
- **Changed:** exact files/instances and summary.
- **Validation:** source checks, hierarchy checks, and errors found/fixed.
- **Playtest:** scenarios, devices, multiplayer paths and console evidence.
- **Data safety:** persistence, economy, remotes and migration impact.
- **Checkpoint:** commit/place version and rollback path.
- **Publish state:** saved only or published with explicit approval.
- **Budget:** actual cost; must remain $0 / 0 Robux by default.
- **Unknowns/blockers:** clearly identify anything not verified.

## Source and provenance

Source inspiration: YorusDevs, “FULL AI GUIDE to make a ROBLOX game or ANY GAME (no experience needed),” public YouTube tutorial: https://youtu.be/1ooI4ouMFbs. The creator's chapter headings identify the 12-stage sequence. This skill's Roblox-specific safety, architecture, test and approval rules are original integration guidance for this repository.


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
- **Correct:** "I inspected `roblox-ai-game-development`, found the exact failing path and verified the repair with evidence."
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

## Subskill: Milestone Planning â€” roblox-ai-game-development subskill

## Parent skill
roblox-ai-game-development

## Mission
Break a game idea into tested, shippable milestones with clear acceptance gates.

## When to load
When starting a new game or vertical slice and needing a phased plan.

## Relationship to parent
This is a focused sub-specialization of **roblox-ai-game-development**. Load it only when the task falls squarely within the focus above; otherwise load the parent skill and let it route deeper.

## Closed-loop implementation loop
Follow the parent skill's six-step evidence loop: **Baseline â†’ Generate â†’ Inspect â†’ Critique â†’ Patch â†’ Verify**. Every change in this subskill must be inspected, tested and reported with exact paths and evidence.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-ai-game-development` and this `milestone-planning` focus, then verified the change with evidence."
- **Incorrect:** Making a subskill change without inspecting the parent place or recording test results.

### Failure recovery
- If Studio or a capability is unavailable, mark the change **BLOCKED** with exact paths and the missing capability.
- If the baseline is unknown, capture it instead of inventing measurements.
- After three failed repair passes, stop and report the remaining defect and next safe action.

## Execution contract
Read root `../AGENT_EXECUTION_CONTRACT.md` before any Studio mutation. Discover active tools, inspect the exact source, make scoped reversible edits, read back changes, test, save a checkpoint and report evidence. No live destructive migration, publishing or policy bypass without explicit approval.

## Server authority
Server owns damage, currency, XP, inventory, ownership, progression, rewards, trades and purchase grants. Clients request intent and render presentation; they do not decide outcomes.

## Subskill: Vertical Slice Execution â€” roblox-ai-game-development subskill

## Parent skill
roblox-ai-game-development

## Mission
Build one playable, polished slice end-to-end with core loop verified.

## When to load
When proving a game concept before full production.

## Relationship to parent
This is a focused sub-specialization of **roblox-ai-game-development**. Load it only when the task falls squarely within the focus above; otherwise load the parent skill and let it route deeper.

## Closed-loop implementation loop
Follow the parent skill's six-step evidence loop: **Baseline â†’ Generate â†’ Inspect â†’ Critique â†’ Patch â†’ Verify**. Every change in this subskill must be inspected, tested and reported with exact paths and evidence.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-ai-game-development` and this `vertical-slice-execution` focus, then verified the change with evidence."
- **Incorrect:** Making a subskill change without inspecting the parent place or recording test results.

### Failure recovery
- If Studio or a capability is unavailable, mark the change **BLOCKED** with exact paths and the missing capability.
- If the baseline is unknown, capture it instead of inventing measurements.
- After three failed repair passes, stop and report the remaining defect and next safe action.

## Execution contract
Read root `../AGENT_EXECUTION_CONTRACT.md` before any Studio mutation. Discover active tools, inspect the exact source, make scoped reversible edits, read back changes, test, save a checkpoint and report evidence. No live destructive migration, publishing or policy bypass without explicit approval.

## Server authority
Server owns damage, currency, XP, inventory, ownership, progression, rewards, trades and purchase grants. Clients request intent and render presentation; they do not decide outcomes.

