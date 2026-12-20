# Compatibility and verification matrix

This repository is a set of Markdown skills and helper assets. It does not bundle a Studio MCP server or pin the user's Roblox Studio installation. Treat the active tool catalogue and the installed Studio as the compatibility authority for every live edit.

## What CI currently proves

| Surface | Tested configuration | Evidence | Does not prove |
|---|---|---|---|
| Skill manifests, routing, packs and Python tests | GitHub Actions on the PR head; Python 3.11 where configured | Passing workflow runs linked from PR checks | Correctness of every instruction or live Studio behavior |
| Luau formatting/lint/type fixtures | Versions pinned in `configs/toolchain.json`; CI installs those exact versions | Roblox Studio Pro v2 validation workflow | Whole-place type correctness or runtime behavior |
| Blender scripts | Headless Blender CI version shown in workflow logs | Blender validation workflow | Model quality, GPU/model inference or target Studio import |
| Roblox Studio | No fixed Studio release is pinned by the repository | NOT RUN in repository CI | Compatibility with a particular Studio release |
| Roblox Studio MCP | Official MCP is discovered at runtime; no server build/version is exposed by this skill repository | Use tool discovery steps in `AGENT_EXECUTION_CONTRACT.md` | That a named tool exists in another client or has a stable schema |
| Agent clients | Markdown/frontmatter skill loading; no client version compatibility suite is published | Install guide and generated subsets | Tool exposure, context limits or behavior for every agent client |
| Devices | No physical device matrix is run by repository CI | Mark device cases NOT RUN until tested | Mobile, console, VR or low-end device behavior |

## Record a real session

For a Studio validation report, record:
- Studio version/build from the running app.
- Agent client and version.
- MCP server identity/version if the client exposes it; otherwise write `not exposed`.
- Place and universe identity, target device/input mode, place version and test date.
- Exact tools discovered and called, including whether each was read-only or write-capable.
- Results and evidence for each scenario, with `PASS`, `FAIL`, `BLOCKED` or `NOT RUN`.

Do not infer a version from a tool name. If the Studio/MCP API changes, re-discover tools, re-open current Creator Hub docs and run a small non-destructive read/write verification before relying on a workflow. Never publish during compatibility probing.

## Current official references

- [Roblox Studio MCP](https://create.roblox.com/docs/studio/mcp)
- [Studio testing modes and Device Simulator](https://create.roblox.com/docs/studio/testing-modes)
- [Luau type checking](https://create.roblox.com/docs/luau/type-checking)

This matrix reports repository verification boundaries, not a promise that every combination is supported.


## Offline work versus Studio work

| Work | Can be done from the repository alone? | Evidence boundary |
|---|---|---|
| Read skills, plan changes, inspect checked-in Luau, docs and project files | Yes | Does not prove the live place matches the checkout |
| Generate a focused subset, run Python validators/tests, format/lint/type-check listed Luau files, build the Rojo demo | Yes, with the pinned tools available | Static or build evidence only; does not prove Studio runtime behavior |
| Run deterministic tests for pure Luau modules | Yes, when a Luau CLI or an explicitly configured test runner is available | Does not prove Roblox engine/service integration |
| Inspect or edit a running place, read back live instances, run a Studio playtest, inspect server/client output | No | Requires a connected, permitted Studio MCP session and the exact live tool operations |
| Validate console/VR/phone behavior, multiplayer latency or published analytics | No | Requires the corresponding device, multiple clients or authorized live environment |
| Upload assets, read/write cloud data or publish a place through Open Cloud | No | Requires explicitly configured credentials, least-privilege access and separate approval for consequential actions |

The repository has **no Luau unit-test runner configured today**. The current Luau CI checks formatting, linting and selected type contracts and builds a demo place; it does not execute Luau unit tests. Add TestEZ, Jest-Lua or another runner only when the target project chooses and pins it. Keep pure logic separable from engine services so it can be tested without pretending service mocks are live Roblox behavior.

## Installing a skill subset into an agent

1. From the repository root, list available packs and build the smallest suitable subset:
   `python scripts/build_skill_subset.py --list-packs`
   `python scripts/build_skill_subset.py --pack <pack-id> --output dist/<pack-id>`
2. Inspect the generated folder and its included `SKILL.md` files. Keep the relative skill-folder structure intact.
3. Copy the generated skill folders into the skills directory configured by the selected agent client, or register that generated directory using the client's supported skills setting.
4. Restart or refresh the client if its skill loader requires it, then ask it to list/read one included skill and confirm the trigger works.
5. For live Roblox work, separately connect Studio MCP and verify the actual discovered tools. Loading Markdown does not connect Studio.

This is a portable Agent Skills-style folder layout, but this repository does not publish a client-version compatibility suite. Client-specific installation paths and discovery behavior can change; use the selected client's current official instructions instead of assuming a path. BloxBot-specific setup is documented in [BLOXBOT-INTEGRATION.md](BLOXBOT-INTEGRATION.md).

## Troubleshooting

| Symptom | Check | Safe next step |
|---|---|---|
| Agent does not load a skill | Confirm the generated subset contains the skill folder and a valid `SKILL.md`; check the client's configured skills directory and refresh/restart behavior | Test with one small skill and inspect the client's loaded-skill view/log |
| Studio is not connected or no Studio tools appear | Confirm the Studio plugin/MCP is running, the client has the right connection, and tool discovery completed | Reconnect, rediscover tools and use a read-only inspection first; report Studio-dependent work BLOCKED until then |
| Wrong `studio_id` or wrong place appears | Compare the selected session/place identity with the user's target and inspect the live hierarchy read-only | Stop before writing; select the correct session, then verify identity again |
| Read works but write is denied | Check MCP permissions, client consent, place edit access and whether the operation is supported by the discovered tool | Do not work around denied access; keep changes as a proposed patch and report the exact permission blocker |
| Save failed or save result is unclear | Re-read the target state and inspect Studio/tool output for an explicit result | Do not claim saved; retry only after understanding whether the prior write partially applied |
| User asked for a publish | Confirm the place/version, destination and explicit approval; distinguish local save from publish | Prepare and verify the artifact first; publish only through an authorized tool after approval |
| Luau tests are missing | Check whether the project has pinned Luau CLI/TestEZ/Jest-Lua dependencies and a runnable test command | Mark unit execution NOT RUN; do not treat static checks or demo build as unit/runtime tests |
