# Security Policy

## Scope

This repository contains agent skills, Markdown guidance and Luau/Python
templates. It is not a deployed service. Relevant risks include:

- Templates or instructions that could modify or destroy a Roblox place, or
  change live player data.
- Client-authoritative patterns that enable exploits in games built from these
  skills.
- Secret leakage (API keys, Roblox cookies, GitHub tokens) through config or
  generated files.
- Prompt injection or untrusted content in repository files that instructs an
  agent to perform unsafe actions.

## Reporting

Do not open a public issue for a suspected vulnerability. Report it privately
to the repository maintainers, for example through GitHub's private
vulnerability reporting on this repository or a direct message to the owner.
Include:

- The affected file(s) and skill.
- What an attacker or a mistaken agent could do.
- Reproduction steps or a minimal example.
- Suggested fix, if you have one.

Never include real tokens, passwords, personal data or live-game IDs in a
report.

## Handling

Maintainers will acknowledge a report, investigate, and coordinate a fix and
disclosure with the reporter. Please give reasonable time to ship a fix before
disclosing details.

## Safety reminders for users

- Treat every script in `scripts/` and skill folders as a reviewed template,
  not a blind command.
- Back up the place before substantial edits, and never publish or migrate live
  data without explicit approval.
- Keep tokens in environment variables, never in `opencode.json`, scripts or
  committed files.
