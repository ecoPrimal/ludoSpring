# Blender

This is the reduced remake path. A Kenshi mesh stays on the install. `ogre_to_obj.py` writes a Wavefront file into `obj/`, and that folder is not part of the repo. `scene.py` is run inside Blender and loads those files into one scene.

```
python ogre_to_obj.py --batch <mesh-folder> obj/animals
python ogre_to_obj.py --walk <mesh-folder> obj/bodies
```

The names match `play/models.json`. `scene.py` stands each mesh on one ground. A full body is one height. An arm, a leg, fur, or a bag is shorter and sits in its own rows. Blender itself is a separate install. It is not in this repo. The blend file stays on the desk.
