# Roblox Security Checklist

Use with roblox-security-engineer/SKILL.md for remotes, progression, combat, inventory, trading, DataStores and purchases.

## Remote boundary
- [ ] Each RemoteEvent/RemoteFunction has a documented purpose and allowed caller.
- [ ] Server validates argument count, types, structure, bounds and enums.
- [ ] Server derives player identity from invocation context, never client-supplied UserId.
- [ ] Server checks state, permission, ownership, distance, line of sight, team, timing and cooldown as relevant.
- [ ] Sensitive actions have per-player/per-action rate limits.
- [ ] Invalid payloads fail closed and do not expose sensitive state.
- [ ] Client cannot choose arbitrary instances, paths, rewards, damage or currency.

## Gameplay and economy
- [ ] Damage, XP, currency, rewards, quests, inventory, trades and progression are server-authoritative.
- [ ] Retryable critical operations are idempotent.
- [ ] Reward loops cannot be replayed for duplicate grants.
- [ ] Combat hit validation uses server-owned state and relevant range/visibility checks.
- [ ] Anti-cheat does not punish legitimate high-latency/accessibility behavior without evidence.

## Purchases
- [ ] Gamepass entitlements are verified server-side.
- [ ] Developer products use MarketplaceService.ProcessReceipt.
- [ ] Receipt handling safely handles retries and duplicate receipts.
- [ ] Product IDs/reward definitions are verified, not placeholders.
- [ ] Prompts clearly state the item/benefit and Robux cost.
- [ ] No purchase or Robux spend occurs without explicit authorization.

## Persistence
- [ ] Existing data/profile architecture is reused.
- [ ] Schema versions/backward compatibility are documented.
- [ ] DataStore calls handle failures, budgets and retries.
- [ ] Tests use a separate test universe or safe test data.
- [ ] No production-wide reset/migration/bulk write without approval.

## Privacy and observability
- [ ] Logs avoid secrets and unnecessary personal data.
- [ ] Security events can be diagnosed without exposing private state.
- [ ] Data collection is minimized and follows platform requirements.
