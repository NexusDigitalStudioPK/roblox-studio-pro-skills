# Contributing

Thanks for improving the Roblox Studio Pro Skills pack.

## Before you start

1. Read `AGENT_EXECUTION_CONTRACT.md`. Every skill must follow it.
2. Read `README.md` for the skill map and install layout.
3. Keep the default budget at $0 / 0 Robux: no paid assets, plugins or services.

## Adding or changing a skill

Each skill lives in `roblox-<domain>/SKILL.md` and must include:

- YAML frontmatter with a unique `name` and a folded `description: >` that
  states what the skill does and when to use it.
- A reference to `../AGENT_EXECUTION_CONTRACT.md`.
- A `## Acceptance` section (for example `## Acceptance checks`) with testable
  criteria.
- A `## Sources` section with official, working URLs only.

Then:

1. Add the skill to the routing table in `roblox-game-builder/SKILL.md`.
2. Add it to the table and install tree in `README.md`.
3. Regenerate or update `manifest.json` (id, version, path, description,
   dependencies, capabilities).
4. If the skill adds a domain, mention it in `CHANGELOG.md`.

## Scripts and templates

- Prefer dry-run, read-only or allowlisted defaults for anything that changes a
  place.
- Never ship placeholder asset IDs, product IDs or fabricated rewards as if
  they were production-ready.
- Keep skill-local copies identical to their canonical shared templates.
- Format Luau with [StyLua](https://github.com/JohnnyMorganz/StyLua) 2.7.0
  (`stylua .`).

## Checks

Run from the repository root:

```bash
python -m unittest discover -s tests -v
python -m compileall -q scripts tests roblox-blender-creature/scripts roblox-detailed-modeling/assets roblox-growth-intelligence-agent/tools
stylua --check .
```

Luau templates still need Roblox Studio validation, and Blender scripts still
need a real Blender run. Python compilation is not a runtime test.

## Pull requests

- Keep each change scoped and explain what was tested in Studio, what was not,
  and what remains blocked.
- Do not commit secrets, tokens, personal data, `.uv-cache/` or `__pycache__/`.
- Do not claim an improvement (visual, performance, retention, revenue) without
  the corresponding evidence.

## Security

Do not report vulnerabilities in public issues. See `SECURITY.md`.
