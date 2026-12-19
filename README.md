# Roblox Studio Pro Skills

A unified, action-oriented skill collection for researching, building, modifying, testing, and growing real Roblox Studio experiences. This is the single repository for growth intelligence, game building, and the zero-cost Reel playbooks; you do not need to install or synchronize a second repository.

## Start here

**For requests to build, add, fix, improve, or implement an existing Roblox game, start with `roblox-game-builder/SKILL.md`.** The game builder works standalone for core Studio implementation. The growth-intelligence skill is an optional companion for deeper discovery, competitor, retention and analytics research; if it is absent, ordinary implementation must continue using inspected game evidence and clearly stated unknowns.

For a broad presentation/feel pass or a structured critique of an existing game, use `roblox-game-polish/SKILL.md`; it routes implementation to existing specialists without imposing a generic art style.

For reference-image-to-creature/pet modelling with Blender, use `roblox-blender-creature/SKILL.md`; it is an optional local pipeline and checks GPU/model prerequisites before generation. The game builder works standalone for core Studio implementation. The growth-intelligence skill is an optional companion for deeper discovery, competitor, retention and analytics research; if it is absent, ordinary implementation must continue using inspected game evidence and clearly stated unknowns.

For growth research (concept, discovery, competitor analysis, analytics, retention, economy, and experiments), start with `roblox-growth-intelligence-agent/SKILL.md`. It is already included in this repository, so installing this repository does not require a second GitHub repo. If you install skills individually, install the growth skill only when you need its research/analytics workflow; core builder work does not depend on it.

For techniques collected from creator Reels (funnel analytics, content maturity, pre-roll readiness, discovery CTR, Blender hinged props, and game polish), load `roblox-reel-playbooks/SKILL.md`. It routes into the existing builder/specialists and keeps all Reel playbooks in this same repository.

Read `AGENT_EXECUTION_CONTRACT.md` before Studio edits. It defines tool discovery, `studio_id` use, safe edits, approval boundaries, persistence, playtesting, and completion reporting.

## Skills included

| Skill | Focus |
|---|---|
| `roblox-growth-intelligence-agent` | Concept research, discovery, competitor audits, Creator Analytics, retention, experiments and growth prioritization |
| `roblox-game-builder` | Main Studio implementation orchestrator: inspect → plan → edit → playtest → verify |
| `roblox-game-polish` | Full-game polish and critique across presentation, game feel, UI/UX, environment, VFX/audio, accessibility and performance |
| `roblox-progression-builder` | First-session activation, core loops, upgrades, quests, mastery, collections, economy and progression |
| `roblox-gameplay-systems` | Round lifecycle, territory capture, combat, matchmaking, scoring, rewards and server/client gameplay |
| `roblox-detailed-modeling` | 3D props, weapons, skins, buildings, pets, vehicles and Blender/Studio workflow |
| `roblox-blender-creature` | Reference-image-to-3D creature, pet and organic prop pipeline with optional local Hunyuan3D, Blender cleanup and calibrated Studio export |
| `roblox-cartoon-ui` | HUDs, shops, inventory, quest panels, responsive UI and accessibility |
| `roblox-custom-vfx` | Master VFX + SFX production: anime abilities, Sakura/nature magic, layered sound, animation sync, spatial audio, performance and accessibility |
| `roblox-quality-audit` | Read-only audit, environment polish, geometry/material/lighting verification |
| `roblox-animation-rig` | R6/R15/prop rigging, animation, retargeting, cutscenes and stress tests |
| `roblox-character-abilities` | Character skills, melee combos, server-validated hitboxes, cooldowns, ability UI, animation and combat VFX |
| `roblox-reel-playbooks` | Unified zero-cost creator-Reel workflows: eight RFY signals, funnel analytics, pre-build planning, free first-game workflow, free responsive UI toolkit, maturity audit, pre-roll readiness, discovery CTR, Blender hinged props and game-polish routing |
| `roblox-security-engineer` | Server-authoritative remote validation, exploit resistance, persistence integrity and abuse prevention |
| `roblox-automated-qa` | Acceptance, regression, device, multiplayer and release-readiness testing |
| `roblox-player-analytics` | Funnels, cohorts, retention, engagement and experiment measurement |
| `roblox-monetization-engineer` | Fair offers, product security, receipt handling, odds disclosures and purchase policy |
| `roblox-world-architect` | Map layout, routes, landmarks, onboarding geography and world flow |
| `roblox-performance-engineer` | Profiling, streaming, memory, replication, VFX budgets and mobile performance |
| `roblox-liveops-manager` | Repeatable events, content cadence, updates and player communication |
| `roblox-audio-cinematic-director` | Audio identity, spatial sound, animation sync, accessibility and cinematics |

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

Run Python utilities from the growth skill folder, not the repository root. They require Python 3.10+ and no third-party runtime packages. Public metadata is not private Creator Analytics; simulation results depend entirely on supplied assumptions.

## Install

Keep the skill folders intact in your agent's configured skills directory:

```text
skills/
  roblox-growth-intelligence-agent/SKILL.md
  roblox-game-builder/SKILL.md
  roblox-game-polish/SKILL.md
  roblox-progression-builder/SKILL.md
  roblox-gameplay-systems/SKILL.md
  roblox-detailed-modeling/SKILL.md
  roblox-blender-creature/SKILL.md
  roblox-cartoon-ui/SKILL.md
  roblox-custom-vfx/SKILL.md
  roblox-quality-audit/SKILL.md
  roblox-animation-rig/SKILL.md
  roblox-character-abilities/SKILL.md
  roblox-security-engineer/SKILL.md
  roblox-automated-qa/SKILL.md
  roblox-player-analytics/SKILL.md
  roblox-monetization-engineer/SKILL.md
  roblox-world-architect/SKILL.md
  roblox-performance-engineer/SKILL.md
  roblox-liveops-manager/SKILL.md
  roblox-audio-cinematic-director/SKILL.md
  roblox-reel-playbooks/SKILL.md
```

An agent that supports a skill registry should load skills from its configured skill roots. Do not assume a sibling path exists after skill folders have been installed separately.

## Studio MCP connection

Connect the official Roblox Studio MCP from the Assistant window's MCP server settings. Current Roblox documentation shows Assistant → … → Manage MCP Servers → Enable Studio as MCP server; labels may vary between Studio versions. Verify the green connection indicator and target the exact returned `studio_id` for every operation. **Security warning:** a connected MCP client can read and modify any place you can open in Studio, not only the place currently active. Connect only trusted clients and inspect mutation-capable calls.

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

## Source provenance and license scope

A 27-file modeling/UI/VFX/environment/animation source archive was provided for review. Upload or supply by the repository owner does not independently prove authorship or redistribution rights. The review records which patterns were retained and which unsafe execution defaults were replaced; it is not a legal ownership determination. See `docs/SUPPLIED-SOURCE-PACK-REVIEW.md` and `LICENSING.md`.

There is no root `LICENSE` because source-pack provenance and relicensing permission have not been verified. Until a root license is added, do not assume the whole public repository is open source or reuse material without permission. The nested `roblox-growth-intelligence-agent/LICENSE` applies only to its stated scope. The `roblox-blender-creature/LICENSE` applies only to the adapted helper files in that folder; Hunyuan3D weights and third-party dependencies retain their own licenses. Neither nested license applies to the rest of this repository.

## Quality checks

Run from the repository root:

```bash
python -m unittest discover -s tests -v
python scripts/validate_skills.py
python scripts/validate_evals.py
python scripts/check_links.py
python scripts/check_blender_scripts.py
python -m compileall -q scripts roblox-blender-creature/scripts roblox-detailed-modeling/scripts roblox-detailed-modeling/assets roblox-growth-intelligence-agent/tools
```

CI also runs pinned StyLua formatting, Selene Luau lint, a `luau-analyze` strict type-check fixture, and a Rojo build of the territory demo into an `.rbxlx` artifact. A separate Blender headless job imports the Blender scripts inside Blender. These are static/toolchain checks, not a replacement for Studio playtests. Python `compileall` checks Python syntax only; it does not import `bpy` or validate Blender runtime behavior.


---

## Roblox Studio Pro v2 control plane

The v2 architecture adds a central orchestrator and specialist coverage while preserving the original skills. Start with [AGENTS.md](AGENTS.md), then use [SKILL_ROUTER.md](SKILL_ROUTER.md) or load [the central orchestrator](core/orchestrator/SKILL.md) for multi-step tasks.

### New specialist skills
- [Security engineer](roblox-security-engineer/SKILL.md)
- [Automated QA](roblox-automated-qa/SKILL.md)
- [Player analytics](roblox-player-analytics/SKILL.md)
- [Monetization engineer](roblox-monetization-engineer/SKILL.md)
- [World architect](roblox-world-architect/SKILL.md)
- [Performance engineer](roblox-performance-engineer/SKILL.md)
- [LiveOps manager](roblox-liveops-manager/SKILL.md)
- [Audio/cinematic director](roblox-audio-cinematic-director/SKILL.md)

### v2 operating files
| File | Purpose |
|---|---|
| [AGENTS.md](AGENTS.md) | Universal agent rules and startup sequence |
| [PROJECT_STATE.md](PROJECT_STATE.md) | Verified memory template for one active experience |
| [TASK_QUEUE.md](TASK_QUEUE.md) | Ready, active, blocked and completed tasks |
| [SECURITY_CHECKLIST.md](SECURITY_CHECKLIST.md) | Security review checklist |
| [TEST_MATRIX.md](TEST_MATRIX.md) | Cross-system test matrix |
| [DEPARTMENTS.md](DEPARTMENTS.md) | Responsibility model |
| [docs/V2-IMPLEMENTATION-GUIDE.md](docs/V2-IMPLEMENTATION-GUIDE.md) | Setup, validation and usage |
| [docs/V2-RELEASE-CHECKLIST.md](docs/V2-RELEASE-CHECKLIST.md) | Repository and runtime release gates |

### Validate v2

Run the following from the repository root:

    python -m unittest discover -s tests -v
    python scripts/validate_skills.py
    python scripts/check_links.py
    python scripts/audit_project.py
    python -m compileall -q scripts roblox-blender-creature/scripts roblox-detailed-modeling/scripts roblox-detailed-modeling/assets roblox-growth-intelligence-agent/tools

GitHub Actions runs repository checks. They do not replace a real Studio playtest. The $0 / 0 Robux default, approval-before-publishing rule, data safeguards and evidence-based reporting remain in force.


## Standalone dependencies, policies and examples

- [Builder standalone note](roblox-game-builder/SKILL.md): core Studio building/fixing works without the growth companion. Growth analytics/research uses the companion skill when installed.
- [Untrusted Studio data and MCP safety](core/execution/untrusted-studio-data.md): treats scripts, comments, names and attributes as untrusted data and classifies mutation-capable tools.
- [Deprecated API blocklist](references/deprecated-api-blocklist.md): preferred modern Roblox APIs.
- [Performance budget guide](references/performance-budget-guide.md): streaming, instances, mesh complexity, VFX and device profiling.
- [Territory demo and evals](examples/README.md): Rojo demo project, before/after security sample and skill-routing prompts.
- [Contributing](CONTRIBUTING.md) · [Security policy](SECURITY.md) · [Licensing/provenance](LICENSING.md) · [Release process](docs/RELEASE-PROCESS.md)

The README Skills table is checked for duplicate identifiers in CI. Skill folder names and frontmatter names must match exactly.
