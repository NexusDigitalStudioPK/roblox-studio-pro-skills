"""Export selected Blender objects to FBX after explicit scale/pivot review.
Run inside Blender. Set OUTPUT_PATH to a local path you own; no upload occurs.
"""
import bpy
import os

OUTPUT_PATH = bpy.path.abspath("//roblox_asset_export.fbx")
APPLY_MODIFIERS = True
FORWARD_AXIS = "-Z"
UP_AXIS = "Y"

def validate_selection():
    selected = list(bpy.context.selected_objects)
    if not selected:
        raise RuntimeError("Select the intended asset collection before export.")
    if any(obj.type == "EMPTY" for obj in selected) and len(selected) == 1:
        raise RuntimeError("Only an Empty is selected. Select the mesh descendants too.")
    for obj in selected:
        if obj.type == "MESH":
            dims = obj.dimensions
            if min(dims) <= 0:
                raise RuntimeError(f"Invalid mesh dimensions: {obj.name}")
    return selected

def export_selected(output_path=OUTPUT_PATH):
    selected = validate_selection()
    directory = os.path.dirname(output_path)
    if directory and not os.path.isdir(directory):
        os.makedirs(directory, exist_ok=True)
    bpy.ops.export_scene.fbx(
        filepath=output_path,
        use_selection=True,
        object_types={"MESH", "EMPTY", "ARMATURE"},
        apply_unit_scale=True,
        apply_scale_options="FBX_SCALE_UNITS",
        use_mesh_modifiers=APPLY_MODIFIERS,
        add_leaf_bones=False,
        bake_anim=False,
        axis_forward=FORWARD_AXIS,
        axis_up=UP_AXIS,
        path_mode="AUTO",
    )
    print(f"Exported {len(selected)} selected objects to: {output_path}")
    print("Next: import a test copy into Roblox Studio and compare scale, orientation, pivot and attachments.")
    return output_path

if __name__ == "__main__":
    export_selected()
