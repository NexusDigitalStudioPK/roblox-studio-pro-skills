# Creator Preference Memory Protocol

## Read at the start of creative or implementation work
1. Read root `CREATOR_PREFERENCES.md` if present.
2. Apply only confirmed defaults that do not conflict with the current request.
3. Treat UNKNOWN entries as unknown. Do not infer a specific theme, palette, camera, sound mood or art style.

## What may be remembered
- Budget and paid-tool boundaries.
- Confirmed code style and context-efficiency preferences.
- Confirmed visual, UI, 3D, animation, VFX and SFX preferences.
- Preferred implementation/reporting workflow and repository conventions.
- Explicit do-not-use rules for assets or systems.

## Evidence and updates
- Use OWNER-CONFIRMED for an explicit instruction.
- Use REPEATED-CONFIRMED only after the preference appears consistently across separate tasks.
- Keep a task-local preference local unless the owner confirms it as a default.
- When the owner corrects a preference, update the file and include the date.
- Keep the profile concise; never persist raw chat logs.

## Privacy and precedence
Never store secrets, account credentials, raw player records, personal identifiers or sensitive personal data. The current user request, platform constraints, security rules and approval gates always outrank remembered preferences.
