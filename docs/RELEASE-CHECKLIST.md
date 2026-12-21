# Release Checklist

Complete every item for a supported skill-pack release.

## Repository

- [ ] `main` has no untracked or unintended files.
- [ ] `manifest.json` has exactly one entry per `roblox-*/SKILL.md` folder.
- [ ] Every skill has frontmatter, contract reference, Peer skills, Starter templates, Sources and Acceptance sections.
- [ ] Relative links and backticked repository paths resolve.
- [ ] Third-party license scope is unchanged and documented.

## Validation

- [ ] `python scripts/validate_skill_pack.py` passes.
- [ ] `python scripts/release_check.py` passes.
- [ ] Python unittest suite passes.
- [ ] Python compileall passes.
- [ ] StyLua `--check` passes for every `.luau` file.

## Installers

- [ ] `install.ps1` installs to a clean directory.
- [ ] `install.ps1 -Force` replaces existing skill folders.
- [ ] `install.sh` installs to a clean directory.
- [ ] `install.sh --force` replaces existing skill folders.
- [ ] Installed output includes `AGENT_EXECUTION_CONTRACT.md`, `manifest.json`, `scripts/`, `references/` and `docs/`.

## Skill quality

- [ ] Every starter module's placeholders are clearly marked.
- [ ] No server-authoritative action is exposed as client-owned.
- [ ] No placeholder asset/product ID is presented as production-ready.
- [ ] No live DataStore migration or destructive Studio operation is included without approval gates.
- [ ] No free-budget, analytics or improvement claim is presented without evidence.

## Publish

- [ ] Update `CHANGELOG.md` and skill-pack versions.
- [ ] Commit the complete change set.
- [ ] Push to `main`.
- [ ] Verify GitHub CI is green.
- [ ] Record the commit and CI run in the release notes.
