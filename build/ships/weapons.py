"""Steel Currents: Naval Battles. One gun looked at by itself, before it is set down everywhere it is carried:

  python build/ships/weapons.py ijn:t41r <dir> [view,view] [--sweep]      the seven views of a mounting; its sweep, its bores
  python build/ships/weapons.py all - --sweep                             the sweep of every mounting in SPEC

A mounting is drawn once, in its navy's file (`KINDS`), and stood wherever a ship carries one. The sweep lifts what elevates from
the lowest it is laid to the highest and measures how near its steel comes to the steel round it, then runs the barrels back by
their recoil; canvas is left out, as it gives. A bore is measured by a line down its middle."""
import sys, os, math, importlib, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import run
from kitship import P, turn_out
from kit import G2B
import bpy
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
D = math.radians

# what each is: calibre in mm, how long its bore is in calibres, how low and how high it is laid, its recoil in metres
SPEC = {
    'hyuga:rk12': (120, 7.9, -5, 80, 0),
    'ijn:t41': (410, 45, -3, 43, .7), 'ijn:t41r': (410, 45, -3, 43, .7), 'ijn:t41a': (410, 45, -3, 43, .7), 'ijn:t36': (356, 45, -5, 43, .6), 'ijn:t36a': (356, 45, -5, 43, .6), 'kongo:t36k': (356, 45, -5, 43, .6), 'kongo:t36kr': (356, 45, -5, 43, .6),
    'ijn:t46': (460, 45, -5, 45, 1.0), 'b65:t31': (310, 50, -5, 45, .6), 'ijn:t155': (155, 60, -7, 55, .4), 'ijn:c14': (140, 50, -7, 35, .3), 'ijn:c15': (152, 50, -7, 30, .3), 'ijn_fine:h127t': (127, 40, -8, 90, .45, .343, .2, .235), 'ijn_fine:h127sf': (127, 40, -8, 90, .35),
    'amagi:t100h': (100, 65, -10, 90, .4), 'ijn:t100s': (100, 65, -10, 90, .4), 'ijn_fine:aa25t': (25, 60, -10, 80, .02), 'ijn_fine:aa25tf': (25, 60, -10, 80, .02), 'ijn_fine:aa25d': (25, 60, -10, 80, .02), 'ijn_fine:aa25s': (25, 60, -10, 80, .02), 'ijn_fine:m40v': (40, 39, -5, 85, 0), 'ijn_fine:s76j': (76, 40, -7, 75, .12, .0, .137, .137)}
VIEWS = '01_hero_3quarter_level,02_side_elevation_0deg,03_side_elevation_max_recoil,04_muzzle_bore_closeup,05_rear_or_open_closeup,06_top_plan,07_clay_raking_light'.split(',')


def drawn(spec):
    mod, k = spec.split(':'); b, g = P('Base'), P('Guns'); tr = importlib.import_module(mod).KINDS[k][0](b, g); turn_out(b); turn_out(g); return b, g, tr


def laid(g, tr, e, back=0.0):
    c = Vector((0, tr[0], tr[1])); m = Matrix.Rotation(-D(e), 3, 'X'); return [c+m @ (Vector(v)-c-Vector((0, 0, back))) for v in g.V]


def runs(g, f, tr, still):
    """Whether a face goes back with its barrel: within `still` (half the barrels' spacing, half breadth, half height) of a bore; the rest stays with the cradle."""
    return all(abs(abs(g.V[i][0])-still[0]) < still[1] and abs(g.V[i][1]-tr[0]) < still[2] for i in f)


def bores(g, tr, cal):
    """Each barrel's axis, how wide its bore is and how deep a line down it goes."""
    zm = max(v[2] for v in g.V); tip = [v for v in g.V if v[2] > zm-.02 and abs(v[1]-tr[0]) < 1.2]; c = []
    for v in tip:
        q = next((q for q in c if any(math.hypot(v[0]-u[0], v[1]-u[1]) < 1.2*cal/1000 for u in q)), None)
        if q is None: c.append([v])
        else: q.append(v)
    out = []; T = BVHTree.FromPolygons([Vector(v) for v in g.V], g.F)
    for vs in c:
        if len(vs) < 6: continue
        x = (min(v[0] for v in vs)+max(v[0] for v in vs))/2; y = (min(v[1] for v in vs)+max(v[1] for v in vs))/2; h = T.ray_cast(Vector((x, y, zm+.5)), Vector((0, 0, -1)))
        r = min(math.hypot(v[0]-x, v[1]-y) for v in vs); out.append((round(x, 3), round(y, 3), round(2*r*1000), round((h[3]-.5) if h[0] else 99, 3)))
    return out, zm


def sweep(spec):
    cal, L, lo, hi, rec, *still = SPEC[spec]; b, g, tr = drawn(spec); solid = lambda p: [f for f, m in zip(p.F, p.M) if p.mats[m] not in ('canvas', 'black')]
    B = BVHTree.FromPolygons([Vector(v) for v in b.V], solid(b)); hard = [f for f in solid(g) if min(math.hypot(g.V[i][1]-tr[0], g.V[i][2]-tr[1]) for i in f) > .24 or len(f) > 20 and False]; used = sorted({i for f in hard for i in f}); bad = []; near = (9, 0)
    es = sorted({lo, 0, hi, *range(lo, hi, 4)}); rows = []
    for e in es:
        for back in ((0,) if e not in (0, hi) else (0, rec)):
            V = laid(g, tr, e, back); now = [f for f in hard if not (back and still) or runs(g, f, tr, still)]; hit = B.overlap(BVHTree.FromPolygons(V, now))
            at = None
            if hit: f = now[hit[0][1]]; c = sum((V[i] for i in f), Vector())/len(f); at = [round(q, 2) for q in c]
            d = min((B.find_nearest(V[i])[3] or 9) for i in used[::max(1, len(used)//900)]); rows.append((e, back, len(hit), round(d*1000), at)); near = min(near, (d, e))
    bs, zm = bores(g, tr, cal); ok = not any(r[2] for r in rows if r[0] > lo-1); n = sum(len(f)-2 for p in (b, g) for f in p.F)
    print(f"{spec}: {'PASS' if ok else 'FAIL'}  trunnion y {tr[0]} z {tr[1]}  muzzle {zm:.2f} m  {n} triangles  bore {bs[0][2] if bs else '?'} mm for {cal}, {bs[0][3]/cal*1000 if bs else 0:.1f} calibres deep, {len(bs)} barrels")
    bad = [r for r in rows if r[2]]; w = max(bad, key=lambda r: r[2]) if bad else None
    if bad: print(f"     touches from {bad[0][0]} to {bad[-1][0]} deg, worst at {w[0]}{' run back' if w[1] else ''}: {w[2]} pairs, at {w[4]}")
    print('     nearest: '+', '.join(f"{r[0]} deg{' run back' if r[1] else ''} {r[3]} mm" for r in rows if r[0] in (lo, 0, hi) and not r[2]))
    return ok


def shots(spec, d, which):
    cal, L, lo, hi, rec, *still = SPEC[spec]; m = run.materials(); run.scene(); sc = bpy.context.scene; os.makedirs(d, exist_ok=True); b, g, tr = drawn(spec); run.place(b, m); G = g
    k = spec.split(':')[1]; lo_ = Vector([min(v[i] for v in b.V) for i in range(3)]); hi_ = Vector([max(v[i] for v in b.V) for i in range(3)]); zm = max(v[2] for v in g.V); bx = ([(0, tr[0])]+[q for q in bores(g, tr, cal)[0]])[-1]; wide = max(hi_.x-lo_.x, 1); H = hi_.y
    f = P('floor'); f.add([(-90, 0, -90), (90, 0, -90), (90, 0, 90), (-90, 0, 90)], [(3, 2, 1, 0)], 'deck'); run.place(f, m); cur = None
    A = (0, H*.5, (lo_.z+zm)*.5); R = max(zm-lo_.z, wide, H)*.62
    cams = {VIEWS[0]: ((R*1.75, H*.6+R*.8, zm*.4+R*1.75), (0, H*.45, (lo_.z+zm)*.36), 34), VIEWS[1]: ((R*3.4, H*.55, A[2]), A, 34), VIEWS[2]: ((R*3.6, H*.8, A[2]), (0, H*.5+R*.45, A[2]*.7), 36), VIEWS[3]: ((bx[0]+cal*.006, bx[1]+cal*.004, zm+cal*.014), (bx[0], bx[1], zm-cal*.004), 30),
            VIEWS[4]: ((-wide*1.15, H*1.35, lo_.z-wide*1.15), (0, H*.5, lo_.z*.45), 36), VIEWS[5]: ((.01, R*3.6, A[2]), A, 34), VIEWS[6]: ((-wide*1.25, H*1.15, hi_.z+wide*1.35), (0, H*.5, hi_.z*.3), 36)}
    for v in which:
        e, back = (hi, rec) if v == VIEWS[2] else (0, 0)
        if cur: bpy.data.objects.remove(cur)
        q = P('Guns'); q.V, q.F, q.M, q.mats = [tuple(x) for x in laid(G, tr, e, back)], G.F, G.M, G.mats; q.crease = getattr(G, 'crease', 35); run.place(q, m); cur = bpy.data.objects[-1] if False else next(o for o in sc.collection.objects if o.name.startswith('Guns'))
        if v == VIEWS[6]: os.environ['CLAY'] = '70'; [sc.collection.objects.unlink(o) for o in list(sc.collection.objects) if o.type == 'LIGHT']; run.scene()
        ey, at, fov = cams[v]; c = bpy.data.cameras.new(v); c.lens_unit = 'FOV'; c.angle = D(fov); c.clip_start = .01; o = bpy.data.objects.new(v, c); sc.collection.objects.link(o)
        E_, A_ = (G2B @ Vector(p) for p in (ey, at)); o.location = E_; o.rotation_euler = (A_-E_).to_track_quat('-Z', 'Y').to_euler(); sc.camera = o; sc.render.filepath = os.path.join(d, f'{k}-{v}.png'); bpy.ops.render.render(write_still=True)


if __name__ == '__main__':
    a = [q for q in sys.argv[1:] if q != '--sweep']; bpy.ops.wm.read_factory_settings(use_empty=True)
    if '--sweep' in sys.argv: [sweep(s) for s in (SPEC if a[0] == 'all' else a[0].split(','))]
    if a[1:] and a[1] != '-': shots(a[0], a[1], [v for v in VIEWS if len(a) < 3 or any(v.startswith(q) for q in a[2].split(','))])
