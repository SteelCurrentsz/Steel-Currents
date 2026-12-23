"""What the modern machines need over the kit's own parts: bodies lofted through sections given
point by point, closed rings for intakes and nacelles, ducts with their fans, nozzles in petals,
bays and wheel wells cut out of her own skin with doors on their hinges, canted fins, rotors."""
from geom import *
from parts import Plane

def spline(C, s, hard=(), closed=False, mirror=True):
    """Points along a curve through C (..., K, D) at parameters s (M,), whole numbers being C's own points. It turns
    sharply only at the points in `hard`. An open one begins and ends square to her centreline when `mirror` is set."""
    C = np.asarray(C, float); K = C.shape[-2]; D = C.shape[-1]
    if closed: C = np.concatenate([C, C[..., :1, :]], -2); n = K
    else: n = K-1
    d = np.diff(C, axis=-2); L = np.maximum(np.linalg.norm(d, axis=-1, keepdims=True), 1e-9); u = d/L; k = C.shape[-2]; tin, tout = np.zeros_like(C), np.zeros_like(C)
    for i in range(k):
        a, b = (i-1, i) if not closed else ((i-1) % n, i % n)
        if (i in hard or (closed and i == k-1 and 0 in hard)): a = b = None
        if a is not None and 0 <= a and b < n: t = (u[..., a, :]*L[..., b, :]+u[..., b, :]*L[..., a, :])/(L[..., a, :]+L[..., b, :]); tin[..., i, :] = tout[..., i, :] = t
        elif a is not None and mirror and not closed: t = u[..., 0 if i == 0 else n-1, :]*A([1, 0]+[1]*(D-2)); tin[..., i, :] = tout[..., i, :] = t/np.maximum(np.linalg.norm(t, axis=-1, keepdims=True), 1e-9)
        else: tin[..., i, :] = tout[..., i, :] = np.nan
    for j in range(n):       # beside a corner the curve comes in the way its other end asks
        o, i = tout[..., j, :].copy(), tin[..., j+1, :].copy(); no, ni = np.isnan(o).any(-1, keepdims=True), np.isnan(i).any(-1, keepdims=True); uj = u[..., j, :]; O = np.where(no, np.where(ni, uj, 1.5*uj-.5*np.where(ni, 0, i)), o); I = np.where(ni, np.where(no, uj, 1.5*uj-.5*np.where(no, 0, o)), i)
        if j == 0: OUT, IN = [], []
        OUT.append(O*L[..., j, :]); IN.append(I*L[..., j, :])
    s = np.asarray(s, float); j = np.clip(np.floor(s+1e-9).astype(int), 0, n-1); t = (s-j)[:, None]; O, I = np.stack(OUT, -2)[..., j, :], np.stack(IN, -2)[..., j, :]; P0, P1 = C[..., j, :], C[..., j+1, :]
    return (2*t**3-3*t**2+1)*P0+(t**3-2*t**2+t)*O+(-2*t**3+3*t**2)*P1+(t**3-t**2)*I

class Shell:
    """A body through sections: rows of (z, [(x, y) ...]) from her spine round her +x side to her keel, as many points in
    each. `wide` is the point q = 1 is at; `hard` the points she has an edge along. It answers what geom.Body does."""
    def __init__(s, rows, wide, hard=(), dens=None):
        rows = sorted(rows, key=lambda r: r[0]); s.K = len(rows[0][1]); assert all(len(r[1]) == s.K for r in rows), [(r[0], len(r[1])) for r in rows]
        s.wide, s.hard = wide, tuple(hard); s.z = A([r[0] for r in rows], float); s.lo, s.hi = s.z[0], s.z[-1]; s.g = pchip([(r[0], *np.asarray(r[1], float).ravel()) for r in rows]); s.memo = {}; s.dens = dens
    def sec(s, z): return s.g(np.asarray(z, float)).reshape(np.shape(z)+(s.K, 2))
    def par(s, q): q = np.asarray(q, float); return np.where(q <= 1, q*s.wide, s.wide+(q-1)*(s.K-1-s.wide))
    def qof(s, t): t = np.asarray(t, float); return np.where(t <= s.wide, t/s.wide, 1+(t-s.wide)/(s.K-1-s.wide))
    def qs(s, m):
        """Where round her to put m or so faces: more where she is long about, and always one on every edge of hers."""
        C = s.sec(s.z).reshape(len(s.z), s.K, 2); L = np.linalg.norm(np.diff(C, axis=1), axis=-1).max(0); w = L*(s.dens or np.ones(s.K-1)); out = [0.]
        for i in range(s.K-1): k = max(1, int(round(m*w[i]/w.sum()))); out += list(i+np.arange(1, k+1)/k)
        return s.qof(A(out))
    def at(s, z, q):
        z, q = np.broadcast_arrays(np.asarray(z, float), np.asarray(q, float)); out = np.zeros(z.shape+(3,)); fz = z.ravel(); fq = q.ravel(); o = out.reshape(-1, 3); uz, ix = np.unique(np.round(fz, 6), return_inverse=True)
        for i, v in enumerate(uz): f = ix.reshape(-1) == i; o[f, :2] = spline(s.sec(v), s.par(fq[f]), s.hard)
        o[:, 2] = fz; o[(fq <= 0) | (fq >= 2), 0] = 0; return out
    def ring(s, z):
        k = round(float(z), 3)
        if k not in s.memo: s.memo[k] = s.at(np.full(361, k), np.linspace(0, 2, 361))[:, :2]
        return s.memo[k]
    def f(s, z):
        z = np.asarray(z, float); C = s.sec(np.clip(z, s.lo, s.hi)); w = C[..., s.wide, :]; one = np.ones(z.shape)*2; return np.stack([C[..., 0, 1], C[..., -1, 1], w[..., 0], w[..., 1], one, one], -1)
    def _find(s, z, v, ax, best):
        z, v = np.broadcast_arrays(np.asarray(z, float), np.asarray(v, float)); out = np.zeros(z.shape)
        for i in np.ndindex(z.shape):
            R = s.ring(z[i]); a, b = R[:-1, ax], R[1:, ax]; o0, o1 = R[:-1, 1-ax], R[1:, 1-ax]; f = (a-v[i])*(b-v[i]) <= 0; t = np.where(np.abs(b-a) > 1e-9, (v[i]-a)/np.where(np.abs(b-a) > 1e-9, b-a, 1), 0); c = (o0+(o1-o0)*t)[f]
            out[i] = best(c) if len(c) else R[np.argmin(np.abs(R[:, ax]-v[i])), 1-ax]
        return out if out.shape else out[()]
    def side(s, z, y): return s._find(z, y, 1, np.max)
    def top(s, z, x=0.): return s._find(z, np.abs(x), 0, np.max)
    def low(s, z, x=0.): return s._find(z, np.abs(x), 0, np.min)
    def arc(s, z, q):
        z, q = np.broadcast_arrays(np.asarray(z, float), np.asarray(q, float)); out = np.zeros(z.shape); fine = np.linspace(0, 2, 361)
        for i in np.ndindex(z.shape): R = s.ring(z[i]); c = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(R, axis=0), axis=1))]); out[i] = np.interp(q[i], fine, c-c[180])
        return out

class Ring:
    """A closed skin through sections, her +x side's alone: rows of (z, [(x, y) or (x, y, how far ahead of z)...]) round it."""
    def __init__(s, rows, hard=(), dens=None):
        rows = sorted(rows, key=lambda r: r[0]); P = [[tuple(p)+(0.,)*(3-len(p)) for p in r[1]] for r in rows]; s.K = len(P[0]); assert all(len(p) == s.K for p in P); s.hard = tuple(hard); s.z = A([r[0] for r in rows], float); s.lo, s.hi = s.z[0], s.z[-1]; s.g = pchip([(r[0], *np.asarray(p, float).ravel()) for r, p in zip(rows, P)]); s.dens = dens; s.P = A(P, float)
    def ts(s, m):
        L = np.linalg.norm(np.roll(s.P[..., :2], -1, 1)-s.P[..., :2], axis=-1).max(0); w = L*(s.dens or np.ones(s.K)); out = [0.]
        for i in range(s.K): k = max(1, int(round(m*w[i]/w.sum()))); out += list(i+np.arange(1, k+1)/k)
        return A(out)
    def at(s, z, t):
        """The ring of points at station z, one a t."""
        C = spline(s.g(float(z)).reshape(s.K, 3), t, s.hard, closed=True); return np.stack([C[:, 0], C[:, 1], z+C[:, 2]], -1)

def round_uv(G, dirn=1):
    """Picture coordinates for a skin given as rows of rings: along her, and round from the ring's own first point."""
    G = np.asarray(G, float); d = np.linalg.norm(np.diff(G, axis=1), axis=-1); a = np.concatenate([np.zeros((len(G), 1)), np.cumsum(d, 1)], 1); a = a-a[:, -1:]/2; return np.stack([-G[..., 2], a], -1)
def sheet_uv(G, U):
    a, b, c, d = U[:-1, :-1], U[:-1, 1:], U[1:, 1:], U[1:, :-1]; return sheet(G), np.stack([np.stack([a, b, c], -2), np.stack([a, c, d], -2)], 2).reshape(-1, 3, 2)
def turn_uv(T, U, way):
    n = fnorm(T); w = way(T.mean(1)) if callable(way) else np.broadcast_to(np.asarray(way, float), n.shape)
    return (T[:, ::-1], U[:, ::-1]) if np.sum(n*w) < 0 else (T, U)
def inset(R, t):
    """A ring of points drawn in by t, square to its own line, in its own plane of x and y."""
    q = R[:-1, :2]; e0, e1 = unit(q-np.roll(q, 1, 0)), unit(np.roll(q, -1, 0)-q); n = unit(np.stack([-(e0+e1)[:, 1], (e0+e1)[:, 0]], -1)); c = q.mean(0); n = n*(-1 if np.sum(n*(q-c)) > 0 else 1); k = np.clip(1/np.maximum((n*np.stack([-e0[:, 1], e0[:, 0]], -1)).sum(1).__abs__(), .5), 1, 1.6); o = R.copy(); o[:-1, :2] = q+n*(t*k)[:, None]; o[-1] = o[0]; return o
def clip_line(P, N, U, a, b):
    """Faces cut along the upright plane through a and b on her plan (x, z)."""
    a, b = A(a, float), A(b, float); d = (b-a)/np.linalg.norm(b-a); q = P.copy(); q[..., 0] = (P[..., 0]-a[0])*d[1]-(P[..., 2]-a[1])*d[0]; X = np.concatenate([P, N], -1); s = q[..., 0]; s[np.abs(s) < 1e-6] = 0; cross = (s.max(1) > 0) & (s.min(1) < 0)
    oP, oN, oU, src = [P[~cross]], [N[~cross]], [U[~cross]], [np.nonzero(~cross)[0]]
    for i in np.nonzero(cross)[0]:
        for sg in (1, -1):
            poly = []
            for k in range(3):
                j = (k+1) % 3; sa, sb = s[i, k]*sg, s[i, j]*sg; Q = (P[i, k], N[i, k], U[i, k]); R = (P[i, j], N[i, j], U[i, j])
                if sa >= 0: poly.append(Q)
                if sa*sb < 0: t = sa/(sa-sb); poly.append(tuple(Q[m]+(R[m]-Q[m])*t for m in range(3)))
            for k in range(1, len(poly)-1): t = (poly[0], poly[k], poly[k+1]); oP.append(A([[v[0] for v in t]])); oN.append(unit(A([[v[1] for v in t]]))); oU.append(A([[v[2] for v in t]])); src.append(A([i]))
    return np.concatenate(oP), np.concatenate(oN), np.concatenate(oU), np.concatenate(src).astype(int)
def inside(poly, x, z):
    P = A(poly, float); Q = np.roll(P, -1, 0); c = np.zeros(np.shape(x), bool)
    for (x0, z0), (x1, z1) in zip(P, Q):
        if z0 != z1: c ^= ((z0 > z) != (z1 > z)) & (x < (x1-x0)*(z-z0)/(z1-z0)+x0)
    return c

class Jet(Plane):
    hatches = None; finn = 7
    # ---- skins ----
    def skin(s, R, chart, seg='body', n=26, gap=.30, crease=40, z0=None, z1=None, half=True, cap=(None, None), sw=None, keep=None, segz=None):
        """A Ring's skin on a chart of its own. cap: swatches that shut its after and fore ends. segz: (z, piece abaft it)."""
        lo, hi = R.lo if z0 is None else z0, R.hi if z1 is None else z1; t = R.ts(n if s.hi else max(8, n//3)); g = gap if s.hi else gap*4; st = [lo]
        for z in [q for q in R.z if lo < q < hi]+[hi]:
            if not s.hi and z-st[-1] < .3 and z != hi: continue
            k = max(1, math.ceil((z-st[-1])/g-1e-6)); st += list(np.linspace(st[-1], z, k+1)[1:])
        if segz: st = sorted(set(st+[segz[0]]))
        G = A([R.at(z, t) for z in st[::-1]]); T, U = sheet_uv(G, round_uv(G)); m = lambda c: c-A([np.interp(c[:, 2], G[::-1, 0, 2], v) for v in (G[::-1, :-1, 0].mean(1), G[::-1, :-1, 1].mean(1))]+[c[:, 2]]).T; T, U = turn_uv(T, U, m); sg = np.full(len(T), seg, object)
        if segz: sg[T.mean(1)[:, 2] < segz[0]] = segz[1]
        N = soup_normals(T, crease)
        if keep is not None: f = keep(T.mean(1)); T, N, U, sg = T[f], N[f], U[f], sg[f]
        S = s.H if half else s.W; S.add(T, N, 0, sg, 'misc:'+sw if sw else chart, U)
        for i, (c, d) in enumerate(zip(cap, (-1, 1))):
            if c: r = G[-1 if i == 0 else 0]; (s.h if half else s.w)(each(fan(r[:-1].mean(0), r), (0, 0, d)), c, sg[-1] if i == 0 else sg[0])
        return G
    def duct(s, R, c1, r1, lip=.02, seg='body', sw='duct', edge='upper', fan_n=22, steps=7, hub=.30, half=True, roll=.02, blade='engine', face=True):
        """What air goes in by: the lip round the ring of points R, the duct behind it brought to a round of r1 about c1, and the fan there."""
        f = s.h if half else s.w; c1 = A(c1, float); I = inset(R, lip); M = (R+inset(R, lip*.45))/2; M = inset(R, lip*.5)+[0, 0, roll]; f(facing(sheet(A([R, M, I])) if s.hi else sheet(A([R, I])), (0, 0, 1)), edge, seg, 60)
        c0 = I[:-1].mean(0); a = np.arctan2(I[:, 1]-c0[1], I[:, 0]-c0[0]); C = c1+r1*np.stack([np.cos(a), np.sin(a), 0*a], -1); k = np.linspace(0, 1, (steps if s.hi else 2)+1); G = []
        for u in k: e = smooth(u); b = I*(1-e)+C*e; b[:, 2] = I[:, 2]*(1-u)+c1[2]*u; G.append(b)
        G = A(G); T = sheet(G); f(facing(T, lambda m: np.stack([np.interp(m[:, 2], [c1[2], c0[2]], [c1[0], c0[0]]), np.interp(m[:, 2], [c1[2], c0[2]], [c1[1], c0[1]]), m[:, 2]], -1)-m), sw, seg, 50)
        if s.hi and face: s.fan(c1, r1, fan_n, hub, seg, half, sw=blade)
        else: f(facing(fan(c1, C), (0, 0, 1)), None, seg, tag=22)
    def fan(s, c, r, n=22, hub=.30, seg='body', half=True, d=1, sw='engine'):
        """A compressor's first row in its casing: spinner, blades set at their pitch, dark between them."""
        c = A(c, float); f = s.h if half else s.w; an = np.linspace(0, 2*PI, 2*12+1); f(facing(fan(c-[0, 0, .10*d], np.stack([c[0]+r*np.cos(an), c[1]+r*np.sin(an), np.full(len(an), c[2]-.10*d)], -1)), (0, 0, d)), None, seg, tag=22)
        f(lathe([(0, .16*d), (hub*r*.45, .12*d), (hub*r*.82, .03*d), (hub*r, -.09*d)], c, 'z', 14), sw, seg, 60, 7)
        w = 2*PI/n; T = []
        for i in range(n):
            a = i*w; p = lambda q, da, dz: c+[q*math.cos(a+da), q*math.sin(a+da), dz*d]; T.append(tris([p(hub*r*.95, -.42*w, .02), p(r*.995, -.30*w, .0), p(r*.995, .40*w, -.075), p(hub*r*.95, .40*w, -.085)], [(0, 1, 2, 3)]))
        f(each(np.concatenate(T), (0, 0, d)), sw, seg, 20, 7)
    def nozzle(s, c, r0, r1, L, n=16, throat=.62, deep=.9, seg='body', half=True, sw='nozzle', inner='burner', saw=0., thick=.018, seal=.94, ax=0., ring=True, mid=None, hold=3, gapw=.90):
        """An afterburner's: n petals from r0 to r1, L long, the seals between them, the flaps inside to the throat, and up it the flame holders and the last turbine.
        saw: how far each petal's end is drawn out to a point. ax: pitch of its axis, radians, + tail down."""
        c = A(c, float); M = rot((1, 0, 0), -ax); F = s.h if half else s.w; f = lambda T, w_, a=38, tag=3: F(T @ M.T+c, w_, seg, a, tag); w = 2*PI/n; rm = r0+(r1-r0)*.42+.02*r0 if mid is None else mid
        cy = lambda r, a, z: A([r*math.sin(a), r*math.cos(a), z])
        if s.lod: k = 12; f(facing(sheet(A([[cy(r, a, z) for a in np.linspace(0, 2*PI, k+1)] for r, z in ((r0, 0), (r1, -L))])), lambda m: m*[1, 1, 0]), sw); f(facing(sheet(A([[cy(r, a, z) for a in np.linspace(0, 2*PI, k+1)] for r, z in ((r1, -L), (r0*throat, -L*.2))])), lambda m: -m*[1, 1, 0]), inner); f(facing(fan(A([0, 0, -L*.2]), [cy(r0*throat, a, -L*.2) for a in np.linspace(0, 2*PI, k+1)]), (0, 0, -1)), None, tag=22); return
        P = []
        for i in range(n):
            a = i*w; h = w*.5*gapw
            for (ra, za), (rb, zb) in (((r0, 0), (rm, -L*.45)), ((rm, -L*.45), (r1, -L))):
                V = [cy(ra, a-h, za), cy(ra*1.012, a, za), cy(ra, a+h, za), cy(rb, a+h, zb), cy(rb*1.012, a, zb-(saw if zb == -L else 0)), cy(rb, a-h, zb)]; P.append(tris(V, [(0, 1, 4, 5), (1, 2, 3, 4)]))
            V = [cy(r1, a-h, -L), cy(r1*1.012, a, -L-saw), cy(r1, a+h, -L), cy(r1-thick, a+h, -L), cy(r1-thick, a, -L-saw), cy(r1-thick, a-h, -L)]; P.append(facing(tris(V, [(0, 1, 4, 5), (1, 2, 3, 4)]), (0, 0, -1)))
        T = np.concatenate(P); f(each(T, lambda m: m*[1, 1, 0]+[0, 0, -1e-3]), sw, 30)
        q = np.linspace(0, 2*PI, n*2+1)+w/2; lo = lambda r, z: [cy(r, a, z) for a in q]; f(facing(sheet(A([lo(r0*seal, -.01), lo(rm*seal, -L*.45), lo(r1*seal, -L*.97)])), lambda m: m*[1, 1, 0]), 'seal', 60)
        rt = r0*throat; f(facing(sheet(A([lo(r1-thick, -L-saw*.4), lo((r1+rt)/2, -L*.62), lo(rt, -L*.22), lo(r0*.80, L*.15), lo(r0*.84, deep)])), lambda m: -m*[1, 1, 0]), inner, 12)
        f(facing(fan(A([0, 0, deep]), lo(r0*.84, deep)), (0, 0, -1)), None, tag=22); f(lathe([(r0*.30, 0), (r0*.26, -.16), (r0*.12, -.34), (0, -.38)], (0, 0, deep), 'z', 14), 'turbine', 60)
        z = deep*.62
        for j in range(hold): r = r0*(.30+.46*j/max(1, hold-1)) if hold > 1 else r0*.5; f(facing(lathe([(r-.018, 0), (r, -.030), (r+.018, 0)], (0, 0, z), 'z', 14), (0, 0, -1)), 'turbine', 20)
        for i in range(8): a = i*PI/4+.2; f(beam(cy(r0*.27, a, z-.004), cy(r0*.82, a, z-.004), (0, 0, -1), .030, .02), 'turbine')
        t = np.linspace(0, 2*PI, 2*n+1); V = []
        for i in range(24): a = i*PI/12; V.append(tris([cy(r0*.30, a-.05, deep-.02), cy(r0*.80, a-.02, deep-.02), cy(r0*.80, a+.09, deep-.06), cy(r0*.30, a+.12, deep-.06)], [(0, 1, 2, 3)]))
        f(each(np.concatenate(V), (0, 0, -1)), 'turbine', 20)
        if ring: f(lathe([(r0*.985, .10), (r0*1.012, .06), (r0*1.012, .0), (r0*.97, -.015)], (0, 0, 0), 'z', n), sw, 60)
    def shut(s, B, z, sw='nozzle', seg='tail', d=-1):
        """The end of a body, plated over."""
        q = B.qs(26) if hasattr(B, 'qs') else np.linspace(0, 2, 27); C = B.at(np.full(len(q), z), q); s.h(each(fan(A([0, float(B.f(z)[3]), z]), C), (0, 0, d)), sw, seg)
    # ---- fins off the upright ----
    def canted(s, draw, x, y, ang, chart=None):
        """What `draw` makes standing on her centreline, leant outboard by ang about (x, y). Her Paint is told by INFO['cant']."""
        H, W = s.H, s.W; s.H, s.W = Soup(), Soup(); draw(); a, b = s.H, s.W; s.H, s.W = H, W; M = rot((0, 0, 1), -ang); o = A([x, y, 0]); s.renamed(a, chart); s.renamed(b, chart)
        if a.P: a.done(); H.add((a.P-[0, y, 0]) @ M.T+o, a.N @ M.T, a.G, a.S, a.M, a.U)
        if b.P: b.done(); H.add((b.P-[0, y, 0]) @ M.T+o, b.N @ M.T, b.G, b.S, b.M, b.U)
    def renamed(s, S, chart):
        if chart and S.P: S.M = [np.array([chart+('I' if str(q) == 'finI' else '') if str(q) in ('fin', 'finI') else q for q in np.atleast_1d(m)], object) if not isinstance(m, str) else m for m in S.M]
    def oneside(s, draw, right=True):
        """What `draw` makes in +x, put on her +x side alone (`right` False), or on her starboard (-x) alone."""
        H = s.H; s.H = Soup(); draw(); a = s.H; s.H = H; a.done(); f = A([-1, 1, 1]) if right else A([1, 1, 1]); o = slice(None, None, -1 if right else 1); s.W.add(a.P[:, o]*f, a.N[:, o]*f, a.G, a.S, a.M, a.U[:, o])
    def tailpipe(s, R, c, a, b, z, sw='nozzle', seg='body', out=0., deep=.5):
        """A plain jet pipe: from the ring R her pod ends in to an oval a by b about c at z, turned `out` outboard, dark within."""
        c = A(c, float); k = len(R); t = np.arctan2((R[:, 1]-c[1])/b, (R[:, 0]-c[0])/a); g = lambda e, dz, dx=0.: np.stack([c[0]+dx+a*e*np.cos(t), c[1]+b*e*np.sin(t), np.full(k, z+dz)], -1); L = [R, g(1.05, (R[:, 2].mean()-z)*.45, out*.4), g(1, 0, out)]; T = facing(sheet(A(L)), lambda m: (m-c-[out*.5, 0, 0])*[1, 1, 0]+[0, 0, -.05]); s.h(T, sw, seg, 30, 3); s.h(facing(sheet(A([g(1, 0, out), g(.92, 0, out), g(.88, deep*.5, out*.4), g(.82, deep, 0)])), lambda m: -(m-c-[out*.5, 0, 0])*[1, 1, 0]+[0, 0, -.08]), 'burner' if s.hi else sw, seg, 30, 3); s.h(facing(fan(c+[0, 0, z-c[2]+deep], g(.82, deep)), (0, 0, -1)), None, seg, tag=22)
    def slab(s, W, seg='tail', charts=('stabU', 'stabL'), n=7): s.wing(W, charts, (seg, seg, seg), caps=False, n=n if s.hi else 5)
    # ---- cut out of her own skin ----
    def hatch(s, name, poly, roof, doors=(), seg='body', y=None, sw='bay', ribs=.34, up=False, walls=True, only=None):
        """A bay in her underside (or, `up`, her back) under the outline `poly` (x, z), its roof at height `roof`, or a function of (x, z). Its lid comes off her own skin in `doors`:
        dict(poly, at, axis, open, name, kind): 'door' opened by the bay, 'gear' standing open while her legs are down, 'brake', or None for a lid that is simply gone. y: (lowest, highest) skin it may take. only: charts it may."""
        s.hatches = (s.hatches or [])+[dict(name=name, poly=[tuple(map(float, p)) for p in poly], roof=roof, doors=doors, seg=seg, y=y, sw=sw, ribs=ribs, up=up, walls=walls, only=only)]
        for i, d in enumerate(doors):
            if d.get('kind', 'gear') is None: continue
            nm = d.get('name') or f'{name}{"ABCD"[i]}'; kind = d.get('kind', 'gear'); d['name'] = nm+('R' if d.get('pair', True) else ''); k = dict(pair=d.get('pair', True) and ('gear' if kind == 'gear' else True), kind=kind, at=list(map(float, d['at'])), axis=unit(A(d['axis'], float)).tolist())
            if kind == 'gear': s.move(d['name'], up=-d['open'], pre=d['open'], stow=True, stay=True, **k)
            elif kind == 'brake': s.move(d['name'], open=d['open'], seg=d.get('seg', 'body'), body=True, **k)
            else: s.move(d['name'], open=d['open'], level=False, **k)
    def cut(s, h, H):
        """One hatch let into the finished skin of her +x half."""
        poly = h['poly']; P, N, U, Gt, Sg, M = H.P, H.N, H.U, H.G, H.S, H.M; lo, hi = A(poly).min(0), A(poly).max(0); way = 1 if h['up'] else -1; un = unit(fnorm(P))
        c = P.mean(1); box = (P[..., 0].max(1) > lo[0]) & (P[..., 0].min(1) < hi[0]) & (P[..., 2].max(1) > lo[1]) & (P[..., 2].min(1) < hi[1]) & (Gt == 0) & np.array([not str(m).startswith('misc') and m != 'none' for m in M]) & (un[:, 1]*way > .06) & (np.array([str(q).startswith(('body', 'wing', 'tail')) for q in Sg]))
        if h['y']: box &= (c[:, 1] > h['y'][0]) & (c[:, 1] < h['y'][1])
        if h['only']: box &= np.isin(M, h['only'])
        p, n, u = P[box], N[box], U[box]; src = np.nonzero(box)[0]; lines = [(a, b) for q in [poly]+[d['poly'] for d in h['doors']] for a, b in zip(q, list(q[1:])+[q[0]])]; seen = set()
        for a, b in lines:
            a, b = A(a, float), A(b, float); k = tuple(sorted([tuple(np.round(a, 4)), tuple(np.round(b, 4))]))
            if k in seen or (abs(a[0]) < 1e-6 and abs(b[0]) < 1e-6): continue
            seen.add(k); p, n, u, w = clip_line(p, n, u, a, b); src = src[w]
        m = p.mean(1); hit = inside(poly, m[:, 0], m[:, 2]); seg = Sg[src].copy(); gone = np.zeros(len(p), bool)
        if not hit.any(): print('  nothing to cut for', h['name']); return H
        for d in h['doors']:
            f = hit & inside(d['poly'], m[:, 0], m[:, 2])
            if d.get('kind', 'gear') is None: continue
            seg[f] = d['name']
            t = d.get('thick', .016); inn = p[f]-n[f]*t; H2 = [inn[:, ::-1], -n[f][:, ::-1]]; d['_in'] = H2; e = s.rim(p[f]); d['_rim'] = [np.stack([a, b, b-nb*t, a-na*t], 0) for a, b, na, nb in s.edge_n(p[f], n[f], e)]
            gone |= f
        lid = hit & ~gone; keep = ~lid; bp = p[hit]
        H.P, H.N, H.U, H.G, H.S, H.M = (np.concatenate([x[~box], y]) for x, y in ((P, p[keep]), (N, n[keep]), (U, u[keep]), (Gt, Gt[src][keep]), (Sg, seg[keep]), (M, M[src][keep])))
        out = Soup(); roof = h['roof'] if callable(h['roof']) else (lambda x, z: np.full(np.shape(x), float(h['roof']))); put = lambda T, sg, w_, a=38: out.add(T, soup_normals(T, a), 0, sg, 'misc:'+w_) if len(T) else None
        for d in h['doors']:
            if '_in' in d:
                out.add(*d['_in'], 0, d['name'], 'misc:'+d.get('sw', 'doorin')); ctr = d['_in'][0].mean((0, 1)); Q = A(d['_rim'])
                if len(Q): T = each(np.concatenate([Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]]), lambda mm: (mm-ctr)*[1, 0, 1]); out.add(T, soup_normals(T, 20), 0, d['name'], 'misc:'+d.get('edge', 'lower'))
        E = [(a, b) for a, b in s.rim(bp) if not (abs(a[0]) < 1e-5 and abs(b[0]) < 1e-5)]; mid = bp.mean((0, 1)); W_ = []
        for a, b in E: ra, rb = float(roof(a[0], a[2])), float(roof(b[0], b[2])); W_.append([a, b, [b[0], rb, b[2]]]); W_.append([a, [b[0], rb, b[2]], [a[0], ra, a[2]]])
        cx = 0. if abs(lo[0]) < 1e-6 else mid[0]; put(each(A(W_, float), lambda mm: (A([cx, 0, mid[2]])-mm)*[1, 0, 1]), h['seg'], h['sw'], 30); T = bp.copy(); T[..., 1] = roof(T[..., 0], T[..., 2]); put(each(T, (0, way, 0)), h['seg'], h['sw'], 30)
        if h['ribs']:       # her frames, and what is run along the walls
            for z in np.arange(lo[1]+h['ribs']*.6, hi[1]-.06, h['ribs']):
                xs = [float(x) for a, b in E if (a[2]-z)*(b[2]-z) < 0 for x in [a[0]+(b[0]-a[0])*(z-a[2])/(b[2]-a[2])]]; ys = [float(y_) for a, b in E if (a[2]-z)*(b[2]-z) < 0 for y_ in [a[1]+(b[1]-a[1])*(z-a[2])/(b[2]-a[2])]]
                if not xs: continue
                x1 = max(xs); x0 = min(xs) if len(xs) > 1 else 0.; r = float(roof(x1, z)); y1 = ys[xs.index(x1)]; put(beam((x1-.001, y1-way*.03, z), (x1-.001, r, z), (-1, 0, 0), .030, .022), h['seg'], h['sw']); put(beam((x0, r+way*.001, z), (x1, r+way*.001, z), (0, way, 0), .030, .022), h['seg'], h['sw'])
                if len(xs) > 1: put(beam((x0+.001, ys[xs.index(x0)]-way*.03, z), (x0+.001, r, z), (1, 0, 0), .030, .022), h['seg'], h['sw'])
        out.done(); H.P, H.N, H.U, H.G, H.S, H.M = (np.concatenate([a, b]) for a, b in ((H.P, out.P), (H.N, out.N), (H.U, out.U), (H.G, out.G), (H.S, out.S), (H.M, out.M))); return H
    @staticmethod
    def rim(P):
        """The open edges of a patch of faces."""
        k = np.round(P, 4); E = {}
        for t, q in zip(P, k):
            for i in range(3): j = (i+1) % 3; a, b = tuple(q[i]), tuple(q[j]); e = (min(a, b), max(a, b)); E.setdefault(e, []).append((t[i], t[j]))
        return [v[0] for v in E.values() if len(v) == 1 and np.linalg.norm(v[0][0]-v[0][1]) > 1e-5]
    @staticmethod
    def edge_n(P, N, E):
        at = {tuple(np.round(p, 4)): n for t, m in zip(P, N) for p, n in zip(t, m)}; return [(a, b, at[tuple(np.round(a, 4))], at[tuple(np.round(b, 4))]) for a, b in E]
    # ---- rotors ----
    def rotor(s, name, c, axis, R, n, chord, root, rate, dirn=1, hub=(.30, .16), sweep=0., coll=.10, twist=.16, phase=0., sw='rotor', tip='rotortip', seg=None, cuff=.055, half=False, droop=.0, taper=None, flat=.12, tab=False, arm=None, tipw=.25):
        """A rotor about `axis` through c: n blades of a wing's section on their cuffs, grips and dampers on a hub. dirn 1 turns against the clock seen from where the axis points."""
        c = A(c, float); ax = unit(A(axis, float)); F = s.h if half else s.w; e = A([0, 0, 1.]) if abs(ax[2]) < .9 else A([1., 0, 0]); u = unit(e-ax*(e @ ax)); M0 = np.stack([u, ax, np.cross(u, ax)], -1)     # local x: out along the blade, y: the axis, z: across
        def blade():
            te = (R-tipw-root)/(R-root); st = A(sorted(set([0, .04, .30, .60, te, (te+1)/2, 1.]))) if s.hi else A([0, te, 1.]); T = []; C = cosp(4 if s.hi else 1); k = len(C); G = []
            for q in st:
                r = root+(R-root)*q; ch = chord*(taper(q) if taper else 1)*(.55 if q == 0 else 1); be = (coll+twist*(1-q)-twist*.3)*1.; sx = sweep*max(0, (r-(R-tipw*1.4))/(tipw*1.4))**1.3; y = -droop*((r-root)/(R-root))**2
                cl = np.concatenate([C[::-1], C[1:-1]]) if s.hi else A([1, .3, 0, .3]); sd = np.concatenate([np.ones(k), -np.ones(k-2)]) if s.hi else A([0, 1, 0, -1]); th = flat*ch*2.6*np.sqrt(np.clip(cl, 0, 1))*(1-cl)*(1 if s.hi else 1); z_ = (.27-cl)*ch-sx; yy = sd*th*.5; G.append(np.stack([np.full(len(cl), r), y+yy*math.cos(be)+z_*math.sin(be), dirn*(z_*math.cos(be)-yy*math.sin(be))], -1))
            G = A(G); w = np.concatenate([G, G[:, :1]], 1); T = sheet(w); cap = fan(G[-1].mean(0), w[-1]); return turned(np.concatenate([T, cap])), len(T)
        B, m = blade(); tipf = B[..., 0].min(1) > R-tipw-1e-5
        for i in range(n):
            a = phase+i*2*PI/n; Q = rot((0, 1, 0), a); X = lambda T: (T @ Q.T) @ M0.T+c
            for f, w_ in ((~tipf, sw), (tipf, tip)): F(X(B[f]), w_, name, 45, 4)
            if s.hi:
                F(X(tube([(hub[0]*.7, 0, 0), (root*.55, 0, 0), (root*.6, 0, 0), (root*1.12, 0, 0)], [cuff, cuff, cuff*1.35, cuff*.95], 8)), 'hub', name, 45, 7); F(X(box((hub[0]*1.02, 0, 0), (.13, cuff*3.4, cuff*2.6))), 'hub', name, tag=7)
                F(X(tube([(hub[0]*.75, cuff*.4, cuff*2.3), (root*.80, cuff*.2, cuff*1.7)], cuff*.42, 7)), 'metal', name, tag=7); F(X(tube([(hub[0]*1.0, -hub[1]*1.0, cuff*1.6), (hub[0]*1.05, -.01, cuff*2.0)], cuff*.28, 6)), 'metal', name, tag=7)
            else: F(X(box((root*.55, 0, 0), (root*1.1, cuff*1.6, cuff*1.6))), 'hub', name, tag=7)       # afar, one bar from hub to blade
        L = lambda T: T @ M0.T+c; h = hub[1]; F(L(lathe([(0, h*.75), (hub[0]*.35, h*.75), (hub[0]*.42, h*.55), (hub[0]*.80, h*.38), (hub[0]*.92, 0), (hub[0]*.80, -h*.38), (hub[0]*.42, -h*.55), (hub[0]*.42, -h), (0, -h)], (0, 0, 0), 'y', 20 if s.hi else 8)), 'hub', name, 45, 7)
        s.move(name, kind='prop', at=c.tolist(), axis=ax.tolist(), R=R, rate=rate*dirn, pair=half)
    def mastpole(s, a, b, r, sw='metal', seg='body', swash=None):
        """The mast under a rotor, with the swashplate its rods come up from."""
        s.w(tube([a, b], r, 14 if s.hi else 6), sw, seg, 60, 7)
        if s.hi and swash: h, q = swash; a = A(a, float); s.w(lathe([(q*.6, .05), (q, .035), (q, -.02), (q*.75, -.05), (r, -.06)], a+[0, h, 0], 'y', 20), 'hub', seg, 45, 7); [s.w(tube([a+[q*.9*math.sin(t), h-.24, q*.9*math.cos(t)], a+[q*.85*math.sin(t), h, q*.85*math.cos(t)]], .018, 6), 'metal', seg, tag=7) for t in (0, 2.1, 4.2)]
    # ---- legs ----
    def noseleg(s, hip, axle, r, tw, up, twin=.0, rk=.075, slide=.5, sw='leg', bar=False, brace=None, light=None, stow=True, name='gearN', hub='wheel', link=1, steer=True):
        """A nose leg on her centreline. twin: how far each wheel stands off it. bar: a catapult's launch bar. brace: (its head) the drag strut."""
        a, b = A(hip, float), A(axle, float); at = lambda t: a+(b-a)*t; k = 14 if s.hi else 6; f = lambda T, w_=sw, tag=0, q=45: s.w(T, w_, name, q, tag); L = np.linalg.norm(b-a); d = (b-a)/L; fw = unit(np.cross((1, 0, 0), d))*A([1, 1, 1]); fw = fw if fw[2] > 0 else -fw; low = 1-(r*1.0)/L if twin == 0 else .985
        f(tube([at(0), at(.05), at(slide-.05), at(slide-.05), at(slide)], [rk, rk*1.1, rk*1.1, rk*1.3, rk*1.3], k)); f(tube([at(slide), at(low)], rk*.72, k), 'chrome', 7)
        if twin: f(tube([b-[twin+tw*.4, 0, 0], b+[twin+tw*.4, 0, 0]], rk*.62, 10 if s.hi else 6)); f(tube([at(.90), b], rk*.95, k)); [s.wheel(b+[q*twin, 0, 0], r, tw, name, half=False, hub=hub) for q in (-1, 1)]
        else: f(box(at(low), (2*tw+.09, .07, .10))); [f(beam(at(low)+[q*(tw+.03), 0, 0], b+[q*(tw+.03), 0, 0], (q, 0, 0), .075, .024)) for q in (-1, 1)]; f(tube([b-[tw+.06, 0, 0], b+[tw+.06, 0, 0]], .022, 8), 'metal', 7); s.wheel(b, r, tw, name, half=False, hub=hub)
        if s.hi:
            p, q0, q1 = at(slide)+fw*link*rk, at((slide+.95)/2)+fw*link*rk*3, at(.90)+fw*link*rk*.8; f(beam(p, q0, fw+[0, .3, 0], .075, .022)); f(beam(q0, q1, fw-[0, .3, 0], .065, .020)); f(tube([q0-[.05, 0, 0], q0+[.05, 0, 0]], .014, 8), 'metal', 7)
            if steer: [f(tube([at(slide*.55)+[x*rk*1.7, 0, 0]-d*.10, at(slide*.55)+[x*rk*1.7, 0, 0]+d*.10], rk*.55, 8), 'metal', 7) for x in (-1, 1)]
            f(tube([at(.1)-fw*rk*1.2, at(slide*.9)-fw*rk*1.3, at(slide+.08)-fw*rk*2.0, at(.9)-fw*rk*.9], .008, 6), 'tyre', 6)
            for h in (light or ()): c = at(h)+fw*(rk+.06); f(lathe([(0, .02), (.055, .015), (.062, -.01), (.045, -.06), (0, -.075)], c, 'z', 12), 'metal', 7); f(lathe([(0, .026), (.050, .020)], c, 'z', 12), 'lamp', 2)
            if bar: q = at(.80)+fw*rk; e = b+fw*(r+.32)+[0, -r*.10, 0]; f(beam(q+[.05, 0, 0], e+[.015, 0, 0], (0, 1, .4), .035, .030), 'metal', 7); f(beam(q-[.05, 0, 0], e-[.015, 0, 0], (0, 1, .4), .035, .030), 'metal', 7); f(box(e, (.12, .045, .07)), 'metal', 7)
        s.move(name, kind='gear', at=a.tolist(), axis=[1, 0, 0], up=up, stow=stow, body=False)
        if brace is not None:
            h = A(brace, float); q = at(slide*.86); v = q-h; k_ = next((t for t in np.linspace(0, PI, 181) if (rot((1, 0, 0), math.copysign(t, up)) @ v)[1] > -.04), PI/2); [s.w(tube([h+[x*.10, 0, 0], q+[x*.03, 0, 0]], rk*.42, 8 if s.hi else 5), sw, name[:-1]+'B', 45) for x in (-1, 1)]; s.move(name[:-1]+'B', kind='gear', at=h.tolist(), axis=[1, 0, 0], up=math.copysign(k_, up), stow=stow, stay=True)
    # ---- what stands on her, and hangs from her ----
    def pylon(s, top, z0, z1, h, w=.10, seg='wingInR', sw='lower', rail=0., drop=None, sharp=.35, half=True):
        """A pylon under `top` (x, y): from z0 aft to z1, h deep. rail: a launcher's rail along its foot. drop: how its foot is drawn aft."""
        x, y = top; dz = .16*(z1-z0) if drop is None else drop; f = s.h if half else s.w; m = 7 if s.hi else 3; q = np.concatenate([np.linspace(0, 1, m), np.linspace(1, 0, m)[1:]]); sd = np.concatenate([np.ones(m), -np.ones(m-1)]); th = np.minimum(1, np.minimum(q/sharp, (1-q)/(sharp*.8))); th = np.sqrt(np.clip(th, 0, 1))*(1-.0*q); G = A([np.stack([x+sd*th*w/2, np.full(len(q), yy), (z1-b)-(z1-b-z0)*q], -1) for yy, b in ((y+.06, 0), (y-h*.85, dz), (y-h, dz*1.25))]); T = facing(sheet(G), lambda c: (c-A([x, 0, 0]))*[1, 0, 0]+[0, 0, 0]); f(each(T, lambda c: np.stack([c[:, 0]-x, 0*c[:, 0], np.where(np.abs(c[:, 0]-x) < w*.1, c[:, 2]-(z0+z1)/2, 0)], -1)), sw, seg, 50); f(each(fan(G[-1].mean(0), np.concatenate([G[-1], G[-1][:1]])), (0, -1, 0)), sw, seg)
        if rail and s.hi: f(box((x, y-h-.025, (z0+z1)/2-dz*.5), (w*.75, .06, rail)), sw, seg)
    def blade_aerial(s, foot, h, c, t=.018, sw='upper', seg='body', sweep=.35, half=False):
        x, y, z = foot; f = s.h if half else s.w; sg = 1 if h > 0 else -1; n = 7 if s.hi else 3; q = np.linspace(0, 1, n); th = t*np.sqrt(np.clip(q, 0, 1))*(1-q)*2.6; r = lambda k, yy, dz: [(x+a, yy, z+dz+c*k*(.5-b)) for a, b in zip(th, q)]+[(x-a, yy, z+dz+c*k*(.5-b)) for a, b in zip(th[::-1], q[::-1])][1:-1]
        G = A([r(1, y-sg*.02, 0), r(.62, y+h, -abs(h)*sweep)]); w = np.concatenate([G, G[:, :1]], 1); f(turned(np.concatenate([sheet(w), fan(G[1].mean(0), w[1])])), sw, seg, 50)
    def vane(s, a, b, r=.012, sw='metal', seg='body', half=True): (s.h if half else s.w)(tube([a, b], [r, r*.5], 6), sw, seg, 60, 7) if s.hi else 0
    def ball_turret(s, c, r, seg='body', half=False, look=(0, 0, 1), sw='metal', eyes=((0, 0, .5), (.45, .1, .24)), neck=None):
        """A sight in its ball, its windows looking `look`."""
        c = A(c, float); f = s.h if half else s.w; a = np.linspace(-PI/2, PI/2, 11 if s.hi else 5); f(lathe([(max(0, r*math.cos(t)), r*math.sin(t)) for t in a], c, 'y', 20 if s.hi else 8), sw, seg, 60, 7)
        if s.hi:
            d = unit(A(look, float)); u = unit(np.cross((0, 1, 0), d)); v = np.cross(d, u)
            for x, y, q in eyes: p = unit(d+u*x+v*y); f(facing(fan(c+p*(r*1.012), [c+p*(r*1.004)+r*q*.62*(math.cos(t)*u+math.sin(t)*v) for t in np.linspace(0, 2*PI, 13)]), p), 'lens', seg, 60, 2)
    def pane(s, B, C, how='side', lift=.012, frame=.030, n=(5, 4), half=True, sw='seal', seg='body', glass='glass'):
        """A window laid on her skin: C its corners, (z, y) up her side, (z, x) over her nose or roof ('top') or under ('low'), or (z, q) as her own rows count."""
        if how != 'q':
            def q_(z, v):
                q = np.linspace(0, 2, 241); R = B.at(np.full(241, float(z)), q); a = R[:, 1] if how == 'side' else R[:, 0]; m = q <= 2 if how == 'side' else q <= 1 if how == 'top' else q >= 1; a, q = a[m], q[m]; o = np.argsort(a, kind='stable'); return float(np.interp(v, a[o], q[o]))
            C = [(z, q_(z, v)) for z, v in C]
        C = A(C, float); n = (n[0]+2, n[1]+2) if s.hi else (3, 3); u, v = np.meshgrid(np.linspace(0, 1, n[0]+1), np.linspace(0, 1, n[1]+1), indexing='ij')
        def at(u, v, l):
            P = lambda u, v: (lambda c: B.at(c[..., 0], c[..., 1]))((1-u)[..., None]*(1-v)[..., None]*C[0]+u[..., None]*(1-v)[..., None]*C[1]+u[..., None]*v[..., None]*C[2]+(1-u)[..., None]*v[..., None]*C[3]); G = P(u, v); e = .02; N = unit(np.cross(P(u+e, v)-P(u-e, v), P(u, v+e)-P(u, v-e))+1e-12); out = np.stack([G[..., 0], G[..., 1]-B.f(G[..., 2])[..., 3], 0*G[..., 0]], -1); sg = np.sign(np.sum(N*out, -1)); return G+N*(sg[..., None]*l)
        d = [x.ravel() for x in np.meshgrid(np.linspace(.03, .97, 26), np.linspace(.03, .97, 26), indexing='ij')]; D = at(*d, 0.); Dn = at(*d, 1.)-D      # the skin behind it is let in, or it stood through the glass
        for S_ in (s.H, s.W):
            for i, P_ in enumerate(S_.P):
                if not (isinstance(S_.M[i], str) and S_.M[i] in ('fus', 'nac') or not isinstance(S_.M[i], str) and str(S_.M[i][0]) in ('fus', 'nac')): continue
                f = P_.reshape(-1, 3); near = np.where(np.all((f > D.min(0)-.04) & (f < D.max(0)+.04), 1))[0]
                if not len(near): continue
                e2 = np.sum((f[near][:, None]-D[None])**2, -1); j = e2.argmin(1); m = e2[np.arange(len(near)), j] < .042**2; f = f.copy(); f[near[m]] -= Dn[j[m]]*(.03 if s.hi else .06); S_.P[i] = f.reshape(P_.shape)
        G = at(u, v, lift); o = lambda m: np.stack([m[:, 0], m[:, 1]-B.f(m[:, 2])[:, 3], np.where(m[:, 2] > B.hi-1.6, .35, 0.)], -1); T = facing(sheet(G), o); s.glassin(T, seg, half) if glass == 'glass' else (s.h if half else s.w)(T, glass, seg, 60, 2)
        if s.hi and frame:
            w = A([np.linalg.norm(G[-1, 0]-G[0, 0])+np.linalg.norm(G[-1, -1]-G[0, -1]), np.linalg.norm(G[0, -1]-G[0, 0])+np.linalg.norm(G[-1, -1]-G[-1, 0])])/2; du, dv = frame/w; U = np.concatenate([u[:, 0], u[-1, 1:], u[::-1, -1][1:], u[0, ::-1][1:]]); V = np.concatenate([v[:, 0], v[-1, 1:], v[::-1, -1][1:], v[0, ::-1][1:]]); g = lambda a, l: at(.5+(U-.5)*(1+2*a*du), .5+(V-.5)*(1+2*a*dv), l); R = A([g(.75, 0.), g(.7, lift+.006), g(-.25, lift+.006), g(-.3, lift)]); R[..., 0] = np.maximum(R[..., 0], 0) if half else R[..., 0]; (s.h if half else s.w)(facing(sheet(R), o), sw, seg, 30)
    def glassin(s, T, seg='body', half=True): T = np.asarray(T, float); s.put(s.H if half else s.W, T, 2, seg, 'glass', 60, np.stack([-T[..., 2], -np.arctan2(np.maximum(T[..., 1]-getattr(s, 'hoodc', 0), 0), np.abs(T[..., 0])+1e-6)*.46], -1))
    def done(s):
        H, W = Plane.done(s)
        for h in (s.hatches or []) if s.hi else []: H = s.cut(h, H)
        return H, W

def huts(z, ct, cw, roof, w, m, b, k=.86):
    """A helicopter's section: ct the top of what stands on her roof and cw its half breadth; roof; w at height m; b her belly."""
    return (z, [(0, ct), (cw*.80, ct-(ct-roof)*.12), (cw, roof+(ct-roof)*.05), (max(cw*1.02, w*.92), roof-(roof-m)*.10), (w, m), (w*.985, m-(m-b)*.55), (w*k, m-(m-b)*.90), (w*k*.6, b+.004), (0, b)])
