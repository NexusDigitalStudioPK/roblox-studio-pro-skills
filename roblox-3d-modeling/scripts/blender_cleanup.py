"""Run inside Blender after setting GLB, NAME, HEIGHT, and TRIS globals.

Optional globals:
  FLIP=False, OFFSET_X=0.0, REPLACE_OWN_COLLECTION=False
The script only operates on the newly imported mesh and its dedicated collection.
"""
from __future__ import annotations

from pathlib import Path

import bpy
import bmesh
import math
import mathutils


g = globals()
GLB = Path(g["GLB"]).expanduser()
NAME = str(g["NAME"])
HEIGHT = float(g.get("HEIGHT", 6.0))
TRIS = int(g.get("TRIS", 15000))
FLIP = bool(g.get("FLIP", False))
OFFSET_X = float(g.get("OFFSET_X", 0.0))
REPLACE_OWN_COLLECTION = bool(g.get("REPLACE_OWN_COLLECTION", False))

if not GLB.is_file():
    raise FileNotFoundError(f"GLB file does not exist: {GLB}")
if not NAME.strip():
    raise ValueError("NAME must be a non-empty collection/object name")
if HEIGHT <= 0:
    raise ValueError("HEIGHT must be greater than zero")
if TRIS <= 0:
    raise ValueError("TRIS must be greater than zero")

collection_name = "COL_" + NAME
collection = bpy.data.collections.get(collection_name)
if collection is not None and len(collection.objects) > 0:
    if not REPLACE_OWN_COLLECTION:
        raise RuntimeError(
            f"{collection_name} already contains objects. Inspect it first; "
            "set REPLACE_OWN_COLLECTION=True only when it is owned by this task."
        )
    for obj in list(collection.objects):
        bpy.data.objects.remove(obj, do_unlink=True)
elif collection is None:
    collection = bpy.data.collections.new(collection_name)

if collection.name not in bpy.context.scene.collection.children:
    bpy.context.scene.collection.children.link(collection)

before = set(bpy.data.objects)
bpy.ops.import_scene.gltf(filepath=str(GLB))
imported = [obj for obj in bpy.data.objects if obj not in before]
if not imported:
    raise RuntimeError("Blender imported no objects from the GLB file")

for obj in imported:
    for user_collection in tuple(obj.users_collection):
        user_collection.objects.unlink(obj)
    collection.objects.link(obj)

meshes = [obj for obj in imported if obj.type == "MESH"]
if not meshes:
    raise RuntimeError("The imported GLB contains no mesh objects")

bpy.ops.object.select_all(action="DESELECT")
for obj in meshes:
    obj.select_set(True)
bpy.context.view_layer.objects.active = meshes[0]
if len(meshes) > 1:
    bpy.ops.object.join()

obj = bpy.context.view_layer.objects.active
if obj is None or obj.type != "MESH":
    raise RuntimeError("Could not establish the imported mesh as the active object")

obj.parent = None
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
obj.name = NAME
obj.data.name = NAME
mesh = obj.data

# Creature orientation heuristic: put the longest horizontal axis on Y,
# then infer the head direction from the upper portion. Review before export.
vertices = [obj.matrix_world @ vertex.co for vertex in mesh.vertices]
xs = [point.x for point in vertices]
ys = [point.y for point in vertices]
if (max(xs) - min(xs)) > (max(ys) - min(ys)):
    mesh.transform(mathutils.Matrix.Rotation(math.radians(90), 4, "Z"))
    vertices = [vertex.co.copy() for vertex in mesh.vertices]

zs = [point.z for point in vertices]
y_values = [point.y for point in vertices]
z_top = min(zs) + 0.7 * (max(zs) - min(zs))
y_mid = sum(y_values) / len(y_values)
negative_end = sum(1 for point in vertices if point.z > z_top and point.y < y_mid)
positive_end = sum(1 for point in vertices if point.z > z_top and point.y > y_mid)
if (positive_end > negative_end) != FLIP:
    mesh.transform(mathutils.Matrix.Rotation(math.pi, 4, "Z"))

bm = bmesh.new()
try:
    bm.from_mesh(mesh)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(mesh)
finally:
    bm.free()

coords = [vertex.co for vertex in mesh.vertices]
if not coords:
    raise RuntimeError("Imported mesh has no vertices after cleanup")
minimum = mathutils.Vector((
    min(point.x for point in coords),
    min(point.y for point in coords),
    min(point.z for point in coords),
))
maximum = mathutils.Vector((
    max(point.x for point in coords),
    max(point.y for point in coords),
    max(point.z for point in coords),
))
height_units = maximum.z - minimum.z
if height_units <= 1e-8:
    raise RuntimeError("Mesh has zero or near-zero height; cannot scale safely")

scale = HEIGHT / height_units
mesh.transform(mathutils.Matrix.Translation((
    -(minimum.x + maximum.x) / 2,
    -(minimum.y + maximum.y) / 2,
    -minimum.z,
)))
mesh.transform(mathutils.Matrix.Scale(scale, 4))
obj.location = (OFFSET_X, 0, 0)

triangle_count = sum(len(poly.vertices) - 2 for poly in mesh.polygons)
if triangle_count > TRIS:
    modifier = obj.modifiers.new("RobloxSkill_Decimate", "DECIMATE")
    modifier.ratio = max(0.01, min(1.0, TRIS / triangle_count))
    bpy.ops.object.select_all(action="DESELECT")
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.modifier_apply(modifier=modifier.name)

try:
    bpy.ops.object.shade_smooth()
except Exception as exc:
    print(f"Smooth shading unavailable; inspect manually: {exc}")

clay = bpy.data.materials.get("RobloxSkill_Clay")
if clay is None:
    clay = bpy.data.materials.new("RobloxSkill_Clay")
clay.diffuse_color = (0.8, 0.8, 0.8, 1.0)
mesh.materials.clear()
mesh.materials.append(clay)

final_triangles = sum(len(poly.vertices) - 2 for poly in mesh.polygons)
print(
    f"{NAME}: {final_triangles} triangles; "
    f"dimensions={tuple(round(value, 3) for value in obj.dimensions)}; "
    f"collection={collection_name}"
)
print("Review orientation, silhouette, topology, and Studio scale before export.")
