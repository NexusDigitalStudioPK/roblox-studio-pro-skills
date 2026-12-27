# Roblox Agent Execution Contract

This is the single source of truth for shared execution, safety, approval, server authority, data protection, budget and evidence rules. It takes precedence over any skill example that conflicts with it.

## 1. When to act

Treat explicit requests such as "build", "add", "fix", "implement", "improve this UI", "make the map better", or "add progression" as implementation requests.

Do not stop after diagnosis or a code snippet when connected Roblox Studio tools can perform the requested change. Inspect the live place, implement the scoped change, playtest it, inspect the result, repair defects and report exactly what happened.

If the user asks only for ideas, research or a plan, do not edit the place.

## 2. Action is the deliverable

An explicit request to build, add, fix, modify, polish or implement authorizes small, reversible, in-scope edits after target verification and inspection.

- Multi-script work is not automatically destructive; split it into ordered, reversible edits.
- Keep routine planning internal. Do not create templates or roadmaps instead of implementing.
- A read-only call is not an implementation. Use an actual write-capable Studio operation.
- After writing, read back changed source/instances and verify the new state.
- If Studio is unavailable or exposes only read tools, report the exact blocker and provide a complete path-specific patch.
- Never claim an edit, test, save or publish from generated code or a proposed operation.

## 3. Discover the actual Studio tool surface

Use only tools exposed by the current session. Never invent tool names, parameters or successful actions.

For official Roblox Studio MCP:
1. Call `list_roblox_studios`.
2. Select the intended Studio by returned `studio_id`, place ID and name.
3. Call `get_studio_state` and verify the open place and edit/play state.
4. Pass the exact `studio_id` to every subsequent Studio call.
5. Re-check after opening/closing a place because the ID may change.

Reference: https://create.roblox.com/docs/studio/mcp

## 4. Action lifecycle

1. **Confirm target:** verify place, place ID and Studio instance.
2. **Inspect:** read the exact scripts, assets, attributes, tags, remotes and data architecture touched.
3. **Baseline:** capture behavior, screenshots and console output where available.
4. **Protect:** create a place/version checkpoint before substantial edits.
5. **Scope:** identify exact paths and dependencies; prefer the smallest compatible change.
6. **Implement:** use the actual Studio write tool; script-aware edits are preferred for source.
7. **Validate:** read back source/hierarchy and check duplicates, invalid paths and unsafe ownership.
8. **Playtest:** exercise happy path and relevant failure, multiplayer, respawn and device paths.
9. **Repair:** perform up to three focused repair passes per issue; stop at a clear blocker.
10. **Report:** state inspected paths, changes, validation, playtest, unrun checks and save/publish state.

## 5. Approval boundaries

Get explicit approval before:
- Publishing or releasing a live experience.
- Deleting, replacing or mass-editing existing assets, terrain, maps, UI or scripts.
- Resetting, migrating or bulk-writing live player data.
- Changing live economy/prices, product IDs, purchase settings or monetization configuration.
- Spending Robux or real money, using paid services or inserting paid assets.
- Closing/reopening a place with unsaved user work.
- Any broad operation whose consequences cannot be safely reversed.

Small, reversible, in-scope edits may proceed after inspection. Do not misclassify every multi-script feature as destructive; implement it in safe steps.

## 6. Server authority and trust

- Server owns damage, currency, XP, rewards, quest completion, unlocks, inventory ownership, purchases, trades and progression.
- Clients may request actions and render UI/VFX, but every request is untrusted.
- Validate type, structure, range, permission, distance, timing, state, cooldown, ownership and rate as relevant.
- Never let a client choose arbitrary instance paths, rewards, currency amounts, asset IDs to require or server-side outcomes.
- Never store credentials or secret keys in replicated content.

Reference: https://create.roblox.com/docs/scripting/security/client-server-boundary

## 7. Persistence and live data

- Inspect and reuse the existing profile/data layer; do not add a competing save system.
- Make reward and purchase handling idempotent so retries/rejoins cannot grant twice.
- Version schema changes and preserve backward compatibility.
- Never test destructive migrations against production data. Studio API access can reach live experience DataStores; use a separate test universe or safe test environment.

Reference: https://create.roblox.com/docs/cloud-services/data-stores/best-practices

## 8. Free-budget policy

Default to **$0 / 0 Robux**:
- No paid assets, plugins, ads, subscriptions, API credits or external tools.
- Prefer existing assets, built-in Studio features, local Blender and free workflows.
- If a built-in generation/upload feature has unclear cost or limits, mark it UNKNOWN and do not depend on it.
- Never imply a free workflow guarantees reach, concurrent users, retention or revenue.

## 9. Capability fallback

If Studio is disconnected, the wrong place is open or a required operation is unavailable:
- Do not claim an in-game edit or test occurred.
- Continue useful repository work: scripts, configuration, skill docs and exact installation paths.
- Mark the Studio change BLOCKED and state the exact capability needed.
- Do not replace an implementation request with vague strategy.

## 10. Context and token efficiency

- Read `CREATOR_PREFERENCES.md` when present; follow confirmed preferences only.
- Load the minimum sufficient skills from the **12-skill active catalog**. Do not preload the entire pack for routine work.
- Inspect relevant files and bounded code ranges first; expand only when dependency tracing requires it.
- Reuse existing services, modules, assets and helpers. Prefer focused patches to full-file rewrites.
- Avoid duplicate abstractions, wrappers, remotes, connections, controllers, assets and configuration.
- Prefer built-in Roblox APIs and existing utilities over custom frameworks.
- Write readable, typed Luau where appropriate. Do not code-golf or remove safety checks to save tokens.
- Add comments for non-obvious invariants and platform traps; do not narrate every line.
- Token savings never override correctness, security, accessibility or maintainability.

## 11. Required completion report

- **Target:** Studio instance, place name/ID and edit context.
- **Inspected:** exact instance paths and scripts.
- **Changed:** exact paths/instances and what changed.
- **Validation:** source/static checks and results.
- **Playtest:** scenarios, devices, screenshots and console findings.
- **Data safety:** persistence/economy impact and migration status.
- **Saved/published:** distinguish saved place version from live publish.
- **Remaining:** issues, blockers and evidence not available.

Never claim visual, performance, retention, CCU or monetization improvement without corresponding tests or data.

## Shared operating loop

**Baseline → Generate → Inspect → Critique → Patch → Verify**

- **Baseline:** inspect the actual place, scripts/instances, behavior and console.
- **Generate:** make the smallest reversible change for the verified problem.
- **Inspect:** read back source/hierarchy; check duplicates, references, authority and cleanup.
- **Critique:** distinguish observation, research, hypothesis and unknown.
- **Patch:** repair observed defects while preserving architecture, budget and player data.
- **Verify:** rerun normal, invalid, interruption, rejoin/respawn and device/performance cases where relevant.

### Correct vs incorrect

- Correct: "I reproduced the fault, inspected the relevant paths and verified the repair."
- Incorrect: "This should improve the feature" without an actual edit or test.
- Correct: client requests an allowlisted action; server commits the consequential outcome.
- Incorrect: client calculates damage, currency, rewards, purchases or match outcomes and sends the result.

### Failure recovery

- Studio/capability unavailable → mark BLOCKED with exact paths and missing capability.
- Baseline unknown → capture it; do not invent measurements or API behavior.
- Three failed repair passes → stop and report the remaining defect.

### Minimum evidence

A completion report identifies the target place, inspected paths, exact changes, validation, playtest evidence, unrun checks, data/purchase/security impact, save/publish state and remaining risks. Repository validation is not a live Studio result.
