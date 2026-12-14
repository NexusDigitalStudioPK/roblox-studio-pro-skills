"""Non-destructive Blender katana blockout generator for Roblox asset prototyping.

Run from Blender's Python console or Text Editor. It creates a new collection and
does not clear or overwrite the existing scene. Export is a separate explicit step.
"""
from __future__ import annotations

import math
import bpy
import bmesh


def _get_or_create_collection(name: str) -> bpy.types.Collection:
    collection = bpy.data.collections.get(name)
    if collection is None:
        collection = bpy.data.collections.new(name)
        bpy.context.scene.collection.children.link(collection)
    return collection


def _make_material(name: str, color: tuple[float, float, float], metallic: float, roughness: float) -> bpy.types.Material:
    material = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    material.diffuse_color = (*color, 1.0)
    material.use_nodes = True
    bsdf = material.node_tree.nodes.get("Principled BSDF") if material.node_tree else None
    if bsdf:
        bsdf.inputs["Base Color"].default_value = (*color, 1.0)
        bsdf.inputs["Metallic"].default_value = metallic
        bsdf.inputs["Roughness"].default_value = roughness
    return material


def _move_to_collection(obj: bpy.types.Object, collection: bpy.types.Collection) -> None:
    for current in list(obj.users_collection):
        current.objects.unlink(obj)
    collection.objects.link(obj)


def _curved_blade(name: str, collection: bpy.types.Collection, material: bpy.types.Material,
                  length: float = 2.9, curve: float = 0.12, segments: int = 18) -> bpy.types.Object:
    mesh = bpy.data.meshes.new(name)
    obj = bpy.data.objects.new(name, mesh)
    collection.objects.link(obj)
    bm = bmesh.new()
    rings = []
    for index in range(segments + 1):
        t = index / segments
        y = 0.06 + t * length
        z_curve = t * t * curve
        taper = 1.0 - 0.65 * t ** 3
        rings.append([
            bm.verts.new((0.0, y, z_curve - 0.06 * taper)),
            bm.verts.new((0.02 * taper, y, z_curve)),
            bm.verts.new((0.0, y, z_curve + 0.025 * taper)),
            bm.verts.new((-0.02 * taper, y, z_curve)),
        ])
    for index in range(segments):
        a, b = rings[index], rings[index + 1]
        for side in range(4):
            next_side = (side + 1) % 4
            bm.faces.new((a[side], a[next_side], b[next_side], b[side]))
    bm.faces.new(tuple(reversed(rings[0])))
    bm.faces.new(tuple(rings[-1]))
    bm.normal_update()
    bm.to_mesh(mesh)
    bm.free()
    obj.data.materials.append(material)
    return obj


def generate_katana(collection_name: str = "Roblox_Katana_Blockout") -> list[bpy.types.Object]:
    collection = _get_or_create_collection(collection_name)
    steel = _make_material("RobloxAsset_Steel", (0.72, 0.78, 0.86), 0.8, 0.3)
    brass = _make_material("RobloxAsset_Brass", (0.68, 0.42, 0.12), 0.75, 0.35)
    wrap = _make_material("RobloxAsset_Wrap", (0.12, 0.10, 0.16), 0.0, 0.8)

    blade = _curved_blade("Katana_Blade", collection, steel)
    created = [blade]

    # Guard and grip are blockout forms; refine only after silhouette and scale review.
    bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.15, depth=0.035,
                                       location=(0, 0.05, 0), rotation=(math.radians(90), 0, 0))
    guard = bpy.context.object
    guard.name = "Katana_Guard_Blockout"
    _move_to_collection(guard, collection)
    guard.data.materials.append(brass)
    created.append(guard)

    bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.045, depth=0.82,
                                       location=(0, -0.42, -0.02), rotation=(math.radians(90), 0, 0))
    handle = bpy.context.object
    handle.name = "Katana_Handle_Blockout"
    _move_to_collection(handle, collection)
    handle.data.materials.append(wrap)
    created.append(handle)

    for obj in created:
        bevel = obj.modifiers.new("SmallEdgeBevel", "BEVEL")
        bevel.width = 0.006
        bevel.segments = 2
    return created


if __name__ == "__main__":
    generated = generate_katana()
    print("Created non-destructive katana blockout:", [obj.name for obj in generated])
    print("No export was run. Inspect scale/pivot and explicitly call an export function when ready.")
