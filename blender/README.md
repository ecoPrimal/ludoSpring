# Blender

This is the reduced remake path. A Kenshi mesh stays on the install. `ogre_to_obj.py` writes a Wavefront file into `obj/`, and that folder is not part of the repo. `scene.py` is run inside Blender and loads those files into one scene.

```
python ogre_to_obj.py --batch <mesh-folder> obj/animals
python ogre_to_obj.py --walk <mesh-folder> obj/bodies
```

The names match `play/models.json`. Blender itself is a separate install. It is not in this repo.
