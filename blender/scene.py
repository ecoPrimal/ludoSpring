"""Load every obj next to this file into one Blender scene.

Run inside Blender. The obj folder is local. It is not part of the repo.
"""
import bpy
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OBJ = os.path.join(HERE, "obj")

bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=True)

paths = []
for dirpath, _dirs, files in os.walk(OBJ):
    for name in sorted(files):
        if name.lower().endswith(".obj"):
            paths.append(os.path.join(dirpath, name))

if not paths:
    raise SystemExit("No obj files. Run ogre_to_obj.py first. The meshes stay on the install.")

x = 0.0
for path in paths:
    before = set(bpy.data.objects)
    try:
        bpy.ops.wm.obj_import(filepath=path)
    except Exception:
        bpy.ops.import_scene.obj(filepath=path)
    for obj in set(bpy.data.objects) - before:
        obj.location.x = x
    x += 3.0

bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, "scene.blend"))
