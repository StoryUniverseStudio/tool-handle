# Tool handle: notes for AI agents

One adjustable wooden handle, with one end shaped to fit the eye of a tool head. It's made for Blender only, with geometry nodes. `README.md` explains every setting to people.

**Read the [shared guide](https://github.com/StoryUniverseStudio/asset-format/blob/main/AGENT_GUIDE.md) first.** It covers getting, linking, changing and releasing any of our assets. This file covers only what is special about this one.

## Files

| File | What it is |
|---|---|
| `Tool handle.blend` | The adjustable model. The node group is called `Tool handle` |
| `asset.json` | The version. It needs no other repositories. [Format](https://github.com/StoryUniverseStudio/asset-format) |

## Use it from Python

```python
import bpy

with bpy.data.libraries.load("Tool handle.blend", link=False) as (src, dst):
    dst.node_groups = ["Tool handle"]
group = dst.node_groups[0]
obj = bpy.data.objects.new("My piece", bpy.data.meshes.new("My piece"))
bpy.context.scene.collection.objects.link(obj)
mod = obj.modifiers.new("Tool handle", "NODES")
mod.node_group = group
ids = {s.name: s.identifier for s in group.interface.items_tree
       if s.item_type == "SOCKET" and s.in_out == "INPUT"}
settings = {"Length": 0.36, "Eye length": 0.03, "Eye width": 0.014, "Eye depth": 0.05}
for name, value in settings.items():
    getattr(mod.properties.inputs, ids[name]).value = value
```

- Set values through `modifier.properties.inputs`, as above. In Blender 5.3 the older `modifier["Socket_2"]` way fails.
- Find inputs by name, not number. The numbers can change between versions.
- Units are metres.

## What to rely on

- **Origin:** the middle of the part inside the head. The handle runs down -Z from there, and the narrow front of the eye faces +X. Put it at the same place as a head made with the same eye sizes, and they fit.
- **Sideways bend** leans towards +Y, or -Y if it's negative.
- **Nothing changes the shape inside the head.** Dents, waves, curves and bends all start below it, so the fit holds with any Seed.
- **Materials:** two slots, `Wood` and `End grain`. The files hold plain placeholders on purpose. [Hickory wood](https://github.com/StoryUniverseStudio/wood-hickory) is made to go with it.
- **Attributes:** `wear` for hand polish and `cavity` for cracks and dents, both on points.
- **It's one wrapped grid,** closed at both ends, and `s` in the script is the distance from the head end.
- **At Background,** the rows are placed by hand where the shape changes. Dents, waves and cracks don't show.
- **UVs:** `UVMap`, where 1 unit is 1 metre.
- **Detail levels:** Hero, Standard and Background share the same names, sizes and origins, so they can be swapped.

## Change it

The script is `tool-handle/make.py` in [Asset authoring](https://github.com/StoryUniverseStudio/asset-authoring). Change it there, make the Blender file again with its `build.py`, then follow the shared guide. Common sizes are `presets` in `asset.json`. Look at it close up and from a few metres away, at all three detail levels.
