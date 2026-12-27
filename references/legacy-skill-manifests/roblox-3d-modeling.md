---
name: roblox-3d-modeling
description: >
  Roblox-ready 3D assets: characters, creatures, pets, NPCs, props, weapons,
  buildings and vehicles with clear silhouettes, rig compatibility, clean UVs,
  efficient geometry and a Blender-to-Studio pipeline.
---

# Roblox 3D Modeling

## Mission

Own 3D asset production for Roblox projects: characters, creatures, pets, NPC models, props, weapons, buildings and vehicles. Produce an inspectable, game-ready result that fits the actual experience, follows the $0 / 0 Robux default and can be verified in the intended Studio place. This skill owns the visual model and its import pipeline, not orchestration, NPC behavior or the live Studio edit itself.

## When to load

Character, pet, enemy, NPC-model or avatar-adjacent asset design or repair; hard-surface props, weapons and architecture; reference-image-to-creature workflows; Blender cleanup and export; mesh/material/UV work. Load with `../roblox-game-builder/SKILL.md` for actual Studio inspection and edits, and `../roblox-npc-ai-engineer/SKILL.md` when NPC behavior or navigation is also involved (this skill owns the rig/model, not the AI brain).

## Required inspection

Check target rig, proportions, animation needs, attachments, collision, mesh/material budgets, art direction and import constraints. Label facts VERIFIED, OBSERVED, OWNER-PROVIDED, RESEARCH, HYPOTHESIS or UNKNOWN. Read actual source and inspect the existing implementation before editing. Identify safe scope, state owner, dependencies, constraints and target environment.

## Domain architecture

Silhouette, readability and movement precede micro-detail. Build clean pivots, named attachments and predictable collision. Separate the visual model from authoritative hitboxes. Keep high-detail source files in the external art pipeline and import only game-ready assets into the place.

## Workflow

1. Inspect the place and find existing assets/skins that the new model must match. Confirm whether the asset is a Tool, character accessory, environment prop, vehicle, or structural piece.
2. Create a blueprint: target dimensions in studs, intended silhouette, component list, pivot/grip, material zones, collisions, attachment names, and performance tier.
3. Choose Blender `bpy/bmesh` for detailed custom geometry or Studio's available procedural model/mesh tools for simpler models. Check tool availability and cost before using generated assets.
4. Build a low-detail blockout and validate scale against the actual R15/target object before adding detail.
5. Add bevels/curves/secondary forms only when they improve silhouette and readability. Avoid decorative trim that floats, intersects, or harms collision.
6. UV unwrap and create PBR maps only when supported by the target pipeline. Apply transforms, recalculate normals, validate orientation, pivots, material maps, and collision.
7. Import into Studio, compare scale/attachments/grip/pivot to the original, and use a copy or backup before replacing anything.
8. Playtest equipping/holding/interaction if relevant. Capture at least three useful views and inspect output/errors.

## Hard constraints

- Treat Blender export scale and orientation as project-specific; verify the first test import against a Studio reference block before detailing.
- Never assume R15 dimensions apply to every rig or game.
- Do not auto-anchor, unanchor, weld, or rewrite collision settings on an entire model without inspecting its hierarchy and constraints.
- Preserve skin parity when replacing a variant: bounding dimensions, pivot, attachments, grip, and animation compatibility.
- Split meshes to comply with current Roblox limits; check the latest official asset/import docs instead of relying on stale triangle budgets.
- Do not upload copyrighted designs or unlicensed reference assets.

## Scripts and assets

Helper scripts live in `scripts/` (not `assets/`):

- `scripts/hy3d_shape.py` — optional local image-to-3D shape generation (Hunyuan3D).
- `scripts/blender_cleanup.py` — collection-scoped mesh cleanup and orientation/scale.
- `scripts/export_roblox_fbx.py` — calibrated FBX export for Studio import.
- `scripts/roblox_studs.luau` — dry-run Studio Command Bar stud-overlay helper.

`assets/` contains `assets/README.md` (usage notes) and `assets/studs_overlay.png` (the overlay texture you must upload yourself before using the stud helper).

Inspect every script and replace example target names/paths using observed project data.

## Image-to-3D creature pipeline (optional)

### Prerequisite and cost gate

The image-to-3D stage is OPTIONAL, not a requirement for every machine. Before attempting it, inspect the machine:
- Blender 4.2 or newer, with a working Blender MCP connector or another confirmed way to run Blender Python.
- Hunyuan3D-2 installed locally with model weights already available.
- A compatible NVIDIA GPU (the upstream project states 8 GB VRAM as a baseline); confirm actual hardware.
- The local Hunyuan3D Python dependencies, including its own PyTorch/CUDA build.

If anything is missing, do not install software, download weights, change drivers or use cloud inference automatically. Report the missing prerequisite and continue with a free Blender/Studio workflow where practical. Downloading model weights requires explicit user approval. Hunyuan3D is governed by the Tencent Hunyuan Community License; check its terms before commercial use. The helper scripts are MIT-licensed, which does not relicense Hunyuan3D weights.

### Reference-image preparation

1. Inspect all references; identify the intended subject and deliverable.
2. For Hunyuan3D, choose one clear full-body view (front three-quarter usually best); do not feed a multi-view sheet.
3. Crop with a small margin; keep other angles and the palette for checking.
4. Record target type, approximate height/width, part separation, style, animation, pivot, collision intent and Studio destination.
5. Keep originals unchanged. Record provenance and permissions for supplied references.

### Build workflow

1. **Inspect tools and project.** Confirm Blender connectivity, the correct Studio place and existing asset conventions.
2. **Preflight generation.** Check GPU, VRAM, installation, model cache, input image, output directory and disk space. Enable weight download only after explicit approval.
3. **Generate a base mesh.** Run `scripts/hy3d_shape.py` only after preflight passes. A mesh is a starting point, not a finished asset.
4. **Clean in a dedicated Blender collection.** Run `scripts/blender_cleanup.py` with GLB, NAME, HEIGHT and TRIS configured. It must not clear the scene or replace a collection unless the explicit replacement flag is set.
5. **Review before export.** Compare front/side/back/three-quarter renders to the reference; inspect silhouette, normals, non-manifold areas, loose fragments and topology. Rotate manually when orientation is unclear.
6. **Export a test asset.** Use `scripts/export_roblox_fbx.py` with an explicit output path and calibrated GLOBAL_SCALE. Calibrate with a reference block in Studio first; there is no universal scale factor.
7. **Import and verify in Studio.** Import into a staging folder, never over the live asset by default. Check scale, orientation, pivot, materials, mesh count, collision, performance and interactions.
8. **Polish and hand off.** Split parts only for clear material/animation/gameplay reasons. Preserve the .blend source, references, exports, settings and provenance.

### Blender cleanup safety

The cleanup script works only on the newly imported mesh and a named collection. It must:
- Refuse to clear a non-empty collection unless REPLACE_OWN_COLLECTION is explicitly enabled for a collection known to belong to this task.
- Refuse missing/invalid paths, non-positive height or triangle targets, and imports with no mesh.
- Leave the rest of the Blender scene untouched.
- Apply orientation and scaling only to the imported mesh.
- Leave export as a separate, explicit step.

### Export and Roblox import safety

- Never overwrite an existing FBX unless ALLOW_OVERWRITE is explicitly true after confirming the target.
- Keep the Blender project and source mesh; do not export or upload automatically.
- Import to a staging location and verify before replacing anything.
- Never mass-change Anchored, CanCollide, CanTouch, CanQuery, Massless, welds, pivots or attachments without inspecting the assembly.

### Optional stud overlay

`scripts/roblox_studs.luau` is a Studio Command Bar helper, dry-run by default. Upload `assets/studs_overlay.png` through an authorized Studio asset workflow, confirm the asset ID, then set APPLY_CHANGES = true after checking the target. It only replaces textures tagged as its own overlay.

### Quality gate

An asset is complete only when:
- Source/reference and rights are recorded.
- The Blender scene remains intact outside the task collection.
- Scale and orientation are validated against a Studio reference.
- Appearance is checked from useful angles.
- Import, pivot, collision, attachment and interaction are verified as relevant.
- The asset runs acceptably in the target experience and on supported devices.
- .blend and export are saved in the agreed location.
- Remaining limitations are stated honestly.

### Required completion report

Report the target asset and place (if Studio was used), references inspected, hardware/software prerequisite results (including whether Hunyuan3D was available), exact Blender collections/files/scripts/Studio paths changed, scale calibration and import checks, tests actually run, save/import/publish state, and cost (no unapproved downloads, paid services or Robux).

## Character production playbook

### Character brief and rig contract

Define silhouette/readability at gameplay camera distance, role, emotion, palette, material language, animation needs, target rig (R6/R15/custom), scale range, accessory policy, collision needs and low-end target. Separate visual requirements from gameplay hitbox requirements; decorative geometry must not determine combat authority.

### Build and integration

1. Block out primary masses and silhouette before detail. Compare against team/enemy roles and the actual environment lighting.
2. Confirm skeleton, joint orientation, attachment names, neutral pose and animation range with the receiving rig/animation owner before production detail.
3. Keep source model and export separate. Record unit scale, axis, pivot, material references, creator and permission evidence.
4. Import one sample in Studio. Verify proportions, materials, rig deformation, accessories, animation clips and collision against the live character controller.
5. For avatar-derived modifications, start from the current applied HumanoidDescription and apply through documented Humanoid methods.
6. Stress test extreme body scales/accessories, respawn, emotes and camera distance across supported devices.

### Failure recovery

- **Joint collapse or deformation:** inspect bone/joint naming, bind pose and weighted transitions; simplify before adding detail.
- **Accessory floats or clips:** validate attachment names/transforms on the target rig.
- **Gameplay hit area changes with cosmetics:** decouple gameplay hitboxes from the render mesh.
- **Avatar application overwrites edits:** read the applied description and Avatar Settings first.
- **Beautiful close-up but unreadable in play:** reduce small detail and retest at real camera distance.

### Acceptance tests

- Target rig, scale range, attachment contract and animation owner are documented.
- Studio import passes visual, deformation, attachment and collision checks on representative devices.
- Cosmetic changes cannot change authoritative hit/reward behavior.
- Asset provenance and modification rights are recorded; rollback source is retained.

## Extended modeling craft standards

### Blueprint and silhouette

Before creating geometry, record:
- Intended use (Tool, Accessory, environment prop, building, vehicle, pet, or skin).
- Observed target dimensions, rig type, attachment/grip positions, pivot, collision and expected interaction.
- Silhouette at thumbnail/gameplay distance, secondary forms, material zones, and performance budget.
- For a skin, the original asset's extents, pivot/PivotOffset, Tool grip, and named attachment frames.

Do not assume an R15 dummy size or universal stud-to-metre conversion. Measure the actual reference in Studio and validate a low-detail import before detailing.

### Shape language

- Hero weapons should have a readable profile, taper and controlled cross-section. A katana-like blade benefits from a four-point ridge/diamond profile, gentle curvature (sori), tip taper, guard, collar, grip and wrap.
- Architectural props can use layered construction: plinth, recessed panels, crown, brackets, seams and fasteners. Avoid floating trim and z-fighting intersections.
- Curves, bevels and smooth shading should support the intended style. Never add detail merely to increase polygon count.
- Keep collision geometry simpler than the visible hero mesh when appropriate.

### UV and surface appearance

Use clean UV islands with suitable margins, consistent texel density, correct normal orientation, and no unintended overlaps when baking. Apply PBR maps through SurfaceAppearance only when the mesh and pipeline support it. Verify color-space and normal/roughness/metalness assignments in Studio. Use material contrast intentionally (metal vs cloth/wood).

### Skin parity verification

Compare the new asset against its original:
- GetExtentsSize and pivot/PivotOffset.
- Tool.Grip and attachment names/CFrames.
- Hand alignment in the actual equip animation.
- Collision, weight/mass, and interaction behavior.

Do not auto-weld or alter anchored/collision settings across every descendant. Inspect each assembly and use a deliberate, reversible joint plan.

### Model visual gate

Inspect at least three views where relevant: full silhouette beside the real rig/reference, three-quarter view, and grip/attachment/detail close-up. Test import, equip, collision and interaction in Play mode. Fix observed defects; do not claim quality solely from a generated mesh or source code.

### Production-ready mesh handoff

- Keep a documented real-world-to-studs scale, origin/pivot, forward/up axes, naming and attachment convention. Apply transforms before export where the workflow permits.
- Separate render geometry from collision intent. Use simple collision proxies for ordinary props; reserve high-fidelity decomposition for gameplay-critical objects.
- Check topology, normals, UVs, material count, PBR maps, transparency, skin weights, rig hierarchy and animation export before importing.
- Use supported Importer formats (.fbx, .gltf/.glb or .obj); inspect the import preview and every warning.
- Choose RenderFidelity and CollisionFidelity intentionally; test contact, doorways, cavities and moving objects in Studio.
- Track source file, version, license/provenance and Roblox asset ID in the asset register.
- Do not invent universal triangle, texture-size or memory budgets. Measure on the weakest supported device.

See `../research/PHYSICS-TERRAIN-3D-WORLD.md` and `../templates/ASSET-IMPORT-CHECKLIST.md`.

## Subskill: Character Modeling

**Focus:** Original character, enemy and avatar-quality models with clean topology and rig compatibility.

**When to load:** When new character assets are needed for the place.

### Architecture

- Block out proportions against the actual avatar/environment before detail.
- Plan joints, pivots, named attachments, collision proxy and animation range up front.
- Keep topology animation-friendly: clean edge loops at deformation areas.
- Separate the visual mesh from the authoritative gameplay hitbox.

### Test matrix

| Test | Setup | Expected |
|---|---|---|
| Rig compatibility | Model imported onto target R6/R15 rig | Animates without joint breaks |
| Scale | Compared with avatar and environment | Proportions match the reference |
| Attachments | Accessories attached by name | Correct transforms, no floating |
| Deformation | Extreme poses tested | No weight-paint artifacts |

## Subskill: Creature Sculpting

**Focus:** High-detail creature sculpts with clean topology for animation.

**When to load:** When original monster or creature assets are needed.

### Architecture

- Start from a reference-image silhouette; keep the sculpt in a dedicated collection.
- Retopologize to an animation-ready mesh before rigging; preserve the high-detail source separately.
- Validate scale against the Studio reference block before export.

### Test matrix

| Test | Setup | Expected |
|---|---|---|
| Sculpt detail | Rendered from three-quarter view | Silhouette reads at gameplay distance |
| Topology | Retopo checked | Clean loops at joints, no non-manifold areas |
| Scale | Imported to Studio | Matches reference dimensions |

## Subskill: Rigging and Export

**Focus:** Blender armature setup and calibrated FBX/glTF export for Roblox Studio.

**When to load:** When creature or prop models must be rigged and imported.

### Architecture

- Armature with consistent joint naming and clean weight paint, compatible with R6/R15 or a documented custom rig.
- Export settings tuned per project; verify scale, orientation and animation settings with a reference block first.

### Test matrix

| Test | Setup | Expected |
|---|---|---|
| Armature import | Rig imported into Studio | Joints correct, no deformation issues |
| Weight paint | Character deforms | No artifacts on extreme poses |
| FBX export | Exported and imported | Geometry, materials and animations intact |

## Subskill: Hard-Surface Modeling

**Focus:** Weapons, props and architecture with beveled edges and clean UVs.

**When to load:** When weapons, props or buildings need detailed geometry.

### Architecture

- Build hero weapons with readable profile, taper and controlled cross-section.
- Layer architectural props: plinth, panels, crown, brackets, seams.
- Keep collision simpler than the visible mesh.

### Test matrix

| Test | Setup | Expected |
|---|---|---|
| Model import | Imported into Studio | Correct scale, no deformation |
| UV layout | Textures applied | No stretching, correct mapping |
| Material assignment | PBR materials assigned | Correct appearance in Studio |

## Subskill: PBR Texturing and UVs

**Focus:** Physically based textures, UV layout and Studio-ready material setup.

**When to load:** When models need realistic, performant materials.

### Architecture

- Clean UV islands with margins and consistent texel density; no unintended overlap when baking.
- Use SurfaceAppearance only when the mesh/import pipeline supports it; verify color space and map assignments.
- Use material contrast intentionally rather than one glossy material.

### Test matrix

| Test | Setup | Expected |
|---|---|---|
| UV mapping | Texture applied | No stretching or seams |
| Map assignments | Normal/roughness/metalness checked | Correct in Studio preview |
| Budget | Texture sizes measured | Within device budget |

## Subskill: Pet and NPC Assets

**Focus:** Companion creature and NPC visual models with expressive proportions and efficient geometry.

**When to load:** When pets or NPCs need distinct visual designs.

### Architecture

- Expressive silhouette at gameplay distance; readability over micro-detail.
- Efficient geometry and materials for many simultaneous instances.
- Deliver a clean rig with named attachments; NPC behavior, perception and pathfinding belong to `../roblox-npc-ai-engineer/SKILL.md`.

### Test matrix

| Test | Setup | Expected |
|---|---|---|
| Silhouette | Viewed at gameplay distance | Instantly distinguishable from other pets/NPCs |
| Instance budget | Many pets active | Frame impact within budget |
| Rig | Animation played | Idle/walk/jump deform cleanly |
| Attachment | Accessory or effect attached | Correct transform, no clipping |

## Collaborating skills

- `../roblox-animation-rig/SKILL.md` — rigging, animation and retargeting.
- `../roblox-asset-pipeline-engineer/SKILL.md` — provenance, import settings and packaging.
- `../roblox-npc-ai-engineer/SKILL.md` — NPC behavior, perception and navigation (not owned here).
- `../roblox-game-builder/SKILL.md` — actual Studio inspection and edits.
- `../roblox-automated-qa/SKILL.md` — verification for substantive changes.

## Required template

Use `../templates/CHARACTER-ART-BRIEF.md` when a task needs a formal artifact or handoff. Templates are optional aids, never a prerequisite or substitute for implementation.

## Research and platform baseline

Start with `../research/README.md`, then consult `../research/ROBLOX-PLATFORM-KNOWLEDGE.md` and `../research/SKILL-RESEARCH-MATRIX.md`. Re-open dynamic Creator Hub references before using APIs, limits or policies that may have changed. Apply general research as a game-specific hypothesis and define how to test it.

## How we work

Follow the shared operating loop in [`AGENT_EXECUTION_CONTRACT.md`](../AGENT_EXECUTION_CONTRACT.md): **Baseline → Generate → Inspect → Critique → Patch → Verify**, with the correct-vs-incorrect, failure-recovery and minimum-evidence rules defined there. Repository validation is not a live Studio result.
