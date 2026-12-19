# Detailed modeling skill assets

This folder packages the three modeling helpers used by roblox-detailed-modeling:
- blender_katana_generator.py — non-destructive collection-based hero weapon blockout.
- blender_export_fbx.py — selected-object-only FBX export helper.
- verify_model.luau — read-only Studio model/Tool structure verifier.

The repository-root \`scripts/\` versions are canonical for whole-project installs. These skill-local copies make the specialist portable when installed as a folder. CI verifies each copy remains byte-for-byte synchronized.

Read ../SKILL.md and ../../references/blender-and-studio-pipeline.md. The Blender scripts are examples, not production guarantees; inspect dimensions, pivots, materials, export settings and overwrite paths before running.
