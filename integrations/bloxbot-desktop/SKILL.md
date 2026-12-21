---
name: roblox-bloxbot-desktop
description: Diagnose and maintain the BloxBot Roblox Pro Windows desktop app; use when it shows a loading cursor but no window, fails to launch, has a hidden Electron window, or needs the Roblox skills, growth-intelligence, and Sculta repositories integrated.
---

# BloxBot desktop diagnostics and repository bridge

## Use this skill when
- BloxBot.exe shows the Windows loading cursor but no window.
- The process opens and exits, or remains running without a visible window.
- The user wants their Roblox skills, growth agent, and Sculta repositories connected to BloxBot.

## Safety rules
- Diagnose the exact supplied build before proposing changes.
- Never delete the user's BloxBot projects, chats, OpenCode configuration, or user data as a first-line fix.
- Do not kill a running BloxBot process without approval; an existing process may hold Electron's single-instance lock.
- Do not disable Defender, SmartScreen, firewall, or Windows security.
- Add new skills without overwriting legacy skill IDs. Check provenance, license, dependencies, frontmatter, and local links.
- Keep development and Robux spending at $0. Model-provider inference may still be billable.
- A valid ZIP/ASAR is not proof of a successful Windows GUI launch or live Studio integration.

## Inspected package baseline (2026-12-20)
- Supplied ZIP size: 163,530,525 bytes; 282 entries; ZIP integrity passed.
- Executable: win-unpacked/BloxBot.exe, Windows PE32+ x64 GUI.
- Electron archive: win-unpacked/resources/app.asar.
- app.asar package metadata: name bloxbot, version 0.16.0, main entry dist-electron/main/main.js.
- Packaged contents: 35 specialist skills, 36 research entries, six production templates, and local VFX/SFX MCP engine files.
- Package metadata identifies paralov/app-bloxbot-ai as the Electron source repository. The connected account has read-only access to that upstream repository; it is not a NexusDigitalStudioPK-owned source repo.

## Why a loading cursor with no window is plausible
The inspected Electron main process acquires a single-instance lock, copies packaged skills, registers IPC, creates the primary BrowserWindow hidden, loads dist/index.html, and shows the window only after ready-to-show. A renderer load failure can therefore leave a running process without a visible window. A stale first process can also cause a second launch to exit. These are hypotheses until confirmed by process state and logs.

## Required diagnosis
1. Obtain the path to the extracted BloxBot.exe.
2. Run scripts/diagnose-bloxbot.ps1 from PowerShell.
3. Read diagnostic.txt and electron.log. Check pre-existing processes, app.asar, skill/engine files, process exit status, and window handle.
4. Check Windows Application event logs for Electron/BloxBot crashes.
5. Classify the fault: stale instance, missing package file, renderer load failure, user-data/config issue, Windows runtime/security block, or OpenCode/MCP initialization.
6. Apply the smallest reversible fix only after evidence. Back up user data before modifying it.

Do not assume an OpenCode download failure prevents the main window from opening; the primary BrowserWindow is created separately from the OpenCode IPC calls.

## Sync the user's owned skill repositories

Use scripts/install-roblox-repo-skills.ps1 after extracting the app and while BloxBot is closed. It downloads the three public Nexus-owned repositories from GitHub, copies only folders containing SKILL.md into both OpenCode skill roots, preserves existing folders instead of overwriting them, and retains the Growth Agent MIT and Sculta GPL-3.0 license files. It does not alter the packaged resources/skills tree. Restart BloxBot after the sync. Internet access is required; no paid service or dependency is used.

## Repository integration map
- NexusDigitalStudioPK/roblox-studio-pro-skills: primary Roblox builder, gameplay, UI, VFX, QA, and workflow skills.
- NexusDigitalStudioPK/roblox-growth-intelligence-agent: discovery, retention, analytics, experiments, economy, and launch research.
- NexusDigitalStudioPK/sculta: 3D, VFX, SFX, and creative production pipeline.
- paralov/app-bloxbot-ai: upstream Electron application source, currently read-only to the connected account.

Keep these repositories as separate sources of truth. Integrate additively, preserve each license and provenance, avoid duplicate skill IDs, and keep Sculta MCP tools distinct from skill documentation. To change Electron startup code, obtain an authorized source fork/checkout, use a feature branch, and build/test the Windows package.

## Acceptance checklist
- Windows startup report collected.
- Existing processes and user data preserved.
- Every new skill has valid frontmatter, unique ID, valid local links, and license/provenance.
- New skills are added to resources/skills without deleting legacy content.
- Electron code fixes are rebuilt from source.
- Windows GUI launch and live Studio MCP are tested separately.
- Final report separates verified results from remaining blockers.
