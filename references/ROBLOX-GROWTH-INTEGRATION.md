# Integrated Roblox Growth Intelligence ↔ Studio Builder Workflow

## One source of truth

Growth intelligence, Studio implementation and specialist skills are maintained in this single repository:

- `roblox-growth-intelligence-agent/` — discovery, concept, research, analytics, retention, economy, progression architecture and experiments.
- `roblox-game-builder/` — live Studio inspection, implementation, playtesting, repair and reporting.
- `roblox-gameplay-systems/`, `roblox-progression-builder/`, `roblox-cartoon-ui/`, `roblox-custom-vfx/`, `roblox-detailed-modeling/`, `roblox-animation-rig/`, `roblox-quality-fiver/` — implementation specialists.

There is no companion-repository dependency. Install relevant skill folders from this repository in the same agent skill environment.

## Responsibility split

### Growth intelligence owns
- Concept and market differentiation.
- Public experience-page and competitor research.
- Creator Analytics interpretation, discovery attribution and retention diagnosis.
- Monetization fairness, experiment design and evidence quality.
- Prioritization, intended player behavior, metrics and guardrails.
- Progression architecture and economy assumptions.

### Studio builder owns
- Inspecting the actual open DataModel and current scripts.
- Mapping recommendations to actual instance/script paths.
- Implementing server/client/data/UI/asset changes.
- Creating new ModuleScripts, Scripts, LocalScripts, folders, remotes and UI only where required.
- Playtesting, inspecting visual/runtime results and repairing defects.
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
8. Acceptance criteria, playtest scenarios and rollback.

The Studio builder must verify all paths and current behavior before applying the handoff. It is not permission to overwrite unrelated systems, reset player data or publish.

## Default task routing

- Growth strategy/audit → growth skill first; no Studio edits unless requested.
- Implement a growth/progression recommendation → growth diagnosis → `roblox-game-builder` → relevant specialist skills.
- Build a new feature → `roblox-game-builder`, then matching specialist skill.
- Fix a bug → inspect actual scripts, make the smallest fix and test normal/regression paths.
- Polish the map → `roblox-quality-fiver`; read-only scan first, targeted approved batches after.
- Shop/quest/progression UI → `roblox-cartoon-ui` plus the skill owning the underlying state.

## Studio actions

Use only tools exposed in the current session. Common capabilities include read/inspect (`list_roblox_studios`, `get_studio_state`, `search_game_tree`, `inspect_instance`, `script_read`, `script_grep`), edit (`multi_edit`, `execute_luau`), and test (`start_stop_play`, `character_navigation`, `screen_capture`, `get_console_output`). Tool schemas change; inspect the live tool list and use the correct `studio_id`.