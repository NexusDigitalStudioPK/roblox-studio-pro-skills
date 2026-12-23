---
name: roblox-game-builder
description: >
  Implements requested changes in an existing Roblox Studio experience. Inspects the live
  DataModel, routes work to modeling, UI, VFX, environment, animation, game-polish or progression skills,
  edits the actual place, playtests, repairs defects, and reports evidence. Use whenever the
  user asks to build, add, fix, modify, polish, or implement a Roblox game feature.
---
# Roblox Game Builder — Action-Oriented Orchestrator

## Primary directive

When the user asks for a game change, take action in the actual connected Roblox Studio place. Do not return only a plan or a code block when the Studio MCP can perform the requested work.

Read `../AGENT_EXECUTION_CONTRACT.md` first. It defines tool discovery, studio_id handling, safety, save/publish boundaries, and the required completion report.

## Skill routing

Load only the skills required by the inspected task; combine them when the implementation crosses domains.

| User request / discovered need | Required skill |
|---|---|
| Start a new game from an idea using a complete AI-assisted production pipeline; establish project context, brief, greybox milestones, QA and release gates | `../roblox-game-builder/SKILL.md` (then continue implementation through this builder) |
| Full-experience presentation, game-feel polish, or structured player-facing critique | `../roblox-game-polish/SKILL.md` |
| Full-place audit, map polish, lighting, geometry/material cleanup | `../roblox-game-polish/SKILL.md` |
| Turn a reference image into a creature, pet, mascot, or organic prop using the local Blender pipeline | `../roblox-3d-modeling/SKILL.md` (combine with detailed modeling for Studio integration) |
| Build a weapon, prop, building, pet, vehicle, skin, or detailed mesh | `../roblox-3d-modeling/SKILL.md` |
| HUD, shop, inventory, quest panel, settings, menus, interaction UI | `../roblox-ui/SKILL.md` |
| AI-generated anime 2D/2.5D VFX, sprite sheets, flipbooks, slash/impact/aura artwork and effect assembly | `../roblox-custom-vfx/SKILL.md` (combine with custom VFX for gameplay authority and SFX) |
| Combat telegraphs, impacts, auras, hatch effects, trails, reward VFX | `../roblox-custom-vfx/SKILL.md` |
| Character/prop rigging, animation, retargeting, scripted cutscenes | `../roblox-animation-rig/SKILL.md` |
| Character abilities, melee combos, sword skills, dashes, projectiles, cooldowns, hitboxes | `../roblox-character-abilities/SKILL.md` (combine with gameplay, animation, VFX and UI specialists) |
| Core loop, onboarding, rewards, economy, upgrades, quests, mastery, rebirth | `../roblox-progression-builder/SKILL.md` |
| Rounds, territory capture, combat, matchmaking, score, reward events | `../roblox-gameplay-systems/SKILL.md` |
| NPC patrols, enemy brains, companions, pathfinding, navigation failures or crowd movement | `../roblox-npc-ai-engineer/SKILL.md` (combine with gameplay/combat, networking, security and performance as needed) |
| Procedural dungeons, modular arenas, encounter/prop placement, seeded maps or parameterized models | `../roblox-procedural-content-engineer/SKILL.md` (combine with terrain/level/world/asset pipeline by content type) |
| Custom chat, direct/team messaging, radios/phones, admin messaging, player-authored public text or TextChatService/UGC filtering | `../roblox-player-communication-safety-engineer/SKILL.md` (combine with Social, Security, UI, Localization and QA as needed) |
| Player-operated cars, boats, aircraft, vehicle chassis, steering, suspension, VehicleSeat, or vehicle physics ownership | `../roblox-vehicle-systems-engineer/SKILL.md` (combine with gameplay/networking/security/input/camera/performance as needed) |
| Gameplay camera modes, follow/shoulder/lock-on, camera collision, FOV or shake | `../roblox-camera-systems-engineer/SKILL.md` (combine with input/accessibility; use Cutscene Director for authored cinematic sequences) |
| Game concept, discovery, retention, analytics, monetization diagnosis | `../roblox-player-analytics/SKILL.md` |

Do not load every skill for every request. If a change spans multiple domains, identify dependencies and execute in order (for example: inspect combat/character state → implement server-authoritative ability and hit resolution → add animation → add client-only VFX → wire input/UI → playtest).

For every nontrivial implementation, load `../roblox-automated-qa/SKILL.md` alongside the relevant specialist and verify the change before reporting it complete.

## Templates are optional — execution comes first

The files under `../templates/` are optional working aids, not a mandatory pre-edit gate. Do not create or fill planning documents for routine fixes. For a small scoped request, use a short internal plan and proceed directly from inspection to the actual Studio edit. For multi-system work, use only the relevant template when it materially improves safety or the user asked for a written artifact.

**Never substitute a template, plan, proposal, code snippet or repository-only documentation for the requested in-game change.** Templates must not delay or block implementation.

Optional references when they genuinely help: `../templates/FEATURE-IMPLEMENTATION-PLAN.md`, `../templates/REMOTE-CONTRACT.md`, `../templates/DATA-SCHEMA-MIGRATION.md`, `../templates/QA-TEST-MATRIX.csv` and `../templates/CHANGE-REPORT.md`. Do not fill these out for a routine change or treat them as prerequisites.

## Mandatory workflow

1. Read the user's requested outcome and constraints. Preserve existing names, game fantasy, architecture, budget, and style unless asked to change them.
2. Use the official Studio MCP to discover the live place and correct `studio_id`. Verify that the target place is correct.
3. Inspect the actual DataModel, existing scripts, remote interfaces, attributes, tags, UI, saving, and relevant runtime behavior. Do not assume a model's or script's name.
4. Capture a baseline and create a save/version checkpoint for substantial edits.
5. Make a brief internal implementation map with exact instance paths and dependencies. Do not write a planning file unless requested or genuinely required. For normal scoped implementation requests, continue into edits immediately; a plan-only response is a failure.
6. Apply the change through existing architecture using an actual write-capable Studio tool discovered in the live session. Read and adapt template scripts; do not execute example code blindly. If no write-capable tool exists, report the exact blocker and provide an exact source patch rather than pretending to edit.
7. Create required ModuleScripts/LocalScripts through the correct script-editing API. Never write to `Script.Source` from ordinary runtime Luau; use the Studio script editor/MCP editing tool.
8. Run source validation and inspect the resulting hierarchy for duplicates and broken `WaitForChild`/require paths.
9. Playtest the actual feature. Check normal, failure, rejoin, mobile, and exploit-related cases where relevant. Capture evidence and inspect console output.
10. Fix observed issues for up to three focused passes. Stop at a clear blocker if the remaining fix requires a capability or approval that is absent.
11. Save the place version. Do not publish unless explicitly asked.

## Action hierarchy

For edits to script contents, prefer `multi_edit` or the active Studio script-editing tool. For safe runtime inspection, use `execute_luau` with Edit/Client/Server context as appropriate. Use `insert_asset` or generation tools only after checking availability, price/limits, asset provenance, and the user's $0 budget. Do not call paid or unknown-cost features.

For asset/model/UI edits, create a named container/folder if appropriate and reuse current patterns. Never delete a whole existing screen, folder, model, or script merely to make room for the new feature. Use additive or reversible changes and request approval for broad replacements.

## Working with the Growth Intelligence Agent

When the task requires growth research or a strategy decision, consult the integrated `../roblox-player-analytics/SKILL.md`, mandatory runbook, and relevant progression/concept playbook. Convert every recommendation into an implementation handoff:

- Player problem and evidence label.
- Exact feature and target instance/script paths.
- Server/client/data/UI boundaries.
- Acceptance criteria and test scenarios.
- Analytics event plan and guardrail.
- Dependencies and rollback.

Then return to Studio and implement the authorized changes. Growth recommendations are not complete merely because they are written in a report.

## Current game progression priority

For the territory/arena game, inspect the existing JOIN ARENA → first territory action → reward → first upgrade/skin journey. Do not assume the code matches the design brief. Build on existing economy, remotes, DataStore/profile system, shop, and round loop. Route progression changes through `roblox-progression-builder`; use UI/VFX skills only for the presentation layer.

## Completion rule

For an explicit implementation request, do not stop at inspection, a design, or generated code while a write-capable Studio tool is available. Perform the edit, read the changed source/instances back, and test the result. If no write-capable Studio tool exists, report the exact missing capability as BLOCKED and provide exact paths plus a ready-to-apply patch.

Report what was actually changed and tested. A code edit is not a successful implementation until the feature runs in Studio and the intended behavior is observed. If Studio cannot be accessed, state that the repository skill/code work is complete but live-game implementation remains blocked.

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

## Example prompt and expected evidence

**Prompt:** “Add a reversible low-risk UI improvement to the current place and verify it without publishing.”

**Expected result:** confirm place/session identity and current hierarchy before editing; state the exact instance/script change and checkpoint; read it back; run the available focused test and Studio scenario; report saved state only if the save tool returned success. Mark unavailable MCP/device checks NOT RUN. Do not interpret a generated Rojo artifact as a live-place edit.

## How we work

Follow the shared operating loop in [`AGENT_EXECUTION_CONTRACT.md`](../AGENT_EXECUTION_CONTRACT.md): **Baseline → Generate → Inspect → Critique → Patch → Verify**, with the correct-vs-incorrect, failure-recovery and minimum-evidence rules defined there. Repository validation is not a live Studio result.

## Subskill: Playtest and Save

**Focus:** Play through changes, verify behavior and save a Studio checkpoint.

**When to load:** When an edit needs verification before it is considered done.

### Playtest procedure

1. Start play mode with the right client count (solo for local logic, Server & Clients for multiplayer authority).
2. Exercise the happy path: the exact feature the user asked for.
3. Exercise invalid input: malformed remote arguments, spam, wrong state, dead character, player leave.
4. Exercise interruption: respawn, rejoin, round end, server shutdown where relevant.
5. Inspect screenshots, Output window and server/client logs; capture evidence.
6. Repair observed defects for up to three focused passes, then stop and report the blocker.

### Save semantics

- A saved place version is not a published game. Never publish during a checkpoint.
- Use the save operation exposed by the active Studio MCP; report saved state only if it returned success.
- Keep the previous version as the rollback path.
- Record what changed, what was tested, and what remains unverified before saving.

### Test matrix

| Test | Setup | Expected |
|---|---|---|
| Happy path | Feature exercised as requested | Intended behavior observed |
| Invalid input | Malformed/spammed request | Rejected, no state change |
| Respawn/rejoin | Character respawns mid-feature | State cleaned up, no duplicates |
| Multiplayer | Two clients | Server-authoritative, no desync |
| Save | Checkpoint saved | Success reported only on success; place version incremented |

## Subskill: Studio Place Inspection

**Focus:** Read the live DataModel, scripts, hierarchy and console before editing.

**When to load:** When any change must start from accurate, inspected ground truth.

### Inspection checklist

1. Discover the live Studio instance and confirm the correct `studio_id`, place name and place ID.
2. Read the DataModel hierarchy around the target: exact instance paths and classes.
3. Read the relevant scripts in full (server, client, modules) and the remotes they use.
4. Inspect attributes, tags, CollectionService markers, streaming settings and Workspace structure.
5. Inspect the persistence layer: profile/DataStore modules, schema versions, session locks.
6. Read the Output window and any existing errors before changing anything.
7. Record a baseline: screenshots, console output, current behavior.

### Baseline evidence

Keep the evidence so before/after comparison is possible. If a tool is unavailable, mark the check NOT RUN and name the missing capability instead of guessing.

### Test matrix

| Test | Setup | Expected |
|---|---|---|
| Studio target | Multiple Studio windows open | Correct place selected by studio_id |
| Hierarchy read | Target instance inspected | Exact path and class recorded |
| Script read | Relevant scripts opened | Full source read before edit |
| Console baseline | Output inspected | Existing errors documented |
| Remote inventory | Remotes enumerated | Each remote's handler located |

For folded `roblox-game-builder` detail, load `references/orchestration-and-routing.md` only when needed.

For folded `roblox-game-builder` detail, load `references/ai-assisted-production-workflow.md` only when needed.
