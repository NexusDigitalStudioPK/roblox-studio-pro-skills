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
