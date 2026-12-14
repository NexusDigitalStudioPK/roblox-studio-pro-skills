# Growth Agent ↔ Studio Builder Integration

## Repositories

- Growth / monetization / discovery / analytics: https://github.com/NexusDigitalStudioPK/roblox-growth-intelligence-agent
- Studio implementation skills: https://github.com/NexusDigitalStudioPK/roblox-studio-pro-skills

Install both repositories' skill folders in the same agent skills directory. Do not merge the two repositories by overwriting one with the other.

## Responsibility split

### Growth agent owns
- Concept and market differentiation.
- Public experience-page and competitor research.
- Creator Analytics interpretation, discovery attribution, retention diagnosis, monetization fairness, experiment design.
- Prioritization and expected player-behavior change.
- Progression architecture and economy design.

### Studio builder owns
- Inspecting the actual open DataModel and current scripts.
- Mapping recommendations to actual instance/script paths.
- Implementing server/client/data/UI/asset changes.
- Creating new ModuleScripts, Scripts, LocalScripts, folders, remotes, and UI only where required.
- Playtesting, inspecting visual/runtime results, and repairing defects.
- Reporting exact paths changed and test evidence.

## Required handoff

A growth recommendation is not a Studio implementation. Convert it to this handoff before editing:

1. Player problem and evidence label (FACT / OBSERVATION / HYPOTHESIS / UNKNOWN).
2. Proposed player-facing behavior.
3. Exact server-side gameplay/state change.
4. Exact client UI/feedback change.
5. Data/save impact and migration plan.
6. Remotes/events and server validation.
7. Analytics milestone/event and guardrail.
8. Acceptance criteria, playtest scenarios, rollback.

The Studio builder must verify all paths and current behavior before applying the handoff. The handoff is not permission to overwrite unrelated systems, reset player data, or publish.

## Default task routing

- "How do I grow this game?" → growth agent first; no Studio edits unless asked.
- "Implement the recommended progression changes" → growth progression playbook + `roblox-progression-builder` + `roblox-game-builder`.
- "Build a new feature" → `roblox-game-builder`, then the matching UI/model/VFX/animation skill.
- "Fix a bug in my game" → inspect actual scripts first; implement the smallest fix; test normal and regression paths.
- "Polish the map" → `roblox-quality-fiver`; read-only scan first, targeted approved batches after.
- "Make a shop/quest/progression UI" → `roblox-cartoon-ui` plus the server/progression skill.

## Studio actions

When connected, use the official tools available in the current session. Common actions include:
- Read/inspect: `list_roblox_studios`, `get_studio_state`, `search_game_tree`, `inspect_instance`, `script_read`, `script_grep`.
- Edit: `multi_edit`, `execute_luau`.
- Test: `start_stop_play`, `character_navigation`, `screen_capture`, `get_console_output`.
- Skills: `list_skills`, `skill`, `create_skill`, `edit_skill` if exposed by the active tool surface.

Tool schemas change; use the live tool list and pass the correct studio_id to every Studio operation.
