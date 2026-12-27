# Active Skill Research Matrix

This matrix maps the 12 active disciplines to the primary Roblox documentation that must be rechecked when platform APIs or policies change. The matrix is an evidence index, not proof that a feature has been tested in Studio.

| Active skill | Primary Creator Hub evidence | Implementation focus |
|---|---|---|
| `roblox-game-builder` | [Studio MCP](https://create.roblox.com/docs/studio/mcp), [testing modes](https://create.roblox.com/docs/studio/testing-modes) | Inspect the intended place, make scoped edits, read back and playtest. |
| `roblox-gameplay-systems` | [Client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary), [PathfindingService](https://create.roblox.com/docs/reference/engine/classes/PathfindingService), [RaycastParams](https://create.roblox.com/docs/reference/engine/datatypes/RaycastParams) | Server-owned combat/state; bounded NPC navigation; vehicle and round lifecycle. |
| `roblox-networking-engineer` | [RemoteEvent](https://create.roblox.com/docs/reference/engine/classes/RemoteEvent), [Memory Stores](https://create.roblox.com/docs/cloud-services/memory-stores), [MessagingService](https://create.roblox.com/docs/reference/engine/classes/MessagingService), [TeleportService](https://create.roblox.com/docs/reference/engine/classes/TeleportService) | Versioned remotes, server validation, ephemeral queues and best-effort cross-server messages. |
| `roblox-world-architect` | [Terrain](https://create.roblox.com/docs/environment/terrain), [Atmosphere](https://create.roblox.com/docs/environment/atmosphere), [Instance streaming](https://create.roblox.com/docs/workspace/streaming), [Performance](https://create.roblox.com/docs/performance-optimization) | Greybox-first world design, terrain, seeded generation, readability and device budgets. |
| `roblox-3d-modeling` | [Modeling](https://create.roblox.com/docs/art/modeling), [Texture specifications](https://create.roblox.com/docs/art/modeling/texture-specifications) | Rig-aware meshes, UV/material compatibility, import QA and asset provenance. |
| `roblox-animation-rig` | [Animator](https://create.roblox.com/docs/reference/engine/classes/Animator), [Animation](https://create.roblox.com/docs/animation), [Camera](https://create.roblox.com/docs/workspace/camera), [Audio](https://create.roblox.com/docs/audio) | Retargeting, animation lifecycle, camera restoration and spatial audio. |
| `roblox-custom-vfx` | [ParticleEmitter](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter), [Beam](https://create.roblox.com/docs/reference/engine/classes/Beam), [Audio objects](https://create.roblox.com/docs/audio/objects) | Bounded effect lifetimes, supported flipbooks, sound mix and profiling. |
| `roblox-ui` | [Adaptive design](https://create.roblox.com/docs/production/publishing/adaptive-design), [ContextActionService](https://create.roblox.com/docs/reference/engine/classes/ContextActionService), [Localization](https://create.roblox.com/docs/production/localization) | Responsive layouts, multi-input activation, accessibility and locale QA. |
| `roblox-progression-builder` | [Onboarding](https://create.roblox.com/docs/production/game-design/onboarding), [Developer products](https://create.roblox.com/docs/production/monetization/developer-products), [Passes](https://create.roblox.com/docs/production/monetization/passes), [Paid random items](https://create.roblox.com/docs/production/monetization/paid-random-items) | Server-validated progression, idempotent rewards, receipt handling and fair economy. |
| `roblox-player-analytics` | [Analytics](https://create.roblox.com/docs/production/analytics), [Custom events](https://create.roblox.com/docs/production/analytics/custom-events), [Experiments](https://create.roblox.com/docs/production/experiments) | Event definitions, cohort quality, exposure and causal-claim discipline. |
| `roblox-automated-qa` | [DataStore best practices](https://create.roblox.com/docs/cloud-services/data-stores/best-practices), [MicroProfiler](https://create.roblox.com/docs/performance-optimization/microprofiler), [Studio testing](https://create.roblox.com/docs/studio/testing-modes) | Typed Luau, persistence safety, reproducible defects, profiling and test evidence. |
| `roblox-security-engineer` | [Client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary), [TextChatService](https://create.roblox.com/docs/chat), [Experience guidelines](https://create.roblox.com/docs/production/publishing/experience-guidelines), [PolicyService](https://create.roblox.com/docs/reference/engine/classes/PolicyService) | Remote threat models, text filtering, privacy, purchases and platform policy. |

## Research rules

- Prefer current official Creator Hub documentation for Roblox API behavior and policy.
- Record the exact API/member and the documentation page supporting it; do not copy an API name from an unverified tutorial.
- Peer-reviewed game-design research may inform hypotheses, but it does not establish Roblox engine behavior or guarantee player outcomes.
- Treat social videos, showcases and GitHub repositories as leads only; translate techniques into supported Roblox workflows and verify them.
- Recheck changing limits, beta/rollout status, API deprecations and policy requirements before implementation.
- Keep the shared execution, safety and approval rules in `AGENT_EXECUTION_CONTRACT.md`; skill-specific documents should contain domain procedures only.

## Validation boundary

A successful repository validator checks the skill pack's structure and references. It does not prove Luau correctness, Studio import behavior, live game performance, retention, discovery or monetization outcomes. Use Studio test modes and the five-task benchmark in [LEAN-PACK-EVALUATION.md](../docs/LEAN-PACK-EVALUATION.md) for behavior evidence.
