"""Shared mesh kit for the Steel Currents weapon pack. Metres, +Y forward, +X right, +Z up. Game meshes only."""
import bpy, bmesh, math
from mathutils import Vector as V, Matrix
pi = math.pi; LOD = 0
def sg(n): return n if not LOD else max(8, int(n*.5))
def lerp(a, b, t): return a+(b-a)*t
def spline(pts, n):
    """Catmull-Rom through pts, n steps a span."""
    P = [V(p) for p in pts]; P = [2*P[0]-P[1]]+P+[2*P[-1]-P[-2]]; out = []
    for i in range(1, len(P)-2):
        a, b, c, d = P[i-1:i+3]
        for k in range(n):
            t = k/n; out.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return out+[P[-2]]
def resample(P, step=None, n=None, closed=False):
    P = [V(p) for p in P]+([V(P[0])] if closed else []); L = [0]
    for a, b in zip(P, P[1:]): L.append(L[-1]+(b-a).length)
    n = n or max(1, round(L[-1]/step)); out = []; j = 0
    for k in range(n if closed else n+1):
        s = L[-1]*k/n
        while j < len(P)-2 and L[j+1] < s: j += 1
        out.append(P[j].lerp(P[j+1], (s-L[j])/((L[j+1]-L[j]) or 1)))
    return out
class Part:
    """Collects faces for one node of the rig; o = its pivot (world, rest pose)."""
    def __init__(s, name, o=(0, 0, 0)): s.name, s.o, s.v, s.f, s.m, s.mats, s.riv = name, V(o), [], [], [], [], []
    def add(s, vs, fs, mat='paint'):
        if mat not in s.mats: s.mats.append(mat)
        n = len(s.v); s.v += [V(v) for v in vs]; s.f += [tuple(n+i for i in f) for f in fs]; s.m += [s.mats.index(mat)]*len(fs)
    def lathe(s, prof, o, ax, seg, mat='paint', closed=False):
        """prof = [(radius, along)] turned about ax at o."""
        ax = V(ax).normalized(); u = ax.orthogonal().normalized(); w = ax.cross(u); o = V(o); vs, fs, rings = [], [], []
        for r, h in prof:
            if r < 1e-6: rings.append([len(vs)]*seg); vs.append(o+ax*h)
            else: rings.append(list(range(len(vs), len(vs)+seg))); vs += [o+ax*h+(u*math.cos(2*pi*k/seg)+w*math.sin(2*pi*k/seg))*r for k in range(seg)]
        for a, b in zip(rings, rings[1:]+([rings[0]] if closed else [])):
            for k in range(seg):
                f = [a[k], a[(k+1) % seg], b[(k+1) % seg], b[k]]; f = [x for i, x in enumerate(f) if x not in f[:i]]
                if len(f) > 2: fs.append(f)
        s.add(vs, fs, mat)
    def tube(s, P, r, n=6, mat='paint', closed=False, cap=True, up=None):
        P = [V(p) for p in P]; N = len(P); vs, fs = [], []; pr = None
        for i, p in enumerate(P):
            a = P[(i-1) % N] if closed or i else p; b = P[(i+1) % N] if closed or i < N-1 else p; t = (b-a).normalized()
            if pr is None: pr = (V(up) if up else t.orthogonal())
            pr = (pr-t*pr.dot(t)); pr = pr.normalized() if pr.length > 1e-5 else t.orthogonal().normalized(); q = t.cross(pr)
            c = 1
            if 0 < i < N-1 or closed:
                d = (p-a).normalized().dot((b-p).normalized()); c = min(1.6, 1/max(.5, math.sqrt(max(0, (1+d)/2))))
            vs += [p+(pr*math.cos(2*pi*(k+.5)/n)+q*math.sin(2*pi*(k+.5)/n))*r*c for k in range(n)]
        for i in range(N if closed else N-1):
            j = (i+1) % N; fs += [(i*n+k, i*n+(k+1) % n, j*n+(k+1) % n, j*n+k) for k in range(n)]
        if cap and not closed: fs += [tuple(range(n))[::-1], tuple((N-1)*n+k for k in range(n))]
        s.add(vs, fs, mat)
    def bar(s, P, nrm, w, h, mat='paint', cap=True):
        """Flat bar along P: w across, h standing off along nrm (function of i or a vector)."""
        P = [V(p) for p in P]; vs, fs = [], []; N = len(P)
        for i, p in enumerate(P):
            t = (P[min(i+1, N-1)]-P[max(i-1, 0)]).normalized(); n = V(nrm(i) if callable(nrm) else nrm); n = (n-t*n.dot(t)).normalized(); q = t.cross(n)*w/2
            vs += [p-q, p+q, p+q+n*h, p-q+n*h]
        for i in range(N-1): a, b = i*4, i*4+4; fs += [(a+k, a+(k+1) % 4, b+(k+1) % 4, b+k) for k in range(4)]
        if cap: fs += [(3, 2, 1, 0), tuple((N-1)*4+k for k in range(4))]
        s.add(vs, fs, mat)
    def box(s, sz, M, mat='paint', c=0):
        """Box with chamfered top and upright edges, sitting on the frame M (z = out)."""
        x, y, z = sz[0]/2, sz[1]/2, sz[2]
        if not c: vs = [(a*x, b*y, h) for h in (0, z) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; fs = [(3, 2, 1, 0), (4, 5, 6, 7)]+[(k, (k+1) % 4, 4+(k+1) % 4, 4+k) for k in range(4)]
        else:
            o = lambda i: [(x-i, -y+c), (x-i, y-c), (x-c, y-i), (-x+c, y-i), (-x+i, y-c), (-x+i, -y+c), (-x+c, -y+i), (x-c, -y+i)]; vs = [(*p, 0) for p in o(0)]+[(*p, z-c) for p in o(0)]+[(*p, z) for p in o(c*.7)]
            fs = [tuple(range(8))[::-1], tuple(range(16, 24))]+[(r*8+k, r*8+(k+1) % 8, r*8+8+(k+1) % 8, r*8+8+k) for r in (0, 1) for k in range(8)]
        s.add([M @ V(v) for v in vs], fs, mat)
    def plate(s, pts, n, t, mat='paint', holes=()):
        """Flat plate from a loop of points with thickness t along -n; holes = loops."""
        n = V(n).normalized(); loops = [[V(p) for p in pts]]+[[V(p) for p in h] for h in holes]; from mathutils.geometry import tessellate_polygon
        allp = [p for l in loops for p in l]; tr = tessellate_polygon(loops); vs = allp+[p-n*t for p in allp]; N = len(allp); fs = []
        for a, b, c in tr:
            if (allp[b]-allp[a]).cross(allp[c]-allp[a]).dot(n) < 0: a, c = c, a
            fs += [(a, b, c), (N+c, N+b, N+a)]
        k = 0
        for li, l in enumerate(loops):
            m = len(l); ar = sum((l[i].cross(l[(i+1) % m]) for i in range(m)), V()).dot(n); fw = (ar > 0) == (li == 0)
            for i in range(m): a, b = k+i, k+(i+1) % m; fs.append((a, N+a, N+b, b) if fw else (b, N+b, N+a, a))
            k += m
        s.add(vs, fs, mat)
    def rivet(s, p, n, r=.02):
        if not LOD: s.riv.append((V(p), V(n).normalized(), r))
    def rivets(s, P, n, step=.13, r=.02, ends=True, closed=False):
        Q = resample(P, step, closed=closed)
        for i, p in enumerate(Q if ends else Q[1:-1]): s.rivet(p, n(p) if callable(n) else n, r)
    def mesh_in(s, me, mat='paint', M=None): s.add([(M @ v.co if M else v.co) for v in me.vertices], [tuple(p.vertices) for p in me.polygons], mat)
def frame(o, z, up=(0, 0, 1)):
    """Matrix whose z looks along z, y as near `up` as it can."""
    z = V(z).normalized(); u = V(up); y = u-z*u.dot(z); y = y.normalized() if y.length > 1e-4 else z.orthogonal().normalized(); x = y.cross(z); return Matrix(((x.x, y.x, z.x, o[0]), (x.y, y.y, z.y, o[1]), (x.z, y.z, z.z, o[2]), (0, 0, 0, 1)))
RV = {'hi': 1, 'none': 0}
def settle(parts):
    """Every rivet onto the skin it is for: one that hangs over a plate laid at a slant, or is sunk in it, is moved along its own axis; one with nothing
    under it goes. Parts that stand still are one body; a part that moves looks only at itself."""
    from mathutils.bvhtree import BVHTree
    def body(ps):
        v, f = [], []
        for p in ps: n = len(v); v += [V(q) for q in p.v]; f += [[n+i for i in t] for t in p.f]
        return BVHTree.FromPolygons(v, f) if f else None
    still = [p for p in parts if p.name in ('Base_Static', 'Housing_Static', 'BlastBag')]; T0 = body(still)
    for p in parts:
        if not p.riv: continue
        T = T0 if p in still else body([p]); out = []
        for q, n, r in p.riv:
            c, _m, _i, d = T.find_nearest(q)
            if d > .006:
                hit = T.ray_cast(q+n*.03, -n, .13)[0]
                if hit is not None: q = hit
                elif d < .03: q = c
                else: continue
            out.append((q, n, r))
        p.riv = out
def rivet_geo(rv, n=5):
    """All rivets as low domes: a ring and a raised smaller ring closed by a point."""
    vs, fs = [], []
    for p, nn, r in rv:
        u = nn.orthogonal().normalized(); w = nn.cross(u); b = len(vs)
        vs += [p-nn*.004+(u*math.cos(2*pi*k/n)+w*math.sin(2*pi*k/n))*r for k in range(n)]+[p+nn*r*.85]
        fs += [(b+k, b+(k+1) % n, b+n) for k in range(n)]
    return vs, fs
def new_mesh(name, vs, fs):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in vs], [], fs); me.update(); return me
def fix_normals(me, merge=1e-5):
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=merge); bmesh.ops.dissolve_degenerate(bm, dist=1e-5, edges=bm.edges); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
def sharp_rivets(part, me, ang=22, off=.055, step=.13, r=.02, keep=lambda e, p, n: True):
    if LOD: return
    """Rows of rivets each side of every fold in a plate body, as its laps were riveted."""
    bm = bmesh.new(); bm.from_mesh(me); E = [e for e in bm.edges if len(e.link_faces) == 2 and math.degrees(e.calc_face_angle(0)) > ang]; adj = {}
    for e in E: [adj.setdefault(v, []).append(e) for v in e.verts]
    done = set(); chains = []
    for e in E:
        if e in done: continue
        done.add(e); ch = list(e.verts)
        for end in (1, 0):
            while True:
                v = ch[-1] if end else ch[0]; u = ch[-2] if end else ch[1]; nx = [x for x in adj[v] if x not in done and abs((x.other_vert(v).co-v.co).normalized().dot((v.co-u.co).normalized())) > .8]
                if len(nx) != 1 and not (nx and len(adj[v]) == 2): break
                done.add(nx[0]); w = nx[0].other_vert(v); ch.append(w) if end else ch.insert(0, w)
        chains.append(ch)
    for ch in chains:
        P = [v.co.copy() for v in ch]; L = sum((b-a).length for a, b in zip(P, P[1:]))
        if L < .3: continue
        Q = resample(P, step)
        for i, p in enumerate(Q):
            if i in (0, len(Q)-1): continue
            j = min(range(len(P)-1), key=lambda j: ((P[j]+P[j+1])/2-p).length); e = bm.edges.get((ch[j], ch[j+1])); t = (P[j+1]-P[j]).normalized()
            for f in e.link_faces:
                d = f.normal.cross(t); c = f.calc_center_median()-p; d = d if d.dot(c) > 0 else -d; q = p+d*off
                if keep(e, q, f.normal): part.rivet(q, f.normal, r)
    bm.free()
