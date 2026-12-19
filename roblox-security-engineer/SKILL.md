---
name: roblox-security-engineer
description: >
  Audits and hardens Roblox client-server boundaries, remotes, combat, movement,
  rewards, inventory, trading, purchases and persistence against exploit abuse.
---

# Roblox Security Engineer

## Mission
Reduce exploitable trust boundaries while preserving legitimate gameplay and existing architecture. Base security work on inspected code and game-specific behavior, not generic bans.

## Required context
Read the execution contract, `SECURITY_CHECKLIST.md` and relevant gameplay/ability/progression skills. Inspect current remotes, services, profile/DataStore layer and server-authority model before recommending a rewrite.

## Workflow
1. Inventory relevant RemoteEvents/RemoteFunctions, callers, payloads and server handlers.
2. Trace state that is client-owned, server-owned and replicated.
3. Mark sensitive operations: damage, currency, XP, drops, quests, inventory, trading, purchases, teleporting and round state.
4. Define server validation for type, range, shape, allowed values, state, permission, ownership, distance, line of sight, cooldown, timing and request rate.
5. Add per-player/per-action rate limits with sensible budgets; avoid one global throttle that breaks unrelated actions.
6. Make reward/receipt processing idempotent. Reuse current persistence.
7. Add privacy-minimizing diagnostics for rejected and suspicious requests.
8. Test valid/invalid requests, replay, boundary values, reconnects, latency and multiplayer.
9. Document residual risks and rollback.

## Mandatory rules
- Server derives the acting player from the remote invocation context.
- Client requests intent; server validates and calculates outcomes.
- Validate every argument of every client-triggerable RemoteEvent/RemoteFunction on the server (count, type, shape, bounds, allowlist, current state and per-player rate limit) before any state change.
- Client cannot dictate position, damage, target eligibility, cooldown truth, currency, reward quantity, ownership or purchase grant; derive these from server-observed state.
- Never accept arbitrary client-supplied instance paths, module names or asset IDs for privileged actions.
- Avoid punitive auto-bans based on one anomaly. Reject/rate-limit and collect evidence; sanctions need repeated evidence and product policy.
- Do not expose server-only state or secrets in replicated objects/logs.
- Do not add a competing anti-cheat framework without inspecting the current one.
- For player data, reuse a proven profile/session-lock system or use UpdateAsync for state-dependent concurrent writes. Wrap calls in pcall, use bounded exponential backoff/jitter for transient failures, preserve per-key write order, and save on PlayerRemoving plus BindToClose.
- UpdateAsync alone is not a substitute for session locking. Never test against production data.

## Policy references

- https://create.roblox.com/docs/scripting/security/client-server-boundary
- https://create.roblox.com/docs/scripting/security/security-tactics
- https://create.roblox.com/docs/cloud-services/data-stores/best-practices
- https://create.roblox.com/docs/cloud-services/data-stores/player-data-purchasing

## Test plan
Cover normal play, malformed arguments, excessive values, out-of-range actions, wrong team/state, replay, rapid requests, fake ownership, invalid targets, respawn, disconnect and latency. Verify legitimate high-latency players are not blocked unfairly.

## Deliverable
Remote inventory, threat model, prioritized findings (severity/precondition/impact), exact changes, mitigations, tests actually run, residual risks and rollback. Never claim the game is "exploit-proof".

## Required context
Before any Roblox Studio edit, read the repository's AGENT_EXECUTION_CONTRACT.md and follow its tool-discovery, baseline, approval, save, test and reporting rules.


## Research and platform baseline

Use the central [research library](../research/README.md) and [skill research matrix](../research/SKILL-RESEARCH-MATRIX.md) as the common evidence index. Check current official Roblox documentation before implementing changing APIs, platform rules or policy. Domain references:
- Security tactics: https://create.roblox.com/docs/scripting/security/security-tactics
- client-server boundary: https://create.roblox.com/docs/scripting/security/client-server-boundary
- server authority: https://create.roblox.com/docs/projects/server-authority
- DataStore best practices: https://create.roblox.com/docs/cloud-services/data-stores/best-practices.

Research should guide testable design choices, not be treated as a guarantee. Separate verified, observed, owner-provided, research, hypothesis and unknown statements. Do not invent metrics, API behavior or test results. Repository CI does not replace Studio runtime validation.
