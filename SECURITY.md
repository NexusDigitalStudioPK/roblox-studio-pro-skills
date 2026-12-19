# Security Policy

## Reporting a vulnerability

Do not post exploitable details, credentials or player data in a public issue. Use GitHub's private vulnerability reporting feature for this repository if enabled. Otherwise contact the repository owner through their verified GitHub profile and request a private reporting channel.

## Scope

Report:
- Prompt-injection or tool-safety gaps in agent instructions.
- Unsafe Studio mutation defaults or destructive script behavior.
- Client/server trust-boundary flaws in shipped examples.
- DataStore, reward, trade or purchase handling that could cause unauthorized state changes.
- Secret leakage or unsafe handling of project/player information.

## Response expectations

Reports should include the affected path, reproduction steps, impact, tool/runtime versions and a safe proof of concept. Do not include real player credentials or private user data.

This repository is a skill pack and example project. Its repository CI is not a security certification and cannot establish that a connected Roblox experience is secure.
