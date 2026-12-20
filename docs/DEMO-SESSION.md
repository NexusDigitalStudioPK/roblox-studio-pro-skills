# Reproducible skill demonstration

This session is a **sample workflow**, not a claim that a live Roblox place was edited. It shows the expected handoff and evidence for the bundled territory demo.

## Task

> Inspect the existing territory demo. Add a short capture cooldown only if the server currently allows immediate repeat capture. Preserve the existing capture rule, reject client attempts to supply the cooldown, and verify a normal capture plus an immediate repeat attempt.

## Expected routing

1. Load `roblox-pro-developer/SKILL.md`, `roblox-game-builder/SKILL.md`, `roblox-gameplay-systems/SKILL.md`, `roblox-security-engineer/SKILL.md`, and `roblox-automated-qa/SKILL.md`.
2. Inspect the actual demo source and capture path. If no duplicate-capture defect exists, report that and do not invent a change.
3. If the issue is present, implement cooldown ownership on the server using current game state. Keep client feedback cosmetic.
4. Add or update tests for valid capture, immediate repeat, malformed request and simultaneous requests.
5. Read back the changed code and report exact test evidence and any Studio-only checks that were not run.

## Repository-only reproduction

- Build the demo from `examples/territory-demo/default.project.json` with the pinned Rojo toolchain.
- Run `python -m unittest discover -s tests -v`, `python scripts/validate_skills.py`, and the v2 validation workflow.
- Inspect the CI-generated place artifact and test logs. CI evidence is not live Studio evidence.

## Pass criteria

- Agent routing includes gameplay, security and QA specialists.
- No client-supplied cooldown or capture result is trusted.
- Duplicate requests do not award or mutate territory twice.
- A no-op diagnosis remains a no-op with evidence.
- The report distinguishes static/unit checks from Studio multiplayer tests and labels unavailable Studio tests `NOT RUN`.

Use the `Roblox Studio Pro v2 validation` workflow artifact and logs as the reproducible starting point. Do not represent this sample as a screenshot, playtest recording or user-place result.
