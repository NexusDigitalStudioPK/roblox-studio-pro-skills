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
| Start a new game from an idea using a complete AI-assisted production pipeline; establish project context, brief, greybox milestones, QA and release gates | `../roblox-ai-game-development/SKILL.md` (then continue implementation through this builder) |
| Full-experience presentation, game-feel polish, or structured player-facing critique | `../roblox-game-polish/SKILL.md` |
| Full-place audit, map polish, lighting, geometry/material cleanup | `../roblox-quality-fiver/SKILL.md` |
| Turn a reference image into a creature, pet, mascot, or organic prop using the local Blender pipeline | `../roblox-blender-creature/SKILL.md` (combine with detailed modeling for Studio integration) |
| Build a weapon, prop, building, pet, vehicle, skin, or detailed mesh | `../roblox-detailed-modeling/SKILL.md` |
| HUD, shop, inventory, quest panel, settings, menus, interaction UI | `../roblox-cartoon-ui/SKILL.md` |
| AI-generated anime 2D/2.5D VFX, sprite sheets, flipbooks, slash/impact/aura artwork and effect assembly | `../roblox-ai-anime-vfx/SKILL.md` (combine with custom VFX for gameplay authority and SFX) |
| Boss kill feels weak; final-hit feedback, boss death choreography, camera/audio payoff and co-op reward handoff | `../roblox-boss-defeat-game-feel/SKILL.md` (combine with gameplay, animation, VFX, audio and camera specialists) |\n| Loot chest opening, Blender split lid/base, hinge, staged reward reveal and secure loot grant | `../roblox-chest-reward-reveal/SKILL.md` (combine with modeling, animation, VFX, inventory and persistence specialists) |\n| Combat telegraphs, impacts, auras, hatch effects, trails, reward VFX | `../roblox-custom-vfx/SKILL.md` |
| Character/prop rigging, animation, retargeting, scripted cutscenes | `../roblox-animation-rig/SKILL.md` |
| Character abilities, melee combos, sword skills, dashes, projectiles, cooldowns, hitboxes | `../roblox-character-abilities/SKILL.md` (combine with gameplay, animation, VFX and UI specialists) |
| Core loop, onboarding, rewards, economy, upgrades, quests, mastery, rebirth | `../roblox-progression-builder/SKILL.md` |
| Rounds, territory capture, combat, matchmaking, score, reward events | `../roblox-gameplay-systems/SKILL.md` |
| Cross-server queues, parties, reservations, teleport recovery | `../roblox-matchmaking/SKILL.md` (combine with gameplay systems) |
| Player profiles, save failures, session locks, schema migrations | `../roblox-data-persistence/SKILL.md` |
| Chat, player-authored signs/names, communication permissions or moderation | `../roblox-player-communications/SKILL.md` |
| UI/game text translation, locale behavior, translated dynamic strings | `../roblox-localization/SKILL.md` |
| Remotes, exploit attempts, rate limits, hit validation, client trust | `../roblox-networking-security/SKILL.md` |
| Input bindings, gamepad/touch parity, rebinding, deadzones | `../roblox-input-systems/SKILL.md` |
| Low FPS, stutter, memory growth, mobile budgets | `../roblox-performance-optimization/SKILL.md` |
| Test plans, regression checks, multiplayer/device QA | `../roblox-testing-qa/SKILL.md` |
| Release, publish, store page, products/passes, rollback | `../roblox-publishing-release/SKILL.md` |
| Camera follow/orbit/first-person/cutscenes | `../roblox-camera-systems/SKILL.md` |
| Physics, constraints, collision groups or tunnelling | `../roblox-physics-tuning/SKILL.md` |
| Sound, music, ducking or audio buses | `../roblox-audio-design/SKILL.md` |
| NPC patrol/chase/flee or state machine AI | `../roblox-npc-ai/SKILL.md` and `../roblox-pathfinding/SKILL.md` |
| Large worlds, Terrain or streaming | `../roblox-terrain-world/SKILL.md` or `../roblox-streaming-world/SKILL.md` |
| Procedural maps, seeds or generated loot | `../roblox-procedural-generation/SKILL.md` |
| Funnel/telemetry schema | `../roblox-analytics-instrumentation/SKILL.md` |
| Purchases, GamePasses or receipts | `../roblox-monetization-systems/SKILL.md` |
| Marketplace/UGC assets | `../roblox-marketplace-ugc/SKILL.md` |
| Reports, blocks or moderation UI | `../roblox-moderation-tools/SKILL.md` |
| Staff/admin commands | `../roblox-admin-systems/SKILL.md` |
| Inventory, equipment or player trading | `../roblox-inventory-trading/SKILL.md` |
| Crafting or material recipes | `../roblox-crafting-systems/SKILL.md` |
| Vehicles or network-owned assemblies | `../roblox-vehicle-systems/SKILL.md` |
| Pets or cosmetic followers | `../roblox-pet-systems/SKILL.md` |
| Tycoon loops or droppers | `../roblox-tycoon-systems/SKILL.md` |
| Obstacles, checkpoints or obbies | `../roblox-obby-systems/SKILL.md` |
| Fishing or catch rarity | `../roblox-fishing-systems/SKILL.md` |
| Tower defense waves/towers | `../roblox-tower-defense/SKILL.md` |
| Runs, permadeath or meta progression | `../roblox-roguelike-systems/SKILL.md` |
| Clans, parties or social presence | `../roblox-social-communities/SKILL.md` |
| Store copy/title/metadata | `../roblox-store-page/SKILL.md` |
| Icon/thumbnail composition | `../roblox-thumbnail-art/SKILL.md` |
| Accessibility audit | `../roblox-accessibility/SKILL.md` |
| Mobile/touch optimization | `../roblox-mobile-optimization/SKILL.md` |
| Live events, flags or rollback | `../roblox-liveops/SKILL.md` |
| Economy exploitation/inflation | `../roblox-economy-security/SKILL.md` |
| AI/player content safety | `../roblox-content-safety/SKILL.md` |
| Competitive integrity/anti-cheat | `../roblox-competitive-anti-cheat/SKILL.md` |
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

## Working with the Growth Intelligence Agent

When the task requires growth research or a strategy decision, consult the integrated `../roblox-growth-intelligence-agent/SKILL.md`, mandatory runbook, and relevant progression/concept playbook. Convert every recommendation into an implementation handoff:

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
## Acceptance checks

- Implementation requests do not stop at advice when the required Studio tools are available.
- The target `studio_id` and place are confirmed before any Studio edit.
- The smallest reversible change is made, and unrelated systems stay untouched.
- The change is playtested, and defects are repaired or reported as blockers.
- The completion report separates saved checkpoints from published changes.

## Peer skills

- `../roblox-ai-game-development/SKILL.md` — routed specialist dependency.
- `../roblox-gameplay-systems/SKILL.md` — routed specialist dependency.
- `../roblox-game-polish/SKILL.md` — routed specialist dependency.
- `../roblox-testing-qa/SKILL.md` — routed specialist dependency.

## Starter templates

- `../AGENT_EXECUTION_CONTRACT.md` — required execution, safety and completion contract.

## Sources

- Roblox Studio documentation: https://create.roblox.com/docs/studio
- Roblox Studio MCP documentation: https://create.roblox.com/docs/studio/mcp
- Roblox scripting documentation: https://create.roblox.com/docs/scripting
