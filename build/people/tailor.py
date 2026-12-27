"""What is sewn or buckled on over the draped cloth: each piece asks the layers under it where they are and lies on them."""
import bpy, math
import numpy as np
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
from cloth import pts, fine, apply
class Under:
    """Everything put on so far."""
    def __init__(s, *objs): s.V, s.F = [], []; [s.add(o) for o in objs]
    def add(s, o, keep=None):
        n = len(s.V); s.V += [o.matrix_world @ v.co for v in o.data.vertices]; s.F += [[i+n for i in p.vertices] for p in o.data.polygons if keep is None or keep(p.center)]; s.t = BVHTree.FromPolygons(s.V, s.F); return o
    def cast(s, o, d, far=.6): h = s.t.ray_cast(Vector(o), Vector(d).normalized(), far); return h[0], h[1]
    def near(s, p): return s.t.find_nearest(Vector(p))
def make(name, V, F, mat, bone=None, smooth=True):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in V], [], F); me.validate(); me.update()
    for p in me.polygons: p.use_smooth = smooth
    o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o); o['mat'] = mat; o['bone'] = bone or ''; return o
def low(G, n, wrap=False):
    """Pull a grid of points taut, as webbing lies over folds and not down in them."""
    G = np.array(G, float)
    for _ in range(n):
        A = np.roll(G, 1, 1), np.roll(G, -1, 1); M = (A[0]+A[1])/2
        if not wrap: M[:, 0], M[:, -1] = G[:, 0], G[:, -1]
        G = G*.5+M*.5
    return G
def slab(name, P, N, th, mat, bone=None, wrap=False, edge=.35, puff=None):
    """A sheet through the grid P (rows x columns) with normals N, `th` thick, its edges eased; closed all round."""
    P, N = np.array(P, float), np.array(N, float); r, c = P.shape[:2]; th = np.broadcast_to(np.asarray(th, float), (r, c)).copy()
    if puff is not None: th = th+puff
    rows = [(0, 0.)]+[(0, edge)]+[(i, 1.) for i in range(r)]+[(r-1, edge), (r-1, 0.)]; V, F = [], []
    for i, k in rows: V += [P[i, j]+N[i, j]*th[i, j]*k for j in range(c)]
    R = len(rows); w = c if wrap else c-1
    for i in range(R-1):
        for j in range(w): a, b = i*c+j, i*c+(j+1) % c; F.append([a, b, b+c, a+c])
    if not wrap:
        for j, fl in ((0, 1), (c-1, 0)):
            q = [i*c+j for i in range(R)]; m = len(V); V.append(np.mean([V[i] for i in q], 0))
            for a, b in zip(q, q[1:]): F.append([a, b, m] if fl else [b, a, m])
        for j in range(c-1): F.append([(R-1)*c+j+1, j+1, j, (R-1)*c+j][::-1])
    else:
        for j in range(c): F.append([(R-1)*c+(j+1) % c, (j+1) % c, j, (R-1)*c+j][::-1])
    o = make(name, V, F, mat, bone); import bmesh; b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(o.data); b.free(); return o
def belt(U, name, z, w, th, mat, bone=None, cx=0, cy=0, tilt=0, n=72, rows=4, taut=10, lift=.001, a0=0, a1=2*math.pi, r=.35, half=None):
    """A band round him at height z. z may be a function of the bearing (0 ahead, turning to his left)."""
    full = abs(a1-a0-2*math.pi) < 1e-6; A = [a0+(a1-a0)*i/(n if full else n-1) for i in range(n)]; P = []
    for k in range(rows):
        row = []
        for a in A:
            d = Vector((math.sin(a), -math.cos(a), 0)); zz = (z(a) if callable(z) else z)+w*(k/(rows-1)-.5); o = Vector((cx, cy, zz))+d*r; h, _ = U.cast(o, -d, r)
            row.append(np.array(h)-[cx, cy, 0] if h is not None else np.array([math.nan]*3))
        row = np.array(row); bad = np.isnan(row[:, 0])
        if bad.any() and not bad.all(): idx = np.arange(n); [row.__setitem__((slice(None), q), np.interp(idx, idx[~bad], row[~bad, q], period=n if full else None)) for q in range(3)]
        P.append(row)
    P = np.array(P); R = np.hypot(P[..., 0], P[..., 1])
    M = R.max(0) if half is None else R.max(0)*half+R.mean(0)*(1-half)            # stiff across its breadth
    for _ in range(taut):
        q = (np.roll(M, 1)+np.roll(M, -1))/2
        if not full: q[0], q[-1] = M[0], M[-1]
        M = np.maximum(M, q)*.6+q*.4
    D = np.array([[math.sin(a), -math.cos(a), 0] for a in A]); G = [[D[i]*(M[i]+lift)+[cx, cy, P[k][i][2]] for i in range(n)] for k in range(rows)]
    return slab(name, G, [[D[i] for i in range(n)]]*rows, th, mat, bone, wrap=full)
def strap(U, name, path, w, th, mat, bone=None, n=40, taut=6, lift=.001, out=.12, cols=3, along=None):
    """Webbing along a line of points given roughly; each is carried on to what is under it, `N` the way out there."""
    Q = np.array(path, float); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]; t = np.linspace(0, L[-1], n); C = np.stack([np.interp(t, L, Q[:, k]) for k in range(3)], 1)
    for _ in range(4): C[1:-1] = (C[:-2]+2*C[1:-1]+C[2:])/4
    def land(p):
        if along is not None:
            if along == 'round':                                     # in to the middle of his trunk
                c = Vector((p[0], .02, min(max(p[2], 0), 1.30))); d = (c-Vector(p)).normalized(); h, nn = U.cast(c-d*.42, d, .42)
            else: h, nn = U.cast(p, along, 1.)
            if h is not None: return np.array(h), np.array(nn)
        h, nn, _, _ = U.near(p); return np.array(h), np.array(nn)
    X, N = map(np.array, zip(*[land(p) for p in C]))
    for _ in range(taut):
        N[1:-1] = N[:-2]+N[1:-1]*2+N[2:]; N /= np.linalg.norm(N, axis=1, keepdims=True); m = (X[:-2]+X[2:])/2; d = ((m-X[1:-1])*N[1:-1]).sum(1); X[1:-1] += N[1:-1]*np.maximum(d, 0)[:, None]*.7+(m-X[1:-1]-N[1:-1]*d[:, None])*.4
    T = np.gradient(X, axis=0); S = np.cross(N, T); S /= np.maximum(np.linalg.norm(S, axis=1, keepdims=True), 1e-6); G = []
    for k in range(cols):
        u = (k/(cols-1)-.5)*w; row = []
        for i in range(n):
            p = X[i]+S[i]*u; h, nn = U.cast(p+N[i]*out, -N[i], out*1.3); e = ((np.array(h)-X[i])*N[i]).sum() if h is not None else 0; row.append(p+N[i]*(lift+max(0, min(e, .010))))
        G.append(row)
    return slab(name, G, [N]*cols, th, mat, bone)
def pad(U, name, o, u, v, d, nu, nv, th, mat, bone=None, taut=4, shape=None, lift=.0008, puff=0, far=.75):
    """A patch: the four-sided piece o + a u + b v (a, b 0 to 1) thrown along d on to what is there. `shape(a, b)` moves a point of it (pointed flaps); `puff` fills it."""
    o, u, v, d = (np.array(q, float) for q in (o, u, v, d)); d /= np.linalg.norm(d); P = np.zeros((nv, nu, 3)); N = np.zeros((nv, nu, 3)); ok = np.zeros((nv, nu), bool)
    for i in range(nv):
        for j in range(nu):
            a, b = j/(nu-1), i/(nv-1)
            if shape: a, b = shape(a, b)
            p = o+u*a+v*b; h, n = U.cast(p-d*.15, d, far)
            if h is not None: P[i, j], N[i, j], ok[i, j] = h, n, 1
            else: P[i, j], N[i, j] = p, -d
    D = P @ d
    if not ok.all(): D[~ok] = D[ok].mean() if ok.any() else 0
    for _ in range(taut):
        q = np.pad(D, 1, mode='edge'); m = (q[:-2, 1:-1]+q[2:, 1:-1]+q[1:-1, :-2]+q[1:-1, 2:])/4; D = np.minimum(D, m)*.5+m*.5
    P = P-np.outer((P @ d-D).ravel(), d).reshape(P.shape); gu, gv = np.gradient(P, axis=1), np.gradient(P, axis=0); N = np.cross(gu, gv); N /= np.maximum(np.linalg.norm(N, axis=2, keepdims=True), 1e-9)
    if (N @ d).mean() > 0: N = -N
    j, i = np.meshgrid(np.linspace(0, 1, nu), np.linspace(0, 1, nv)); f = (16*j*(1-j)*i*(1-i))**.6*puff
    return slab(name, P+N*lift, N, th, mat, bone, puff=f)
def button(U, name, p, d, r, mat, bone=None, th=.003):
    h, n = U.cast(np.array(p)-np.array(d)*.15, d, .8)
    if h is None: return None
    q = n.to_track_quat('Z', 'Y').to_matrix(); V, F = [], []; prof = [(r, 0), (r, th*.7), (r*.8, th), (r*.62, th*.72), (0, th*.72)]; m = 12
    for a, z in prof: V += [np.array(h)+np.array(q @ Vector((a*math.cos(2*math.pi*i/m), a*math.sin(2*math.pi*i/m), z))) for i in range(m)]
    for k in range(len(prof)-1): F += [[k*m+i, k*m+(i+1) % m, (k+1)*m+(i+1) % m, (k+1)*m+i] for i in range(m)]
    return make(name, V, F, mat, bone)
def body_of(part, mat, bone, scale=1):
    """A kit.Part (the game's axes) as one object a material, in Blender's."""
    out = []
    for k, m in enumerate(part.mats):
        F = [f for f, q in zip(part.F, part.M) if q == k]
        if not F: continue
        ids = sorted({i for f in F for i in f}); at = {i: n for n, i in enumerate(ids)}; V = [(part.V[i][0], -part.V[i][2], part.V[i][1]) for i in ids]
        o = make(part.name+'_'+m, V, [[at[i] for i in f] for f in F], mat.get(m, m), bone, smooth=False); o.data.shade_smooth() if False else None; out.append(o)
    return out
def crisp(o, deg=35):
    import bmesh; b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.remove_doubles(b, verts=b.verts, dist=1e-5); lim = math.radians(deg)
    for f in b.faces: f.smooth = True
    for e in b.edges: e.smooth = len(e.link_faces) == 2 and e.calc_face_angle(0) < lim
    b.to_mesh(o.data); b.free(); return o
