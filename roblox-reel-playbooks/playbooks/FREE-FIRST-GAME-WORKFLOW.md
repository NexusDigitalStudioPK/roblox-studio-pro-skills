# Create Your First Roblox Game for $0

## Goal
Guide a beginner from an empty Studio project to a small, playable, safely published experience without buying plugins, assets, subscriptions or Robux.

Official starting points:
- https://create.roblox.com/docs/tutorials/curriculums/studio
- https://create.roblox.com/docs/production/publishing/publish-games
- https://create.roblox.com/docs/studio/testing-modes
- https://create.roblox.com/docs/studio/collaboration

## Phase 1 — Start safely
1. Install Roblox Studio from Roblox's official site and sign in.
2. Create a new experience from a simple template appropriate to the intended loop.
3. Save/publish a private working copy early so the project is associated with the creator account.
4. Create a backup/version checkpoint before major changes.
5. Learn Explorer, Properties, Output, Toolbox/Creator Store, Script Editor and playtest controls.

## Phase 2 — Build a vertical slice
1. Implement only the essential player action.
2. Add one clear objective and one obstacle/challenge.
3. Add feedback (animation, sound, UI or visual state) and one meaningful reward.
4. Add a repeat/next-goal step.
5. Keep the map small and optimize the route to the core action.

## Phase 3 — Make it safe and robust
- Server validates rewards, currency, damage, inventory, purchases and progression.
- Treat all client requests as untrusted; validate type, range, ownership, distance, cooldown and game state.
- Never put secrets or service credentials in client scripts.
- Avoid free models with obfuscated scripts or unknown remote behavior; inspect all inserted scripts and dependencies.
- Add persistence only after the core loop is stable; use safe schemas, validation, error handling and a migration/rollback plan.
- Use Roblox moderation, privacy and Community Standards requirements.

## Phase 4 — Test before release
- Play Solo and Start Server with multiple clients.
- Test respawn, reconnect, leaving mid-action, low performance, and exploit-like invalid requests.
- Test mobile touch, desktop mouse/keyboard and gamepad/console where relevant.
- Check UI readability, safe areas, aspect ratios, focus navigation and loading.
- Inspect Output for errors and warnings; fix rather than suppress.
- Ask a few real testers to complete the core loop without coaching and observe where they hesitate.

## Phase 5 — Publish carefully
- Publish a private build first.
- Check title, description, icon, thumbnails and age/content questionnaire for accuracy.
- Set public access only after owner approval and platform requirements are met.
- Do not promise earnings or players. Monitor Creator Analytics and player feedback after release.

## $0 rules
Use Studio and free official docs. No paid plugins, assets, ads, subscriptions, cloud compute, AI credits, paid review or Robux spend. A free plugin is optional, not a required dependency.

## Agent behavior
If asked to create the game in an existing place, inspect the actual Studio DataModel and use the integrated builder. Never replace the user's project with a generic template without explicit permission. Save before editing, implement small steps, test them, and state exactly what was saved or published.
