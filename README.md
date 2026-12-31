# Tool handle

One adjustable wooden handle for Blender that suits axes, broad axes, hatchets, hammers, sledgehammers and shovels.

![Nine handles made from the same model](images/shapes.jpg)

- **Fits the tool:** give the handle and the head the same three eye sizes, and they go together
- **Any period:** straight, or with the curve that later axes have
- **Real geometry:** drawknife marks, dents and cracks are modelled, not painted on
- **Three detail levels:** for 4K close-ups, normal shots and backgrounds
- **CC0:** free for anything, with no credit needed

## Quick start

1. **For an adjustable one,** open `Tool handle.blend`, or append the **Tool handle** object to your scene. Select it and change the settings in its Geometry Nodes modifier.
2. **For a common size,** use the settings under [Common sizes](#common-sizes).
3. Replace the placeholder **Wood** and **End grain** materials with [Hickory wood](https://github.com/StoryUniverseStudio/wood-hickory), which is what the pictures here show, or with your own.

The handle hangs down from the head. The origin is in the middle of the part that goes inside it.

Made and tested in Blender 5.3. Older versions haven't been tested.

## Settings

| Setting | What it does |
|---|---|
| Length | The whole handle, including the part inside the head |
| Grip width, Grip thickness | Front to back, and side to side |
| Flat sides | From oval to flat-sided |
| Curve | 0 is straight. About 0.6 suits later axes |
| Sideways bend | Leans the far end to one side, for broad axes |
| Eye length, Eye width | The size of the hole in the head that it fits |
| Eye point | How much the front of the hole narrows |
| Eye depth | How much of the handle is inside the head |
| Stands out | How far the end sticks out of the top of the head |
| Shoulder | How gradually it changes from the head end to the grip |
| Swell, Swell length | A thicker far end, so it doesn't slip out of the hand |
| End rounding | How rounded the far end is |
| Seed | A different one for each number |
| Unevenness, Tool marks | From machine-made to shaped by hand |
| Knocks | Dents, with more of them near the head. Not shown at Background |
| Hand wear | Polished where hands hold it |
| Cracks | Fine drying cracks at the ends. Hero only |
| Wood, End grain | The materials |
| Grain position | Slides the wood picture around the handle, to choose which grain shows |
| Detail | Hero, Standard or Background |

## Common sizes

These are settings, not finished files. Each one is under `presets` in [asset.json](asset.json), so you can set the same numbers yourself, or have a finished shape made. For that you need [Asset format](https://github.com/StoryUniverseStudio/asset-format) in a folder beside this one:

```
blender -b --factory-startup --python-exit-code 1 -P ../asset-format/compile.py -- asset.json --library .. --make "axe-handle-810:Hero"
```

| Piece | Length | Shape |
|---|---|---|
| Axe handle 810 | 81 cm | Straight |
| Curved axe handle 900 | 90 cm | Curved |
| Broad axe handle 630 | 63 cm | Bent sideways |
| Hatchet handle 360 | 36 cm | Straight |
| Hammer handle 330 | 33 cm | Straight |
| Sledgehammer handle 900 | 90 cm | Straight |
| Shovel handle 1200 | 120 cm | Round |
| Bearded axe handle 700 | 70 cm | Straight |
| Maul handle 900 | 90 cm | Straight and thick |

Names, sizes and origins match at every level, so you can swap one level for another.

## Detail levels

![Hero, Standard and Background versions](images/detail-levels.jpg)

| Level | Faces on Axe handle 810 |
||---|---|
| Hero | About 98,700 |
| Standard | About 1,600 |
| Background | 160 |

![Close-up at Hero detail](images/close-up.jpg)

## Using your own wood

- The UV map is called `UVMap`. One UV unit is 1 metre, with the grain along U.
- Two point attributes, from 0 to 1, are there for your material to use: `wear` where hands polish it, and `cavity` for cracks and dents.

## Changing the design

You don't need any scripts to use this. The one that makes the Blender file is in [Asset authoring](https://github.com/StoryUniverseStudio/asset-authoring), with those for our other assets.

Notes for AI agents are in [AGENTS.md](AGENTS.md). The version and other details are in [asset.json](asset.json), in a [format](https://github.com/StoryUniverseStudio/asset-format) that programs can read.

## Textures

None are included. The pictures use other repositories, made from the textures below with their colours adjusted.

All textures were made by [ambientCG](https://ambientcg.com/) and released under CC0. No credit is required, but they deserve it.

| Used for | Texture | Original | Also listed at | Download used |
|---|---|---|---|---|
| Wood, in the pictures | Wood 095 | [ambientCG](https://ambientcg.com/a/Wood095) | [CC0 Textures](https://cc0-textures.com/t/cc0t-wood-095) | [8K JPG](https://ambientcg.com/get?file=Wood095_8K-JPG.zip) |
| End grain, in the pictures | Tree End 003 | [ambientCG](https://ambientcg.com/a/TreeEnd003) | [CC0 Textures](https://cc0-textures.com/t/cc0t-tree-end-003) | [4K JPG](https://ambientcg.com/get?file=TreeEnd003_4K-JPG.zip) |

See [ambientCG's licence page](https://docs.ambientcg.com/license/) for their terms.

## Made with AI assistance

This was made with AI assistance, using **Claude Opus 5.6** by [Anthropic](https://www.anthropic.com/) (model ID `claude-opus-5-6`) in [Claude Code](https://claude.com/claude-code).

- **What the AI did:** wrote the Blender Python scripts that generate the models and materials, chose the textures, rendered the previews and wrote this readme.
- **What a person did:** directed the work, set the quality target and reviewed the results.
- **What isn't from this process:** the texture images, which are ambientCG's work, as credited above.

## Licence

[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). You can copy, change and use this for anything, including commercial work, without asking or giving credit. The full text is in [LICENSE](LICENSE).

## Versions

- **1.1.0:** finished files are no longer stored here. Their settings are under `presets` in `asset.json`, and [Asset format](https://github.com/StoryUniverseStudio/asset-format) makes them. The script has moved to [Asset authoring](https://github.com/StoryUniverseStudio/asset-authoring). The adjustable file is the same
- **1.0.1:** adds tags and a thumbnail to asset.json. The Blender files are the same
- **1.0.0:** first version
