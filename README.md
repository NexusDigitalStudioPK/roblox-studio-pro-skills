# Roblox Studio Pro Skills

A unified, action-oriented skill collection for researching, building, modifying, testing, and growing real Roblox Studio experiences. This is the single repository for growth intelligence, game building, and the zero-cost Reel playbooks; you do not need to install or synchronize a second repository.

## Start here

**For requests to build, add, fix, improve, or implement an existing Roblox game, start with `roblox-game-builder/SKILL.md`.**

For growth research (concept, discovery, competitor analysis, analytics, retention, economy, and experiments), start with `roblox-growth-intelligence-agent/SKILL.md`. When implementation is requested, the growth skill hands its prioritized recommendation to the builder and specialist skills.

For techniques collected from creator Reels (funnel analytics, content maturity, pre-roll readiness, discovery CTR, Blender hinged props), load `roblox-reel-playbooks/SKILL.md`. It routes into the existing builder/specialists and keeps all Reel playbooks in this same repository.

Read `AGENT_EXECUTION_CONTRACT.md` before Studio edits. It defines tool discovery, `studio_id` use, safe edits, approval boundaries, persistence, playtesting, and completion reporting.

## Skills included

| Skill | Focus |
|---|---|
| `roblox-growth-intelligence-agent` | Concept research, discovery, competitor audits, Creator Analytics, retention, experiments and growth prioritization |
| `roblox-game-builder` | Main Studio implementation orchestrator: inspect → plan → edit → playtest → verify |
| `roblox-progression-builder` | First-session activation, core loops, upgrades, quests, mastery, collections, economy and progression |
| `roblox-gameplay-systems` | Round lifecycle, territory capture, combat, matchmaking, scoring, rewards and server/client gameplay |
| `roblox-detailed-modeling` | 3D props, weapons, skins, buildings, pets, vehicles and Blender/Studio workflow |
| `roblox-cartoon-ui` | HUDs, shops, inventory, quest panels, responsive UI and accessibility |
| `roblox-custom-vfx` | Server-triggered/client-rendered VFX, telegraphs, impacts, auras, cleanup and performance |
| `roblox-quality-audit` | Read-only audit, environment polish, geometry/material/lighting verification |
| `roblox-animation-rig` | R6/R15/prop rigging, animation, retargeting, cutscenes and stress tests |
| `roblox-character-abilities` | Character skills, melee combos, server-validated hitboxes, cooldowns, ability UI, animation and combat VFX |
| `roblox-reel-playbooks` | Unified zero-cost creator-Reel workflows: eight RFY signals, funnel analytics, pre-build planning, free first-game workflow, free responsive UI toolkit, maturity audit, pre-roll readiness, discovery CTR and Blender hinged props |

## One integrated workflow

1. **Understand the game and player problem.** Use the growth skill's runbook, current Roblox Creator Hub sources, public game evidence and owner-provided analytics. Label facts, observations, research, hypotheses and unknowns.
2. **Prioritize a measurable change.** State the player friction, intended behavior, evidence, expected outcome, primary metric, guardrail, effort, risk and rollback.
3. **Inspect the live Studio place.** The builder verifies the actual DataModel, scripts, persistence, UI, remotes, current behavior and target `studio_id`.
4. **Implement the change.** Route to gameplay, progression, UI, VFX, modeling, animation or QA specialists. Make the smallest reversible change that addresses the bottleneck.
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
  roblox-progression-builder/SKILL.md
  roblox-gameplay-systems/SKILL.md
  roblox-detailed-modeling/SKILL.md
  roblox-cartoon-ui/SKILL.md
  roblox-custom-vfx/SKILL.md
  roblox-quality-audit/SKILL.md
  roblox-animation-rig/SKILL.md
  roblox-character-abilities/SKILL.md
  roblox-reel-playbooks/SKILL.md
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

The original growth toolkit is included under `roblox-growth-intelligence-agent/`. Its nested `LICENSE` applies to files in that growth skill folder. No blanket open-source license is declared for the rest of this repository.

## Quality checks

Run from the repository root:

```bash
python -m unittest discover -s tests -v
python -m compileall -q scripts roblox-growth-intelligence-agent/tools
```

Luau scripts still require Roblox Studio validation. Blender scripts still require Blender execution; Python compilation alone does not validate Blender runtime behavior.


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
    python -m compileall -q scripts roblox-growth-intelligence-agent/tools

GitHub Actions runs repository checks. They do not replace a real Studio playtest. The $0 / 0 Robux default, approval-before-publishing rule, data safeguards and evidence-based reporting remain in force.
