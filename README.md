# Roblox Studio Pro Skills

A collection of AI-agent skill guides, Luau utilities, and Blender workflows for higher-quality Roblox Studio development.

## Included skills

| Skill | Focus |
|---|---|
| `roblox-detailed-modeling` | Blender `bpy`/`bmesh` modeling, UV/PBR workflow, FBX export, and Studio parity checks |
| `roblox-cartoon-ui` | Stylized and AAA-inspired Roblox HUDs, shops, inventories, interaction states, and UI audits |
| `roblox-custom-vfx` | Gameplay-driven visual effects, server-authoritative triggers, cleanup, and mobile budgets |
| `roblox-quality-fiver` | Environment audits, geometry/material/lighting polish, and in-game verification |
| `roblox-animation-rig` | Blender/Studio rigging, animation sequencing, stress tests, and scripted cutscenes |

## Repository contents

The original source bundle is included as `roblox-studio-pro-skills.zip`. It contains each skill's `SKILL.md`, reference notes, and scripts. Extract it at the repository root to restore the complete folder structure:

```bash
unzip roblox-studio-pro-skills.zip
```

The extracted directories are designed to be used as agent skills. Keep each skill folder intact so its relative links to `references/` and `scripts/` continue to work.

## Important notes

- These materials are workflow guides and starter utilities, not a guarantee that generated assets or code are production-ready. Review and test changes in a copy of your Roblox place before shipping.
- Some skill instructions assume access to Roblox Studio MCP tools and/or Blender. Those integrations are external prerequisites and are not bundled here.
- Replace example names, asset IDs, paths, and project-specific settings before running scripts.
- The repository does not currently declare an open-source license. Unless a license is added, default copyright applies; do not assume permission to redistribute or use the contents beyond applicable law.

## Contributing

Please submit focused pull requests with a clear description, reproduction steps, and Studio/Blender version details where relevant.
