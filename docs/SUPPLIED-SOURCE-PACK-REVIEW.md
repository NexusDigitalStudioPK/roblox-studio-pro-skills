# Builder Source-Pack Technical Review

This technical review covers a 27-file source pack spanning detailed modeling, cartoon UI, custom VFX, environment polish, and animation/rigging. The repository retains selected design patterns and safer replacements rather than blindly executing every template. The pack's authorship and redistribution rights are not established here; see LICENSING.md.

## Reusable design material retained

- Detailed modeling: curved/tapered ridge-profile blade, guard, collar, grip wraps, layered architectural props, UV/PBR workflow, and skin-parity checks.
- Cartoon UI: stylized windows, shadow backing, header ribbons, tactile buttons, ViewportFrame previews, modal focus, seven UI states, and phone/desktop/gamepad verification.
- Custom VFX: three-beat telegraph/impact/fade structure, weapon/area/reward/level-up archetypes, mobile-budget concepts, and cleanup verification.
- Environment polish: category-based audit and small-batch geometry/material/lighting/UI improvement.
- Animation/rigging: four-beat pose sheet, pivot-aware rigid props, Blender/FBX workflow, R6/R15/Mixamo mapping concepts, and repeat-play/skip/respawn testing.

## Unsafe or non-production defaults found and replaced

| Original pattern | Risk | Current replacement |
|---|---|---|
| Model verifier unanchored all descendants and inserted WeldConstraints | Can break intentional moving assemblies, doors, vehicles, Tool rigs and physics | scripts/verify_model.luau is read-only and reports parts/joints/attachments |
| Map audit auto-anchored parts and changed collision based on heuristics | Can break moving platforms, gameplay volumes and assemblies; heuristic overlaps can be intentional | scripts/audit_and_fix.luau is a capped read-only scanner; apply fixes are separate and path-scoped |
| Environment script applied global Lighting changes and created ambient emitter at a hard-coded world origin | Changes the whole game look and emits in the wrong zone | scripts/elevate_environment.luau is dry-run by default; apply requires explicit flags and a reviewed anchor |
| HUD builder destroyed/replaced existing ScreenGuis | Can remove working player HUDs and scripts | scripts/build_aaa_player_hud.luau refuses to replace an existing named GUI and defaults to dry-run |
| Shop builder destroyed an existing ShopGui and included rbxassetid://0 item placeholders | Can destroy a working shop and show broken art/false item data | scripts/build_shop_ui_template.luau creates only an empty optional shell and no fake catalogue/purchase flow |
| UI factory cleared all ViewportFrame descendants when refreshing a preview | Can delete content owned by another component | scripts/CartoonUIFactory.luau refreshes only the named WorldModel/Camera that it created |
| Blender katana generator cleared the entire user's scene and exported automatically | Destructive to unrelated Blender work and may bake incorrect scale/pivot | scripts/blender_katana_generator.py creates a new collection and does not export automatically |
| Blender chest generator deleted every object in current scene | Can erase unrelated source assets | scripts/blender_chest_rig_anim.py creates a new collection and does not export automatically |
| Blender export helpers applied transforms to every selected object as a side effect | Can change pivots, animation, dimensions and downstream rigging | Export helpers are selected-only; transforms are user-reviewed and export is a separate explicit call |
| VFX scripts could be wired without a documented RemoteEvent bootstrap | Client may wait forever or use inconsistent folders | scripts/VFXServerBootstrap.server.luau initializes the allowlisted RemoteEvent on server startup |

## Deliberately not copied as executable defaults

- The original Blender chest builder's global scene deletion was removed; a new collection-based chest rig example is provided instead.
- The original katana generator's clear-scene and automatic-export steps were removed; the detailed geometry is retained in a new collection-based blockout generator.
- The original quality scanner's automatic geometry/physics mutations were removed; diagnosis and applying changes are separate stages.
- The original HUD/shop destructive replacement behavior and fake asset IDs were removed.
- The original auto-weld model verifier was replaced with a read-only structure inspector.

## Remaining limits

- Luau templates require validation in the actual Roblox Studio environment. Python unit tests do not validate Luau behavior, 3D appearance, Blender operator compatibility, asset import, or runtime networking.
- Blender examples must be run in Blender, and final assets must be imported/tested in Studio.
- Studio API/tool schemas can change; use the current connected tool surface and correct studio_id.
- No script should be run blindly. Inspect target paths and preserve existing architecture, UI, physics and data.
- No paid asset generator, upload, ads, plugin or external service is required or assumed. Maintain the $0 / 0 Robux constraint.


## Provenance and redistribution limitation

This document records technical review findings only. It does not establish the source pack's authorship, original license or the right to redistribute or relicense archive-derived material. The existence of the pack in this repository is not proof of copyright ownership. See `LICENSING.md`; do not add a root MIT/Apache license or claim all archive-derived material as original work until provenance and permissions are confirmed.
