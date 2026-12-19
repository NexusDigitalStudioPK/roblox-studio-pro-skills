# Changelog

All notable skill-pack changes are recorded here. Game changes belong here only when the target game and implementation are verified.

## [Unreleased]

### Added
- Central orchestrator, router, planner and evidence-based decision engine.
- Agent operating instructions, project-state template, task queue and rollback protocol.
- Eight specialist skills: security, automated QA, player analytics, monetization, world design, performance, LiveOps and audio/cinematics.
- Security/test checklists, reusable templates, zero-budget and quality configuration.
- Repository validators, audit helper and GitHub Actions validation.

### Preserved
- Existing builder, growth, progression, gameplay, ability, UI, VFX, modeling, animation, quality and Reel playbook skills.
- Existing execution contract, scripts, references, tests and workflow.

### Scope note
This release changes the skill repository. It does not edit a live Roblox experience or prove runtime behavior.


### Hardening pass
- Preserved the existing `roblox-quality-fiver` skill identity and routed the expanded QA specialist separately as `roblox-automated-qa`.
- Added folder/frontmatter alignment and duplicate README skill-row validation.
- Added explicit MCP prompt-injection/untrusted-place-data rules and concrete place version rollback steps.
- Added RemoteEvent validation, server-owned movement/rewards, DataStore retries/session-locking and BindToClose requirements.
- Added paid-random-item odds and PolicyService checks, dark-pattern prohibitions and per-user trade restrictions.
- Added performance budget guidance for streaming, instances, mesh complexity, particles and mobile devices.
- Added StyLua, Selene, Luau strict helper checks, Rojo demo build and separate Blender headless smoke workflow.
- Added example demo, before/after remote hardening sample, routing eval prompts, contributor/security/licensing notes and issue templates.

### Release status
- This branch is a draft pull request; no v2 release tag or GitHub Release has been created. Follow docs/RELEASE-PROCESS.md after merge.


### Latest mainline integration
- Retained the VFX + SFX specialist and bundled server/client starter scripts and reference recipes.
- Added Blender modeling/export and read-only verification helpers to the modeling specialist.
- Added growth playbooks for discovery packaging, first-session activation, retention/progression and fair monetization, plus launch readiness, retention/session quality, monetization/economy health and social/cooperation references.
- Retained quality environment diagnostics and reversible polish assets under `roblox-quality-fiver/`; no duplicate quality-audit skill folder is included.
