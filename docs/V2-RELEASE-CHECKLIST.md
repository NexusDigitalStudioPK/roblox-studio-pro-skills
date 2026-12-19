# v2 Release Checklist

## Repository
- [ ] New skills are registered in SKILL_ROUTER.md.
- [ ] Skill manifests pass validation.
- [ ] JSON configuration parses.
- [ ] README local links pass.
- [ ] Root unit tests pass.
- [ ] Existing tests and workflows remain present.
- [ ] No secrets or private player data are committed.

## Agent behavior
- [ ] Orchestrator reads execution contract before Studio work.
- [ ] Correct Studio instance/place is verified.
- [ ] Evidence labels are used.
- [ ] Skills are selected by task, not all loaded at once.
- [ ] Approval boundaries are respected.
- [ ] Project memory is updated only after verified work.

## Runtime
- [ ] Roblox Studio connection confirmed in actual agent environment.
- [ ] A safe test place is available.
- [ ] Relevant Luau and in-game tests run.
- [ ] Multiplayer/device tests run where relevant.
- [ ] No unintended publishing occurred.
- [ ] Blocked tests are reported.

## Release decision
- Repository CI: PASS / FAIL / NOT RUN
- Studio verification: PASS / FAIL / BLOCKED / NOT RUN
- Release approval: PENDING / APPROVED


## Additional v2 hardening gates
- [ ] Top-level skill folder equals frontmatter name; names are unique.
- [ ] README Skills included table has no duplicate skill IDs.
- [ ] No stale quality-skill name or duplicate quality-audit folder is referenced.
- [ ] Growth companion is documented as optional for core builder implementation.
- [ ] Roblox remotes, DataStore and BindToClose hard rules are present.
- [ ] Monetization policy checks use PolicyService and odds disclosures where relevant.
- [ ] MCP prompt-injection and mutation-tool approval rules are present.
- [ ] Rollback steps include local file, Git and Roblox Version History checkpoints.
- [ ] StyLua, Selene, luau-analyze strict fixture and Rojo demo build pass in CI.
- [ ] Blender scripts import in the separate headless Blender CI job.
- [ ] Example place artifact and routing evals are available.
- [ ] License/provenance inventory is complete before creating a root LICENSE.
- [ ] After merge, create an annotated semver tag and GitHub Release.
