# Roblox Studio Pro — Production Template Library

Templates are optional working tools, not prerequisites or substitutes for implementation.

## Creator memory and preferences
- CREATOR-PREFERENCES.md — confirmed creative/workflow preferences, evidence, confidence and update rules.

## Project and feature
- PROJECT-BRIEF.md, CORE-LOOP.md, FEATURE-IMPLEMENTATION-PLAN.md, CHANGE-REPORT.md
- BUG-REPORT.md, bug-report.md, feature-spec.md, implementation-plan.md, test-report.md
- PLAYTEST-SESSION.md, RELEASE-READINESS.md

## Engineering and architecture
- LUAU-MODULE-SPEC.md — module APIs, types, ownership and tests.
- REMOTE-REPLICATION-DESIGN.md — payloads, authority, replication and failure tests.
- DATA-PERSISTENCE-REVIEW.md — schemas, profile lifecycle, recovery and migration.
- BUILD-RELEASE-CHECKLIST.md — reproducible builds, CI, staged rollout and rollback.
- PHYSICS-SYSTEM-DESIGN.md — assemblies, constraints, authority, ownership, collision and test gates.
- REMOTE-CONTRACT.md, DATA-SCHEMA-MIGRATION.md

## Gameplay and economy
- COMBAT-TUNING-SHEET.md, MATCHMAKING-STATE-MACHINE.md, INVENTORY-ITEM-SCHEMA.md
- QUEST-STATE-MACHINE.md, ECONOMY-SIMULATION-WORKSHEET.md, SOCIAL-FEATURE-SPEC.md
- PROGRESSION-DESIGN.md, MONETIZATION-CATALOG.csv, MONETIZATION-REVIEW.md
- LIVEOPS-EVENT.md, LIVEOPS-RUNBOOK.md

## Experience, growth and accessibility
- UI-WINDOW-SYSTEM-SPEC.md — window registry, modal stack, z-order, focus and accessibility.
- FIRST-SESSION-PLAYTEST.md, RETENTION-EXPERIMENT-BRIEF.md
- INPUT-ACCESSIBILITY-CHECKLIST.md, UI-MOTION-SPEC.md, LOCALIZATION-READINESS.md
- DISCOVERY-CREATIVE-TEST.md, ANALYTICS-METRIC-DICTIONARY.csv

## World, art and asset pipeline
- LEVEL-BLOCKOUT-REVIEW.md, TERRAIN-BIOME-SPEC.md, ENVIRONMENT-LIGHTING-BRIEF.md
- CHARACTER-ART-BRIEF.md, ASSET-IMPORT-CHECKLIST.md, ASSET-PROVENANCE-REGISTER.csv
- ANIMATION-BEAT-SHEET.csv, WORLD-DESIGN-REVIEW.md

## Reel-inspired boss and reward workflows\n- `roblox-boss-defeat-game-feel/templates/boss-defeat-beat-sheet.md` — defeat beats, timing, server authority and evidence.\n- `roblox-boss-defeat-game-feel/templates/boss-defeat-test-matrix.md` — solo/co-op, duplicate reward, interruption and accessibility tests.\n- `roblox-chest-reward-reveal/templates/chest-asset-and-rig-checklist.md` — Blender split meshes, pivots, UVs and Studio hinge/rig validation.\n- `roblox-chest-reward-reveal/templates/chest-reveal-sequence.md` — marker, reward and reveal cue plan.\n- `roblox-chest-reward-reveal/templates/chest-interaction-test-matrix.md` — secure claim, persistence, multiplayer and reset tests.\n\n## VFX, audio and cinematics
- SPRITESHEET-TECH-SPEC.md, VFX-REVIEW-LOOP.md, SFX-MIX-PLAN.md
- CUTSCENE-DESIGN-SHEET.md, VFX-SFX-CUE-SHEET.csv, AUDIO-CINEMATIC-CUE-SHEET.csv

## Security, QA, performance and operations
- SECURITY-THREAT-MODEL.md, QA-TEST-PLAN.md, QA-TEST-MATRIX.csv
- PERFORMANCE-BASELINE.md, LIVE-INCIDENT-RUNBOOK.md

## Player communication and safety
- PLAYER-COMMUNICATION-SAFETY-REVIEW.md — classify every text surface, document TextChatService/filtering path, privacy, rate limits and failure tests.

## Vehicle systems
- VEHICLE-SYSTEM-DESIGN.md — chassis/assembly graph, constraints, handling targets, driver lifecycle, network ownership and multiplayer test matrix.

## NPC, procedural content and camera systems
- NPC-AI-BEHAVIOR-SPEC.md — NPC states, perception, navigation, pathfinding, server authority and population tests.
- PROCEDURAL-CONTENT-GENERATION-SPEC.md — generator identity, seed/version, constraints, seed suites and quality/diversity/controllability.
- CAMERA-CONTROLLER-SPEC.md — camera ownership, modes, collision, comfort, cross-device QA and restoration.

## New specialist templates
- LUAU-MODULE-SPEC.md
- REMOTE-REPLICATION-DESIGN.md
- DATA-PERSISTENCE-REVIEW.md
- BUILD-RELEASE-CHECKLIST.md
- COMBAT-TUNING-SHEET.md
- MATCHMAKING-STATE-MACHINE.md
- INVENTORY-ITEM-SCHEMA.md
- QUEST-STATE-MACHINE.md
- ECONOMY-SIMULATION-WORKSHEET.md
- SOCIAL-FEATURE-SPEC.md
- FIRST-SESSION-PLAYTEST.md
- RETENTION-EXPERIMENT-BRIEF.md
- INPUT-ACCESSIBILITY-CHECKLIST.md
- UI-MOTION-SPEC.md
- LOCALIZATION-READINESS.md
- DISCOVERY-CREATIVE-TEST.md
- LEVEL-BLOCKOUT-REVIEW.md
- TERRAIN-BIOME-SPEC.md
- ENVIRONMENT-LIGHTING-BRIEF.md
- CHARACTER-ART-BRIEF.md
- ASSET-IMPORT-CHECKLIST.md
- SPRITESHEET-TECH-SPEC.md
- VFX-REVIEW-LOOP.md
- SFX-MIX-PLAN.md
- CUTSCENE-DESIGN-SHEET.md
- LIVE-INCIDENT-RUNBOOK.md

Fill templates with observed facts and real evidence. Mark missing measurements UNKNOWN and tests NOT RUN or BLOCKED. Templates do not authorize destructive edits, publication, purchases or production data migration.

## New memory and specialist templates
- CREATOR-PREFERENCES.md
- PHYSICS-SYSTEM-DESIGN.md
- UI-WINDOW-SYSTEM-SPEC.md


## BloxBase research
- BLOXBASE-TREND-RESEARCH.md — dated competitor/trend snapshot, evidence ledger and testable hypotheses.
- BLOXBASE-TEMPLATE-AUDIT.md — security, rights, architecture and compatibility review for free templates only.

## Layered 3D VFX production
- LAYERED-VFX-LAYER-INVENTORY.md — per-layer purpose, geometry, material, depth, timing and runtime ownership.
- LAYERED-VFX-IMPORT-CHECKLIST.md — Blender/export/Studio import and runtime checks.
- LAYERED-VFX-REVIEW-MATRIX.md — multi-angle, device, lifecycle and measured performance review.


## BloxBase research
- BLOXBASE-TREND-RESEARCH.md — dated competitor/trend snapshot, evidence ledger and testable hypotheses.
- BLOXBASE-TEMPLATE-AUDIT.md — security, rights, architecture and compatibility review for free templates only.

## Layered 3D VFX production
- LAYERED-VFX-LAYER-INVENTORY.md — per-layer purpose, geometry, material, depth, timing and runtime ownership.
- LAYERED-VFX-IMPORT-CHECKLIST.md — Blender/export/Studio import and runtime checks.
- LAYERED-VFX-REVIEW-MATRIX.md — multi-angle, device, lifecycle and measured performance review.


## Environment, spellcraft and dash

- PROCEDURAL-ENVIRONMENT-ART-BRIEF.md — biome identity, camera composition, materials, water/atmosphere and target-device constraints.
- ENVIRONMENT-RENDERING-MAPPING-MATRIX.md — Roblox equivalents/approximations for displacement, triplanar mapping, foliage, IBL, soft shadows, AO, water flow, fog, rays and bloom.
- FOLIAGE-AND-ENVIRONMENT-LOD-PLAN.md — deterministic scatter, slope/material filters, LOD, density, collision and performance.
- SPELL-ABILITY-BEAT-SHEET.md — cast, windup, charge, release, travel, impact, target reaction and recovery.
- SPELL-HIT-CONTRACT-AND-STATE-MACHINE.md — server-validated cast/impact identity, transitions, cancellation and deduplication.
- SPELL-AREA-DENIAL-AND-REACTION-QA.md — target reaction priority, persistent-zone rules and multiplayer QA.
- DASH-FEEL-TUNING-SHEET.md — movement mechanics, latency, collision, displacement and server movement limits.
- DASH-PRESENTATION-MATRIX.md — input, pose, launch, travel, camera, VFX and SFX cues.
- DASH-MULTIPLAYER-PERFORMANCE-QA.md — afterimage/transparency limits, simultaneous player load and cancellation cleanup.


## Procedural environment lookdev
- PROCEDURAL-ENVIRONMENT-ART-BRIEF.md — biome identity, camera composition, materials, water/atmosphere and target-device requirements.
- ENVIRONMENT-RENDERING-MAPPING-MATRIX.md — Roblox-native support/approximations for WebGL/Three.js render techniques.
- FOLIAGE-AND-ENVIRONMENT-LOD-PLAN.md — deterministic foliage density, slope/material filters, LOD and performance controls.
