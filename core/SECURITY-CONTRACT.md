# Shared security contract

This is the canonical cross-skill security baseline. Specialists add domain-specific threat models rather than copying this checklist.

- Treat every client request and replicated value as untrusted.
- The server owns damage, currency, XP, rewards, quest completion, unlocks, inventory ownership, purchases, trades and progression.
- Validate type, structure, bounds, permission, distance, timing, state, cooldown, ownership and rate limits as relevant.
- Use server-side idempotency for retried rewards, purchases and trades.
- Never accept arbitrary client-selected instance paths, reward amounts, asset IDs to require, or privileged actions.
- Keep secrets and privileged credentials out of replicated containers.
- Preserve existing persistence systems and test migrations only in isolated environments.
- Record threat cases, expected server decision, rejection behavior and regression evidence.

Official baseline: https://create.roblox.com/docs/scripting/security/client-server-boundary
