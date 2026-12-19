# Roblox Growth Intelligence (Integrated Skill)

This skill is part of the single **Roblox Studio Pro Skills** repository. It handles evidence-led game research, concept differentiation, public experience audits, Creator Analytics interpretation, onboarding/retention diagnosis, progression architecture, economy pacing and experiment design.

## Load the skill

Install this folder as the `roblox-growth-intelligence-agent` skill. For actual Studio implementation, also install the sibling skill folders from this same repository:

- `roblox-game-builder` — inspect, plan, implement, playtest, repair and report.
- `roblox-gameplay-systems` — rounds, territory, combat, score, matchmaking and reward flow.
- `roblox-progression-builder` — first-session activation, progression, quests, upgrades and economy.
- `roblox-cartoon-ui`, `roblox-custom-vfx`, `roblox-detailed-modeling`, `roblox-animation-rig`, `roblox-quality-fiver` — specialist presentation and QA skills.

When implementation is requested, do not stop at advice: produce the evidence-to-build handoff, load local builder/specialist skills, inspect the actual Studio place, implement the scoped change and playtest it. Follow `../AGENT_EXECUTION_CONTRACT.md`.

## Core references

- `SKILL.md` — mandatory growth operator process and routing.
- `workflows/GROWTH-OPERATOR-RUNBOOK.md` — full audit/research/diagnosis sequence.
- `docs/ROBLOX-DISCOVERY-MODEL.md` — Roblox discovery and metric definitions.
- `docs/SOURCE-QUALITY.md` and `docs/RESEARCH-BASIS.md` — evidence hierarchy and research transfer limits.
- `docs/PROGRESSION-LOOP-PLAYBOOK.md` — progression architecture and implementation guidance.

## Focused playbooks

- `playbooks/DISCOVERY-PACKAGING-PLAYBOOK.md` — experience-page promise, metadata, creative and source-aware packaging.
- `playbooks/FIRST-SESSION-ACTIVATION-PLAYBOOK.md` — join, orientation, first meaningful action, payoff and next goal.
- `playbooks/RETENTION-PROGRESSION-PLAYBOOK.md` — cohort-based return diagnosis, progression ladder, economy and healthy reasons to return.
- `playbooks/FAIR-MONETIZATION-PLAYBOOK.md` — optional offer integrity, nonpayer fairness, receipt security and measurement.
- `docs/LAUNCH-READINESS-PLAYBOOK.md` — pre-launch readiness and staged release decisions.
- `docs/RETENTION-AND-SESSION-QUALITY-PLAYBOOK.md` — cohort-aware retention and session quality diagnosis.
- `docs/MONETIZATION-AND-ECONOMY-HEALTH-PLAYBOOK.md` — fair monetization, economy pacing and purchase integrity.
- `docs/SOCIAL-COOPERATION-PLAYBOOK.md` — optional co-op, party fairness and social safety.
- `docs/BUILD-IMPLEMENTATION-HANDOFF.md` — required growth-to-Studio handoff.
- `workflows/` — audit, analytics and experimentation procedures.
- `templates/` — audit, experiment and economy input templates.
- `tools/game_intelligence/` — read-only public experience metadata collector.
- `tools/progression_intelligence/` — zero-dependency economy pacing simulator.

## Python tools

Python 3.10+ is required. Both tools have no third-party runtime dependencies. Run from this folder:

```bash
python -m unittest discover -s tests -v
python -m tools.game_intelligence.cli "https://www.roblox.com/games/PLACE_ID/slug" --output reports/game.json
python -m tools.progression_intelligence.cli templates/progression-economy.example.json --output reports/progression-simulation.json
```

The economy template contains synthetic placeholders. Replace them with observed game inputs before interpreting results. Public metadata is not private Creator Analytics.

## BloxBot

For BloxBot's persistent Instructions setting, use `BLOXBOT-INSTRUCTIONS.md`. It directs BloxBot to inspect the connected Studio project, use only tools exposed in its session and report blockers honestly.

## Budget and safety

Use the repository's $0 / 0 Robux default. No bots, fake visits, click farms, paid assets, plugins, advertisements or services. No publishing, destructive replacements, live data migrations or live monetization changes without explicit approval.