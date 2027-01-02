"""Steel Currents: Naval Battles. Plates that show their backs, turned about: turn_out settles a shut shell, but a screen or
a lid open along an edge can come out either way. She is looked at from all round, and any joined run seen from behind more
than from before is wound the other way. A ship asks for it with FACE_OUT = (lowest, highest, aftmost, foremost, breadth)."""
import math, collections
from mathutils import Vector
from mathutils.bvhtree import BVHTree


def runs(p):
    """The joined run each face of a piece belongs to, corners at one place being one."""
    par = list(range(len(p.V)))
    def find(a):
        while par[a] != a: par[a] = par[par[a]]; a = par[a]
        return a
    at = {}
    for i, v in enumerate(p.V): par[find(i)] = find(at.setdefault(tuple(round(c, 4) for c in v), i))
    for f in p.F:
        for a in f[1:]: par[find(a)] = find(f[0])
    return [find(f[0]) for f in p.F]


def face_out(parts, y0, y1, z0, z1, w, step=.33, passes=2):
    V, F, own = [], [], []; R = {id(p): runs(p) for p in parts}
    for p in parts: o = len(V); V += [Vector(v) for v in p.V]; F += [[o+i for i in f] for f in p.F]; own += [(p, r) for r in R[id(p)]]
    T = BVHTree.FromPolygons(V, F, epsilon=0); seen = collections.defaultdict(lambda: [0, 0]); C = Vector((0, (y0+y1)/2, (z0+z1)/2)); L = max(z1-z0, 2*w)/2+4; n = int(2*L/step)
    for i in range(16):
        for e in (.04, .4, .9):
            a = 2*math.pi*(i+.37*e)/16; d = -Vector((math.sin(a)*math.cos(e), math.sin(e), math.cos(a)*math.cos(e))); r = d.cross(Vector((0, 1, 0))).normalized(); u = r.cross(d); m = int((y1-y0+6+L*e)/step)
            for j in range(n):
                for k in range(m):
                    q = C+r*((j+.5*(k % 2))*step-L)+u*((k+.31)*step-m*step/2); h = T.ray_cast(q-d*200, d)
                    if h[0] is not None and h[0].y > y0 and abs(h[1].dot(d)) > .05: p, g = own[h[2]]; seen[(id(p), g)][h[1].dot(d) > 0] += 1
    bad = {k for k, (f, b) in seen.items() if b > f and b > 1}
    for p in parts: p.F = [tuple(f)[::-1] if (id(p), g) in bad else f for f, g in zip(p.F, R[id(p)])]
    return len(bad)


def each(parts, y0, y1, z0, z1, w, step=.3, passes=2, ratio=4, tilts=(.05, .5, 1.1), ways=16):
    """Face by face, whatever it is joined to: one seen from behind and hardly ever from before is turned about. For lone flat plates turn_out cannot
    judge, and for a plate set wrong in a run that is otherwise right. Returns how many it turned."""
    turned = 0; fast = set()                                                                                # a shut skin is right by its volume: only open ones are looked at
    for p in parts:
        E = collections.defaultdict(set); R = runs(p); rep = {}; at = [rep.setdefault(tuple(round(c, 4) for c in v), i) for i, v in enumerate(p.V)]
        for f, g in zip(p.F, R): E[g].update((at[a], at[b]) for a, b in zip(f, f[1:]+f[:1]) if at[a] != at[b])
        shut = {g for g, e in E.items() if all((b, a) in e for a, b in e)}; fast.update((id(p), k) for k, g in enumerate(R) if g in shut)
    for _ in range(passes):
        V, F, own = [], [], []
        for p in parts: o = len(V); V += [Vector(v) for v in p.V]; own += [(p, k) for k in range(len(p.F))]; F += [[o+i for i in f] for f in p.F]
        T = BVHTree.FromPolygons(V, F, epsilon=0); seen = collections.defaultdict(lambda: [0, 0]); C = Vector((0, (y0+y1)/2, (z0+z1)/2)); L = max(z1-z0, 2*w)/2+2; n = int(2*L/step)
        for i in range(ways):
            for e in tilts:
                a = 2*math.pi*(i+.37*e)/ways; d = -Vector((math.sin(a)*math.cos(e), math.sin(e), math.cos(a)*math.cos(e))); r = d.cross(Vector((0, 1, 0))).normalized(); u = r.cross(d); m = int((y1-y0+4+L*abs(e))/step)
                for j in range(n):
                    for k in range(m):
                        h = T.ray_cast(C+r*((j+.5*(k % 2))*step-L)+u*((k+.31)*step-m*step/2)-d*200, d)
                        if h[0] is not None and h[0].y > y0 and abs(h[1].dot(d)) > .05: seen[h[2]][h[1].dot(d) > 0] += 1
        bad = [k for k, (f, b) in seen.items() if b > 2 and b > ratio*f and (id(own[k][0]), own[k][1]) not in fast]
        for k in bad: p, q = own[k]; p.F[q] = tuple(p.F[q])[::-1]
        turned += len(bad)
        if not bad: break
    return turned


def backs(parts, reach=.45, mats=('glass', 'black')):
    """A plate laid close on something (the glass in a scuttle, the lining of a funnel, a boat's ceiling) has its back to it: one with a wall just before its face
    and none behind it is turned about. Returns how many it turned."""
    V, F, own = [], [], []
    for p in parts: o = len(V); V += [Vector(v) for v in p.V]; F += [[o+i for i in f] for f in p.F]
    T = BVHTree.FromPolygons(V, F, epsilon=0); turned = 0
    def clear(c, d, e=.004):
        h = T.ray_cast(c+d*e, d, reach); return h[0] is None
    for p in parts:
        if getattr(p, 'solid', False) or p.name == 'Hull': continue
        E = collections.defaultdict(set); R = runs(p); rep = {}; at = [rep.setdefault(tuple(round(c, 4) for c in v), i) for i, v in enumerate(p.V)]
        for f, g in zip(p.F, R): E[g].update((at[a], at[b]) for a, b in zip(f, f[1:]+f[:1]) if at[a] != at[b])
        shut = {g for g, e in E.items() if all((b, a) in e for a, b in e)}; n_ = []
        for k, (f, g) in enumerate(zip(p.F, R)):
            m_ = p.M[k]; m_ = m_ if isinstance(m_, str) else p.mats[m_]
            if g in shut or m_ not in mats: continue
            v = [Vector(p.V[i]) for i in f]; n = Vector()
            for a, b in zip(v, v[1:]+v[:1]): n += a.cross(b)
            if n.length < 1e-9: continue
            n.normalize(); c = (v[0]+v[1]+v[2])/3
            if clear(c, -n) and not clear(c, n): n_.append(k)
        for k in n_: p.F[k] = tuple(p.F[k])[::-1]
        turned += len(n_)
    return turned
