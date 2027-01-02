"""Steel Currents: Naval Battles. Mountings of the Imperial Navy's drawn for the game off photographs and wartime
arrangement drawings, rivet by rivet, ready for any ship to take: her file says `KINDS.update(ijn_mounts.KINDS)` and names
one in her SEATS.

  g127h   12.7 cm twin Type 89 in its closed gun house            on no ship yet
  g25h    25 mm triple Type 96 in its closed gun house            on no ship yet
  rk28    12 cm 28-tube rocket launcher, its two men behind shields    the Hyuga
  t46j    46 cm triple turret of the Yamatos                                  on no ship yet
  t41j    41 cm twin turret of the Nagatos as rebuilt                         on no ship yet
  t36j    36 cm twin turret of the Ises, Fusos and Kongos                     on no ship yet
  t203c   20.3 cm twin turret, Model C, the Aobas'                            on no ship yet
  t203t   20.3 cm twin turret, Model E, the Takaos'                           on no ship yet
  t155j   15.5 cm triple turret, the Mogamis' first and the Yamatos'          on no ship yet
  s127c   12.7 cm twin, Model C, of the Kageros and their sisters             on no ship yet
  tt61q   61 cm quadruple torpedo tubes, Type 92, in their shield             on no ship yet
  tt61t   61 cm triple, Type 90, the same a tube narrower                     on no ship yet
  t51j    51 cm twin turret of the A-150 design, never built                  on no ship yet
  t31j    31 cm triple turret of the B-65 class, never built                  on no ship yet
  t203j   20.3 cm triple turret, a design, never built                        on no ship yet
  t150j   15 cm triple turret of the Yodo design, never built                 on no ship yet
  t152j   15.2 cm twin turret of the Agano class                              on no ship yet
  c14j    14 cm casemate gun of the Nagatos and Ises                          on no ship yet
  s14j    14 cm single in its shield: Tenryu, Kitakami, Yubari, Hosho         on no ship yet
  c15j    15.2 cm casemate gun of the Kongos and Fusos                        on no ship yet
  c20j    20 cm casemate gun of the Akagi and Kaga                            on no ship yet
  d100j   10 cm twin in its closed house: Akizuki, Oyodo, Taiho               on no ship yet
  d127j   12.7 cm twin Type 89 behind its open shield                         on no ship yet
  d76j    7.6 cm twin Type 98 of the Agano class                              on no ship yet
  h12j    12 cm single high-angle gun: Aoba, Furutaka                         on no ship yet
  h12t    12 cm twin high-angle guns of the Akagi                             on no ship yet
  s127j   12.7 cm single of the Matsu class                                   on no ship yet
  t14j    14 cm twin gunhouse of the Yubari                                   on no ship yet
  h8j     8 cm single high-angle gun of the Tosa's time                       on no ship yet
  aa25o   25 mm Type 96 triple, open                                          on no ship yet
  aa25p   25 mm Type 96 twin, open                                            on no ship yet
  aa25q   25 mm Type 96 single                                                on no ship yet
  mg13j   13.2 mm Type 93 twin                                                on no ship yet
  aa40v   40 mm twin Type 91 (Vickers), the Mutsu's                           on no ship yet
  aa40w   40 mm twin Type 5: Yodo, Mogami, Satsuma                            on no ship yet
  d127k   12.7 cm twin Type 89, model A1, open mounting                       on no ship yet
  d127l   12.7 cm twin Type 89, model A1, with its breech cover               on no ship yet

They are drawn in `mounts/` in metres with x to starboard, y ahead and z up; here they are turned into the game's frame and
given its paints. Pictures of the outside only: whatever is behind a plate is a plain solid."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mounts'))
import mountkit
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from mathutils.geometry import tessellate_polygon

PAINT = {'paint': 'grey', 'hoop': 'grey', 'slat': 'grey', 'rail': 'rail', 'gun': 'gun', 'bore': 'black', 'glass': 'glass', 'dark': 'dark', 'brass': 'brass', 'canvas': 'canvas', 'wood': 'wood', 'cover': 'canvas', 'tread': 'deck', 'red': 'red', 'white': 'white', 'bloomer': 'black'}
MADE = {}; BACKS = [0]


def drawn(name):
    """What `name` builds, once, every face of it turned to the side it can be seen from."""
    if name not in MADE: MADE[name] = W = __import__(name).build(); mountkit.settle(W['parts']); seen_side(W['parts'])
    return MADE[name]


def seen_side(parts, rays=24, far=12.0):
    """Every separate skin is wound one way round, then turned whole: one that shuts by its volume, an open one (a plate here has a
    skin either side of it) to the side the daylight reaches it from."""
    V, F = [], []
    for p in parts: n = len(V); V += p.v; F += [tuple(n+i for i in f) for f in p.f]
    n = len(V); V += [Vector((x, y, -.001)) for x, y in ((-9, -9), (9, -9), (9, 9), (-9, 9))]; F.append((n, n+1, n+2, n+3))            # and the deck it stands on
    tree = BVHTree.FromPolygons(V, F, epsilon=0.0); g = math.pi*(3-math.sqrt(5)); D = []
    for i in range(rays): u = 1-(i+.5)/rays*.97; q = math.sqrt(1-u*u); D.append(Vector((q*math.cos(g*i), q*math.sin(g*i), u)))
    for p in parts:
        key, rep = {}, []
        for v in p.v: rep.append(key.setdefault(tuple(round(c, 4) for c in v), len(key)))
        nb = {}; E, W_ = ({}, {})
        for k, f in enumerate(p.f):
            for a, b in zip(f, f[1:]+f[:1]):
                for M_, a, b in ((E, a, b), (W_, rep[a], rep[b])):
                    if a != b: M_.setdefault((min(a, b), max(a, b)), []).append((k, a < b))
        two = lambda M_: [q for q in M_.values() if len(q) == 2]                              # joined at an edge that is theirs and no other's: solids whose corners only meet stay apart
        for (k, x), (l, y) in two(E)+two(W_): nb.setdefault(k, []).append((l, x == y)); nb.setdefault(l, []).append((k, x == y))
        shut = {k: False for M_ in (W_,) for q in M_.values() if len(q) == 1 for k, _ in q}
        flip, skins = {}, []
        for k in range(len(p.f)):
            if k in flip: continue
            flip[k] = False; todo = [k]; skin = []
            while todo:
                a = todo.pop(); skin.append(a)
                for b, same in nb.get(a, ()):
                    if b not in flip: flip[b] = flip[a] != same; todo.append(b)
            skins.append(skin)
        for skin in skins:
            tri = []
            for k in skin:
                f = p.f[k][::-1] if flip[k] else p.f[k]; q = [p.v[i] for i in f]
                for a, b, c in tessellate_polygon([q]) if len(q) > 3 else [(0, 1, 2)]:
                    n = (q[b]-q[a]).cross(q[c]-q[a]); m = sum((q[i].cross(q[(i+1) % len(q)]) for i in range(len(q))), Vector())
                    if n.length > 1e-9: tri.append((q[a], q[b], q[c], n if n.dot(m) >= 0 else -n))
            if not tri: continue
            if all(shut.get(k, True) for k in skin): o = tri[0][0]; w = sum((a-o).dot(n) for a, b, c, n in tri)
            else:
                w = 0
                for a, b, c, n in tri[::max(1, len(tri)//90)]:
                    A = n.length; n = n/A; R_ = Vector((0, 0, 1)).rotation_difference(n)
                    for o in ((a+b+c)/3, a*.6+b*.2+c*.2, a*.2+b*.6+c*.2, a*.2+b*.2+c*.6):
                        for d in D:
                            r = R_ @ d
                            for s in (1, -1): h = tree.ray_cast(o+n*s*.0006, r*s, far)[3]; w += s*A*(1 if h is None else .02*min(h, 1.0))
            if w < 0:
                for k in skin: flip[k] = not flip[k]
        p.f = [tuple(reversed(f)) if flip[k] else f for k, f in enumerate(p.f)]
        for k in range(len(p.f)):                                         # a single sheet that is seen from behind too has a back put to it
            if shut.get(k, True): continue
            f = p.f[k]; q = [p.v[i] for i in f]; n = sum((q[i].cross(q[(i+1) % len(q)]) for i in range(len(q))), Vector())
            if n.length < .003: continue
            n.normalize(); R_ = Vector((0, 0, -1)).rotation_difference(n); m = sum(q, Vector())/len(q); up = 0
            for o in [m*.4+v*.6 for v in q]+[m]: up += sum(tree.ray_cast(o-n*.0006, R_ @ d, far)[3] is None for d in D)
            if up > .06*rays*(len(q)+1): p.f.append(tuple(reversed(f))); p.m.append(p.m[k]); BACKS[0] += 1


def take(name, one=False):
    """`one`: nothing of it lifts (torpedo tubes), so it is all one piece."""
    def kind(b, g):
        """What trains goes to b, what lifts to g."""
        W = drawn(name)
        for p in W['parts']:
            to = b if one or p.name in ('Base_Static', 'Housing_Static', 'BlastBag') else g; fr = lambda V: [(-v[0], v[2], v[1]) for v in V]
            for i, m in enumerate(p.mats): to_faces(to, fr(p.v), [f for f, k in zip(p.f, p.m) if k == i], PAINT[m])
            if p.riv: v, f = mountkit.rivet_geo(p.riv, getattr(p, 'dome', 5)); to_faces(to, fr(v), f, 'grey')
        b.sided = g.sided = True; t = W['trunnion']; return round(t[2], 4), round(t[1], 4)
    kind.__doc__ = name; return kind


def to_faces(to, V, F, mat):
    """Those faces and the points they stand on."""
    use = sorted({i for f in F for i in f}); at = {i: k for k, i in enumerate(use)}
    if F: to.add([V[i] for i in use], [tuple(at[i] for i in f) for f in F], mat)


KINDS = {'g127h': (take('gunhouse127'), 2), 'g25h': (take('gunhouse25'), 3), 'rk28': (take('rockets12'), 28),
         't46j': (take('turret46'), 3),
         't41j': (take('turret41'), 2),
         't36j': (take('turret36'), 2),
         't203c': (take('turret203'), 2),
         't203t': (take('turret203e'), 2),
         't155j': (take('turret155'), 3),
         's127c': (take('gun127c'), 2),
         'tt61q': (take('tubes61', one=True), 4), 'tt61t': (take('tubes61t', one=True), 3),
         't51j': (take('jp51'), 2),
         't31j': (take('jp31'), 3),
         't203j': (take('jp203t'), 3),
         't150j': (take('jp150t'), 3),
         't152j': (take('jp152t'), 2),
         'c14j': (take('jp14c'), 1),
         's14j': (take('jp14d'), 1),
         'c15j': (take('jp15c'), 1),
         'c20j': (take('jp20c'), 1),
         'd100j': (take('jp100'), 2),
         'd127j': (take('jp89'), 2),
         'd76j': (take('jp76t'), 2),
         'h12j': (take('jp12s'), 1),
         'h12t': (take('jp12t'), 2),
         's127j': (take('jp127s'), 1),
         't14j': (take('jp14t'), 2),
         'h8j': (take('jp8s'), 1),
         'aa25o': (take('jp25t'), 3),
         'aa25p': (take('jp25d'), 2),
         'aa25q': (take('jp25s'), 1),
         'mg13j': (take('jp13t'), 2),
         'aa40v': (take('jp40v'), 2),
         'aa40w': (take('jp40b'), 2),
         'd127k': (take('jp89a'), 2),
         'd127l': (take('jp89b'), 2)}
