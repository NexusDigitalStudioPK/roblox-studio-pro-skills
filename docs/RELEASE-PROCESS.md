# Release and Versioning Process

## Version policy
Use Semantic Versioning for the skill-pack interface:
- MAJOR: incompatible skill names, routing contracts or installation layout changes.
- MINOR: new skills, workflows or compatible capabilities.
- PATCH: backward-compatible fixes and documentation corrections.

## Before tagging
1. Merge the release candidate to the default branch.
2. Run all GitHub Actions checks and review their logs.
3. Confirm all imported content has documented rights according to LICENSING.md.
4. Confirm all new skill names/folders/routes and local references pass validation.
5. Update CHANGELOG.md with the exact release date and summary.
6. Run Roblox Studio and Blender runtime checks where the release changes their workflows; record unavailable checks honestly.
7. Create an annotated Git tag such as `v2.0.0` on the merged default-branch commit.
8. Create a GitHub Release from that tag with notes and tested toolchain versions.

## Consumer pinning
Consumers should pin a tag or commit SHA rather than a moving branch. Until a release tag exists, use a specific commit SHA and treat it as a development snapshot.

## Rollback
A bad skill-pack release can be rolled back by pinning the previous known-good tag/commit. Do not delete history or force-update published tags. For a bad Roblox place update, use the place Version History procedure in core/execution/rollback-protocol.md; restoring a version creates a new place version and does not publish it automatically.
