# VFX skill assets

This folder packages the four runtime templates used by roblox-custom-vfx:
- VFXService.luau — server-only, allowlisted broadcast service.
- VFXServerBootstrap.server.luau — initializes the RemoteEvent before client listeners.
- VFXController.luau — local cosmetic presentation.
- VFXClient.client.luau — client event bridge with a second effect-ID allowlist.

The repository-root \`scripts/\` versions are canonical for whole-project installs. These skill-local copies make the specialist portable when installed as a folder. CI verifies each copy remains byte-for-byte synchronized.

Read ../SKILL.md and ../references/vfx-recipes-and-budgets.md before adapting a template. Do not install duplicates of an existing remote/controller; inspect the live place and integrate with its actual architecture.
