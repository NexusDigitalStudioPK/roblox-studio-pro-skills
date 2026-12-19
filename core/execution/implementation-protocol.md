# Implementation Protocol

1. Confirm the correct Studio instance, experience and place.
2. Inspect relevant DataModel paths, scripts, remotes, tags, attributes, UI and persistence.
3. Record baseline screenshots/console and reproduce the issue when possible.
4. Save a version/checkpoint before substantial edits.
5. Map exact target paths, dependencies and current contracts.
6. Reuse current modules/services; avoid duplicate remotes, UI, controllers or DataStores.
7. Make one scoped change at a time; prefer script-aware editor tools for source changes.
8. Keep gameplay authority on the server and input/presentation on the client.
9. Validate changed source/hierarchy and check duplicate objects and broken references.
10. Playtest happy path, failure path, rejoin/persistence, multiplayer and relevant devices.
11. Inspect logs/visual state; repair observed defects in at most three focused passes per issue.
12. Save the place; publishing requires explicit approval.
13. Update project memory and write an evidence-based report.

Never write script source through ordinary runtime Luau. Use the active Studio script-editing API. Do not execute examples until placeholders, object paths and side effects are verified.
