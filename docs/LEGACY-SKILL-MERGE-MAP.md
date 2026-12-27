# Legacy 41 → active 12 skill merge map

This map records the disposition of every skill manifest in the pre-refactor 41-skill catalog. The active router, catalog, installer and subset builder use only the 12 destination skills below.

| Legacy skill | Active destination | Content retained / merged |
|---|---|---|
| `roblox-3d-modeling` | `roblox-3d-modeling` | Character/creature modeling, sculpt, topology, UVs, rig-aware assets and import QA. |
| `roblox-animation-rig` | `roblox-animation-rig` | Rigs, animation, retargeting, markers and cleanup. |
| `roblox-asset-pipeline-engineer` | `roblox-3d-modeling` | Export/import, naming, provenance, collision and asset validation. |
| `roblox-audio-cinematic-director` | `roblox-animation-rig` | Cinematic timing, spatial audio and synchronized cues. |
| `roblox-automated-qa` | `roblox-automated-qa` | Test layers, Studio evidence, regression and release checks. |
| `roblox-build-release-engineer` | `roblox-automated-qa` | Build integrity, source control, CI and release verification. |
| `roblox-camera-systems-engineer` | `roblox-animation-rig` | Camera modes, cutscene ownership, restoration and input interruption. |
| `roblox-character-abilities` | `roblox-gameplay-systems` | Ability state, cooldown, hit resolution, animation/VFX handoff. |
| `roblox-code-review-refactoring` | `roblox-automated-qa` | Luau review, module boundaries, maintainability and safe refactors. |
| `roblox-combat-systems-engineer` | `roblox-gameplay-systems` | Server-owned damage, raycasts, combat state and edge cases. |
| `roblox-custom-vfx` | `roblox-custom-vfx` | Particles, beams, trails, flipbooks, SFX and bounded cleanup. |
| `roblox-data-persistence-engineer` | `roblox-automated-qa` | DataStore boundaries, schema migration, retries and idempotency. |
| `roblox-debugging-engineer` | `roblox-automated-qa` | Reproduction, root-cause isolation, repair and regression. |
| `roblox-discovery-packaging-specialist` | `roblox-player-analytics` | Experience promise, title/icon/thumbnail testing and evidence-based discovery. |
| `roblox-economy-balancer` | `roblox-progression-builder` | Sources/sinks, time-to-earn, balance scenarios and fairness. |
| `roblox-environment-lighting-artist` | `roblox-world-architect` | Lighting, materials, atmosphere, foliage and readability. |
| `roblox-game-builder` | `roblox-game-builder` | Whole-place orchestration, Studio inspection, scoped implementation and delivery. |
| `roblox-game-design-scoping` | `roblox-game-builder` | Acceptance criteria, vertical slices, scope and dependency planning. |
| `roblox-game-polish` | `roblox-custom-vfx` + `roblox-world-architect` + `roblox-ui` | Holistic presentation is routed to the actual owner by finding; old Reel framing and duplicated polish boilerplate removed. |
| `roblox-gameplay-systems` | `roblox-gameplay-systems` | Rounds, objectives, territory, state transitions and gameplay rules. |
| `roblox-input-accessibility-engineer` | `roblox-ui` | Cross-input support, focus, reduced motion and accessibility. |
| `roblox-live-incident-responder` | `roblox-security-engineer` | Containment, evidence preservation, recovery and incident verification. |
| `roblox-liveops-manager` | `roblox-progression-builder` | Timed events, UTC windows, rollback and staged configuration. |
| `roblox-localization-specialist` | `roblox-ui` | Localized strings, text expansion, number/date formats and locale QA. |
| `roblox-luau-engineer` | `roblox-automated-qa` | Typed Luau, service boundaries, modules and testable logic. |
| `roblox-matchmaking-engineer` | `roblox-networking-engineer` | Queues, reservations, party assignment and teleport failure. |
| `roblox-monetization-engineer` | `roblox-progression-builder` + `roblox-security-engineer` | Purchase design in progression; receipt trust/idempotency and policy in security. |
| `roblox-networking-engineer` | `roblox-networking-engineer` | Remotes, replication, latency and cross-server communication. |
| `roblox-npc-ai-engineer` | `roblox-gameplay-systems` | NPC decision/navigation and PathfindingService recovery. |
| `roblox-onboarding-designer` | `roblox-ui` + `roblox-player-analytics` | First-session UX in UI; funnel definition and evidence in analytics. |
| `roblox-performance-engineer` | `roblox-automated-qa` + relevant domain skill | Profiling, device budgets and measured before/after checks. |
| `roblox-player-analytics` | `roblox-player-analytics` | Metric definitions, cohorts, funnels, experiments and uncertainty. |
| `roblox-player-communication-safety-engineer` | `roblox-security-engineer` | TextChatService, non-chat text filtering, reporting and privacy. |
| `roblox-policy-compliance-engineer` | `roblox-security-engineer` | Experience guidelines, paid random item rules, maturity and asset rights. |
| `roblox-procedural-content-engineer` | `roblox-world-architect` | Seeded generation, bounds, connectivity and reproducible layouts. |
| `roblox-progression-builder` | `roblox-progression-builder` | Quests, milestones, reward state, unlocks and mastery. |
| `roblox-security-engineer` | `roblox-security-engineer` | Server authority, validation, rate limits and exploit resistance. |
| `roblox-social-systems-engineer` | `roblox-networking-engineer` | Parties, groups, invitations and membership lifecycle. |
| `roblox-ui` | `roblox-ui` | HUD, menus, shops, inventory, navigation and UI motion. |
| `roblox-vehicle-systems-engineer` | `roblox-gameplay-systems` + `roblox-networking-engineer` | Vehicle constraints/gameplay plus network ownership and trust boundaries. |
| `roblox-world-architect` | `roblox-world-architect` | World layout, terrain, traversal, spawn flow and spatial design. |

## Reference loading policy

- Each active `SKILL.md` is a short router. It links only to the detailed references required for that discipline.
- The installer and subset builder copy only active manifests and explicitly linked per-skill references. They do not copy the 41 legacy manifests or unlinked legacy folders.
- Existing tools, assets, templates and detailed historical files remain in the repository for traceability. They are not automatically loaded; add a path to an active manifest only after reviewing its correctness, license, cost and relevance.
- Shared safety, approval, server-authority, persistence and evidence rules are defined once in `AGENT_EXECUTION_CONTRACT.md`.
- The previous 82 micro-subskills are not active routing units. Their useful procedures are represented by discipline references and task-specific routing.
- No Instagram/Reel is treated as technical evidence. Techniques are retained only when they can be independently described in supported Roblox workflows.

## Verification boundary

The merge map documents ownership, not a claim that every historical paragraph has been ported word-for-word. All 41 original manifests are preserved under `references/legacy-skill-manifests/`; inactive root paths are short aliases. The 12 active skills and linked references are the maintained, installable surface. The five-task behavior benchmark remains NOT RUN until Studio and controlled model runs are executed.
