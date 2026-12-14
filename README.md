# Roblox Studio Pro Skills

A practical, action-oriented skill collection for building, modifying, testing, and polishing real Roblox Studio experiences. It combines the uploaded modeling/UI/VFX/quality/animation skill pack with a game-builder orchestrator and a progression implementation skill.

## Start here

**Use `roblox-game-builder/SKILL.md` as the default entry point whenever the user asks to build, add, fix, improve, or implement something in an existing Roblox game.**

The orchestrator:
- Inspects the actual open Studio place before editing.
- Discovers the tool surface and uses the correct `studio_id`.
- Routes the work to the right domain skill.
- Makes real Studio edits when tools are available.
- Tests the change in Play mode, inspects screenshots/console output, and repairs observed defects.
- Saves a place version but never publishes without explicit approval.

Read `AGENT_EXECUTION_CONTRACT.md` before running any skill. It defines safe edits, approvals, persistence, tool discovery, and completion reporting.

## Skills included

| Skill | Focus |
|---|---|
| `roblox-game-builder` | Main action orchestrator: inspect → plan → edit → playtest → verify |
| `roblox-progression-builder` | First-session activation, core loops, upgrades, quests, mastery, economy, progression implementation |
| `roblox-gameplay-systems` | Round lifecycle, territory capture, combat, scoring, rewards and server/client gameplay systems |
| `roblox-gameplay-systems` | Round lifecycle, territory capture, combat, scoring, rewards, server/client gameplay systems |
| `roblox-detailed-modeling` | 3D props, weapons, skins, buildings, pets, vehicles, Blender/Studio workflow |
| `roblox-cartoon-ui` | HUDs, shops, inventory, quest panels, responsive UI, gamepad/accessibility |
| `roblox-custom-vfx` | Server-triggered/client-rendered VFX, telegraphs, impacts, auras, cleanup/performance |
| `roblox-quality-fiver` | Read-only audit, environment polish, geometry/material/lighting verification |
| `roblox-animation-rig` | R6/R15/prop rigging, animation, retargeting, cutscenes, stress tests |

## Companion growth agent

For strategy and analytics, install the companion repository in the same skill environment:

**[NexusDigitalStudioPK/roblox-growth-intelligence-agent](https://github.com/NexusDigitalStudioPK/roblox-growth-intelligence-agent)**

The growth agent diagnoses concept, discovery, onboarding, retention, monetization, progression, and experiments. This builder repository turns those findings into actual changes in the open Studio place.

Recommended combined workflow:
1. Growth agent identifies the player problem and prioritized changes.
2. `roblox-game-builder` converts the chosen change into an exact Studio implementation.
3. `roblox-progression-builder` or a specialist skill creates the server/client/data/UI changes.
4. Studio playtests verify the behavior; measured analytics later determine whether the change helped.

Do not stop at a growth report when the user has asked for implementation and Studio tools are connected.

## Install

Keep each skill folder intact in your agent's configured skills directory. Example layout:

```text
skills/
  roblox-game-builder/SKILL.md
  roblox-progression-builder/SKILL.md
  roblox-gameplay-systems/SKILL.md
  roblox-detailed-modeling/SKILL.md
  roblox-cartoon-ui/SKILL.md
  roblox-custom-vfx/SKILL.md
  roblox-quality-fiver/SKILL.md
  roblox-animation-rig/SKILL.md
```

Install the growth agent from its own repository beside these folders. The user can invoke the orchestrator with requests such as:
- "Inspect my open game and fix the broken round-start flow."
- "Add the best genre-fit progression loops to this game and implement them."
- "Improve the shop UI, wire it to the real inventory, and test mobile."
- "Add a combat telegraph VFX that only plays after the server validates the attack."
- "Audit my map, fix the top three safe environment issues, and show before/after proof."

## Studio MCP connection

The skills use the official Roblox Studio MCP when it is available. Enable it in Studio under Assistant → … → Manage MCP Servers → Enable Studio as MCP server. Each Studio tool call must target the correct studio instance.

Official setup and tool reference: https://create.roblox.com/docs/studio/mcp

If Studio is not connected or a required tool is missing, the agent must not pretend to have changed the game. It should still provide exact repository code/paths and state the live-game blocker.

## Safety and budget

- Default development/asset/marketing budget: **$0 / 0 Robux**.
- No fake visits, bots, click farms, paid assets, paid plugins, or advertising spend.
- Preserve the current game's architecture and player data.
- Server owns rewards, damage, inventory, purchases, and progression; clients only request/display.
- Scripts under `scripts/` are reviewed starter templates, not blind commands.
- Save checkpoints before substantial edits. Never publish without explicit approval.
- Do not run global Lighting, anchoring, UI replacement, or data migration changes without inspecting their impact.

## Source archive review

The owner-supplied 27-file builder archive was reviewed and its useful modeling, UI, VFX, environment and animation techniques were incorporated. Unsafe global scene/GUI/physics operations were replaced with scoped, dry-run, or read-only variants. See [docs/SUPPLIED-SOURCE-PACK-REVIEW.md](docs/SUPPLIED-SOURCE-PACK-REVIEW.md) for the exact decisions.

## Source and licensing

This repository includes a skill pack based on the source archive supplied by the repository owner, with safety and execution instructions revised for action-oriented use. No open-source license has been declared. Unless a license is added, default copyright applies; do not assume unrestricted redistribution outside this repository.

## Quality checks

Run the repository checks with:

```bash
python -m unittest discover -s tests -v
python -m compileall -q .
```

Luau scripts must still be validated in Roblox Studio. Python compilation is not a substitute for Blender or Studio runtime tests.
