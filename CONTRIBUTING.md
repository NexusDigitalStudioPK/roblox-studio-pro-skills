# Contributing to Roblox Studio Pro Skills

Thanks for helping improve this skill pack. Contributions should make the agent safer, more reliable and easier to validate.

## Before opening a pull request
- Check existing skills and the router before adding a new skill.
- Preserve folder/name alignment: each top-level `roblox-*/SKILL.md` frontmatter `name` must exactly equal its folder name.
- Keep skills focused. Add to an existing specialist instead of duplicating responsibilities.
- Read AGENTS.md and AGENT_EXECUTION_CONTRACT.md.
- Treat source-pack provenance and license scope according to LICENSING.md.
- Never commit credentials, private player data, copyrighted assets or unlicensed audio/models.

## Required for a new skill
- Folder named with lowercase kebab-case.
- SKILL.md frontmatter with a unique `name` and a useful `description`.
- `name` exactly matches the folder name.
- Clear activation conditions, mission, workflow, safety boundaries and concrete deliverables.
- Link to AGENT_EXECUTION_CONTRACT.md.
- Add the skill to SKILL_ROUTER.md and README.md exactly once.
- Add routing/format tests where useful.

Start a new manifest with the scaffold command:
```bash
python scripts/scaffold_skill.py --name roblox-example-specialist --title "Example Specialist" --description "Use for example-specific Roblox tasks."
```
The command refuses invalid names and existing folders. It creates only the starter manifest; it does not bypass the new-skill admission gate or auto-register unfinished work. Complete the specialist, research and tests, then update the catalog, a focused pack and the full-team pack, router, README and research matrix. Run `python scripts/validate_skills.py` and the test suite before submitting.

## Code and content checks
Run locally:
```bash
python -m unittest discover -s tests -v
python scripts/validate_skills.py
python scripts/check_links.py
python scripts/check_blender_scripts.py
python -m compileall -q scripts roblox-blender-creature/scripts roblox-detailed-modeling/scripts roblox-detailed-modeling/assets roblox-growth-intelligence-agent/tools
```

For Luau changes, use the pinned StyLua, Selene and Luau toolchain declared in configs/toolchain.json. CI checks formatting/linting and strict type-check fixtures. New standalone Luau examples should start with `--!strict`.

For Blender scripts, Python compile checks only validate syntax. Runtime behavior must be smoke-tested inside Blender; see scripts/blender_smoke.py and the Blender CI job.

## Pull request checklist
- [ ] Change is scoped and backwards-compatible.
- [ ] All skill references and documentation are updated.
- [ ] Security and data/purchase implications are considered.
- [ ] Tests were run; NOT RUN/BLOCKED is stated honestly.
- [ ] Before/after sample or evaluation prompt added for meaningful behavior changes.
- [ ] New or materially changed skills define inputs, outputs, definition of done, failure modes and an example prompt with expected evidence.
- [ ] If skill behavior was evaluated, record client/model, prompt, artifacts and actual result using docs/EVAL-PROTOCOL.md; do not treat structural CI as behavior evidence.
- [ ] Changelog updated.
- [ ] No live game was changed/published by repository-only tests.
