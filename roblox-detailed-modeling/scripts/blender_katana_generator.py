"""Blender bpy starter: procedural low-poly katana blockout.
Run inside Blender's scripting workspace. It creates a named collection and objects;
it does not export or upload anything. Tune dimensions after measuring the real target rig.
"""
import bpy
import math
from mathutils import Vector

COLLECTION_NAME = "Generated_Katana_Blockout"

def clear_generated_collection():
    collection = bpy.data.collections.get(COLLECTION_NAME)
    if collection:
        for obj in list(collection.objects):
            bpy.data.objects.remove(obj, do_unlink=True)
    else:
        collection = bpy.data.collections.new(COLLECTION_NAME)
        bpy.context.scene.collection.children.link(collection)
    return collection

def move_to_collection(obj, collection):
    for old in list(obj.users_collection):
        old.objects.unlink(obj)
    collection.objects.link(obj)

def make_material(name, color, metallic=0.0, roughness=0.45):
    mat = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    mat.diffuse_color = (*color, 1.0)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = (*color, 1.0)
        bsdf.inputs["Metallic"].default_value = metallic
        bsdf.inputs["Roughness"].default_value = roughness
    return mat

def cube_part(name, location, scale, material, collection, bevel=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=location)
    obj = bpy.context.object
    obj.name = name
    obj.dimensions = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if material:
        obj.data.materials.append(material)
    if bevel > 0:
        mod = obj.modifiers.new("Edge bevel", "BEVEL")
        mod.width = bevel
        mod.segments = 2
        obj.modifiers.new("Weighted normals", "WEIGHTED_NORMAL")
    move_to_collection(obj, collection)
    return obj

def build():
    collection = clear_generated_collection()
    steel = make_material("Katana_Steel", (0.55, 0.68, 0.78), 0.78, 0.24)
    dark = make_material("Katana_DarkMetal", (0.09, 0.11, 0.15), 0.7, 0.3)
    wrap = make_material("Katana_HandleWrap", (0.18, 0.08, 0.06), 0.05, 0.72)

    # Blender units are placeholders. Confirm scale against a Studio reference part.
    blade_length, blade_width, blade_depth = 2.6, 0.16, 0.045
    blade = cube_part("Blade_Blockout", (0, blade_length * 0.5, 0), (blade_width, blade_length, blade_depth), steel, collection, 0.018)
    blade["role"] = "blade"
    blade["scale_note"] = "Placeholder dimensions; calibrate to target in Roblox Studio"

    tip = cube_part("Tip_Blockout", (0, blade_length + 0.08, 0), (0.10, 0.22, blade_depth), steel, collection, 0.02)
    tip.rotation_euler[2] = math.radians(0)
    guard = cube_part("Guard", (0, -0.08, 0), (0.48, 0.09, 0.09), dark, collection, 0.025)
    handle = cube_part("Handle", (0, -0.58, 0), (0.13, 0.92, 0.13), wrap, collection, 0.045)
    pommel = cube_part("Pommel", (0, -1.08, 0), (0.19, 0.12, 0.16), dark, collection, 0.035)

    # Keep a named root empty to make pivot review explicit.
    bpy.ops.object.empty_add(type="PLAIN_AXES", location=(0, -0.08, 0))
    root = bpy.context.object
    root.name = "Katana_Pivot_Review"
    move_to_collection(root, collection)
    for obj in (blade, tip, guard, handle, pommel):
        obj.parent = root
    root["pivot_note"] = "Review pivot/grip orientation before export"

    bpy.ops.object.select_all(action="DESELECT")
    root.select_set(True)
    bpy.context.view_layer.objects.active = root
    return root

if __name__ == "__main__":
    build()
