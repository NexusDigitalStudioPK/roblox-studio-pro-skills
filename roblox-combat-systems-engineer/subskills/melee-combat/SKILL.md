---
name: roblox-combat-systems-engineer.melee-combat
parent: roblox-combat-systems-engineer
description: >-
  Server-authoritative melee combat: swing hitboxes, hurt states, cooldowns,
  distance validation and anti-replay for swords, fists and close-quarters abilities.
---

# Melee Combat — roblox-combat-systems-engineer subskill

## Parent skill
[roblox-combat-systems-engineer](../SKILL.md)

## Mission
Implement server-authoritative melee attacks where the client requests intent and the
server validates distance, line of sight, target eligibility, cooldown and hurt-state
application before any damage is applied.

## When to load
Close-quarters combat is a core pillar: swords, fists, claws or any melee ability where
the attacker must be near the target.

## Relationship to parent
This is a focused sub-specialization of **roblox-combat-systems-engineer**. Load it only
for melee hitbox, swing timing and hurt-state work; otherwise load the parent skill and
let it route deeper.

## Architecture

### Server-owned attack flow
1. Client fires a remote requesting an attack with `attacker`, `target` and `timestamp`.
2. Server derives the attacker from the remote callback `player` — never trusts a
   caller-supplied UserId or character reference.
3. Server validates:
   - attacker and target are valid `Character` instances with `Humanoid`/`HumanoidRootPart`
   - attacker is alive, not stunned, and not on cooldown
   - target is alive, on the same team or a valid enemy, within melee range
   - distance between attacker and target roots is <= the weapon's max range
   - line of sight is not fully blocked where the weapon requires it
   - the request timestamp is within the replay window and not a duplicate
4. Server applies damage, sets hurt state, starts cooldown and replicates a hit effect
   only to relevant clients.

### Hitbox vs raycast
- Use a short-lived server-side `Part` hitbox (`CanCollide=false`, `CanQuery=true`,
  `Transparency=1`) welded to the attacker's weapon/root for sweep attacks.
- Use `Workspace:Raycast()` for thrust/stab attacks where a single line is more precise.
- Never trust a client-supplied hit list or hit positions.

### Cooldown and rate limiting
- Per-player, per-attack-type token bucket with bounded storage.
- Clean up on `PlayerRemoving` and character respawn.
- Reject floods before they reach damage logic.

## Test matrix

| Test | Setup | Expected |
|---|---|---|
| Valid melee hit | Two characters within range, attacker not on cooldown | Damage applied, hurt state set, cooldown started |
| Out of range | Target beyond max range | Request rejected, no damage |
| Dead attacker | Attacker's Humanoid health <= 0 | Request rejected |
| Cooldown bypass | Rapid repeated requests within cooldown | All but first rejected |
| Forged target | Client supplies a target it doesn't own | Rejected; server uses callback player as attacker |
| Replay attack | Same timestamp/request sent twice | Second request rejected as duplicate |
| Line of sight blocked | Wall between attacker and target | Rejected (for sweep weapons requiring LOS) |
| Respawn mid-combat | Attacker respawns during cooldown | Cooldown state cleaned up or reset |

## Closed-loop implementation loop

Follow the parent skill's six-step evidence loop: **Baseline → Generate → Inspect → Critique → Patch → Verify**.

### Correct vs incorrect
- **Correct:** "I inspected `roblox-combat-systems-engineer`, validated server distance
  and cooldown, and verified the melee hit with evidence."
- **Incorrect:** Letting the client calculate damage or send a hit list to the server.

### Failure recovery
- If Studio or a capability is unavailable, mark the change **BLOCKED** with exact paths.
- If the baseline is unknown, capture it instead of inventing range or timing values.
- After three failed repair passes, stop and report the remaining defect.

## Execution contract
Read root `../../AGENT_EXECUTION_CONTRACT.md` before any Studio mutation. Discover active
tools, inspect the exact source, make scoped reversible edits, read back changes, test,
save a checkpoint and report evidence. No live destructive migration, publishing or policy
bypass without explicit approval.

## Server authority
Server owns damage, currency, XP, inventory, ownership, progression, rewards, trades and
purchase grants. Clients request intent and render presentation; they do not decide
outcomes.

## Platform references
- [RemoteEvent security](https://create.roblox.com/docs/scripting/security/client-server-boundary)
- [Raycast](https://create.roblox.com/docs/workspace/raycasting)
- [Humanoid](https://create.roblox.com/docs/characters/humanoid)
