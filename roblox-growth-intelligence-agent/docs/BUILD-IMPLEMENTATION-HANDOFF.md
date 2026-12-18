# Growth Agent → Roblox Studio Builder Handoff

## Two agents, one workflow

Install both repositories' skill folders in the same agent skills directory:

- Growth, discovery, analytics, monetization and progression design:
  https://github.com/NexusDigitalStudioPK/roblox-growth-intelligence-agent
- Live Roblox Studio building, gameplay systems, UI, VFX, models, animation and QA:
  https://github.com/NexusDigitalStudioPK/roblox-studio-pro-skills

Do not overwrite one repository with the other. They are complementary.

## Responsibility split

### Growth Intelligence Agent
Owns:
- Game concept, player fantasy, originality and market positioning.
- Competitor and public experience-page research.
- Current Roblox discovery/analytics interpretation.
- Funnel diagnosis, onboarding, retention and monetization diagnosis.
- Progression architecture, economy design and experiment hypothesis.
- Priority, player behavior intended to change, metrics and guardrails.

### Studio Builder
Owns:
- Inspecting the actual open Studio place and the live DataModel.
- Identifying exact scripts, modules, remotes, UI, assets, tags, attributes and persistence systems.
- Converting a growth recommendation into a buildable technical change.
- Creating or editing the real in-game scripts, modules, UI, assets and data paths.
- Playtesting, debugging, before/after evidence and a completion report.

A recommendation is not an implementation. When the user explicitly asks to build, add, fix, or implement, the task is not complete until the Studio Builder has made and tested the scoped change—or has reported a precise Studio capability blocker.

## Mandatory routing

Use the task intent to select the path:

| User request | Required path |
|---|---|
| Research how to grow a game, identify bottlenecks, audit analytics | Growth agent; do not edit Studio unless requested |
| Implement a recommended growth/progression change | Growth diagnosis → roblox-game-builder → roblox-progression-builder and/or roblox-gameplay-systems → Studio tests |
| Add/fix rounds, arena entry, territory capture, combat, score, rewards | roblox-game-builder → roblox-gameplay-systems; add progression/UI/VFX skills as needed |
| Add quest/upgrade/mastery/unlock/rebirth progression | roblox-game-builder → roblox-progression-builder → UI/VFX if needed |
| Build a shop/HUD/quest panel | roblox-cartoon-ui plus the server/gameplay/progression skill that owns the underlying state |
| Build a model/skin/prop/vehicle | roblox-detailed-modeling; use animation/VFX skills if rigged or animated |
| Create effects or cutscenes | roblox-custom-vfx / roblox-animation-rig |
| Audit/polish an environment | roblox-quality-fiver; read-only audit before targeted, approved fixes |

## Required handoff packet

Before an in-game edit, turn the growth recommendation into a concise implementation packet:

1. **Player problem:** the friction or unmet player need.
2. **Evidence:** FACT, OBSERVATION, RESEARCH, HYPOTHESIS or UNKNOWN; source, date and cohort when applicable.
3. **Expected player behavior:** what the player should do or understand after the change.
4. **Current implementation:** actual instance/script paths inspected in Studio; do not guess names.
5. **Server changes:** authoritative gameplay event, state transition, validation and reward logic.
6. **Client changes:** UI, input, feedback, VFX, accessibility and device behavior.
7. **Persistence:** exact save fields/compatibility impact; reuse existing profile system.
8. **Analytics:** event/milestone and primary metric plus at least one player-experience guardrail.
9. **Acceptance tests:** normal path, edge/failure/rejoin/exploit cases, mobile/desktop/controller where supported.
10. **Rollback:** smallest reversible fallback and what must be restored.

Then implement the requested change. Do not stop at this packet when the user has asked for implementation and the tools are available.

## Studio execution contract

The Builder must:
1. Discover actual Studio tools and select the correct place/instance using the returned studio_id.
2. Inspect the actual DataModel and read relevant source before modifying it.
3. Capture a baseline and save a place version before substantial edits.
4. Make the smallest scoped change using current project conventions.
5. Test the actual feature in Play mode; inspect console output and screenshots.
6. Repair observed defects in bounded passes (three focused attempts per issue).
7. Save a place version after significant changes.
8. Never publish/release without explicit user approval.

All Studio tools must use the correct studio_id; never invent a missing tool or claim a command succeeded without a returned result. Studio MCP saves a version but saving is not publishing.

## Approval and $0 budget

A direct user request to implement a specific feature authorizes small, reversible, in-scope code/UI changes after inspection. Ask for approval before broad destructive edits, mass asset replacement, live data migration/reset, live purchase configuration, publishing, or any paid/unknown-cost action.

Keep the owner's constraint at **$0 / 0 Robux**. No paid plugins, assets, ads, services, creator fees, subscriptions or API credits. Do not use bots, fake users, bought visits, click farms or engagement manipulation.

## Honest completion report

Report:
- Target place and Studio instance.
- Exact scripts/instances inspected.
- Exact paths/objects changed.
- Validation and playtest scenarios actually completed.
- Console/screenshot findings.
- Data/persistence impact.
- Saved vs published status.
- Remaining blockers and unknowns.

Do not claim a retention, CCU, revenue, visual or performance lift without the relevant measured evidence.

## Current arena/territory game focus

The first in-game journey to inspect is:

**JOIN ARENA → understand the controls/objective → first valid territory action → clear reward feedback → first meaningful upgrade/skin goal.**

Inspect whether these systems already exist before changing them. Use the gameplay-systems skill for round/capture/combat logic, progression-builder for rewards/upgrades/mastery, UI skill for presentation, and VFX skill only for optional visual feedback. Avoid duplicated round managers, currencies, remotes, shops, profile systems or reward grants.
