---
name: roblox-custom-vfx
description: >
  Implements gameplay-driven Roblox visual effects such as combat telegraphs, impacts, trails,
  level-ups, auras, and reveal animations with authoritative server triggers, client-only rendering,
  motion accessibility, mobile quality scaling, and cleanup tests.
---

# Roblox Custom VFX

Read `../AGENT_EXECUTION_CONTRACT.md`. Build effects in the actual place when Studio tools are available. Never connect a VFX remote directly to an unvalidated gameplay claim.

## Workflow

1. Inspect existing combat/effect systems, remote paths, assets, cleanup folders, and performance patterns.
2. Define the three effect beats: telegraph/wind-up, impact/peak, fade/cleanup. Ensure the telegraph matches the actual server-validated gameplay radius/timing.
3. Keep gameplay outcomes server-authoritative. A server gameplay script validates the action/hit/reward and only then broadcasts a small allowlisted effect message. Clients render transient visuals only.
4. Keep remote payloads typed, bounded, and allowlisted. Never accept arbitrary class names, asset IDs, instance paths, Lua code, or permanent world mutations from clients.
5. Use a ModuleScript for a module that returns a table (such as `VFXService`); install `VFXServerBootstrap.server.luau` as a server Script to call `VFXService.Init()` at server startup. The gameplay system calls `VFXService.Broadcast()` only after its own server validation. Use a client LocalScript to listen to the remote and dispatch allowlisted effect IDs to `VFXController`.
6. Respect reduced-motion settings and quality tiers; the sample controller skips effects when `GuiService.ReducedMotionEnabled` is true. Prefer client-side transient parts under a dedicated folder, short lifetimes, `Debris` cleanup, and no unnecessary shadows/collisions.
7. Playtest normal trigger, invalid request, spam/cooldown rejection, player leave, and cleanup. Check that no VFX instances remain after the max lifetime.

## Rules

- VFX never grant damage, currency, loot, unlocks, or purchase success.
- Don't rotate/move a live replicated gameplay model for an effect; animate a local clone or a dedicated cosmetic rig.
- Cap effect radius, lifetime, particle count, lights, and remote payload size.
- Respect player motion/accessibility preferences.
- Never trust a client as the authority to broadcast a global effect.

## Included templates

- `scripts/VFXService.luau` — server-side ModuleScript.
- `scripts/VFXServerBootstrap.server.luau` — server Script that creates the RemoteEvent before clients wait for it.
- `scripts/VFXController.luau` — client-side ModuleScript.
- `scripts/VFXClient.client.luau` — safe allowlisted remote-to-controller bridge (to be integrated with the game's actual event IDs).
- `references/vfx-recipes-and-budgets.md`.


## Extended VFX design standards (reviewed from the supplied source pack)

### Three-beat timing
Every combat or reward effect should define:
- **Wind-up / telegraph:** readable warning that matches the server's actual timing and area.
- **Impact / peak:** short, high-contrast payoff after the server has validated the result.
- **Fade / cleanup:** controlled fade and guaranteed destruction/return-to-pool.

### Common archetypes
Choose only the archetype that fits the feature:
- Weapon swing: Trail between named attachments during the active swing window; brief impact sparks/shock ring.
- Area effect: boundary telegraph using the same radius as the authoritative server attack; then impact and aftermath.
- Reward reveal: readable anticipation, reveal burst, and optional short-lived idle effect.
- Level-up/buff: brief pillar/aura or radial accent, never a permanent screen-obscuring effect.
- Dash/movement: short trail with cooldown and cleanup.

### Performance and accessibility
Use temporary client-local cosmetic parts, non-colliding/non-querying objects, Debris cleanup or a bounded pool, and no live replicated gameplay-model mutation for cosmetic motion. The supplied recipes' particle counts and rates are starting heuristics only—profile the actual scene and low-end devices before adopting them. Reduce particle count/light/shadow/camera movement for constrained quality tiers. Respect GuiService.ReducedMotionEnabled and avoid white full-screen flashes or prolonged camera shake.

### Cleanup proof
Track active VFX under a dedicated folder or collection; after the longest effect lifetime plus a small buffer, verify that the effect's own instances have been removed. Do not use an unconditional workspace.VFX child-count assertion if other game systems legitimately own effects in that folder; tag or namespace the instances created by the tested feature.
