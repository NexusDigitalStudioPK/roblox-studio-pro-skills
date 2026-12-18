# Roblox Growth Intelligence Agent

A research-driven Agent Skill for analyzing Roblox discovery, player behavior, retention, monetization, and growth. This is an operating procedure, not an algorithm hack.

## What it does
- Research current Roblox Creator Hub docs and staff announcements.
- Separate facts, research, observations, hypotheses and unknowns.
- Audit game pages, competitors, packaging, onboarding and progression.
- Validate original game concepts, memorable identity, authentic creative assets, and organic launch proof.
- Design and implement genre-fit progression loops, reward pacing, mastery, quests, and safe progression analytics.
- Diagnose Creator Analytics by acquisition source and cohort.
- Prioritize fixes and create measurable experiments.
- Evaluate results and update the backlog.

## BloxBot setup

BloxBot uses a persistent **Instructions** feature and the official Roblox Studio MCP. It does not automatically execute a generic repository `SKILL.md` or the Python collector. For BloxBot, open `BLOXBOT-INSTRUCTIONS.md` and paste its full contents into BloxBot's Instructions setting. The instructions deliberately use only tools available in the active BloxBot session and explain when to stop if a capability is unavailable.

## Install
Copy this repository's skill files into your agent's configured skills directory. For actual in-game implementation, also install the companion builder repository https://github.com/NexusDigitalStudioPK/roblox-studio-pro-skills beside it in the same skill environment. The growth agent handles research, diagnosis and experiment design; roblox-game-builder plus the relevant specialist skill handles the real Studio edits and tests. Do not overwrite one repo with the other. Example growth path: .claude/skills/roblox-growth-intelligence-agent/ . Use your agent's configured skills directory.

## Invoke
- Audit this experience: [URL].
- Analyze these Creator Analytics screenshots.
- Research competitors and identify a differentiated game concept.
- Diagnose first-play bounce and D1 retention.
- Create a 30-day experiment backlog.
- Implement this recommendation in my open Roblox Studio game using the companion builder skills.

## Files
- SKILL.md: mandatory operating instructions
- docs/ROBLOX-DISCOVERY-MODEL.md: dated platform model
- docs/ORIGINAL-GAME-CONCEPT.md: differentiation, identity, authentic creative, and organic launch validation
- docs/PROGRESSION-LOOP-PLAYBOOK.md: layered progression architecture and practical agent implementation directive
- docs/BUILD-IMPLEMENTATION-HANDOFF.md: required handoff from growth diagnosis to live Studio builder
- docs/RESEARCH-BASIS.md: paper bibliography and synthesis
- docs/SOURCE-QUALITY.md: evidence hierarchy
- workflows/: audit, analytics and experiments
- templates/: audit and experiment templates
- tools/game_intelligence/: read-only public experience snapshot CLI
- tools/progression_intelligence/: zero-dependency progression-economy pacing simulator (assumptions only, not player analytics)
- templates/progression-economy.example.json: clearly labelled synthetic input example
- docs/GAME-INTELLIGENCE-MODULE.md: collector contract, limitations and agent procedure
- tests/: parser tests

## Progression economy simulator

Use only after inspecting the game's actual reward rates, recurring currency sinks, session durations, and milestone costs. The example template contains synthetic placeholders and is not a balance recommendation.

    python -m tools.progression_intelligence.cli templates/progression-economy.example.json --output reports/progression-simulation.json

Run the tests with:

    python -m unittest discover -s tests -v

The simulator is a planning aid that calculates time-to-afford estimates from supplied assumptions. It supports an optional starting balance. It does not predict retention, fun, player behavior, monetization, or discovery.

## Limits
Roblox's private ranking implementation is not public. Public game pages do not expose private analytics. Academic studies from mobile games, MMOs and other platforms are hypotheses, not Roblox-specific causal proof. Verify official docs on every task.

## Key sources
- https://create.roblox.com/docs/discovery
- https://create.roblox.com/docs/discovery-faq
- https://create.roblox.com/docs/production/analytics
- https://create.roblox.com/docs/production/analytics/acquisition
- https://about.roblox.com/publications/solving-content-gap-roblox-game-recommendations-llm-based-profile-generation-reranking

MIT License.

## Operating runbook
For substantive work, the agent must execute `workflows/GROWTH-OPERATOR-RUNBOOK.md` rather than jumping to generic advice. It covers source validation, player promise, packaging, first-session observation, core loop, progression, social systems, monetization, cohort attribution, bottleneck selection, experiments and post-test learning.

## Current research notes
The discovery reference is dated and includes current RFY attribution clarifications. The research basis distinguishes Roblox-specific evidence from peer-reviewed studies on other game contexts. Research outside Roblox is used to generate hypotheses, never to claim access to Roblox's private ranking formula.
