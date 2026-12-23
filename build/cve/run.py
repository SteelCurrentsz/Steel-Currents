"""Steel Currents: Naval Battles. Build one of the escort carriers and write her .glb.

  python build/cve/run.py bogue|casablanca out.glb [--look dir]

--look draws her from a few sides besides. The .glb is marked afterwards by build/brand.mjs."""
import sys, os, json, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ship                      # noqa: F401
from kit import turn_out, G2B
import bpy
from mathutils import Vector
from math import radians as D

PAINT = {'hull': (.17, .18, .2), 'grey': (.19, .2, .22), 'dark': (.07, .075, .085), 'deck': (.1, .115, .14), 'flight': (.09, .11, .15), 'wood': (.27, .2, .12), 'canvas': (.24, .23, .2),
         'glass': (.02, .03, .04), 'gun': (.06, .065, .07), 'rail': (.16, .17, .19), 'black': (.012, .012, .014), 'brass': (.45, .33, .12)}


def main():
    kind, out = sys.argv[1:3]; bpy.ops.wm.read_factory_settings(use_empty=True)
    ship_ = importlib.import_module(kind); parts, tr = ship_.build()
    mats = {}
    for k, c in PAINT.items():
        m = mats[k] = bpy.data.materials.new(k); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
        b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Roughness'].default_value = .7
    total = 0; names = set(); seat = {q[1]: [q[0], q[1], *map(float, q[2:])] for q in ship_.SEATS}      # where each mounting stands goes in the file with it
    for p in parts:
        if not getattr(p, 'solid', False) and p.name != 'Hull': turn_out(p)
        assert p.name not in names, p.name; names.add(p.name)
        me = bpy.data.meshes.new(p.name); me.from_pydata([tuple(G2B @ Vector(v)) for v in p.V], [], p.F)
        for m in p.mats: me.materials.append(mats[m])
        me.polygons.foreach_set('material_index', p.M)
        ob = bpy.data.objects.new(p.name, me)
        if p.name in seat: ob['seat'], ob['kind'], ob['trunnion'] = seat[p.name][2:6], seat[p.name][0], list(tr[seat[p.name][0]])
        bpy.context.scene.collection.objects.link(ob)
        me.shade_smooth(); me.set_sharp_from_angle(angle=D(35)); n = sum(len(f)-2 for f in p.F); total += n
        if not getattr(p, 'solid', False): print(f'{p.name}: {n} faces')
    print('all told', total)
    if out != '-': bpy.ops.export_scene.gltf(filepath=out, export_format='GLB', export_yup=True, export_texcoords=False, export_apply=True, export_extras=True)
    if '--look' in sys.argv: look(sys.argv[sys.argv.index('--look')+1], kind)


VIEWS = {'bow': ((58, 26, 150), (0, 5, 22), 34), 'quarter': ((95, 32, -118), (0, 5, -22), 34), 'stbd': ((-240, 14, 4), (0, 6, 0), 37), 'port': ((240, 14, 4), (0, 6, 0), 37),
         'island': ((-42, 27, 47), (-14, 18, 24), 32), 'under': ((60, -22, -95), (0, -2, -30), 40), 'stern': ((-24, 16, -108), (0, 9, -66), 34), 'fcsl': ((30, 24, 94), (2, 10, 58), 34), 'side': ((52, 12, 0), (10, 8, 0), 60), 'aftside': ((-46, 14, -52), (-12, 9, -46), 50)}


def look(d, kind):
    sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.render.threads_mode = 'FIXED'; sc.render.threads = 2; sc.cycles.samples = 10; sc.cycles.use_denoising = False; sc.render.resolution_x, sc.render.resolution_y = 1500, 850; sc.view_settings.view_transform = 'Standard'
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.55, .65, .78, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .75
    s = bpy.data.lights.new('s', 'SUN'); s.energy = 4; s.angle = .01; so = bpy.data.objects.new('s', s); so.rotation_euler = (D(50), D(12), D(35)); sc.collection.objects.link(so)
    pick = os.environ.get('VIEW', ','.join(VIEWS)).split(',')
    for v in pick:
        e, a, f = VIEWS[v] if v in VIEWS else json.loads(os.environ['EYE']); c = bpy.data.cameras.new(v); c.lens_unit = 'FOV'; c.angle = D(f); c.clip_end = 2000
        o = bpy.data.objects.new(v, c); sc.collection.objects.link(o); E, A = (G2B @ Vector(q) for q in (e, a)); o.location = E; o.rotation_euler = (A-E).to_track_quat('-Z', 'Y').to_euler()
        sc.camera = o; sc.render.filepath = os.path.join(d, f'{kind}-{v}.png'); bpy.ops.render.render(write_still=True)


main()
