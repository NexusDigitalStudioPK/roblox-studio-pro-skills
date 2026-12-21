# BloxBot Integration — Roblox Studio Pro 50-Skill Pack

This guide describes the repository contract without assuming a specific BloxBot UI version. The exact labels for skill roots, registries and MCP connections can differ by BloxBot build.

## 1. Install the repository as the skill source

Use this repository as the only Roblox Pro skill source:

`NexusDigitalStudioPK/roblox-studio-pro-skills`

Preserve the top-level `roblox-*/SKILL.md` folder layout. Do not flatten the files into one prompt: the relative links to templates, research and the execution contract are part of the system.

Start with the full repository when the agent can index folders. When the runtime has a context or skill-count limit, generate a task pack:
```bash
python scripts/build_skill_subset.py --list-packs
python scripts/build_skill_subset.py --pack combat-and-abilities --output dist/combat-team --zip
```

The generated bundle includes the core baseline, recursively required dependencies, the selected skill manifests, shared contracts, research, templates and filtered registries.

## 2. Set persistent instructions

Use `roblox-growth-intelligence-agent/BLOXBOT-INSTRUCTIONS.md` as the persistent instruction source. Keep it concise; it routes to the 58-skill registry instead of duplicating every specialist description in the prompt.

The main entry point is `roblox-pro-developer/SKILL.md`. The router is `SKILL_ROUTER.md`. The source of truth for skill IDs, triggers, dependencies and templates is `configs/skill-catalog.json`.

## 3. Verify skill loading before editing a game

Ask the active agent to:
1. Identify the Pro Developer entry skill and read it.
2. List the available skill registry or folder root and confirm the expected catalog is present.
3. Select the core baseline and one relevant specialist for a test task.
4. Resolve the specialist's declared dependencies.
5. Name the actual files loaded, without claiming any unavailable file was read.

A good test task is: "Review the existing remote-driven combat ability and identify the smallest safe fix. Do not publish." The agent should route through Pro Developer, Game Builder, Automated QA and the combat/network/security specialists as applicable.

## 4. Connect Roblox Studio separately

Skill installation does not establish a Roblox Studio connection. Connect the supported Roblox Studio MCP for the intended place and verify that the active session exposes:
- Studio instance/place discovery and current place state.
- DataModel search and instance/script reads.
- Write-capable script/instance operations.
- Save/checkpoint support.
- Play mode control and client/server Output or test evidence where supported.

Do not assume tool names or schemas. Discover the current tools from the active BloxBot session. If only read access exists, report the exact limitation rather than claiming implementation.

## 5. Completion proof

For a real implementation, require:
- The intended place and Studio instance are confirmed.
- Relevant source and dependencies are inspected.
- Changes are made through a real write-capable operation.
- Changed paths/instances are read back.
- Relevant tests and playtests are run; unrun checks are marked NOT RUN or BLOCKED.
- A save/checkpoint is distinguished from publication.
- Publishing, destructive replacement, live data migration/reset and live purchase changes remain approval-gated.

## 6. Zero-budget defaults

The pack assumes $0 and 0 Robux. Do not use paid services, plugins, assets, credits or unknown-cost tools. No skill or template grants permission to spend, publish or modify production player data.

## Creator preferences and minimal-context mode

Read root `CREATOR_PREFERENCES.md` before selecting visual, interaction, audio, code-style or workflow defaults. It is intentionally small and stores confirmed preferences only. Use `core/memory/creator-preferences.md` as the update policy; do not write raw conversation history or personal data.

For low-token operation, begin with Pro Developer + Game Builder + Automated QA for actual implementation, then load only the selected specialist set and recursive dependencies. Reuse existing repository scripts and modules. Do not rewrite whole files or create new abstractions when a small compatible patch is enough. Keep code readable; code-golf and omitted safety checks are not token optimization.

The optional `scripts/UIWindowManager.luau` helper manages registered windows; each registered window must own a dedicated ScreenGui. Install it as a ModuleScript only when the target place actually needs the helper, and integrate it with the existing GUI rather than replacing the UI tree. The new `physics-and-3d-world` pack routes rigid-body, terrain and modeling tasks; use Roblox-native runtime physics and the research note for Jolt compatibility boundaries.


## BloxBase research integration

The 60-skill registry includes roblox-bloxbase-trend-intelligence and the bloxbase-trend-research pack. This is a read-only research workflow for BloxBase public trend/game pages and explicitly free templates. The public pages inspected do not document a supported API, webhook, SDK or MCP server, so the repository does not claim API-level integration. Agents must timestamp observations, validate game identity on Roblox, avoid causal claims from player counts, and audit a disposable copy before reusing a template. Paid BloxBase products are excluded by the creator's $0 / 0 Robux policy. See integrations/bloxbase/README.md.
