"""Modelling kit for the coast guns. Game frame throughout: +Z the way the gun
points, +Y up, metres, ground at y = 0. Turned to Blender's Z-up only when a
piece becomes an object (x,y,z) -> (x,-z,y), so glTF export gives the game frame back."""
import math, random
import numpy as np
from mathutils import Matrix, Vector, Euler
from mathutils.geometry import tessellate_polygon
import bpy

pi = math.pi
D = math.radians

def T(x=0, y=0, z=0): return Matrix.Translation((x, y, z))
def RX(a): return Matrix.Rotation(a, 4, 'X')
def RY(a): return Matrix.Rotation(a, 4, 'Y')
def RZ(a): return Matrix.Rotation(a, 4, 'Z')
AX = {'z': Matrix.Identity(4), 'x': RY(pi/2), 'y': RX(-pi/2)}   # local +z laid along the axis

class Part:
    """One rigid piece (base, mount, cradle, barrel...) in its own frame."""
    def __init__(s, name, pivot=(0, 0, 0), parent=None):
        s.name, s.pivot, s.parent = name, pivot, parent
        s.V, s.F, s.M, s.S = [], [], [], []     # verts, faces, material, smooth group flag
        s.mats = []; s.stack = [Matrix.Identity(4)]; s.mat = 'paint'
    # --- transform stack ---
    def push(s, m): s.stack.append(s.stack[-1] @ m); return s
    def pop(s): s.stack.pop(); return s
    def at(s, m): return _At(s, m)
    def add(s, V, F, mat=None, m=None):
        mat = mat or s.mat
        X = s.stack[-1] @ m if m is not None else s.stack[-1]
        if X.determinant() < 0: F = [f[::-1] for f in F]
        o = len(s.V); s.V += [tuple(X @ Vector(v)) for v in V]
        if mat not in s.mats: s.mats.append(mat)
        k = s.mats.index(mat)
        s.F += [tuple(i + o for i in f) for f in F]; s.M += [k] * len(F)
    # --- solids ---
    def box(s, w, h, d, x=0, y=0, z=0, c=None, mat=None, r=None):
        """Chamfered box centred at x,y,z; r = Matrix turn about its centre."""
        c = min(w, h, d) * .12 if c is None else c
        c = min(c, .02 if c is None else c, min(w, h, d) * .45)
        a = (w/2, h/2, d/2); V = []; I = {}
        for ax in range(3):
            for sx in (-1, 1):
                for sy in (-1, 1):
                    for sz in (-1, 1):
                        g = (sx, sy, sz)
                        I[(ax, g)] = len(V)
                        V.append([g[k] * (a[k] - (0 if k == ax else c)) for k in range(3)])
        F = []
        def quad(p, n):
            q = [Vector(V[i]) for i in p]
            nn = (q[1]-q[0]).cross(q[2]-q[0])
            F.append(tuple(p) if nn.dot(Vector(n)) > 0 else tuple(p[::-1]))
        for ax in range(3):
            u, v = (ax+1) % 3, (ax+2) % 3
            for sg in (-1, 1):
                p = []
                for su, sv in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                    g = [0]*3; g[ax] = sg; g[u] = su; g[v] = sv; p.append(I[(ax, tuple(g))])
                n = [0]*3; n[ax] = sg; quad(p, n)
            for su in (-1, 1):          # edges along ax
                for sv in (-1, 1):
                    p = []
                    for (fa, sa) in ((u, -1), (u, 1), (v, 1), (v, -1)):
                        g = [0]*3; g[ax] = sa; g[u] = su; g[v] = sv; p.append(I[(fa, tuple(g))])
                    n = [0]*3; n[u] = su; n[v] = sv; quad(p, n)
        for sx in (-1, 1):
            for sy in (-1, 1):
                for sz in (-1, 1):
                    g = (sx, sy, sz); quad([I[(0, g)], I[(1, g)], I[(2, g)]], g)
        m = T(x, y, z) @ r if r is not None else T(x, y, z)
        s.add(V, F, mat, m)
    def cube(s, w, h, d, x=0, y=0, z=0, mat=None, r=None):
        V = [(a*w/2, b*h/2, e*d/2) for a in (-1, 1) for b in (-1, 1) for e in (-1, 1)]
        F = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
        s.add(V, F, mat, T(x, y, z) @ r if r is not None else T(x, y, z))
    def lathe(s, prof, x=0, y=0, z=0, ax='z', seg=32, mat=None, a0=0, a1=2*pi, r=None):
        """prof: [(radius, along)] turned about the axis. radius 0 closes to a point."""
        full = abs(a1 - a0 - 2*pi) < 1e-6; n = seg if full else seg + 1
        V, F, R = [], [], []
        for (rad, t) in prof:
            if rad < 1e-6: R.append([len(V)]); V.append((0, 0, t)); continue
            R.append(list(range(len(V), len(V)+n)))
            for i in range(n):
                a = a0 + (a1 - a0) * i / seg; V.append((rad*math.cos(a), rad*math.sin(a), t))
        for p, q in zip(R, R[1:]):
            for i in range(seg):
                j = (i+1) % n
                if len(p) == 1 and len(q) == 1: continue
                if len(p) == 1: F.append((p[0], q[j], q[i]))
                elif len(q) == 1: F.append((p[i], p[j], q[0]))
                else: F.append((p[i], p[j], q[j], q[i]))
        if not full:
            for k in (0, seg):
                c = [r_[k] if len(r_) > 1 else r_[0] for r_ in R]
                F.append(tuple(c if k else c[::-1]))
        fl = RY(pi) if ax == '-x' else RX(pi) if ax in ('-y', '-z') else Matrix.Identity(4)
        m = T(x, y, z) @ (r if r is not None else Matrix.Identity(4)) @ fl @ AX[ax[-1]]
        s.add(V, F, mat, m)
    def cyl(s, r0, L, x=0, y=0, z=0, ax='z', seg=24, c=None, mat=None, r1=None, r=None):
        """Cylinder centred at x,y,z with chamfered ends."""
        r1 = r0 if r1 is None else r1
        c = min(r0, r1, L) * .1 if c is None else c
        s.lathe([(0, -L/2), (r0-c, -L/2), (r0, -L/2+c), (r1, L/2-c), (r1-c, L/2), (0, L/2)], x, y, z, ax, seg, mat, r=r)
    def pipe(s, ro, ri, L, x=0, y=0, z=0, ax='z', seg=24, mat=None, c=None, r=None):
        c = (ro-ri)*.15 if c is None else c
        s.lathe([(ri, -L/2+c), (ri+c, -L/2), (ro-c, -L/2), (ro, -L/2+c), (ro, L/2-c), (ro-c, L/2), (ri+c, L/2), (ri, L/2-c), (ri, -L/2+c)],
                x, y, z, ax, seg, mat, r=r)
    def ring(s, R, t, x=0, y=0, z=0, ax='y', seg=48, sec=8, mat=None, a0=0, a1=2*pi, r=None):
        """Torus bar of thickness t."""
        s.lathe([(R + t*math.cos(-2*pi*i/sec), -t*math.sin(-2*pi*i/sec)*-1) for i in range(sec+1)], x, y, z, ax, seg, mat, a0, a1, r)
    def plate(s, poly, th, holes=(), m=None, c=.004, mat=None):
        """Flat plate: polygon in local x,y; thickness centred on local z. Chamfered rims."""
        def area(p): return sum(p[i][0]*p[(i+1) % len(p)][1]-p[(i+1) % len(p)][0]*p[i][1] for i in range(len(p)))/2
        def inset(p, d):
            n = len(p); o = []
            for i in range(n):
                a, b, e = Vector(p[i-1]), Vector(p[i]), Vector(p[(i+1) % n])
                u, v = (b-a), (e-b)
                if u.length < 1e-9 or v.length < 1e-9: o.append(tuple(b)); continue
                u.normalize(); v.normalize()
                n1, n2 = Vector((-u.y, u.x)), Vector((-v.y, v.x)); q = n1+n2
                if q.length < 1e-6: o.append(tuple(b)); continue
                q.normalize(); o.append(tuple(b + q*(d/max(.35, q.dot(n1)))))
            return o
        loops = [list(poly) if area(poly) > 0 else list(poly)[::-1]] + [list(h) if area(h) < 0 else list(h)[::-1] for h in holes]
        c = min(c, th*.4); V, F = [], []; top, bot = [], []
        for L in loops:
            I = inset(L, c); n = len(L); o = len(V)
            V += [(x, y, th/2) for x, y in I] + [(x, y, th/2-c) for x, y in L] + [(x, y, -th/2+c) for x, y in L] + [(x, y, -th/2) for x, y in I]
            for k in range(3):
                for i in range(n):
                    j = (i+1) % n; F.append((o+k*n+i, o+(k+1)*n+i, o+(k+1)*n+j, o+k*n+j))
            top.append([(o+i) for i in range(n)]); bot.append([(o+3*n+i) for i in range(n)])
        for idx, sg in ((top, 1), (bot, -1)):
            flat = [i for L in idx for i in L]
            if len(idx) == 1 and len(flat) <= 4: tris = [tuple(range(len(flat)))]
            else: tris = tessellate_polygon([[Vector((V[i][0], V[i][1], 0)) for i in L] for L in idx])
            for t in tris:
                t = [flat[i] for i in t]
                A = sum(V[t[i]][0]*V[t[(i+1) % len(t)]][1]-V[t[(i+1) % len(t)]][0]*V[t[i]][1] for i in range(len(t)))
                if abs(A) < 1e-12: continue
                F.append(tuple(t) if A*sg > 0 else tuple(t[::-1]))
        s.add(V, F, mat, m)
    def side(s, poly_zy, th, x, holes=(), mat=None, c=.004):
        """Plate standing fore and aft: polygon given as (z, y), its middle at x."""
        s.plate(poly_zy, th, holes, T(x, 0, 0) @ Matrix(((0, 0, 1, 0), (0, 1, 0, 0), (1, 0, 0, 0), (0, 0, 0, 1))), c, mat)
    def flat(s, poly_xz, th, y, holes=(), mat=None, c=.004):
        """Plate lying down: polygon (x, z), its middle at y."""
        s.plate(poly_xz, th, holes, T(0, y, 0) @ Matrix(((1, 0, 0, 0), (0, 0, 1, 0), (0, 1, 0, 0), (0, 0, 0, 1))), c, mat)
    def front(s, poly_xy, th, z, holes=(), mat=None, c=.004, r=None):
        s.plate(poly_xy, th, holes, T(0, 0, z) @ (r or Matrix.Identity(4)), c, mat)
    def tube(s, pts, r, sec=8, mat=None, closed=False, caps=True, sq=None):
        """Round bar bent through points (sq=(w,h): flat bar)."""
        P = [Vector(p) for p in pts]; n = len(P); V, F = [], []
        up = None
        for i, p in enumerate(P):
            a = P[(i-1) % n] if (i or closed) else p; b = P[(i+1) % n] if (i < n-1 or closed) else p
            t = (b-a).normalized()
            if up is None:
                up = Vector((0, 1, 0)) if abs(t.y) < .9 else Vector((0, 0, 1))
            u = up - t*up.dot(t)
            if u.length < 1e-4: u = t.orthogonal()
            u.normalize(); w = t.cross(u); up = u
            k = 1.0
            if (0 < i < n-1) or closed:
                d = (p-a).normalized().dot((b-p).normalized()); k = 1/max(.5, math.sqrt((1+d)/2))
            if sq:
                for (sx, sy) in ((1, 1), (-1, 1), (-1, -1), (1, -1)): V.append(p + w*(sx*sq[0]/2*k) + u*(sy*sq[1]/2*k))
            else:
                for j in range(sec):
                    a_ = 2*pi*j/sec; V.append(p + (w*math.cos(a_) + u*math.sin(a_))*r*k)
        m_ = 4 if sq else sec
        for i in range(n if closed else n-1):
            for j in range(m_):
                q = (j+1) % m_; i2 = (i+1) % n
                F.append((i*m_+j, i*m_+q, i2*m_+q, i2*m_+j))
        if caps and not closed: F += [tuple(range(m_))[::-1], tuple(range((n-1)*m_, n*m_))]
        s.add(V, F, mat)
    def bar(s, a, b, w, h=None, mat=None):
        """Strut from a to b: round if h is None (w = radius) else flat w x h."""
        s.tube([a, b], w, mat=mat, sq=None if h is None else (w, h))
    def loft(s, rings, mat=None, caps=True, closed=True, strip=False):
        """strip: each ring is an outer run and an inner run back; ends are closed by quads between the two."""
        n = len(rings[0]); V = [p for r in rings for p in r]; F = []
        for k in range(len(rings)-1):
            for i in range(n if closed else n-1):
                j = (i+1) % n; F.append((k*n+i, k*n+j, (k+1)*n+j, (k+1)*n+i))
        if strip:
            e = (len(rings)-1)*n
            for i in range(n//2-1): q = (i, i+1, n-2-i, n-1-i); F += [q[::-1], tuple(e+j for j in q)]
            caps = False
        if caps: F += [tuple(range(n))[::-1], tuple(range((len(rings)-1)*n, len(rings)*n))]
        s.add(V, F, mat)
    # --- fittings ---
    def bolt(s, x, y, z, r=.02, h=None, ax='y', mat=None, seg=6, turn=0):
        h = h or r*.9
        s.lathe([(r, 0), (r, h*.8), (r*.82, h), (0, h)], x, y, z, ax[-1], seg, mat, turn, turn+2*pi, RY(pi) if ax == '-x' else RX(pi) if ax in ('-y', '-z') else None)
    def rivet(s, x, y, z, r=.015, ax='y', mat=None):
        s.lathe([(r, 0), (r*.8, r*.42), (0, r*.62)], x, y, z, ax[-1], 7, mat, 0, 2*pi, RY(pi) if ax == '-x' else RX(pi) if ax in ('-y', '-z') else None)
    def bolts(s, n, R, x=0, y=0, z=0, ax='y', r=.02, h=None, a0=0, a1=2*pi, fn=None, mat=None):
        k = n if abs(a1-a0-2*pi) < 1e-6 else max(1, n-1); q = ax[-1]
        for i in range(n):
            a = a0+(a1-a0)*i/k; c, d = R*math.cos(a), R*math.sin(a)
            p = {'y': (x+c, y, z+d), 'z': (x+c, y+d, z), 'x': (x, y+c, z+d)}[q]
            (fn or s.bolt)(*p, r=r, ax=ax, mat=mat, **({'h': h, 'turn': a} if fn is None else {}))
    def rivets(s, a, b, n, r=.015, ax='y', mat=None):
        for i in range(n):
            t = i/(n-1) if n > 1 else .5
            s.rivet(*[a[k]+(b[k]-a[k])*t for k in range(3)], r=r, ax=ax, mat=mat)
    def rib(s, *a, **k): s.side(*a, **k)
    def handwheel(s, R, x, y, z, ax='x', mat=None, spokes=4, knob=True, t=None, r=None):
        t = t or R*.075
        with s.at(T(x, y, z) @ (r or Matrix.Identity(4)) @ AX[ax]):
            s.ring(R, t, ax='z', seg=28, sec=7, mat=mat); s.cyl(R*.17, R*.34, mat=mat, seg=14)
            for i in range(spokes):
                a = 2*pi*i/spokes; s.bar((R*.12*math.cos(a), R*.12*math.sin(a), 0), (R*math.cos(a), R*math.sin(a), 0), t*.8, mat=mat)
            if knob: s.lathe([(0, 0), (t*.7, 0), (t*.7, R*.2), (t*1.6, R*.3), (t*1.6, R*.62), (0, R*.7)], R*.98*math.cos(.5), R*.98*math.sin(.5), 0, 'z', 10, 'wood')
    def gear(s, R, w, teeth, x=0, y=0, z=0, ax='x', depth=None, a0=0, a1=2*pi, ri=None, mat='steel', r=None):
        """Toothed wheel or arc (rack) with real teeth."""
        depth = depth or R*2.2/teeth*1.4; full = abs(a1-a0-2*pi) < 1e-6; ri = ri if ri is not None else R*.55
        n = max(3, round(teeth*(a1-a0)/(2*pi))); P = []
        for i in range(n):
            for f, rad in ((0, R-depth), (.22, R-depth), (.38, R), (.62, R), (.78, R-depth)):
                a = a0+(a1-a0)*(i+f)/n; P.append((rad*math.cos(a), rad*math.sin(a)))
        m = T(x, y, z) @ (r or Matrix.Identity(4)) @ AX[ax]
        if full:
            k = max(12, n//2); s.plate(P, w, [[(ri*math.cos(2*pi*i/k), ri*math.sin(2*pi*i/k)) for i in range(k)]] if ri > 0 else (), m, .002, mat)
        else:
            P.append(((R-depth)*math.cos(a1), (R-depth)*math.sin(a1)))
            k = max(4, n); P[0] = P[0]; P += [(ri*math.cos(a1+(a0-a1)*i/k), ri*math.sin(a1+(a0-a1)*i/k)) for i in range(k+1)]
            s.plate(P, w, (), m, .002, mat)
    def ladder(s, h, w=.4, x=0, y=0, z=0, r=None, step=.28, mat=None):
        with s.at(T(x, y, z) @ (r or Matrix.Identity(4))):
            for q in (-1, 1): s.box(.05, h, .012, q*w/2, h/2, 0, .002, mat)
            for i in range(int(h/step)): s.cyl(.013, w, 0, step*(i+.6), 0, 'x', 8, .001, mat)
    def railing(s, pts, h=1.0, mids=1, r=.021, mat=None, every=1.3):
        """Stanchions and rails along points (their feet)."""
        P = [Vector(p) for p in pts]
        for k in range(mids+1):
            yy = h*(k+1)/(mids+1); s.tube([p+Vector((0, yy, 0)) for p in P], r if k == mids else r*.8, 8, mat)
        for i, (a, b) in enumerate(zip(P, P[1:])):
            n = max(1, round((b-a).length/every))
            for j in range(n + (i == len(P)-2)):
                q = a+(b-a)*(j/n); s.cyl(r, h, q.x, q.y+h/2, q.z, 'y', 8, .001, mat); s.cyl(r*2.3, .014, q.x, q.y+.007, q.z, 'y', 10, .002, mat)
    def tread(s, w, d, x, y, z, mat=None, bars=None):
        """Open grating: bearing bars and a frame."""
        n = bars or max(3, int(d/.07))
        for q in (-1, 1): s.box(.012, .035, d, x+q*(w/2-.006), y, z, .002, mat)
        for i in range(n): s.box(w-.02, .028, .009, x, y, z-d/2+d*(i+.5)/n, .001, mat)
        for q in (-1, 1): s.box(w, .035, .012, x, y, z+q*(d/2-.006), .002, mat)
    def spring(s, R, t, L, turns, x, y, z, ax='z', mat='steel', sec=6):
        n = int(turns*14); M = T(x, y, z) @ AX[ax]
        s.tube([tuple(M @ Vector((R*math.cos(2*pi*turns*i/n), R*math.sin(2*pi*turns*i/n), L*i/n))) for i in range(n+1)], t, sec, mat)

    def diff(s, a, b, mat=None, op='DIFFERENCE'):
        """What fn a draws less what fn b draws, or the two in one skin with op='UNION' (both closed solids)."""
        import bmesh
        ob = []
        for f in (a, b):
            q = Part('t'); f(q); turn_out(q); me = bpy.data.meshes.new('t'); me.from_pydata([v for v in q.V], [], q.F)
            bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6); bm.to_mesh(me); bm.free()
            o = bpy.data.objects.new('t', me); bpy.context.scene.collection.objects.link(o); ob.append(o)
        m = ob[0].modifiers.new('b', 'BOOLEAN'); m.object = ob[1]; m.operation = op; m.solver = 'EXACT'; m.use_self = True
        e = ob[0].evaluated_get(bpy.context.evaluated_depsgraph_get()); me = e.to_mesh()
        s.add([tuple(v.co) for v in me.vertices], [tuple(p.vertices) for p in me.polygons], mat)
        for o in ob: bpy.data.objects.remove(o)
    def text(s, t, h, m, mat='white', th=.003, font=None):
        """Raised lettering, h high, laid in the plane m's local x,y."""
        c = bpy.data.curves.new('t', 'FONT'); c.body = t; c.size = h*1.38; c.align_x = 'CENTER'; c.resolution_u = 6; c.extrude = th; c.offset = h*.028
        o = bpy.data.objects.new('t', c); bpy.context.scene.collection.objects.link(o)
        me = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()
        import bmesh
        bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.verts.index_update()
        s.add([tuple(v.co) for v in bm.verts], [tuple(v.index for v in f.verts) for f in bm.faces], mat, m); bm.free(); bpy.data.objects.remove(o)

INWARD = {'bore'}      # an open skin of these is looked at from inside
def turn_out(p):
    """Every separate skin faces out: closed ones by their volume, open ones by which way most of them looks."""
    if getattr(p, 'sided', False): return 0                          # turned already, face by face (ships/ijn_mounts.py)
    V = np.array(p.V, float); n = len(V); par = np.arange(n)
    # weld by place to find skins
    key = {}; rep = np.empty(n, int)
    for i, v in enumerate(np.round(V, 5)): rep[i] = key.setdefault(tuple(v), i)
    def f(a):
        while par[a] != a: par[a] = par[par[a]]; a = par[a]
        return a
    for F in p.F:
        a = f(F[0])
        for b in F[1:]:
            b = f(b)
            if a != b: par[b] = a
    G = {}
    for k, F in enumerate(p.F): G.setdefault(f(F[0]), []).append(k)
    turned = 0
    for ks in G.values():
        E = {}; vol = 0; ctr = V[sorted({i for k in ks for i in p.F[k]})].mean(0); area = 0
        for k in ks:
            F = p.F[k]; q = V[list(F)]-ctr
            for i in range(1, len(F)-1): vol += np.dot(q[0], np.cross(q[i], q[i+1])); area += np.linalg.norm(np.cross(q[i]-q[0], q[i+1]-q[0]))
            for i in range(len(F)): a, b = rep[F[i]], rep[F[(i+1) % len(F)]]; E[(a, b)] = E.get((a, b), 0)+1
        shut = all((b, a) in E for a, b in E); want = -1 if (not shut and p.mats[p.M[ks[0]]] in INWARD) else 1
        if abs(vol) < (1e-7 if shut else 2e-5)*max(area, 1e-9): continue   # flat: no side of it is the outer one, so it stays as it was drawn
        if vol*want < 0:
            turned += len(ks)
            for k in ks: p.F[k] = p.F[k][::-1]
    return turned

def fights(p, tol=.0004, room=.02, least=2e-5):
    """Triangles of one piece lying in the plane of another's, looking the same way, where they can be seen: [(area, face, piece, other pieces, normal, place)]."""
    from mathutils.bvhtree import BVHTree
    V = [Vector(v) for v in p.V]; key = {}; par = list(range(len(V))); T = []; own = []
    def fd(a):
        while par[a] != a: par[a] = par[par[a]]; a = par[a]
        return a
    for i, v in enumerate(V): par[fd(i)] = fd(key.setdefault(tuple(round(c, 5) for c in v), i))
    for i, f in enumerate(p.F):
        for a in f[1:]: par[fd(a)] = fd(f[0])
        for k in range(1, len(f)-1): T.append((f[0], f[k], f[k+1])); own.append(i)
    pc = [fd(t[0]) for t in T]; b = BVHTree.FromPolygons(V, T); size = {}; out = []
    for i, t in enumerate(T): size[pc[i]] = size.get(pc[i], 0)+(V[t[1]]-V[t[0]]).cross(V[t[2]]-V[t[0]]).length/2
    for i, t in enumerate(T):
        A, B, C = (V[k] for k in t); c = (B-A).cross(C-A)
        if c.length/2 < least: continue
        N = c.normalized(); hit = 0; ex = None; oth = set()
        for u, v in ((1/3, 1/3), (.05, .05), (.9, .05), (.05, .9), (.45, .45), (.05, .45), (.45, .05), (.2, .2), (.6, .2), (.2, .6)):
            q = A+(B-A)*u+(C-A)*v; O = {pc[j] for _, nn, j, d in b.find_nearest_range(q, tol) if pc[j] != pc[i] and nn.dot(N) > .9995}
            if O and b.ray_cast(q+N*(tol*2.5), N, room)[0] is None: hit += 1; ex = q; oth |= O
        if hit: out.append((c.length/2*hit/10, own[i], pc[i], oth, N, ex))
    return out, size

def settle(p, lift=.0025, rounds=12):
    """Where two pieces share a plane they flicker, and the bake blackens them: the smaller piece's face is lifted clear."""
    n0 = None
    for r in range(rounds):
        L, size = fights(p); n0 = len(L) if n0 is None else n0
        if not L: break
        mv = {}; key = {}; at = lambda i: tuple(round(c, 5) for c in p.V[i])
        seen = {(c, o) for _, k, c, O, N, _ in L for o in O}
        for _, k, c, O, N, _ in L:
            if any((size[c], c) < (size[o], o) or (o, c) not in seen for o in O):
                for i in p.F[k]: mv.setdefault((c, at(i)), []).append(N)
        # every corner of that piece at those places goes along
        V = p.V; q = {}
        par = list(range(len(V)))
        def fd(a):
            while par[a] != a: par[a] = par[par[a]]; a = par[a]
            return a
        for i in range(len(V)): par[fd(i)] = fd(key.setdefault(at(i), i))
        for f in p.F:
            for a in f[1:]: par[fd(a)] = fd(f[0])
        for i in range(len(V)):
            Ns = mv.get((fd(i), at(i)))
            if not Ns: continue
            U = []
            for N in Ns:
                if all(N.dot(u) < .98 for u in U): U.append(N)
            d = sum(U, Vector((0, 0, 0)))
            if len(U) > 1 and all(abs(U[0].dot(u)) > .2 for u in U[1:]): d = d/len(U)      # round a bend: along the middle way
            q[i] = tuple(Vector(V[i])+d*lift*(1 if r == 0 else .55+.13*(r % 5)))
        for i, v in q.items(): V[i] = v
    return n0, len(L)

class _At:
    def __init__(s, p, m): s.p, s.m = p, m
    def __enter__(s): s.p.push(s.m); return s.p
    def __exit__(s, *a): s.p.pop()

def circ(r, n=24, cx=0, cy=0, a0=0): return [(cx+r*math.cos(a0+2*pi*i/n), cy+r*math.sin(a0+2*pi*i/n)) for i in range(n)]
def arc(r, a0, a1, n, cx=0, cy=0): return [(cx+r*math.cos(a0+(a1-a0)*i/n), cy+r*math.sin(a0+(a1-a0)*i/n)) for i in range(n+1)]
def rrect(x0, y0, x1, y1, r, n=4):
    return arc(r, pi, 1.5*pi, n, x0+r, y0+r)+arc(r, 1.5*pi, 2*pi, n, x1-r, y0+r)+arc(r, 0, .5*pi, n, x1-r, y1-r)+arc(r, .5*pi, pi, n, x0+r, y1-r)

G2B = Matrix(((1, 0, 0, 0), (0, 0, -1, 0), (0, 1, 0, 0), (0, 0, 0, 1)))
def realise(parts, mats, sharp=32):
    """Parts -> Blender objects, parented, normals weighted by face area."""
    obs = {}
    for p in parts:
        print('TURNED OUT', p.name, turn_out(p), 'of', len(p.F)); print('SHARED PLANES', p.name, settle(p))
        me = bpy.data.meshes.new(p.name); me.from_pydata([tuple(G2B @ Vector(v)) for v in p.V], [], p.F); me.validate()
        for m in p.mats: me.materials.append(mats[m])
        if len(me.polygons) == len(p.M): me.polygons.foreach_set('material_index', p.M)
        else: raise RuntimeError(f'{p.name}: {len(p.M)-len(me.polygons)} bad faces')
        ob = bpy.data.objects.new(p.name, me); bpy.context.scene.collection.objects.link(ob)
        me.shade_smooth(); me.set_sharp_from_angle(angle=D(sharp))
        w = ob.modifiers.new('wn', 'WEIGHTED_NORMAL'); w.keep_sharp = True; w.weight = 60
        obs[p.name] = ob
    for p in parts:
        ob = obs[p.name]; ob.location = G2B @ Vector(p.pivot)
        if p.parent: ob.parent = obs[p.parent]
    return obs
def tris(parts): return {p.name: sum(len(f)-2 for f in p.F) for p in parts}
