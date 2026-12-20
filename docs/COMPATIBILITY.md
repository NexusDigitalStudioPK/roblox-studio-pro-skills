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
