# Gameplay VFX Recipes and Budgets

## Authority boundary
Combat, captures, damage, loot, currency and progression are resolved by the server. VFX only renders presentation after the validated outcome. Never use VFX messages as gameplay commands.

## Message contract
The provided VFX service accepts allowlisted effect IDs and bounded Vector3/Color3 data from server code. The gameplay script that calls it must independently validate player action, range, state, cooldown and result. Never let arbitrary clients broadcast effects to everyone.

## Effect lifecycle
- Telegraph: communicates the real attack shape/radius before the event.
- Impact: occurs only after authoritative resolution.
- Fade/cleanup: short lifetime, no permanent instance leaks.
- Use client-local cosmetic parts, no collisions/touch/query, and Debris cleanup.
- Never mutate or pivot the live replicated gameplay model for a cosmetic effect; use a local clone for moving visuals.

## Accessibility/performance
Check the game's Reduced Motion setting and quality policy. Avoid high-frequency particles, full-screen flashes, large dynamic lights, excessive shadows and long-lived parts. Provide a reduced-motion path and tune for low-end devices.

## Templates
- scripts/VFXService.luau: server-only ModuleScript, called only after game-specific validation.
- scripts/VFXController.luau: client-only presentation module.
- scripts/VFXClient.client.luau: LocalScript bridge with an effect-ID allowlist.
