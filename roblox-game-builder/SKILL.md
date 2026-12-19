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
| Full-experience presentation, game-feel polish or structured player-facing critique | `../roblox-game-polish/SKILL.md` |
| Turn a reference image into a creature, pet, mascot or organic prop using the local Blender pipeline | `../roblox-blender-creature/SKILL.md` (combine with detailed modeling for Studio integration) |
| Full-place audit, map polish, lighting, geometry/material cleanup | `../roblox-quality-audit/SKILL.md` |
| Build a weapon, prop, building, pet, vehicle, skin, or detailed mesh | `../roblox-detailed-modeling/SKILL.md` |
| HUD, shop, inventory, quest panel, settings, menus, interaction UI | `../roblox-cartoon-ui/SKILL.md` |
| Combat telegraphs, impacts, auras, hatch effects, trails, reward VFX | `../roblox-custom-vfx/SKILL.md` |
| Character/prop rigging, animation, retargeting, scripted cutscenes | `../roblox-animation-rig/SKILL.md` |
| Character abilities, melee combos, sword skills, dashes, projectiles, cooldowns, hitboxes | `../roblox-character-abilities/SKILL.md` (combine with gameplay, animation, VFX and UI specialists) |
| Core loop, onboarding, rewards, economy, upgrades, quests, mastery, rebirth | `../roblox-progression-builder/SKILL.md` |
| Rounds, territory capture, combat, matchmaking, score, reward events | `../roblox-gameplay-systems/SKILL.md` |
| Game concept, discovery, retention, analytics, monetization diagnosis | `../roblox-growth-intelligence-agent/SKILL.md` |

Do not load every skill for every request. If a change spans multiple domains, identify dependencies and execute in order (for example: inspect combat/character state → implement server-authoritative ability and hit resolution → add animation → add client-only VFX → wire input/UI → playtest).

## Mandatory workflow

1. Read the user's requested outcome and constraints. Preserve existing names, game fantasy, architecture, budget, and style unless asked to change them.
2. Use the official Studio MCP to discover the live place and correct `studio_id`. Verify that the target place is correct.
3. Inspect the actual DataModel, existing scripts, remote interfaces, attributes, tags, UI, saving, and relevant runtime behavior. Do not assume a model's or script's name.
4. Capture a baseline and create a save/version checkpoint for substantial edits.
5. Produce an implementation map with exact instance paths and a small ordered change list. For normal scoped implementation requests, continue into edits; do not stop at the plan.
6. Apply the change through existing architecture. Read and adapt the template scripts; do not execute example code blindly.
7. Create required ModuleScripts/LocalScripts through the correct script-editing API. Never write to `Script.Source` from ordinary runtime Luau; use the Studio script editor/MCP editing tool.
8. Run source validation and inspect the resulting hierarchy for duplicates and broken `WaitForChild`/require paths.
9. Playtest the actual feature. Check normal, failure, rejoin, mobile, and exploit-related cases where relevant. Capture evidence and inspect console output.
10. Fix observed issues for up to three focused passes. Stop at a clear blocker if the remaining fix requires a capability or approval that is absent.
11. Save the place version. Do not publish unless explicitly asked.

## Action hierarchy

For edits to script contents, prefer `multi_edit` or the active Studio script-editing tool. For safe runtime inspection, use `execute_luau` with Edit/Client/Server context as appropriate. Use `insert_asset` or generation tools only after checking availability, price/limits, asset provenance, and the user's $0 budget. Do not call paid or unknown-cost features.

For asset/model/UI edits, create a named container/folder if appropriate and reuse current patterns. Never delete a whole existing screen, folder, model, or script merely to make room for the new feature. Use additive or reversible changes and request approval for broad replacements.

## Optional Growth Intelligence dependency

The game builder works standalone for inspecting, building, fixing and testing a Roblox experience. The growth-intelligence skill is an optional companion for deeper discovery research, competitor analysis, retention analytics and experiment design. This repository includes that companion, so no second GitHub repository is required when installing the complete pack.

When the growth skill is installed and the task needs research or a strategy decision, consult `../roblox-growth-intelligence-agent/SKILL.md`, its runbook and the relevant playbook. If it is not installed, do not block ordinary implementation: use verified in-game evidence, owner-provided analytics and current official Roblox documentation, and label unavailable research UNKNOWN. Do not pretend the growth companion ran.

Convert every available growth recommendation into an implementation handoff:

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

Report what was actually changed and tested. A code edit is not a successful implementation until the feature runs in Studio and the intended behavior is observed. If Studio cannot be accessed, state that the repository skill/code work is complete but live-game implementation remains blocked.
