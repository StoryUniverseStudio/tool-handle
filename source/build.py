"""Rebuilds every .blend file in this repository.

Run from the repository folder:
    blender -b --factory-startup --python-exit-code 1 -P source/build.py

Edit the shape in tool_handle.py, or the ready-made sizes below. Don't edit the ready-made files by hand.
"""
import bpy, bmesh, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.environ.get('OUT', os.path.dirname(HERE)); sys.path.insert(0, HERE)
import tool_handle as model

NAME = 'Tool handle'
MATERIALS = {'Wood': ((.42, .27, .15), 0, .5), 'End grain': ((.30, .19, .10), 0, .7)}   # socket: (base colour, metallic, roughness), plain placeholders only
DEFAULT = {}
ALL = ('Hero', 'Standard', 'Background')
READY_MADE = [   # name, settings, levels
    ('Axe handle 810', dict(), ALL),
    ('Curved axe handle 900', dict(Length=.9, Curve=.6), ALL),
    ('Broad axe handle 630', dict(Length=.63, Curve=.12, Sideways_bend=-.06, Eye_length=.052, Eye_width=.021, Eye_depth=.08), ALL),
    ('Hatchet handle 360', dict(Length=.36, Grip_width=.031, Grip_thickness=.022, Eye_length=.03, Eye_width=.014, Eye_depth=.05, Shoulder=.05, Swell=.35, Swell_length=.045), ALL),
    ('Hammer handle 330', dict(Length=.33, Grip_width=.032, Grip_thickness=.024, Eye_length=.024, Eye_width=.015, Eye_point=0., Eye_depth=.028, Shoulder=.09, Swell=.1), ALL),
    ('Sledgehammer handle 900', dict(Length=.9, Grip_width=.037, Grip_thickness=.028, Eye_length=.036, Eye_width=.025, Eye_point=0., Eye_depth=.06, Shoulder=.2, Swell=.1), ALL),
    ('Shovel handle 1200', dict(Length=1.2, Grip_width=.036, Grip_thickness=.036, Flat_sides=0., Eye_length=.031, Eye_width=.031, Eye_point=0., Eye_depth=.12, Shoulder=.15, Swell=0., Hand_wear=.8), ALL),
    ('Bearded axe handle 700', dict(Length=.7, Eye_depth=.06), ALL),
    ('Maul handle 900', dict(Length=.9, Grip_width=.039, Grip_thickness=.029, Eye_depth=.07, Shoulder=.14), ALL),
]
FILES = [(l, l, lambda n: True) for l in ALL]   # file suffix, level, which ready-made pieces


SHAPES = {}   # name: how many holes and separate parts Hero has, so a hole can't go missing at Standard


def fresh():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene; s.unit_settings.system = 'METRIC'; s.unit_settings.length_unit = 'MILLIMETERS'; mats = {}
    for n, (c, metal, rough) in MATERIALS.items():
        m = bpy.data.materials.new(n); m.use_nodes = True; m.diffuse_color = (*c, 1); b = m.node_tree.nodes['Principled BSDF']
        b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Metallic'].default_value = metal; b.inputs['Roughness'].default_value = rough; mats[n] = m
    return s, mats


def save(suffix=''):
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, f'{NAME}{suffix}.blend'), compress=True, relative_remap=True)


sockets = lambda mats: {n.replace(' ', '_'): m for n, m in mats.items()}
s, mats = fresh(); g = model.build(); g.asset_mark()
o = model.new(NAME, g, s.collection, Detail='Standard', **sockets(mats), **DEFAULT); o.asset_mark(); save()
for suffix, level, wanted in FILES:
    s, mats = fresh(); g = model.build(); col = bpy.data.collections.new(NAME + 's'); s.collection.children.link(col); y = 0
    for i, (n, settings, levels) in enumerate(READY_MADE):
        if level not in levels or not wanted(n): continue
        k = {'Seed': i + 1, **settings}; o = model.new(n, g, col, Detail=level, **sockets(mats), **k); bpy.context.view_layer.update()
        dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg)
        order = [list(mats).index(m.name) if m else 0 for m in me.materials]; idx = [order[p.material_index] if order else 0 for p in me.polygons]
        o.modifiers.clear(); old = o.data; o.data = me; bpy.data.meshes.remove(old); me.name = n; me.materials.clear(); [me.materials.append(m) for m in mats.values()]
        me.polygons.foreach_set('material_index', idx); me.uv_layers.active = me.uv_layers['UVMap']; me.update()
        bm = bmesh.new(); bm.from_mesh(me); gaps = sum(len(e.link_faces) != 2 for e in bm.edges); vol = bm.calc_volume(signed=True) * 1e6; bm.free()
        o.location = (0, y, 0); y += max(o.dimensions.y, .02) + .03; o.asset_mark()
        print('BAKED', level, n, len(me.polygons), 'faces', [round(v * 1000, 1) for v in o.dimensions], 'mm, gaps', gaps, f'volume {vol:.2f} cm3', 'INVALID' if me.validate() else 'ok')
        if gaps or vol <= 0: sys.exit(f'{n} is not a closed surface')
        count = len(me.vertices) - len(me.edges) + len(me.polygons)
        if level != 'Background' and SHAPES.setdefault(n, count) != count: sys.exit(f'{n} has a different number of holes at {level}')
    for x in list(bpy.data.node_groups): bpy.data.node_groups.remove(x)
    save(f' - {suffix}')
