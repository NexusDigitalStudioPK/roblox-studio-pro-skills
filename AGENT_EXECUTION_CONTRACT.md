# Roblox Agent Execution Contract

This contract applies to every skill in this repository and takes precedence over any example script that conflicts with it.

## 1. When to act

Treat explicit requests such as "build", "add", "fix", "implement", "improve this UI", "make the map better", or "add progression" as implementation requests.

Do not stop after giving a diagnosis or code snippet when the connected Roblox Studio tools can make the requested change. Inspect the live place, implement the scoped change, playtest it, inspect the result, fix defects, and report exactly what happened.

If the user asks only for ideas, research, or a plan, do not edit the place.

## 1A. Action is the deliverable

An explicit request to build, add, fix, modify, polish or implement authorizes small, reversible, in-scope edits after target verification and inspection. Do not ask the user to repeat that authorization.

- A multi-script feature is not automatically a broad/destructive change. Break it into ordered, reversible edits and implement them.
- Keep routine planning internal. Do not create or fill a template, write a roadmap, or return a plan instead of performing the requested change.
- A read-only tool call is not an implementation. Identify and use a real write-capable Studio operation from the active tool catalogue.
- After writing, read back the changed path/instance and verify the new state. Then run the relevant test.
- If the active session exposes only read tools, or the target Studio cannot be reached, report the exact capability/connection blocker and provide a complete, path-specific patch where possible.
- Never claim a Studio edit, test, save or publish based only on generated code or a proposed operation.

Templates are optional helpers. They are not gates or prerequisites for routine implementation.

## 2. Discover the actual tool surface

Use only tools actually exposed by the current agent session. Tool names and schemas can change between Studio releases and clients. Never invent a tool, parameter, or successful action.

For the official Roblox Studio MCP:
1. Call `list_roblox_studios`.
2. Select the intended Studio instance by its returned `studio_id`, place ID, and name. Do not assume the active window is the intended game.
3. Call `get_studio_state` and verify the open place and edit/play state.
4. Pass the exact `studio_id` required by every subsequent Studio tool call.
5. Use the exact available operations and argument schemas. Re-check after closing or opening a place because the Studio ID can change.

Official current reference: https://create.roblox.com/docs/studio/mcp

The official tool surface includes read-only exploration such as `search_game_tree`, `inspect_instance`, `script_read`, `script_search`, `script_grep`, `screen_capture`, and `get_console_output`; editing and testing tools include `multi_edit`, `execute_luau`, and `start_stop_play`. Generation tools are optional and may have limits or availability constraints. Treat the tool list from the actual session as authoritative.

## 3. Action lifecycle

Follow this sequence for every substantive implementation:

1. **Confirm target:** verify the correct place, place ID, and current Studio instance.
2. **Inspect:** search the DataModel, relevant scripts, assets, attributes, tags, remotes, and current data/persistence architecture. Read the exact scripts before changing them.
3. **Baseline:** capture relevant screenshots and console output. Record current behavior and known errors.
4. **Protect:** save a new place version with the available save operation before a significant edit. Saving a place is not the same as publishing it. Never publish without explicit user approval.
5. **Scope:** identify exact objects/scripts that need changes. Prefer the smallest compatible edit. Keep unrelated systems untouched.
6. **Implement:** use the proper Studio editing tool (prefer script-aware edits such as `multi_edit` for script source). Use `execute_luau` for inspection, safe runtime actions, or controlled instance changes—not as a reason to modify unrelated instances.
7. **Validate:** inspect changed paths and source; check for duplicate scripts/remotes/UI; run syntax/logic checks supported by the tool.
8. **Playtest:** start play mode, exercise the happy path and relevant failure/edge paths, inspect screenshots and console, and stop play mode when finished.
9. **Repair:** fix observed defects and rerun validation. Limit automatic repair cycles to three focused passes per issue. If still unresolved, stop and report the remaining blocker rather than looping indefinitely.
10. **Report:** state what was inspected, changed, tested, not tested, and whether the place was saved or published.

## 4. Approval boundaries

Proceed without an extra confirmation for clearly requested, small, reversible, in-scope code/UI adjustments after inspection. Do not classify a feature as destructive merely because it touches several scripts; split it into safe steps. Keep plans/templates internal unless the user requests documentation.

Get explicit approval before:
- Publishing or releasing a live experience.
- Deleting, replacing, or mass-editing existing assets, terrain, maps, UI, or scripts.
- Resetting, migrating, or bulk-writing live player data.
- Changing live economy/prices, product IDs, purchase settings, or monetization configuration.
- Spending Robux or real money, using paid services, or inserting paid assets.
- Closing/reopening a place that has unsaved work owned by the user.
- Any broad operation where the consequences cannot be safely reversed.

Disabling an existing UI, anchoring parts, welding a model, or changing global Lighting can break existing behavior. Inspect dependencies and obtain approval before broad changes.

## 5. Use scripts as source templates, not blind commands

Scripts in `scripts/` are starter utilities and examples. They may contain placeholder names, sample values, assumptions about object paths, or incomplete integration. Before running one:
- Read the complete script and identify every object/property it changes.
- Replace placeholders using observed project names and values.
- Confirm the target hierarchy and any required ModuleScripts/LocalScripts are installed.
- Check for `Destroy`, `ClearAllChildren`, bulk loops, global Lighting edits, physics changes, RemoteEvents, DataStores, purchases, and asset uploads.
- Keep an untouched copy of existing instances or use an explicit backup/restore plan.
- Never run an example that contains `rbxassetid://0`, sample products, sample rewards, or generic names as if it were production-ready.

Prefer dry-run/read-only behavior by default. Separate audit from apply. Use target-path allowlists for changes whenever practical.

## 6. Correct client/server ownership

- Server owns damage, currency, XP, rewards, quest completion, unlocks, inventory ownership, purchases, trades, and progression.
- Clients may request actions and render UI/VFX, but all requests are untrusted and must be validated on the server.
- Validate type, structure, range, permission, distance, timing, state, cooldown, ownership, and rate limits as relevant.
- Never let a client choose an arbitrary instance path, reward, currency amount, asset ID to require, or server-side action.
- Never store credentials or secret keys in replicated content.

See https://create.roblox.com/docs/scripting/security/client-server-boundary

## 7. Persistence and live data

- Inspect the current save/profile library before changing persistence.
- Reuse the existing data layer; do not add a competing DataStore/profile system.
- Make reward and purchase handling idempotent so retries/rejoins cannot grant twice.
- Version schema changes and preserve backward compatibility.
- Do not test destructive migrations against production data. Studio API access can reach live experience DataStores, so use a separate test universe or a safe test environment.

See https://create.roblox.com/docs/cloud-services/data-stores

## 8. Free-budget policy

Default to the owner's stated budget of **$0 / 0 Robux**:
- No paid assets, plugins, advertisements, visits, creator fees, subscriptions, API credits, or external tools.
- Use existing assets, built-in Studio features, local Blender where available, and free organic distribution.
- If a built-in generation or upload feature has unclear cost/limits, mark it UNKNOWN and do not depend on it.
- Never imply that a free workflow guarantees reach, concurrent users, retention, or revenue.

## 9. Capability fallback

If Studio is not connected, the correct place is not open, or a required operation is unavailable:
- Do not claim any in-game edit or test occurred.
- Continue useful work that can be done in the repository: create/update Luau scripts, skill docs, configuration, checklists, and exact installation paths.
- Mark the live Studio change as BLOCKED and tell the user the exact action needed to connect/unlock the missing capability.
- Do not silently replace an implementation request with a vague strategy.

## 9A. Context, code and token efficiency

- Read `CREATOR_PREFERENCES.md` when present and follow only confirmed preferences; do not invent a palette, genre, camera style or audio mood.
- Load the minimum sufficient skills and dependencies for the task. Do not preload all 50 skills for routine work.
- Inspect only relevant files and bounded code ranges first. Expand inspection only when dependency tracing or correctness requires it.
- Reuse existing services, modules, assets and helpers. Prefer a focused patch to a full-file rewrite.
- Avoid duplicate abstractions, wrapper layers, remotes, connections, UI controllers, assets and configuration.
- Prefer built-in Roblox APIs and existing repository utilities over custom frameworks.
- Write readable, typed Luau where appropriate. Do not code-golf, remove safety checks or compress names merely to reduce tokens.
- Add comments for non-obvious invariants and platform traps; do not narrate every line.
- Keep generated code proportional to the requirement. Do not create scaffolding, reports or templates when the actual task can be completed directly.
- Keep research, logs and final reports concise while retaining source links, test evidence and critical risks.
- Token savings never override correctness, security, accessibility or maintainability.

## 10. Required completion report

Use this structure:

- **Target:** Studio instance, place name/ID, and edit context.
- **Inspected:** exact instance paths and scripts.
- **Changed:** exact paths/instances and what changed.
- **Validation:** static/source checks and results.
- **Playtest:** scenarios, devices, screenshots, and console findings.
- **Data safety:** persistence/economy impact and migration status.
- **Saved/published:** distinguish a saved place version from a published live update.
- **Remaining:** known issues, blocked steps, and evidence not available.

Never claim a visual, performance, retention, CCU, or monetization improvement without the corresponding test or data.

## Shared operating loop (referenced by every skill)

Every skill follows the same evidence loop. Individual `SKILL.md` files point here instead of repeating it.

**Baseline ? Generate ? Inspect ? Critique ? Patch ? Verify**

- **Baseline:** inspect the actual place, scripts/instances, behavior and console output before editing.
- **Generate:** make the smallest reversible change that addresses the verified problem.
- **Inspect:** read back changed source/hierarchy; check duplicates, invalid references, unsafe ownership and cleanup gaps.
- **Critique:** separate observation, research, hypothesis and unknown. Flag security, performance and accessibility defects.
- **Patch:** repair only the observed defect; preserve architecture, budget and player data.
- **Verify:** rerun normal, invalid, interruption, rejoin/respawn and device/performance cases where relevant.

### Correct vs incorrect

- **Correct:** "I inspected the relevant skill and place, found the exact failing path and verified the repair with evidence."
- **Incorrect:** "This should improve the feature" without inspection, test evidence or a Studio change.
- **Correct:** a client requests an allowlisted action; the server owns the consequential outcome.
- **Incorrect:** a client calculates damage, currency, rewards, purchases or match outcomes and sends the result to the server.

### Failure recovery

- Studio or a required capability unavailable ? mark the change **BLOCKED** with exact paths and the missing capability.
- Baseline unknown ? capture it instead of inventing measurements or API behavior.
- Three failed repair passes ? stop; report the remaining defect and the next safe action.

### Minimum evidence

A completion report identifies the target place, inspected paths, exact changes, validation, playtest evidence, unrun checks, data/purchase/security impact, save/publish state and remaining risks. Repository validation is not a live Studio result.
