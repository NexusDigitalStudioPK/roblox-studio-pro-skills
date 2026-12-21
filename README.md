# Roblox Studio Pro Skills

A unified, action-oriented skill collection for researching, building, modifying, testing, and growing real Roblox Studio experiences. This is the single repository for growth intelligence, game building, game polish, AI-assisted production, and zero-cost Reel playbooks; you do not need to install or synchronize a second repository.

## Start with the Quickstart

Use [`docs/QUICKSTART.md`](docs/QUICKSTART.md) for installation, validation and the shortest implementation routes.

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
| `roblox-player-communications` | TextChatService, filtered player-authored text, communication permissions, moderation and rate limits |
| `roblox-data-persistence` | DataStore profile lifecycle, session ownership, ordered retries, schema migration and recovery |
| `roblox-matchmaking` | Cross-server queues, MemoryStore coordination, idempotent match formation and teleport recovery |
| `roblox-localization` | Source-string capture, reviewed translations, dynamic content, locale QA and safe player text boundaries |
| `roblox-networking-security` | Remotes, server authority, payload validation, rate limits, hit validation and exploit resistance |
| `roblox-input-systems` | Cross-platform input, action bindings, deadzones, buffering, touch controls and rebinding |
| `roblox-performance-optimization` | Measurement-led profiling and fixes for FPS, stutter, memory, draw calls and mobile budgets |
| `roblox-testing-qa` | Test plans, unit/integration/multiplayer/device QA, evidence and release gates |
| `roblox-publishing-release` | Versioning, staging, store page, products/passes, analytics, rollback and post-launch monitoring |
| `roblox-detailed-modeling` | 3D props, weapons, skins, buildings, pets, vehicles; includes Blender blockout/export and read-only Studio verification templates |
| `roblox-blender-creature` | Reference-image-to-3D creature, pet and organic prop pipeline with optional local Hunyuan3D, Blender cleanup and calibrated Studio export |
| `roblox-cartoon-ui` | HUDs, shops, inventory, quest panels, responsive UI and accessibility |
| `roblox-custom-vfx` | Master VFX + SFX production with server/client starter scripts, effect recipes, audio stacks, animation sync, performance and accessibility |
| `roblox-quality-fiver` | Read-only audit, opt-in environment polish, local guide marker and geometry/material/lighting verification |
| `roblox-animation-rig` | R6/R15/prop rigging, animation, retargeting, cutscenes and stress tests |
| `roblox-character-abilities` | Character skills, melee combos, server-validated hitboxes, cooldowns, ability UI, animation and combat VFX |
| `roblox-reel-playbooks` | Unified zero-cost creator-Reel workflows: eight RFY signals, funnel analytics, pre-build planning, free first-game workflow, free responsive UI toolkit, maturity audit, pre-roll readiness, discovery CTR, Blender hinged props, and game-polish routing |
| `roblox-bloxbot-desktop` | Diagnose BloxBot Windows startup failures and safely sync the user's Roblox skills, growth-intelligence and Sculta repositories |
| `roblox-bloxbot-desktop` | Diagnose BloxBot Windows startup failures and safely sync the user's Roblox skills, growth-intelligence and Sculta repositories |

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

## Install

Use the install script instead of copying folders by hand. It reads `manifest.json` and installs every skill plus `AGENT_EXECUTION_CONTRACT.md`, `scripts/`, `references/` and `docs/` so relative references keep resolving.

```powershell
# Windows PowerShell; default target is ~/.config/opencode/skills
./install.ps1
./install.ps1 -Target "C:\path\to\skills" -Force
# If PowerShell blocks the script: powershell -ExecutionPolicy Bypass -File ./install.ps1
```

```bash
# macOS / Linux
./install.sh                       # default: ~/.config/opencode/skills
./install.sh /path/to/skills --force
```

Manual layout if you prefer copying:

```text
skills/
  roblox-growth-intelligence-agent/SKILL.md
  roblox-game-builder/SKILL.md
  roblox-ai-game-development/SKILL.md
  roblox-ai-anime-vfx/SKILL.md
  roblox-game-polish/SKILL.md
  roblox-progression-builder/SKILL.md
  roblox-gameplay-systems/SKILL.md
  roblox-player-communications/SKILL.md
  roblox-data-persistence/SKILL.md
  roblox-matchmaking/SKILL.md
  roblox-localization/SKILL.md
  roblox-networking-security/SKILL.md
  roblox-input-systems/SKILL.md
  roblox-performance-optimization/SKILL.md
  roblox-testing-qa/SKILL.md
  roblox-publishing-release/SKILL.md
  roblox-detailed-modeling/SKILL.md
  roblox-blender-creature/SKILL.md
  roblox-cartoon-ui/SKILL.md
  roblox-custom-vfx/SKILL.md
  roblox-quality-fiver/SKILL.md
  roblox-animation-rig/SKILL.md
  roblox-character-abilities/SKILL.md
  roblox-reel-playbooks/SKILL.md
  roblox-bloxbot-desktop/SKILL.md
  roblox-bloxbot-desktop/SKILL.md
```

An agent that supports a skill registry should load skills from its configured skill roots. Do not assume a sibling path exists after skill folders have been installed separately.

## Studio MCP connection

Enable the official Roblox Studio MCP in Studio under Assistant → … → Manage MCP Servers → Enable Studio as MCP server. Each Studio operation must target the correct returned Studio instance.

Official setup: https://create.roblox.com/docs/studio/mcp

If Studio is not connected or a required tool is missing, do not pretend to have changed the game. Provide exact repository code/paths and state the live-game blocker.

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
python scripts/validate_skill_pack.py
python scripts/release_check.py
python -m unittest discover -s tests -v
python -m compileall -q scripts roblox-growth-intelligence-agent/tools
stylua --check .
```

Luau scripts still require Roblox Studio validation. Blender scripts still require Blender execution; Python compilation alone does not validate Blender runtime behavior.


## BloxBot desktop support

The roblox-bloxbot-desktop skill diagnoses Windows launch failures and maps the three Nexus-owned Roblox repositories into BloxBot without replacing legacy skills. It includes a non-destructive PowerShell diagnostic at roblox-bloxbot-desktop/scripts/diagnose-bloxbot.ps1 and an additive installer at roblox-bloxbot-desktop/scripts/install-roblox-repo-skills.ps1. Run it against the extracted BloxBot.exe when the app shows a loading cursor but no window. See roblox-bloxbot-desktop/references/repo-map.md for source ownership and integration boundaries.

Add roblox-bloxbot-desktop/SKILL.md to the configured skills root.
