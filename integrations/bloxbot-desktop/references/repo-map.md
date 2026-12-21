# BloxBot and Roblox repository map

Last checked: 2026-12-20.

| Repository | Access | Role |
|---|---|---|
| https://github.com/NexusDigitalStudioPK/roblox-studio-pro-skills | User-owned; admin/push | Main Roblox implementation, gameplay, UI, VFX, QA, and workflow skills |
| https://github.com/NexusDigitalStudioPK/roblox-growth-intelligence-agent | User-owned; admin/push | Discovery, retention, analytics, experiments, economy, and launch research |
| https://github.com/NexusDigitalStudioPK/sculta | User-owned; admin/push | 3D, VFX, SFX, and creative production pipeline |
| https://github.com/paralov/app-bloxbot-ai | Upstream; read-only | Electron desktop application source identified by the supplied package metadata |

## Packaged build facts

The supplied BloxBot Roblox Pro Complete Edition ZIP contains 282 entries and passed its ZIP integrity check. It includes a Windows x64 GUI executable, resources/app.asar, 35 skill folders, 36 research entries, six templates, and local VFX/SFX MCP engines. The app.asar metadata reports BloxBot 0.16.0 and points to paralov/app-bloxbot-ai.

A package integrity pass is not a Windows GUI launch test. The primary Electron BrowserWindow is initially hidden and shown on ready-to-show; therefore a renderer load failure can leave a process without a visible window. A stale first process can also hold the single-instance lock. Confirm with the diagnostic script before changing files.

## Integration contract

1. Keep the three Nexus-owned repositories as separate sources of truth.
2. Add skills additively; do not overwrite the legacy 35-skill tree or silently change IDs.
3. Preserve source licenses and attribution, particularly for growth-toolkit files and third-party skills.
4. Keep Sculta MCP tools separate from descriptive skill documents.
5. Build Electron changes only from an authorized source checkout/fork. The connected GitHub permission for the upstream app repository is read-only.
6. Never claim the desktop app or Roblox Studio connection is fixed until tested on Windows with a real open Studio place.
