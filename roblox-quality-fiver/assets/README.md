# Quality Fiver skill assets

This folder packages the three diagnostics and polish helpers used by roblox-quality-fiver:
- audit_and_fix.luau — historical filename; read-only environment diagnostics.
- elevate_environment.luau — dry-run Lighting preset and optional ambient-dust example; application needs both explicit confirmation flags.
- InteractiveGuide.luau — temporary visual pointer that returns an idempotent cleanup function.

The repository-root \`scripts/\` versions are canonical for whole-project installs. These skill-local copies make the specialist portable when installed as a folder. CI verifies each copy remains byte-for-byte synchronized.

Read ../SKILL.md and ../../references/audit-playbooks.md. Never run apply modes without inspecting the actual game and obtaining any required approval.
