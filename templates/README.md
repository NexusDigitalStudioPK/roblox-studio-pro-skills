# Roblox Production Templates

Copy only the templates relevant to the task into a project planning folder. Fill them with observed project facts; they are production tools, not decorative paperwork.

## Core production
- PROJECT-BRIEF.md — audience, player promise, constraints and current technical state.
- CORE-LOOP.md — player action, feedback, payoff and next choice.
- FEATURE-IMPLEMENTATION-PLAN.md — exact paths, dependencies, scope, tests and rollback.
- CHANGE-REPORT.md — precise record of work, evidence and blockers.

## Gameplay, data and progression
- REMOTE-CONTRACT.md — client/server payload shape, validation, rate limiting and rejection behavior.
- DATA-SCHEMA-MIGRATION.md — safe profile changes, versions, retries and rollback.
- PROGRESSION-DESIGN.md — first-session through mastery goals, rewards and pacing.
- MONETIZATION-CATALOG.csv — products, entitlements, receipt validation and fair alternatives.

## Art, animation and effects
- ASSET-PROVENANCE-REGISTER.csv — creator, source, license, permission and verified asset IDs.
- ANIMATION-BEAT-SHEET.csv — anticipation, action, impact, recovery, markers and cancellation.
- VFX-SFX-CUE-SHEET.csv — synchronized visual/audio beats, authoritative triggers, budgets and cleanup.

For AI-drawn 2D effects, also use the existing roblox-ai-anime-vfx/templates folder. For effect architecture use roblox-custom-vfx/SKILL.md.

## Specialist operations
- SECURITY-THREAT-MODEL.md — trust boundaries, threat register, server invariants, negative tests and rollback.
- QA-TEST-PLAN.md — repeatable test cases, environment, evidence, test layers and release gates.
- PERFORMANCE-BASELINE.md — comparable device/scenario captures, bottleneck diagnosis and before/after comparison.
- ANALYTICS-METRIC-DICTIONARY.csv — event definitions, cohorts, windows, denominators, sources and guardrails.
- MONETIZATION-REVIEW.md — product/grant architecture, receipt idempotency, policy, odds and fairness.
- WORLD-DESIGN-REVIEW.md — zones, routes, sightlines, spawn fairness, device checks and playtest evidence.
- LIVEOPS-RUNBOOK.md — versioned event state, schedules, idempotent claims, operations and rollback.
- AUDIO-CINEMATIC-CUE-SHEET.csv — cue purpose, asset rights, modern Audio object graph, priority, accessibility and cleanup.

## Testing, operations and release
- QA-TEST-MATRIX.csv — test setup, expected/actual result, device, evidence and status.
- PLAYTEST-SESSION.md — neutral player tasks, observations and measures.
- LIVEOPS-EVENT.md — bounded events, fairness, reset rules, monitoring and shutdown.
- BUG-REPORT.md — reproducible defects and regression coverage.
- RELEASE-READINESS.md — gameplay, security, data, devices, rights and approval gates.

## Rules
1. Inspect the real place, source, remotes, profile system, assets and UI first.
2. Label claims FACT, OBSERVATION, HYPOTHESIS or UNKNOWN. Record source and date for changing platform behavior.
3. Never invent place IDs, asset IDs, product IDs, API names, analytics, test results, licenses or prices.
4. Preserve existing architecture; do not install competing save, economy, remotes, UI or analytics frameworks.
5. Valuable state stays server-authoritative. Client UI and VFX do not decide damage, currency, inventory, purchases or rewards.
6. Default to $0 / 0 Robux. Unknown-cost tools and services are not assumed free.
7. Audit first; apply only scoped, reversible changes. Follow AGENT_EXECUTION_CONTRACT.md for approvals.
8. Do not publish, migrate live data or change live prices without the required explicit approval.
9. Report tests that actually ran; mark blocked and untested paths honestly.
10. A completed template is not proof of implementation or compliance.
