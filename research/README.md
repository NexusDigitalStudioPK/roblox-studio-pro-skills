# Roblox Pro Developer Research Library

This library is the shared knowledge source for all skills in this repository. It combines peer-reviewed game-design research with official Roblox platform documentation and engineering practice.

## Read in this order
1. [Game-design research](GAME-DESIGN-RESEARCH.md) — peer-reviewed theory, study findings, limitations and actionable design implications.
2. [Roblox platform knowledge](ROBLOX-PLATFORM-KNOWLEDGE.md) — official Creator Hub references for Studio MCP, Luau, security, data, performance, analytics, UX and monetization.
3. [Physics, terrain and 3D-world research](PHYSICS-TERRAIN-3D-WORLD.md) — Roblox-native physics, Jolt boundaries, terrain voxels, Blender import and collision fidelity.
4. [NPC AI and pathfinding](NPC-AI-AND-PATHFINDING.md) — pathfinding, modifiers, links, streaming, server authority and NPC scaling.
5. [Procedural content generation](PROCEDURAL-CONTENT-GENERATION.md) — deterministic seeds, ProceduralModel, evaluation, diversity and controllability.
6. [Vehicle physics and systems](ROBLOX-VEHICLE-PHYSICS.md) — assemblies, mechanical constraints, VehicleSeat limitations, network ownership and vehicle security.
7. [Communication safety](ROBLOX-COMMUNICATION-SAFETY.md) — TextChatService classification, TextService filtering, player privacy and custom messaging UI constraints.
8. [Skill research matrix](SKILL-RESEARCH-MATRIX.md) — maps every specialist to its evidence sources and decisions.

## How to use this research
- **Official Roblox documentation** is authoritative for current Roblox APIs, platform features, policy and service behavior. Re-open the relevant page immediately before implementation.
- **Peer-reviewed research** supports general hypotheses about motivation, feedback, onboarding, multiplayer and procedural content. It is not Roblox-specific unless the paper explicitly studies Roblox.
- **Empirical experience data** from the actual game outranks general patterns when well-defined and comparable.
- **Creator videos, Reels, social posts and competitor observations** are idea sources, not verified platform documentation or proof of causal uplift.
- Record author/date, publication venue, DOI or official URL and what the source can and cannot support.
- Keep recommendations falsifiable: define expected player behavior, metric, cohort, guardrail and test.
- Never invent the Roblox discovery algorithm, weights, benchmarks, player counts or causal effects.
- Do not treat an abstract as enough to copy a design intervention; consult the full paper when available and respect limitations.

## Evidence labels
| Label | Meaning |
|---|---|
| VERIFIED | Confirmed in the intended current project or current official platform source |
| OBSERVED | Directly seen in a playtest, Studio hierarchy, screenshot or log |
| OWNER-PROVIDED | Supplied by the project owner, not independently checked |
| RESEARCH | Supported by a cited paper or reputable empirical source |
| HYPOTHESIS | Plausible game-specific explanation awaiting a test |
| UNKNOWN | Not inspected, unavailable or not independently confirmed |

## Review cadence
Research snapshots in this repo were assembled on **2026-12-20**. This is a dated starting point, not a promise that platform docs stay unchanged. Re-check dynamic Roblox APIs, limits, product rules, eligibility and service rollout before use.


## Skill quality maintenance
Use [SKILL-QUALITY-AND-RESEARCH-STANDARD.md](../docs/SKILL-QUALITY-AND-RESEARCH-STANDARD.md) when adding or materially revising skills. Structural checks are automated; correctness and live-game outcomes still require human review and Studio evidence.
