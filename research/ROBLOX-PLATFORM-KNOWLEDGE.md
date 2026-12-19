# Roblox Platform Knowledge — Official Sources

**Snapshot date: 2026-12-19.** Official Creator Hub documentation is authoritative for current Roblox APIs and policies. Open the linked page again before implementing a changing feature; code snippets and notes in this repository are not a substitute for current reference documentation.

## Studio and AI-agent integration
- [Roblox Studio MCP setup and tool reference](https://create.roblox.com/docs/studio/mcp) — Studio runs a local MCP server and exposes operations to inspect the DataModel, read/edit scripts, run Luau and playtest. Discover actual connected tool schemas in the agent session; availability and client configuration matter.
- [AI on Roblox](https://create.roblox.com/docs/ai/accelerated-workflows) — AI-assisted Studio setup and workflow overview.
- [Luau type checking](https://create.roblox.com/docs/luau/type-checking) — gradual typing modes; use strict typing for pure contracts/modules where it improves correctness and respect existing code style.
- [Luau getting started](https://luau.org/getting-started/) — CLI and static tooling information; pin tool versions deliberately and re-check upstream releases before upgrades.

## Client/server architecture and security
- [Client-server runtime](https://create.roblox.com/docs/projects/client-server) — execution contexts, replication and client/server separation.
- [Server authority](https://create.roblox.com/docs/projects/server-authority) — authoritative simulation concepts; use the supported model appropriate to the game.
- [Security tactics](https://create.roblox.com/docs/scripting/security/security-tactics) — assume client inputs can be manipulated; server decides valuable outcomes.
- [Client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary) — validate arguments, context, permission, ownership and rate limits on the server.
- [Server-side detection](https://create.roblox.com/docs/scripting/security/server-side-detection) — detection, mitigation and escalation; one anomaly is not evidence for punitive sanction.
- [Remote events and callbacks](https://create.roblox.com/docs/scripting/events/remote) — select RemoteEvent/RemoteFunction/UnreliableRemoteEvent according to delivery semantics.
- [Network ownership](https://create.roblox.com/docs/physics/network-ownership) — understand physics simulation ownership and its effect on trust and consistency.

Engineering rule: clients request intent; the server validates current state and derives authoritative results. Validate every client-triggerable remote's payload shape, type, bounds, ownership, state, distance/line-of-sight where relevant, cooldown and per-player request rate before changing state. Make reward, purchase and claim operations idempotent.

## Persistence and cross-server state
- [Data stores](https://create.roblox.com/docs/cloud-services/data-stores) — durable experience data; separate Studio/test data from production data.
- [DataStore best practices](https://create.roblox.com/docs/cloud-services/data-stores/best-practices) — small fixed stores, per-key organization, pcall, bounded retries with exponential backoff/jitter, ordered retries per key, and UpdateAsync where concurrent updates require latest state.
- [Memory stores](https://create.roblox.com/docs/cloud-services/memory-stores) — high-throughput ephemeral cross-server state such as matchmaking/queues; not a replacement for durable player profiles.

Never introduce a second profile/DataStore framework before inspecting the existing one. Test save/load, failure, retries, duplicate claims, rejoin and shutdown in a safe test experience. Never perform a live data reset/migration without explicit approval.

## Performance, rendering and streaming
- [Performance optimization](https://create.roblox.com/docs/performance-optimization) — profile, identify, improve and monitor.
- [MicroProfiler](https://create.roblox.com/docs/performance-optimization/microprofiler) — frame-level task timing to distinguish script, physics, animation and rendering costs.
- [Workspace streaming](https://create.roblox.com/docs/workspace/streaming) — instance streaming can affect join time and memory, but changes which Workspace instances are available on clients. Test streamed-out references, respawn, teleport, persistent models and fast movement.

Do not invent universal part counts, triangle limits, particle budgets or frame-rate improvements. Set budgets from target devices and measured representative scenes. Compare equivalent before/after runs with device, graphics level, player count, network conditions and method recorded.

## Player experience, input and analytics
- [Onboarding / FTUE](https://create.roblox.com/docs/production/game-design/onboarding) — first minutes, goals and funnel drop-off.
- [Analytics overview](https://create.roblox.com/docs/production/analytics) — engagement, retention, monetization and technical signals available to the experience.
- [Funnel events](https://create.roblox.com/docs/production/analytics/funnel-events) — onboarding, progression and shop steps.
- [Retention](https://create.roblox.com/docs/production/analytics/retention) — cohort-based D1/D7/D30 definitions.
- [Experiments](https://create.roblox.com/docs/production/experiments) — controlled tests can measure causal impact when correctly configured and sufficiently powered.
- [Cross-platform input](https://create.roblox.com/docs/input) and [gamepad input](https://create.roblox.com/docs/input/gamepad) — support touch, keyboard/mouse and gamepad where the experience claims support.

Define each event, denominator, cohort and time window. Public experience metadata is not private Creator Analytics. Correlation is not causation; do not attribute changes to one feature if acquisition, seasonality, platform mix or updates also changed.

## Purchases, policy and player restrictions
- [Monetization overview](https://create.roblox.com/docs/production/monetization) — transparent purchase design and platform requirements.
- [Developer products](https://create.roblox.com/docs/production/monetization/developer-products) — server-side ProcessReceipt handling.
- [Paid random items policy](https://create.roblox.com/docs/production/monetization/paid-random-items) — possible outcomes and numerical odds must be disclosed for paid random items, including relevant indirect Robux-funded currencies.
- [PolicyService](https://create.roblox.com/docs/reference/engine/classes/PolicyService) — per-player policies based on location, age group and platform; retrieve and respect applicable flags rather than guessing eligibility.

Never grant purchases from a client-only completion callback. Process receipts idempotently, verify real product IDs and prices, handle retries/disconnects, and fail closed when required player-policy information is unavailable. Live product/price changes require explicit owner approval.

## Source maintenance
- API/class/member/property names and restrictions can change.
- Search snippets are discovery aids, not enough evidence for a breaking API change.
- Prefer current official class/API reference and migration docs.
- When a feature is unavailable in the connected Studio build or tool schema, report the mismatch and implement a supported alternative only when safe.
