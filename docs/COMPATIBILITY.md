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

Build only the skills needed for the task:

```bash
python scripts/build_skill_subset.py --pack combat-and-abilities --output dist/combat-and-abilities
```

Keep each skill as a folder containing its `SKILL.md`; preserve any relative `assets/`, `references/` and `scripts/` directories. Copy the generated skill folders into a supported project-level skills directory:

| Client | Project directory | Local check |
|---|---|---|
| Codex | `.agents/skills/` | Start a new session and ask it to invoke one included skill |
| Cursor | `.agents/skills/` or `.cursor/skills/` | Open Customize → Skills or invoke the skill in Agent chat |
| Claude Code | `.claude/skills/` | Start Claude Code in the repository and check the `/` skill menu |

For a direct local one-line installation with GitHub CLI, use the generated subset as the source and select the client/scope:
`gh skill install ./dist/combat-and-abilities <skill-name> --from-local --agent codex --scope project`
Check `gh skill install --help` first; availability and argument support depend on the installed CLI version. This repository has no tagged release yet, so the install flow here is based on the local generated bundle.

Project folder copy examples:

```bash
mkdir -p .agents/skills
cp -R dist/combat-and-abilities/roblox-* .agents/skills/
```

```powershell
New-Item -ItemType Directory -Force .agents/skills | Out-Null
Get-ChildItem dist/combat-and-abilities -Directory | Copy-Item -Destination .agents/skills -Recurse -Force
```

For Claude Code, replace `.agents/skills` with `.claude/skills`. For Cursor, either supported project skills root above may be used. Reopen/refresh the client if it does not discover the files, then verify one skill is visible and activates for a matching prompt. This documents format and paths; it is not a client runtime compatibility test. Loading skill files never connects Roblox Studio.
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


### Official agent documentation

- [Codex and Claude Code skill installation paths](https://developers.openai.com/api/reference/cli#use-the-cli-from-a-coding-agent)
- [Claude Code skill folders and discovery](https://code.claude.com/docs/en/skills)
- [Cursor Agent Skills directories and discovery](https://cursor.com/docs/context/skills)
- [Agent Skills structure and authoring](https://developers.openai.com/api/docs/guides/tools-skills)


## Roblox development tool support

| Tool | Repository status | What the evidence means |
|---|---|---|
| Rojo | Pinned and used in CI for the demo place build | Builds this checked-in demo mapping; does not validate a user's full place mapping or Studio plugin compatibility |
| StyLua | Pinned and run in CI | Formatting check on the listed Luau paths |
| Selene | Pinned and run in CI | Lint check on the listed Luau paths |
| Luau CLI / luau-analyze | Pinned and run in CI | Static/type checks on selected pure Luau contracts, not whole-place analysis |
| Wally | Not configured or run in this repository | Projects may use it; inspect and respect that project's `wally.toml` and lockfile before package changes |
| Rokit | Not configured or run in this repository | Projects may use it to pin Roblox tooling; do not silently install or alter tool versions |
| luau-lsp | Not configured in CI | Can support editor diagnostics when the target project configures Roblox types and aliases; no editor integration result is claimed |
| TestEZ / Jest-Lua | No runner configured | Luau unit tests are NOT RUN here; adopt only when the target project explicitly selects and pins a runner |

Do not describe an optional tool as supported by CI just because a skill mentions it. When a target project uses Wally, Rokit or luau-lsp, record its config/lockfile, exact versions and project-specific commands in that project's setup docs before changing the pipeline.