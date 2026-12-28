"""python3 look.py : a clay look at whatever is in the scene. `shots(prefix, [(eye, at, lens)...])`."""
import bpy, math, os
from mathutils import Vector
def clay(objs=None, hexes=None):
    m = bpy.data.materials.get('clay') or bpy.data.materials.new('clay'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (.42, .41, .39, 1); b.inputs['Roughness'].default_value = .62
    for o in objs or [o for o in bpy.data.objects if o.type == 'MESH']:
        if not o.data.materials: o.data.materials.append(m)
def shots(prefix, views, w=560, h=900, samples=14):
    sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.samples = samples; sc.cycles.use_denoising = True; sc.render.resolution_x = w; sc.render.resolution_y = h; sc.cycles.max_bounces = 3
    if 'sun' not in bpy.data.objects:
        for n, r, e, a in (('sun', (.75, .1, .6), 3.2, .15), ('back', (1.0, 0, 3.6), 1.3, .6)):
            l = bpy.data.lights.new(n, 'SUN'); l.energy = e; l.angle = a; o = bpy.data.objects.new(n, l); o.rotation_euler = r; sc.collection.objects.link(o)
        W = bpy.data.worlds.new('w'); sc.world = W; W.use_nodes = True; W.node_tree.nodes['Background'].inputs[0].default_value = (.42, .46, .52, 1); W.node_tree.nodes['Background'].inputs[1].default_value = .75
        c = bpy.data.cameras.new('cam'); o = bpy.data.objects.new('cam', c); sc.collection.objects.link(o); sc.camera = o
    out = []
    for i, (e, a, l) in enumerate(views):
        c = sc.camera; c.location = e; c.data.lens = l; c.rotation_euler = (Vector(a)-Vector(e)).to_track_quat('-Z', 'Y').to_euler(); sc.render.image_settings.file_format = 'JPEG'; sc.render.filepath = f'{prefix}{i}.jpg'; bpy.ops.render.render(write_still=True); out.append(sc.render.filepath)
    return out
FRONT = [((0, -5.2, 1.05), (0, 0, .92), 85), ((3.7, -3.7, 1.3), (0, 0, .92), 85), ((0, 5.2, 1.2), (0, 0, .92), 85)]
FACE = [((0, -1.6, 1.66), (0, 0, 1.65), 110), ((1.1, -1.15, 1.7), (0, 0, 1.65), 110)]
