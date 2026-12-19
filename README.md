# Roblox Studio Pro Skills

A unified, action-oriented skill collection for researching, building, modifying, testing, and growing real Roblox Studio experiences. This is the single repository for growth intelligence, game building, game polish, AI-assisted production, and zero-cost Reel playbooks; you do not need to install or synchronize a second repository.

## Start here

**For requests to build, add, fix, improve, or implement an existing Roblox game, start with `roblox-game-builder/SKILL.md`.**

For starting a game from an idea with an AI agent, or establishing a complete AI-assisted production workflow, load `roblox-ai-game-development/SKILL.md`. It follows 12 stages from AI/tool selection and project briefing through greyboxing, validation, versioning, safe publishing, and evidence-led iteration; it hands actual Studio implementation to the builder and existing specialists.

For AI-generated anime-style 2D/2.5D combat artwork, sprite sheets, flipbooks, slashes, impact frames, auras and energy effects, use `roblox-ai-anime-vfx/SKILL.md`; it integrates with the canonical VFX/SFX system.

For a broad presentation/feel pass or a structured critique of an existing game, use `roblox-game-polish/SKILL.md`; it routes implementation to the existing specialists without imposing a generic art style.

For reference-image-to-creature/pet modelling with Blender, use `roblox-blender-creature/SKILL.md`; it is an optional local pipeline and checks GPU/model prerequisites before generation.

For growth research (concept, discovery, competitor analysis, analytics, retention, economy, and experiments), start with `roblox-growth-intelligence-agent/SKILL.md`. When implementation is requested, the growth skill hands its prioritized recommendation to the builder and specialist skills.

For techniques collected from creator Reels (funnel analytics, content maturity, pre-roll readiness, discovery CTR, Blender hinged props, and game polish), load `roblox-reel-playbooks/SKILL.md`. It routes into the existing builder/specialists and keeps all Reel playbooks in this same repository.

Read `AGENT_EXECUTION_CONTRACT.md` before Studio edits. It defines tool discovery, `studio_id` use, safe edits, approval boundaries, persistence, playtesting, and completion reporting.

## Skills included

| Skill | Focus |
|---|---|
| `roblox-growth-intelligence-agent` | Concept research, discovery, competitor audits, launch readiness, retention, economy/monetization health, social/co-op design, Creator Analytics and experiments |
| `roblox-game-builder` | Main Studio implementation orchestrator: inspect → plan → edit → playtest → verify |
| `roblox-ai-anime-vfx` | AI-assisted 2D/2.5D anime VFX art-to-Roblox pipeline: transparent artwork, sprite sheets, flipbooks, layered effects, SFX/gameplay sync, accessibility and cleanup |
| `roblox-ai-game-development` | 12-stage AI-assisted production workflow: project context, game brief, organization, concept, integrations, greybox-first development, QA, checkpoints, safe publishing and iteration |
| `roblox-game-polish` | Full-game polish and critique across presentation, game feel, UI/UX, environment, VFX/audio, accessibility and performance |
| `roblox-progression-builder` | First-session activation, core loops, upgrades, quests, mastery, collections, economy and progression |
| `roblox-gameplay-systems` | Round lifecycle, territory capture, combat, matchmaking, scoring, rewards and server/client gameplay |
| `roblox-detailed-modeling` | 3D props, weapons, skins, buildings, pets, vehicles; includes Blender blockout/export and read-only Studio verification templates |
| `roblox-blender-creature` | Reference-image-to-3D creature, pet and organic prop pipeline with optional local Hunyuan3D, Blender cleanup and calibrated Studio export |
| `roblox-cartoon-ui` | HUDs, shops, inventory, quest panels, responsive UI and accessibility |
| `roblox-custom-vfx` | Master VFX + SFX production with server/client starter scripts, effect recipes, audio stacks, animation sync, performance and accessibility |
| `roblox-quality-fiver` | Read-only audit, opt-in environment polish, local guide marker and geometry/material/lighting verification |
| `roblox-animation-rig` | R6/R15/prop rigging, animation, retargeting, cutscenes and stress tests |
| `roblox-character-abilities` | Character skills, melee combos, server-validated hitboxes, cooldowns, ability UI, animation and combat VFX |
| `roblox-reel-playbooks` | Unified zero-cost creator-Reel workflows: eight RFY signals, funnel analytics, pre-build planning, free first-game workflow, free responsive UI toolkit, maturity audit, pre-roll readiness, discovery CTR, Blender hinged props, and game-polish routing |

## One integrated workflow

1. **Understand the game and player problem.** Use the growth skill's runbook, current Roblox Creator Hub sources, public game evidence and owner-provided analytics. Label facts, observations, research, hypotheses and unknowns.
2. **Prioritize a measurable change.** State the player friction, intended behavior, evidence, expected outcome, primary metric, guardrail, effort, risk and rollback.
3. **Inspect the live Studio place.** The builder verifies the actual DataModel, scripts, persistence, UI, remotes, current behavior and target `studio_id`.
4. **Implement the change.** Route to gameplay, progression, UI, VFX, modeling, animation, game-polish or QA specialists. Make the smallest reversible change that addresses the bottleneck.
5. **Playtest and repair.** Exercise the actual feature, inspect screenshots and console output, repair observed defects and report what was verified.
6. **Measure and learn.** Compare valid cohorts and guardrails. Never claim a retention, CCU, discovery, revenue or conversion lift without measured evidence.

A growth recommendation is not an implementation. When the user explicitly requests a build/change and Studio tools are connected, the agent must act rather than stop at generic advice. When Studio is unavailable, report the exact blocker and do not claim the live game changed.

## Integrated growth tools and references

The integrated growth skill includes a read-only public experience collector in `roblox-growth-intelligence-agent/tools/game_intelligence/`, a zero-dependency progression economy simulator in `roblox-growth-intelligence-agent/tools/progression_intelligence/`, discovery/research references, audit/analytics/experiment workflows, templates, and BloxBot persistent instructions.

Four focused growth playbooks cover discovery packaging, first-session activation, retention/progression health, and fair monetization under `roblox-growth-intelligence-agent/playbooks/`.

Run Python utilities from the growth skill folder, not the repository root. They require Python 3.10+ and no third-party runtime packages. Public metadata is not private Creator Analytics; simulation results depend entirely on supplied assumptions.

## Reusable production templates

The root [production template library](templates/README.md) contains copy-ready project briefs, core-loop and feature plans, remote contracts, data migrations, progression/economy, asset provenance, animation/VFX/SFX cue sheets, QA/playtest, live-ops, bug, release and change-report templates. Builder and specialist skills route agents to the relevant templates; use only what the task needs.

## Install

Keep the skill folders intact in your agent's configured skills directory:

```text
skills/
  roblox-growth-intelligence-agent/SKILL.md
  roblox-game-builder/SKILL.md
  roblox-ai-game-development/SKILL.md
  roblox-ai-anime-vfx/SKILL.md
  roblox-game-polish/SKILL.md
  roblox-progression-builder/SKILL.md
  roblox-gameplay-systems/SKILL.md
  roblox-detailed-modeling/SKILL.md
  roblox-blender-creature/SKILL.md
  roblox-cartoon-ui/SKILL.md
  roblox-custom-vfx/SKILL.md
  roblox-quality-fiver/SKILL.md
  roblox-animation-rig/SKILL.md
  roblox-character-abilities/SKILL.md
  roblox-reel-playbooks/SKILL.md
```

An agent that supports a skill registry should load skills from its configured skill roots. Do not assume a sibling path exists after skill folders have been installed separately.

## Studio MCP connection

Enable the official Roblox Studio MCP in Studio under Assistant → … → Manage MCP Servers → Enable Studio as MCP server. Each Studio operation must target the correct returned Studio instance.

Official setup: https://create.roblox.com/docs/studio/mcp

If Studio is not connected or a required tool is missing, do not pretend to have changed the game. Provide exact repository code/paths and state the live-game blocker.

## Activate the skills in BloxBot

A skill repository is not itself a Studio connection. **Skills provide instructions; Studio MCP provides the ability to edit the live place.** Both must be configured.

1. Install the relevant skill folders from this repository into BloxBot's active skill directory or skill registry. Merely cloning the repository does not mean BloxBot has loaded the skills.
2. Replace BloxBot's persistent Instructions with the compact [BLOXBOT-INSTRUCTIONS.md](roblox-growth-intelligence-agent/BLOXBOT-INSTRUCTIONS.md). BloxBot does not automatically reload this file from GitHub.
3. In Roblox Studio, enable the official Studio MCP and connect it in BloxBot. Verify the current session exposes both read tools and a **write-capable** script/instance editing operation. A connection that can only inspect or read cannot change the game.
4. Start with a small, reversible implementation request. The expected behavior is inspect → edit the actual place → read the changed source back → playtest → save a checkpoint. If no write operation is available, BloxBot must report the exact blocker rather than returning a plan.

Official Studio MCP setup: https://create.roblox.com/docs/studio/mcp

## Safety and $0 budget

- Default development/asset/marketing budget: **$0 / 0 Robux**.
- No fake visits, bots, click farms, paid assets/plugins, ads or services.
- Preserve the current game's architecture and player data.
- Server owns rewards, damage, inventory, purchases and progression; clients only request/display.
- Scripts under `scripts/` are reviewed starter templates, not blind commands.
- Save checkpoints before substantial edits. Never publish without explicit approval.
- Do not run global Lighting, anchoring, UI replacement or data migration changes without inspecting impact.
- No guaranteed growth, virality, CCU, retention, Home placement or revenue claims.

## Source archive review and license scope

The owner-supplied 27-file builder archive was reviewed; useful modeling, UI, VFX, environment and animation techniques were incorporated. Unsafe global scene/GUI/physics operations were replaced with scoped, dry-run or read-only variants. See `docs/SUPPLIED-SOURCE-PACK-REVIEW.md`.

The original growth toolkit is included under `roblox-growth-intelligence-agent/`. Its nested `LICENSE` applies to files in that growth skill folder. The nested MIT license in `roblox-blender-creature/` applies only to its adapted Blender/Hunyuan3D helper files. Hunyuan3D weights and third-party dependencies remain under their own licenses. No blanket open-source license is declared for the rest of this repository.

## Quality checks

Run from the repository root:

```bash
python -m unittest discover -s tests -v
python -m compileall -q scripts roblox-growth-intelligence-agent/tools
```

Luau scripts still require Roblox Studio validation. Blender scripts still require Blender execution; Python compilation alone does not validate Blender runtime behavior.
