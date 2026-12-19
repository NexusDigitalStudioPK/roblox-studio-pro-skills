# Unified Roblox Growth + Studio Builder Architecture

This repository is the single source of truth for game improvement strategy and hands-on Roblox Studio implementation.

## Agent routing

`roblox-growth-intelligence-agent` discovers and diagnoses player problems using current official evidence, public experience research, owner-provided analytics and structured experiments.

`roblox-game-builder` takes an explicitly authorized implementation request, inspects the actual Studio place, translates the selected fix into exact instance paths and edits, routes to specialists, playtests and reports proof.

Specialists provide focused execution:

- `roblox-gameplay-systems`: round lifecycle, territory, combat, matchmaking, scoring and reward events.
- `roblox-progression-builder`: first-session payoff, goals, economy, quests, mastery and persistence.
- `roblox-cartoon-ui`: HUD, menus, shops, inventory and quest UI.
- `roblox-custom-vfx`: validated event feedback and transient effects.
- `roblox-detailed-modeling`: props, skins, structures and models.
- `roblox-blender-creature`: reference-image creature/pet/organic prop generation, Blender cleanup and calibrated Studio export.
- `roblox-game-polish`: holistic presentation, game-feel critique and coordinated finishing passes across specialists.
- `roblox-animation-rig`: rigs, animation and cutscenes.
- `roblox-quality-audit`: environment and quality audits.

## Required end-to-end loop

Research → evidence ledger → bottleneck → ranked implementation brief → actual Studio inspection → scoped change → playtest/repair → saved checkpoint → measurement plan → experiment review.

Never claim a recommendation is implemented until the live Studio project was changed and the behavior was observed. Never claim growth impact without valid measured data.

## Packaging and license scope

The growth implementation, docs, templates, tools and tests are contained in `roblox-growth-intelligence-agent/`. Its nested MIT license applies to that subtree. Builder assets and the action contract remain in the repository root.