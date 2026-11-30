"""Stand every local obj on one ground, at one height, and save life.blend.

Run inside Blender. The obj folder stays on the desk. It is not part of the repo.
A part (an arm, a leg, fur, a bag) is shorter and sits in its own rows.
"""
import bpy
import os
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
OBJ = os.path.join(HERE, "obj")
PARTS = ("stump", "arm", "leg", "fur", "hair", "luggage", "bags", "spike")

bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=True)

paths = []
for dirpath, _dirs, files in os.walk(OBJ):
    for name in sorted(files):
        if name.lower().endswith(".obj"):
            paths.append(os.path.join(dirpath, name))

if not paths:
    raise SystemExit("No obj files. Run ogre_to_obj.py first. The meshes stay on the install.")


def is_part(name):
    n = name.lower().replace("nospike", "")
    return any(key in n for key in PARTS)


def world_bounds(obj):
    bpy.context.view_layer.update()
    xs, ys, zs = [], [], []
    for corner in obj.bound_box:
        w = obj.matrix_world @ Vector(corner)
        xs.append(w.x)
        ys.append(w.y)
        zs.append(w.z)
    return min(xs), max(xs), min(ys), max(ys), min(zs), max(zs)


def stand(obj, gx, gy, target):
    obj.location = (0.0, 0.0, 0.0)
    obj.rotation_euler = (0.0, 0.0, 0.0)
    obj.scale = (1.0, 1.0, 1.0)
    bpy.context.view_layer.update()
    _x0, _x1, _y0, _y1, z0, z1 = world_bounds(obj)
    height = z1 - z0
    if height < 1e-8:
        return
    obj.scale = (target / height, target / height, target / height)
    bpy.context.view_layer.update()
    x0, x1, y0, y1, z0, z1 = world_bounds(obj)
    tall = max(z1 - z0, 1e-8)
    foot = max(x1 - x0, y1 - y0)
    if foot > tall * 3.5:
        shrink = (tall * 3.5) / foot
        obj.scale = tuple(axis * shrink for axis in obj.scale)
        bpy.context.view_layer.update()
        x0, x1, y0, y1, z0, z1 = world_bounds(obj)
    obj.location = (gx - (x0 + x1) / 2, gy - (y0 + y1) / 2, -z0)


bodies = []
parts = []
for path in paths:
    before = set(bpy.data.objects)
    bpy.ops.wm.obj_import(filepath=path)
    born = [o for o in bpy.data.objects if o not in before and o.type == "MESH"]
    (parts if is_part(os.path.splitext(os.path.basename(path))[0]) else bodies).extend(born)

for i, obj in enumerate(bodies):
    stand(obj, (i % 10) * 4.0, -(i // 10) * 4.5, 2.2)
for i, obj in enumerate(parts):
    stand(obj, (i % 12) * 2.4, -28.0 - (i // 12) * 2.4, 0.7)

bpy.ops.mesh.primitive_plane_add(size=80, location=(18, -16, 0))
ground = bpy.context.active_object
ground.name = "ground"

cam_data = bpy.data.cameras.new("DeskCam")
cam_data.type = "ORTHO"
cam_data.ortho_scale = 62
cam_data.clip_end = 500
cam = bpy.data.objects.new("DeskCam", cam_data)
bpy.context.scene.collection.objects.link(cam)
cam.location = (18, -48, 34)
direction = Vector((18, -16, 0)) - cam.location
cam.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
bpy.context.scene.camera = cam

out = os.path.join(HERE, "life.blend")
bpy.ops.wm.save_as_mainfile(filepath=out)
print("stood", len(bodies), "bodies and", len(parts), "parts")
