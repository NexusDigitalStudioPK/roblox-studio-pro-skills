# Roblox Studio Pro — Unified Developer Brain

This pack is maintained as a single repository for an AI-assisted Roblox development team: game design, Studio implementation, gameplay systems, progression, security, analytics, optimization, art, animation, VFX/SFX, monetization, QA and live operations.

**Start with `roblox-pro-developer/SKILL.md`.** It is the single entry skill and coordinates the shared execution contract, research library and specialist skills. Existing projects are built on in place; do not replace working architecture or player data.

## Start here

- **Build, fix, improve or implement an existing experience:** `roblox-pro-developer/SKILL.md` → `roblox-game-builder/SKILL.md` → the minimum relevant specialists.
- **Create a game from an idea:** `roblox-pro-developer/SKILL.md` + `roblox-ai-game-development/SKILL.md` + builder.
- **Research why players leave or how to improve a loop:** `roblox-growth-intelligence-agent/SKILL.md` + `roblox-player-analytics/SKILL.md`; route the selected change to builder/progression/UI.
- **Read the core rules:** `AGENTS.md`, `AGENT_EXECUTION_CONTRACT.md`, `SKILL_ROUTER.md`.
- **Research papers and Roblox official docs:** `research/README.md`.

## Skills included

| Skill | Focus |
|---|---|
| `roblox-pro-developer` | Main orchestrator; whole-game reasoning and specialist routing |
| `roblox-game-builder` | Inspect, edit, verify, playtest and save the actual Studio place |
| `roblox-ai-game-development` | Milestone-driven game creation from idea to tested release |
| `roblox-growth-intelligence-agent` | Discovery, competitor research, player retention and growth diagnosis |
| `roblox-player-analytics` | Metric definitions, funnels, cohorts and experiments |
| `roblox-progression-builder` | Core loops, onboarding, quests, upgrades, mastery and economy |
| `roblox-gameplay-systems` | Combat, territory, round lifecycle, matchmaking and rewards |
| `roblox-character-abilities` | Abilities, combos, hitboxes, projectiles and cooldowns |
| `roblox-security-engineer` | Server authority, remote validation and exploit resistance |
| `roblox-automated-qa` | Functional, integration, regression, persistence and multiplayer tests |
| `roblox-performance-engineer` | Profiling, memory, replication, streaming and mobile performance |
| `roblox-monetization-engineer` | Secure optional purchases, receipts, entitlements and fairness |
| `roblox-liveops-manager` | Sustainable events, content cadence, resets and player return loops |
| `roblox-world-architect` | Maps, routes, arenas, landmarks and world readability |
| `roblox-cartoon-ui` | HUD, shops, inventory, menus, quests and responsive UI |
| `roblox-game-polish` | Overall game feel, presentation and player-facing quality |
| `roblox-quality-fiver` | Environment audit, lighting, materials and scoped map polish |
| `roblox-detailed-modeling` | Props, weapons, buildings, vehicles, pets and detailed meshes |
| `roblox-blender-creature` | Optional local creature/pet modeling pipeline |
| `roblox-animation-rig` | Rigs, animation, retargeting and cutscenes |
| `roblox-custom-vfx` | Gameplay VFX/SFX architecture, readable feedback and cleanup |
| `roblox-ai-anime-vfx` | Original 2D/2.5D anime-style artwork, spritesheets and flipbooks |
| `roblox-audio-cinematic-director` | Sound design, audio cues, camera and cinematic sequences |
| `roblox-reel-playbooks` | Turn creator techniques into original, verifiable game improvements |

## One integrated development loop

1. **Understand:** convert the user request into a concrete player outcome and identify scope, budget and approvals.
2. **Inspect:** select the correct Studio instance/place; inspect DataModel, scripts, remotes, player-data layer, UI, assets and behavior.
3. **Research:** use current Creator Hub sources for platform facts and peer-reviewed literature for general game-design hypotheses. Record source, date and limitations.
4. **Diagnose:** separate verified facts, observations, owner-provided evidence, research, hypotheses and unknowns.
5. **Prioritize:** rank player impact, evidence confidence, reach, reversibility, effort and risk.
6. **Implement:** use existing architecture and actual write-capable Studio tools. A plan or code snippet is not an edit.
7. **Verify:** read back changed paths; validate, test multiplayer/security/persistence/device cases as applicable.
8. **Playtest and repair:** inspect output and player experience, fix observed defects, capture evidence.
9. **Save and measure:** checkpoint the place; measure only well-defined metrics and guardrails.
10. **Record:** update shared memory with verified facts and report exact changes and limitations.

## Research library

Research is centralized in `research/`:
- `GAME-DESIGN-RESEARCH.md`: peer-reviewed work on motivation, feedback, onboarding, social play, procedural content and difficulty.
- `ROBLOX-PLATFORM-KNOWLEDGE.md`: official Roblox docs for MCP, Luau, security, persistence, performance, analytics, input and monetization.
- `SKILL-RESEARCH-MATRIX.md`: evidence routing for every specialist.

Papers guide hypotheses; current Roblox Creator Hub docs govern platform APIs/policies; actual playtest and correctly defined in-game data determine whether a change works. None of the papers guarantees 100 CCU, viral reach, Home recommendations, retention or revenue.

## Shared production resources

- [`templates/README.md`](templates/README.md): project brief, core loop, feature plan, remote contract, data migration, progression, asset provenance, animation/VFX/SFX cue sheets, QA/playtest, LiveOps, bug, release and change reports.
- `examples/territory-demo/`: small Rojo example showing server-authoritative remote validation; it is a teaching/demo project, not a production profile or purchase system.
- `configs/`: default game config, project-specific quality/performance config examples and zero-budget policy.
- `core/`: orchestrator, execution, memory and quality-gate protocols.
- `scripts/`: static repository validators and reviewed helper scripts.
- `tests/`: unit tests, routing evaluations and strict Luau fixtures.

## BloxBot activation

A Git checkout alone does not mean BloxBot has loaded the skills. Install the required top-level skill folders into BloxBot's configured skill root/registry, then use the compact [BloxBot persistent instructions](roblox-growth-intelligence-agent/BLOXBOT-INSTRUCTIONS.md).

For actual in-game editing, enable the official [Roblox Studio MCP](https://create.roblox.com/docs/studio/mcp) and connect BloxBot. Confirm that the active session exposes both read operations and a write-capable script/instance operation. A read-only connection cannot implement changes. Studio MCP is the execution bridge; these skills are the instructions/knowledge.

### Install all skills

Keep the folder structure intact when supported. The top-level skill folders are the 24 entries in the Skills included table above. If the agent uses a skill registry, register each folder and set the repo as their common parent so relative references work. If the client installs folders separately, configure explicit roots rather than assuming sibling paths.

## Safety and default budget

- Default development budget is **$0 / 0 Robux**. Unknown-cost tools/assets/services are not assumed free.
- Do not use paid assets/plugins, subscriptions, cloud credits, ads or external generators unless the owner changes the budget and approves.
- Server owns damage, currency, XP, inventory, ownership, rewards, progression, trades and purchase grants.
- Reuse the existing profile/DataStore system. Never silently introduce a competing persistence framework.
- Preserve player data, working UI, core loops and current game identity.
- Publishing, major deletion/replacement, live data migration/reset and live monetization configuration require explicit approval.
- Use original or verified licensed assets. Never invent asset IDs, product IDs, metrics, API methods or test results.
- No bots, fake visits, click farms, misleading thumbnails, false scarcity or manipulative purchase prompts.
- Repository CI does not prove the game ran in Studio. Luau, imported assets, Blender scripts and runtime behavior need their relevant validation.

## Quality checks

From repository root:

```bash
python -m unittest discover -s tests -v
python scripts/validate_skills.py
python scripts/validate_evals.py
python scripts/check_links.py
python scripts/audit_project.py
python scripts/check_blender_scripts.py
python -m compileall -q scripts roblox-growth-intelligence-agent/tools
```

For the demo place (when Rojo is installed):

```bash
rojo build examples/territory-demo/default.project.json --output territory-demo.rbxlx
```

Luau formatting/lint/typecheck, Blender runtime, Studio playtests and live-game analytics are separate evidence layers. Report exactly which checks ran.
