"""Steel Currents: Naval Battles. Build one of the ships made for the game in
Blender and write her .glb.

  python build/ships/run.py fletcher out.glb [--look dir]     (out.glb may be -)
  python build/ships/run.py --gun usn:dp30 dir                one mounting alone, for a look

--look draws her from the views her file lists besides; VIEW=name,name picks some.
The .glb is marked afterwards by build/brand.mjs. Each mounting goes out as two
nodes, `name` and `name_Guns`, its seat, kind and trunnions in the node's extras."""
import sys, os, json, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kitship                    # noqa: F401
from kitship import P, T, RY, turn_out
from kit import G2B
import bpy
from mathutils import Vector
from math import radians as D

PAINT = {'hull': (.17, .18, .2), 'grey': (.19, .2, .22), 'smooth': (.19, .2, .22), 'slate': (.058, .07, .078), 'dark': (.07, .075, .085), 'deck': (.15, .165, .18), 'wood': (.27, .2, .12), 'canvas': (.24, .23, .2), 'lino': (.12, .075, .055), 'glass': (.02, .03, .04),
         'gun': (.06, .065, .07), 'rail': (.16, .17, .19), 'black': (.012, .012, .014), 'brass': (.45, .33, .12), 'white': (.62, .63, .64), 'red': (.2, .03, .02), 'yellow': (.39, .23, .03), 'blue': (.025, .047, .112), 'bronze': (.36, .24, .1), 'amber': (.9, .52, .12), 'lit': (.3, .32, .32), 'strip': (.17, .08, .05), 'green': (.03, .16, .06), 'sail': (.4, .385, .34)}
FLAT = {'glass': .15, 'brass': .35, 'bronze': .4, 'gun': .45}


def materials():
    mats = {}
    for k, c in PAINT.items():
        m = mats[k] = bpy.data.materials.new(k); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
        b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Roughness'].default_value = FLAT.get(k, .62)
    return mats


def place(p, mats, extra=None):
    me = bpy.data.meshes.new(p.name); me.from_pydata([tuple(G2B @ Vector(v)) for v in p.V], [], p.F)
    for m in p.mats: me.materials.append(mats[m])
    me.polygons.foreach_set('material_index', p.M); ob = bpy.data.objects.new(p.name, me)
    if extra: ob['seat'], ob['kind'], ob['trunnion'] = extra
    bpy.context.scene.collection.objects.link(ob); me.shade_smooth(); me.set_sharp_from_angle(angle=D(getattr(p, 'crease', 35)))
    return sum(len(f)-2 for f in p.F)


def borrow(ship_, mats):
    """Pieces she shares with another of the game's own ships, taken whole out of that one's model: BORROW = (her .glb, {piece: metres it goes ahead})."""
    f, want = ship_.BORROW; was = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../assets/models', f)); got = [o for o in bpy.data.objects if o not in was]; n = 0
    for o in got:
        if o.type != 'MESH' or o.name not in want: bpy.data.objects.remove(o); continue
        for i, m in enumerate(o.data.materials): o.data.materials[i] = mats[m.name.split('.')[0]]
        o.location += G2B.to_3x3() @ Vector((0, 0, want[o.name])) if len(G2B) == 4 else G2B @ Vector((0, 0, want[o.name])); n += 1; o.pop('brand', None)
    assert n == len(want), (n, len(want))


def built(ship_):
    """Her pieces and her trunnions, with what a yard hangs on her walls once she stands (fitout.py)."""
    parts, tr = ship_.build()
    if hasattr(ship_, 'FIT') and not os.environ.get('NOFIT'):
        import fitout; own = {q[1] for q in ship_.SEATS}; ps = [p for p in parts if p.name.replace('_Guns', '') not in own]
        fitout.fit(ps, [fitout.swings(p, *map(float, q[2:5])) for q in ship_.SEATS for p in parts if p.name == q[1]], **ship_.FIT)
    return parts, tr


def settle(ship_, parts):
    """Every plate's face outward."""
    [turn_out(p) for p in parts if not getattr(p, 'solid', False) and p.name != 'Hull']
    if hasattr(ship_, 'FACE_OUT'): import faceout; print('turned about:', faceout.face_out([p for p in parts if p.name != 'Hull' or True], *ship_.FACE_OUT))
    if hasattr(ship_, 'FACE_EACH'):
        import faceout; hold = [p for p in parts if getattr(p, 'solid', False) or p.name == 'Hull']; whole = getattr(ship_, 'FACE_WHOLE', False); skip = getattr(ship_, 'FACE_SKIP', ())     # FACE_WHOLE: her hull and decks stand in the way, as they do; FACE_SKIP: parts left alone
        print('turned one by one:', faceout.each([p for p in parts if p.name not in skip and (whole or p not in hold)], *ship_.FACE_EACH, hold=hold))
    if hasattr(ship_, 'FACE_BACKS'): import faceout; print('backs to the wall:', faceout.backs(parts, ship_.FACE_BACKS))
    if hasattr(ship_, 'FACE_JUDGE'): import faceout; print('judged, turned and given a back:', faceout.judge(parts))


def main():
    kind, out = sys.argv[1:3]; bpy.ops.wm.read_factory_settings(use_empty=True)
    if kind == '--gun': return gun(out, sys.argv[3])
    ship_ = importlib.import_module(kind); parts, tr = built(ship_); mats = materials()
    total = 0; names = set(); seat = {q[1]: [q[0], q[1], *map(float, q[2:])] for q in ship_.SEATS}
    settle(ship_, parts)
    for p in parts:
        assert p.name not in names, p.name; names.add(p.name)
        n = place(p, mats, (seat[p.name][2:6], seat[p.name][0], list(tr[seat[p.name][0]])) if p.name in seat else None); total += n
        if not getattr(p, 'solid', False): print(f'{p.name}: {n} faces')
    if hasattr(ship_, 'BORROW'): borrow(ship_, mats)
    print('all told', total, 'faces')
    if out != '-': bpy.ops.export_scene.gltf(filepath=out, export_format='GLB', export_yup=True, export_texcoords=False, export_apply=True, export_extras=True)
    if '--look' in sys.argv: scene(bottom=True); mooded(ship_); look(sys.argv[sys.argv.index('--look')+1], kind, ship_.VIEWS)


def mooded(ship_):
    """MOOD=1: her paint worn and a dark light (mood.py)."""
    if os.environ.get('FACE'): import mood; return mood.wrong()
    if os.environ.get('MOOD'): import mood; mood.mood(getattr(ship_, 'SOOT', None), getattr(ship_, 'KEY', (40, 56)))


def gun(spec, d):
    mod, k = spec.split(':'); fn = importlib.import_module(mod).KINDS[k][0]; b, g = P('b'), P('g'); print(k, fn(b, g)); turn_out(b); turn_out(g); m = materials()
    print('faces', place(b, m), place(g, m)); f = P('floor'); f.add([(-60, 0, -60), (60, 0, -60), (60, 0, 60), (-60, 0, 60)], [(3, 2, 1, 0)], 'deck'); place(f, m); scene(); s = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0     # stand back for a big one
    look(d, k, {'a': ((6.5*s, 4.5*s, 8*s), (0, 1.4, .4*s), 30), 'b': ((-6.5*s, 5*s, -7.5*s), (0, 1.4, 0), 30), 'c': ((9.5*s, 1.8*s, .5*s), (0, 1.5, .5*s), 32)})


def scene(bottom=False):
    sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.samples = int(os.environ.get('SAMPLES', 24)); sc.cycles.use_denoising = True; sc.cycles.max_bounces = 4
    try: sc.cycles.denoiser = 'OPENIMAGEDENOISE'
    except Exception: sc.cycles.use_denoising = False
    sc.render.resolution_x, sc.render.resolution_y = map(int, os.environ.get('SIZE', '1600x900').split('x')); sc.view_settings.view_transform = 'Standard'
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.6, .68, .78, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .85
    s = bpy.data.lights.new('s', 'SUN'); s.energy = 4.2; s.angle = .02; so = bpy.data.objects.new('s', s); so.rotation_euler = (D(48), D(14), D(35)); sc.collection.objects.link(so)
    if not bottom: return
    # her boot top and her bottom, by height
    n = bpy.data.materials['hull'].node_tree; b = n.nodes['Principled BSDF']; geo = n.nodes.new('ShaderNodeNewGeometry'); xyz = n.nodes.new('ShaderNodeSeparateXYZ'); r = n.nodes.new('ShaderNodeValToRGB'); mr = n.nodes.new('ShaderNodeMapRange')
    mr.inputs[1].default_value, mr.inputs[2].default_value = -10, 10; r.color_ramp.interpolation = 'CONSTANT'; e = r.color_ramp.elements; e[0].color = (.16, .03, .025, 1); e[1].position = .5; e[1].color = (.012, .012, .014, 1); q = e.new(.5+.45/20); q.color = (*PAINT['hull'], 1)
    n.links.new(geo.outputs['Position'], xyz.inputs[0]); n.links.new(xyz.outputs['Z'], mr.inputs[0]); n.links.new(mr.outputs[0], r.inputs[0]); n.links.new(r.outputs[0], b.inputs['Base Color'])


def look(d, kind, views):
    sc = bpy.context.scene; os.makedirs(d, exist_ok=True)
    for v in os.environ.get('VIEW', ','.join(views)).split(','):
        e, a, f = views[v] if v in views else json.loads(os.environ['EYE']); c = bpy.data.cameras.new(v); c.lens_unit = 'FOV'; c.angle = D(f); c.clip_end = 12000
        o = bpy.data.objects.new(v, c); sc.collection.objects.link(o); E, A = (G2B @ Vector(q) for q in (e, a)); o.location = E; o.rotation_euler = (A-E).to_track_quat('-Z', 'Y').to_euler()
        sc.camera = o; sc.render.filepath = os.path.join(d, f'{kind}-{v}.png'); bpy.ops.render.render(write_still=True)


if __name__ == '__main__': main()
