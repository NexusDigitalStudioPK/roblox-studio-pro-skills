# Changelog

All notable skill-pack changes are recorded here. Game changes belong here only when the target game and implementation are verified.

## [Unreleased]

### Lean 12-skill refactor (Phase 2 in progress)
- Consolidated the active catalog and packs from 41 specialist entries to 12 broad implementation disciplines; updated the router and quickstart.
- Rewrote all 12 active manifests to stay below 150 lines and point to the shared execution contract. Added focused, lazy-loaded Roblox implementation references with Luau examples for combat validation, pathfinding, input, animation, VFX and persistence.
- Added a catalog-driven installer and changed subset generation to copy only each selected manifest and its linked references instead of entire legacy skill folders.
- Replaced the nested 82-item micro-subskill registry with an empty registry; detailed workflows are now file references loaded only when needed.
- Added a five-task controlled benchmark specification. All Studio comparisons remain NOT RUN; no model-vs-no-model effectiveness claim is made.
- Preserved all 41 original manifests under `references/legacy-skill-manifests/` and replaced inactive root manifests with short aliases; installers/subsets exclude the archive and select only the 12 active skills.
- Repository tests and CI have not yet been rerun for this branch; do not treat these edits as validated until the workflow completes.


### Improved
- Added client-specific subset install guidance, Studio troubleshooting and a model-behavior eval protocol; expanded task contracts/examples for gameplay, builder, performance, monetization, persistence and UI, with section gates. Documented the pinned Rojo/StyLua/Selene/Luau checks and clarified that Wally, Rokit, luau-lsp and a Luau unit-test runner are not configured here.
- Added safe specialist scaffolding and documented the research, review, registry, routing and test steps required before a new skill is ready.
- Expanded asset import/provenance, VFX comparison, onboarding funnels, discovery creative tests, retention experiment validity and server-authoritative combat playbooks.
- Added section-level quality gates and current Creator Hub source links for the six strengthened specialists.
- Expanded incident response, character production, typed Luau architecture, cutscene cleanup, level blockouts and cross-device accessibility, with enforced section gates and source links.
- Added a tested/unverified compatibility matrix, a non-claiming sample session, Open Cloud secret/publish guardrails, and adaptive UI plus animation handoff checklists.
- Corrected stale skill counts/edition headers; confirmed the README has one gameplay-systems table row. Kept the root license reserved because the imported archive's redistribution rights remain unverified.

### Added
- Central orchestrator, router, planner and evidence-based decision engine.
- Agent operating instructions, project-state template, task queue and rollback protocol.
- Eight specialist skills: security, automated QA, player analytics, monetization, world design, performance, LiveOps and audio/cinematics.
- Security/test checklists, reusable templates, zero-budget and quality configuration.
- Repository validators, audit helper and GitHub Actions validation.

### Preserved
- Existing builder, growth, progression, gameplay, ability, UI, VFX, modeling, animation, quality and Reel playbook skills.
- Existing execution contract, scripts, references, tests and workflow.

### Maintenance
- Normalized subskill headings in SKILL.md and skill reference files (removed the redundant — roblox-<skill> subskill suffix) and updated configs/subskills.json paths and descriptions to match; fixed the router's stale folded-skill reference, wrong example subskills and shorthand skill names in routing tables; corrected the subskill count claim (82, not 110).
- Fixed stale skill-count references (55/51 → 41) across README, BloxBot integration docs, the game-builder orchestration reference and the changelog.
- Kept the four VFX scripts installed in 
oblox-custom-vfx/assets/ and pointed the skill at them; broadened the skill file-presence test to ssets/, scripts/ and 
eferences/ paths.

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

### Continued 41-skill expansion
- Added a confirmed creator-preference memory profile and update protocol; unspecified creative details remain UNKNOWN.
- Added token/context-efficiency rules that favor focused inspection, minimum skill loading and small reusable edits without code-golf or weaker safety.
- Added the twentieth task pack, `physics-and-3d-world`, and its recursive skill dependencies.
- Added a typed Luau window manager for registered ScreenGuis, stack order, focus restoration and Escape handling; existing UI is never cleared or replaced.
- Added physics/Jolt compatibility, terrain, collision, Blender import and procedural-world research, plus new UI-window and physics templates.
- Extended the research matrix and sound-design evidence with current source limitations.
- Repository validation passed: 63 Python tests, all skill/pack/config and 23 routing checks, Luau formatting/lint/type checks, Rojo demo build and Blender workflow. No live Studio place was modified or tested.

### GitHub Actions Node.js 24 runtime migration
- Updated all workflow references from `actions/checkout@v4` to `actions/checkout@v7`.
- Updated all workflow references from `actions/setup-python@v5` to `actions/setup-python@v7`.
- Updated the demo artifact upload from `actions/upload-artifact@v4` to `actions/upload-artifact@v7`.
- Retained existing workflow inputs and artifact archive defaults; CI reruns verify behavior on the hosted runner.


### Specialist expansion and quality hardening
- Added dedicated NPC AI/navigation, procedural content generation and gameplay camera systems skills after auditing the existing skill ownership boundaries.
- Added Roblox Creator Hub research for PathfindingService, pathfinding modifiers/links, streaming, ProceduralModel generation/sandboxing, camera and input systems; added peer-reviewed pathfinding/PCG evidence with scope limitations.
- Added three specialist implementation/spec templates and three focused task packs; expanded the library to 53 skills and 23 packs.
- Tightened Input and Accessibility routing so general input/accessibility does not duplicate custom camera-controller ownership.
- Added specialist section requirements to the skill validator and tests that keep the new skills, catalog, routing, research and bundles synchronized.
- Added the skill quality/research maintenance standard. It defines evidence-led review triggers and distinguishes structural checks from human and live Studio validation.


### Vehicle systems specialist
- Added a dedicated Vehicle Systems Engineer for cars, boats, aircraft and rideable machines, with explicit boundaries between vehicle physics, gameplay outcomes, input, camera, security and performance.
- Added Creator Hub research for assemblies, mechanical/mover constraints, HingeConstraint, VehicleSeat topology limitations and network-ownership security.
- Added a vehicle-system design template and a vehicles-and-physics subset pack; expanded the library to 54 skills and 24 packs.
- Extended routing evaluations and cross-linked gameplay, world/character/camera collaborators where their ownership boundaries meet vehicle work.


### Communication safety and persistence/matchmaking refinement
- Added Player Communication and Safety Engineer after reviewing current Roblox Chat System Guidelines. It separates TextChatService chat flows from filtered non-chat player-authored text and forbids unsafe fallback behavior.
- Added Communication Safety evidence note and review template, integrated routing, and strengthened Social Systems ownership boundaries.
- Deepened Data Persistence with stable-key/size guidance, in-memory profiles, serialized retries, session ownership tokens, migration recovery and fail-closed load behavior.
- Deepened Matchmaking with MemoryStoreQueue invisibility/duplicate-processing semantics, idempotent match claims, current TeleportAsync guidance and partial-party recovery.
- Deepened Localization with Automatic Text Capture limits, manual-translation preservation, LocalizationTable runtime constraints and asynchronous translator lifecycle.


### Economy, audio and release discipline refinements
- Expanded SFX design with current Audio object graphs, 2D/3D audience scoping, AudioDeviceOutput privacy behavior, emitter/listener parenting, asset privacy and concurrent mix budgets.
- Expanded Economy Balancer with source/sink/stock equations, reproducible cohort simulation, fixed-seed holdout validation, sensitivity analysis, exploit loops and approved staged tuning.
- Expanded Build and Release with partial/full Rojo source-of-truth boundaries, fork-PR secret isolation, action lockfile/SHA pinning, least privilege, protected environments, artifact provenance and same-artifact promotion.
- Added quality-standard section gates, phrase-level regression checks and updated research matrix/platform notes.


### Monetization receipt and analytics experiment hardening
- Expanded monetization guidance for cross-server concurrent ProcessReceipt execution, PurchaseId durability, out-of-order pending receipts, no time-based retries and unresolved acknowledgement recovery.
- Expanded analytics guidance for current event-name/custom-field limits, server-only published event logging, recurring funnelSessionId behavior, experiment MDE/rollout/duration, staged configs and exposure-versus-assignment.
- Added quality-standard headings and regression phrases for both high-risk specialists; updated the research matrix and official platform knowledge index.


### Inventory, quest and progression transaction hardening
- Expanded Inventory Systems with server-owned OperationIds, conservation invariants, stable item instance identity, cross-profile trade escrow/journals, recoverable world-drop claims and failure injection requirements.
- Expanded Quest Systems with trusted server EventIds, replay-deduplicated progress, idempotent reward claims, UTC period IDs, catalog migration and cross-system reward recovery.
- Connected Progression Builder to the existing Quest, Inventory, Economy, Persistence, Monetization and Security owners so it does not create competing reward/transaction handlers.
- Added specialist section gates and tests for the new transaction semantics; updated research matrix and platform knowledge on one-key versus multi-profile transaction boundaries.


### Shared progression transactions and LiveOps configuration
- Added inventory OperationId/conservation rules, trade escrow/journal lifecycle, world-drop recovery and failure-injection requirements.
- Added quest EventId replay protection, idempotent reward claims, UTC period IDs and catalog migration compatibility.
- Connected Progression Builder and LiveOps to existing Quest, Inventory, Economy, Persistence, Monetization and Security ownership instead of parallel reward handlers.
- LiveOps now documents staged Experience Configs, safe fallback defaults, conditional rule order, rollout/kill-switch behavior and preservation of existing claim history.
- Added specialist quality gates and domain-specific regression phrases for inventory, quests, progression and LiveOps.
