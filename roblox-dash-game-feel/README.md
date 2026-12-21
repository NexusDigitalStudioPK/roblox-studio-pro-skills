# Roblox Dash and Speed Game Feel

A specialist for making dashes feel immediate, directional and fast through separate movement/VFX tuning, afterimage budgeting, camera lag options, speed lines, animation timing and audio.

- Main skill: SKILL.md
- Tuning sheet: ../templates/DASH-FEEL-TUNING-SHEET.md
- Presentation matrix: ../templates/DASH-PRESENTATION-MATRIX.md
- Multiplayer/performance QA: ../templates/DASH-MULTIPLAYER-PERFORMANCE-QA.md
- Creator reference: https://www.instagram.com/reel/DehPnhjxUvB/

The creator's caption exposed the five-step headline, not the full sequence. The skill labels technical implications and public discussion separately from verified creator instructions.


## Optional local starter helper

- [scripts/DashPresentationController.luau](../scripts/DashPresentationController.luau) — bounded local afterimage snapshots and optional FOV pulse. It does not set movement velocity/CFrame or validate the dash. Use only as a presentation example and profile transparency cost in the real avatar/multiplayer scene.
