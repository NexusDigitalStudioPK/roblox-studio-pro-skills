# Blender → Roblox Studio Modeling Pipeline

## 1. Measure the real target

Before modeling, record the actual Studio asset's extents, rig type, pivot, Tool grip, attachment names/CFrames, collision and intended interaction. Do not assume R15 proportions or a universal Blender-to-stud conversion.

Create a Studio reference Part with known dimensions and import a simple blockout first. Adjust Blender scene scale and FBX export settings until the blockout matches.

## 2. Build a clean blockout

- Use named collections and objects.
- Separate functional parts (blade, guard, handle, hinge, wheel) where separate pivots or materials are needed.
- Apply object scale before export where appropriate.
- Keep pivots intentional and documented.
- Avoid tiny floating decorative parts and unnecessary geometry.
- Use a simpler collision representation than the visible mesh when appropriate.

## 3. UV and materials

- Apply transforms and inspect normals.
- UV unwrap with adequate island margins and consistent texel density.
- Avoid accidental overlaps unless intentionally mirrored.
- Use PBR maps only if the Studio import path supports them.
- Keep material count and texture resolution appropriate for the target device.
- Verify SurfaceAppearance map assignment and color space after import.

## 4. FBX export

The included export script exports selected mesh/empty/armature objects only. Before running:
- Confirm selection contains the intended asset and required descendants.
- Confirm forward/up axis with a test import.
- Confirm unit scale and pivot.
- Export to a local path; do not assume export means upload.
- Keep a source .blend file and a known-good Studio copy.

## 5. Studio import verification

Import as a new test asset first. Compare:
- Extents and orientation against the reference block.
- Pivot and Tool grip.
- Attachment names and local frames.
- Material appearance under actual game lighting.
- Collision and mass/physics behavior.
- Equip animation and player interaction.

Use the read-only scripts/verify_model.luau after setting its target path to the imported model. It reports dimensions/pivot and hierarchy counts; it does not certify visual quality or automatically fix the model.

## 6. Replacement and rollback

Only replace the production asset after explicit approval, backup and parity checks. Keep the previous asset available for rollback. Do not mass-weld, anchor or rewrite collision across descendants without inspecting assembly structure.

## 7. $0 rule

Prefer Blender and Roblox Studio's built-in import/modeling tools. Do not require paid plugins, paid asset generators, subscriptions or cloud compute. Optional AI model generation must pass the project's budget, hardware and licensing gates first.
