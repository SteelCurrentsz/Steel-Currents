"""What the big ones need over the kit's own parts: windows let into her skin with clear glass in them,
noses that are all glass, power turrets by name, nacelles, bay doors, and no undercarriage: a heavy is only ever
seen flying. A kind's `build(p)` is her outside; its `inside(p)`, drawn with a Cabin (cabin.py), what a man walks through."""
from geom import *
from parts import Plane

def split(P, N, U, d):
    """Faces cut where `d`, a figure given at every corner, is nought. Returns the pieces and the face each came of."""
    d = d.copy(); d[np.abs(d) < 1e-6] = 0; cross = (d.max(1) > 0) & (d.min(1) < 0); oP, oN, oU, src = [P[~cross]], [N[~cross]], [U[~cross]], [np.nonzero(~cross)[0]]
    for i in np.nonzero(cross)[0]:
        for sg in (1, -1):
            poly = []
            for k in range(3):
                j = (k+1) % 3; sa, sb = d[i, k]*sg, d[i, j]*sg; Q = (P[i, k], N[i, k], U[i, k]); R = (P[i, j], N[i, j], U[i, j])
                if sa >= 0: poly.append(Q)
                if sa*sb < 0: t = sa/(sa-sb); poly.append(tuple(Q[m]+(R[m]-Q[m])*t for m in range(3)))
            for k in range(1, len(poly)-1): t = (poly[0], poly[k], poly[k+1]); oP.append(A([[v[0] for v in t]])); oN.append(unit(A([[v[1] for v in t]]))); oU.append(A([[v[2] for v in t]])); src.append(A([i]))
    return np.concatenate(oP), np.concatenate(oN), np.concatenate(oU), np.concatenate(src).astype(int)
def holds(poly, u, v):
    P = A(poly, float); Q = np.roll(P, -1, 0); c = np.zeros(np.shape(u), bool)
    for (x0, y0), (x1, y1) in zip(P, Q):
        if y0 != y1: c ^= ((y0 > v) != (y1 > v)) & (u < (x1-x0)*(v-y0)/(y1-y0)+x0)
    return c
def rim(P):
    """The open edges of a patch of faces, as pairs of (face, corner, corner)."""
    k = np.round(P, 4); E = {}
    for f, q in enumerate(k):
        for i in range(3): j = (i+1) % 3; a, b = tuple(q[i]), tuple(q[j]); E.setdefault((min(a, b), max(a, b)), []).append((f, i, j))
    return [v[0] for v in E.values() if len(v) == 1 and np.linalg.norm(P[v[0][0], v[0][1]]-P[v[0][0], v[0][2]]) > 1e-5]
AXES = dict(side=(2, 1, lambda n: n[:, 0] > .10), top=(0, 2, lambda n: n[:, 1] > .10), low=(0, 2, lambda n: n[:, 1] < -.10), front=(0, 1, lambda n: n[:, 2] > .10), back=(0, 1, lambda n: n[:, 2] < -.10))
def rounded(u0, u1, v0, v1, r=.04, n=3):
    """A rectangle with its corners taken off, as a window's are."""
    out = []
    for cu, cv, a0 in ((u1-r, v1-r, 0), (u0+r, v1-r, PI/2), (u0+r, v0+r, PI), (u1-r, v0+r, 1.5*PI)): out += [(cu+r*math.cos(a0+PI/2*i/n), cv+r*math.sin(a0+PI/2*i/n)) for i in range(n+1)]
    return out
def disc(u, v, r, n=20): return [(u+r*math.cos(2*PI*i/n), v+r*math.sin(2*PI*i/n)) for i in range(n)]

class Heavy(Plane):
    clear = True; wins = None; finn = 9
    def window(s, poly, proj='side', frame=.026, only=('fus',), thick=.011, sw='frame', glass=True, bars=(), lim=None):
        """A window in her skin under the outline `poly`: (z, y) for one in her side, (x, z) in her top or belly, (x, y) in her nose or tail.
        glass False: a hole. bars: (a, b, width) glazing bars across it. lim: (axis, least, most) skin it may take."""
        s.wins = (s.wins or [])+[dict(poly=[tuple(map(float, p)) for p in poly], proj=proj, frame=frame, only=only, thick=thick, sw=sw, glass=glass, bars=bars, lim=lim)]
    def pane(s, B, za, zb, qa, qb, **k):
        """A pane on the lines of B from za back to zb and from qa round to qb (0 her spine, 1 her side, 2 her keel), corners a little off."""
        i = 0 if (qa+qb)/2 < .42 else 2 if (qa+qb)/2 > 1.58 else 1; e = .10*min(1, abs(za-zb)); P = [(za, qa+(qb-qa)*t) for t in (0, .25, .5, .75, 1)]+[(za+(zb-za)*t, qb) for t in (.25, .5, .75, 1)]+[(zb, qb+(qa-qb)*t) for t in (.25, .5, .75, 1)]+[(zb+(za-zb)*t, qa) for t in (.25, .5, .75)]
        G = B.at(*A(P).T); s.window([(p[2], p[1]) if i == 1 else (0. if min(qa, 2-qb) <= 0 and p[0] < 1e-6 else p[0], p[2]) for p in G], ('top', 'side', 'low')[i], k.pop('frame', .022), **k)
    def cut(s, w, H):
        u, v, ok = AXES[w['proj']]; poly = w['poly']; lo, hi = A(poly).min(0), A(poly).max(0); Pu, Pv = H.P[..., u], H.P[..., v]; ch = np.isin(H.M, w['only'])
        f = ch & (H.G != 2) & ok(unit(fnorm(H.P))*(s.inward and -1 or 1)) & (Pu.max(1) > lo[0]) & (Pu.min(1) < hi[0]) & (Pv.max(1) > lo[1]) & (Pv.min(1) < hi[1])
        if w['lim']: a, b, c = w['lim']; m = H.P[..., a].mean(1); f &= (m > b) & (m < c)
        if not f.any(): return H
        p, n, q = H.P[f], H.N[f], H.U[f]; src = np.nonzero(f)[0]
        lines = list(zip(poly, poly[1:]+poly[:1]))
        for a, b in lines:
            if abs(a[0]) < 1e-6 and abs(b[0]) < 1e-6 and u == 0: continue
            L = math.hypot(b[0]-a[0], b[1]-a[1])
            if L < 1e-6: continue
            near = (p[..., u].max(1) > lo[0]-.01) & (p[..., u].min(1) < hi[0]+.01) & (p[..., v].max(1) > lo[1]-.01) & (p[..., v].min(1) < hi[1]+.01)      # only what lies about it is cut
            d = ((p[near][..., u]-a[0])*(b[1]-a[1])-(p[near][..., v]-a[1])*(b[0]-a[0]))/L; P2, N2, U2, i2 = split(p[near], n[near], q[near], d); s2 = src[near][i2]
            p, n, q, src = np.concatenate([p[~near], P2]), np.concatenate([n[~near], N2]), np.concatenate([q[~near], U2]), np.concatenate([src[~near], s2])
        m = p.mean(1); hit = holds(poly, m[:, u], m[:, v]); g = H.G[src].copy(); M = H.M[src].copy(); keep = np.ones(len(p), bool)
        if w['glass']: g[hit] = 2; M[hit] = 'none'
        else: keep = ~hit
        J = lambda x, y: np.concatenate([x[~f], y[keep]]); bp, bn, bs = p[hit], n[hit], H.S[src][hit]
        H.P, H.N, H.U, H.G, H.S, H.M = J(H.P, p), J(H.N, n), J(H.U, q), J(H.G, g), J(H.S, H.S[src]), J(H.M, M)
        if len(bp) and w['frame']:
            out = Soup(); s.edges(out, bp, bn, bs, w); out.done(); H.P, H.N, H.U, H.G, H.S, H.M = (np.concatenate([a, b]) for a, b in ((H.P, out.P), (H.N, out.N), (H.U, out.U), (H.G, out.G), (H.S, out.S), (H.M, out.M)))
        return H
    inward = False
    def edges(s, out, bp, bn, bs, w):
        """Round a window: its frame on her skin, standing proud of it and carried round behind."""
        E = [(bp[f, i], bp[f, j], bn[f, i], bn[f, j], bs[f]) for f, i, j in rim(bp) if not (abs(bp[f, i, 0]) < 1e-5 and abs(bp[f, j, 0]) < 1e-5)]
        s.loops(out, E, bp.mean((0, 1)), w['frame'], w['thick'], w['sw'])
        for a, b, wd in w['bars']: P = [A(a, float)+(A(b, float)-A(a, float))*t for t in np.linspace(0, 1, 9)]; T = ribbon(P, [unit(bn.mean((0, 1)))]*9, wd, w['thick']); out.add(T, soup_normals(T, 38), 0, bs[0], 'misc:'+w['sw'])
    def loops(s, out, E, c, wd, th, sw):
        """Edges chained into runs, and each run a flat bar bent round it, one piece."""
        k = lambda p: tuple(np.round(p, 4)); at = {}
        for i, e in enumerate(E):
            for j in (0, 1): at.setdefault(k(e[j]), []).append((i, j))
        left = set(range(len(E))); ends = [q[0] for q in at.values() if len(q) == 1]
        while left:
            st = next((q for q in ends if q[0] in left), None); i, j = st or (next(iter(left)), 0); left.discard(i); e = E[i]; pts, ns = [e[j], e[1-j]], [e[2+j], e[3-j]]; sg = e[4]
            while True:
                nx = [(a, b) for a, b in at[k(pts[-1])] if a in left]
                if not nx: break
                a, b = nx[0]; left.discard(a); e = E[a]; pts.append(e[1-b]); ns.append(e[3-b])
            P, N = [pts[0]], [ns[0]]
            for p, n in zip(pts[1:], ns[1:]):
                if np.linalg.norm(p-P[-1]) > .012: P.append(p); N.append(n)
            if len(P) < 2: continue
            closed = np.linalg.norm(A(P[0])-A(P[-1])) < .013 and len(P) > 3; P, N = A(P), A(N)
            if closed: P[-1] = P[0]; N[-1] = N[0]
            m = len(P); V = []
            for q in range(m):
                a = P[(q-1) % (m-1)] if closed else P[max(q-1, 0)]; b = P[(q+1) % (m-1)] if closed else P[min(q+1, m-1)]; d = unit(b-a); n = unit(N[q]-d*(N[q] @ d)); o = np.cross(d, n); h = wd/2; V.append([P[q]-o*h-n*th*.6, P[q]-o*h+n*th*.55, P[q]-o*h*.8+n*th, P[q]+o*h*.8+n*th, P[q]+o*h+n*th*.55, P[q]+o*h-n*th*.6, P[q]-o*h-n*th*.6])
            G = A(V); T = sheet(G); mid = G[:, :6].mean(1); cc = np.repeat((mid[:-1]+mid[1:])/2, 12, 0); T = np.where((np.sum(fnorm(T)*(T.mean(1)-cc), 1) < 0)[:, None, None], T[:, ::-1], T); out.add(T, soup_normals(T, 40), 0, sg, 'misc:'+sw)
    def done(s):
        H, W = Plane.done(s)
        for w in (s.wins or []) if s.hi else []: H = s.cut(w, H)
        if s.lod:      # afar her windows are painted dark
            pass
        for S in (H, W): f = S.G == 2; S.S[f] = [('glass_'+q[4:] if q.startswith('gun_') else 'glass') for q in S.S[f]]
        return H, W
    # ---- all glass ----
    def glazed(s, B, z0=None, z1=None, hoops=(), runs=(), r=.012, seg='body', sw='frame', q0=0., q1=2., n=34, cap=False, facet=False):
        """A nose or tail that is a greenhouse: clear panes on the lines of B, with hoops and fore-and-aft bars (q, za, zb) of their own size."""
        z0, z1 = B.lo if z0 is None else z0, B.hi if z1 is None else z1; n = n if s.hi else 10; zs = sorted(set([z0, z1]+list(z for z in B.z if z0 < z < z1)))[::-1]; k = [zs[0]]
        for a, b in zip(zs, zs[1:]): m = 1 if facet else max(1, math.ceil((a-b)/(.16 if s.hi else .8))); k += list(np.linspace(a, b, m+1)[1:])
        Z, Q = np.meshgrid(k, np.linspace(q0, q1, n), indexing='ij'); G = B.at(Z, Q); T = facing(sheet(G), lambda m: np.stack([m[:, 0], m[:, 1]-B.f(m[:, 2])[:, 3], 0*m[:, 0]], -1)); N = soup_normals(T, 8 if facet else 70); s.H.add(T, unit(N+1e-12), 2, seg, 'none' if s.hi else 'misc:pane')
        if not s.hi: return
        bar = lambda P, w=1.: s.bar(P, B, r*w, sw, seg)
        for h in hoops: z, a, b, w = (list(h)+[q0, q1, 1.][len(h)-1:]) if isinstance(h, (tuple, list)) else (h, q0, q1, 1.); m = n if facet and (a, b) == (q0, q1) else 25; bar(B.at(np.full(m, z), np.linspace(a, b, m)), w)
        for q_ in runs: q, za, zb = q_[:3]; zz = A([zb]+[z for z in B.z if zb < z < za]+[za]) if facet else np.linspace(za, zb, 11); bar(B.at(zz, np.full(len(zz), q)), q_[3] if len(q_) > 3 else 1.)
    def bar(s, P, B, r, sw='frame', seg='body'):
        """A glazing bar on the lines of a body: flat, showing inside and out."""
        P = A(P, float); c = np.stack([0*P[:, 0], B.f(P[:, 2])[:, 3], P[:, 2]], -1); n = unit((P-c)*[1, 1, .15]+1e-9)
        for i in range(len(P)): n[i] = n[i] if np.linalg.norm(n[i]) > .5 else A([0, 0, 1.])
        s.h(ribbon(P-n*r*.9, n, r*2.6, r*1.8), sw, seg, 50)
    def pod(s, z0, z1, x, y, hw, hh, sw='upper', seg='body', half=True, pw=2.2, fore=.5, blunt=2.):
        """A smooth blister from z0 aft to z1, fullest at `fore` of its length; x and y may go with z."""
        f = lambda v, z: v(z) if callable(v) else v; n = 13 if s.hi else 5; t = (1-np.cos(np.linspace(0, PI, n)))/2; w = np.where(t < 1-fore, t/(1-fore), (1-t)/fore); w = np.maximum((1-(1-w)**blunt)**.5, .03)
        s.loft([(z, f(x, z), f(y, z), hw*k, hh*k, pw) for z, k in zip(z1+(z0-z1)*(1-t[::-1]), w[::-1])], sw, seg, half=half)
    def aside(s, x, draw):
        """What `draw` makes on her centreline, whole, made x off it: on one side of her only."""
        H, W = s.H, s.W; s.H, s.W = Soup(), Soup(); draw(); a, b = s.H, s.W; s.H, s.W = H, W; o = A([x, 0, 0]); f = A([-1, 1, 1])
        if a.P: a.done(); W.add(a.P+o, a.N, a.G, a.S, a.M, a.U); W.add(a.P[:, ::-1]*f+o, a.N[:, ::-1]*f, a.G, a.S, a.M, a.U[:, ::-1])
        if b.P: b.done(); W.add(b.P+o, b.N, b.G, b.S, b.M, b.U)
    def pilot(s, at, kind='leather', seg='body', suit='suit', scale=1.):
        """The man at her stick, to the waist, as he is seen through the hood. kind: 'leather' (helmet, goggles, mask, a yellow
        waistcoat), 'jet' (hard helmet, dark visor), 'headset' (bareheaded, a headset on). `at` the middle of his head."""
        if s.lod: return
        o = A(at, float); J = lambda T: T*scale+o; pt = lambda *P: [A(q, float) for q in P]; w = lambda T, sw, a=60, tag=24: s.w(J(T), sw, seg, a, tag)
        oval = lambda c, r, k=(1, 1, 1), n=14: turned(lathe([(r*math.sin(t), -r*math.cos(t)) if 0 < t < PI else (0, -r*math.cos(t)) for t in np.linspace(0, PI, 9)], (0, 0, 0), 'y', n))*k+A(c)
        w(oval((0, -.018, .012), .088, (.84, 1.22, 1.0)), 'skin'); w(tube(pt((0, -.07, -.01), (0, -.17, -.02)), .052, 10), 'skin'); w(oval((0, -.022, .102), .015, (.8, 1.5, 1), 8), 'skin')
        if kind == 'jet':
            w(oval((0, .022, -.008), .128, (.92, 1., 1.06), 20), 'white'); T = oval((0, .012, .010), .126, (.90, .74, 1.04), 20); c = T.mean(1); w(T[(c[:, 2] > .055) & (c[:, 1] > -.045)], 'lens', 60, 21)
            w(oval((0, -.075, .092), .042, (.95, 1.15, .95), 10), 'black'); w(tube(pt((0, -.10, .12), (.05, -.20, .13), (.12, -.30, .08)), .016, 8), 'black')
        elif kind == 'leather':
            T = oval((0, .004, -.012), .102, (.90, 1.14, 1.02), 18); c = T.mean(1); w(T[~((c[:, 2] > .028) & (c[:, 1] < .048))], 'leather')
            for x in (-1, 1): w(oval((x*.092, -.02, -.005), .032, (.55, 1.15, 1), 10), 'leather'); w(facing(lathe([(0, .010), (.026, .008), (.031, -.014)], (0, 0, 0), 'z', 12), lambda m: m+[0, 0, .02])+[x*.036, .066, .076], 'dial', 60, 21)
            w(tube(pt((-.094, .05, 0), (-.06, .067, .070), (0, .067, .084), (.06, .067, .070), (.094, .05, 0)), .012, 6), 'black'); w(oval((0, -.068, .086), .040, (.95, 1.05, .8), 10), 'black'); w(tube(pt((0, -.095, .11), (.04, -.19, .12), (.11, -.29, .07)), .013, 8), 'black')
        else:
            T = oval((0, .014, -.012), .096, (.90, 1.10, 1.02), 16); c = T.mean(1); w(T[~((c[:, 2] > .02) & (c[:, 1] < .056))], 'leather'); w(tube(pt((-.094, -.01, 0), (-.07, .09, 0), (0, .118, 0), (.07, .09, 0), (.094, -.01, 0)), .009, 6), 'black'); [w(oval((x*.09, -.02, 0), .036, (.5, 1.1, 1), 10), 'black') for x in (-1, 1)]; w(tube(pt((.09, -.03, .01), (.06, -.07, .09), (.015, -.07, .108)), .005, 5), 'black')
        w(np.concatenate([tube(pt((0, -.13, -.02), (0, -.175, -.02), (0, -.215, -.02), (0, -.30, -.01), (0, -.44, 0), (0, -.60, .02)), [.055, .085, .130, .140, .128, .124], 16, True, 1.42)]), suit)
        for x in (-1, 1): w(tube(pt((x*.165, -.205, -.02), (x*.215, -.27, 0), (x*.235, -.42, .06), (x*.18, -.50, .20), (x*.08, -.50, .30)), [.050, .060, .052, .044, .034], 10), suit); w(oval((x*.06, -.495, .325), .040, (.9, .8, 1.1), 8), 'leather')
        if kind != 'headset': [w(beam((x*.085, -.18, .062), (x*.055, -.50, .150), (0, .1, 1), .040, .008), 'metal') for x in (-1, 1)]
        if kind == 'leather': [w(tube(pt((x*.055, -.165, .055), (x*.075, -.26, .125), (x*.070, -.40, .135)), [.030, .042, .034], 8), 'vest') for x in (-1, 1)]
    # ---- engines ----
    def nacelle(s, x, draw, seg='wingInR'): s.beside(x, draw)
    def merlin(s, B, seg, y, z, side=.0, n=6, step=.20, flame=False):
        """Exhausts down both flanks of an engine that is on her centreline until `beside` moves it: draw inside `beside`."""
        s.stubs(B, [z-step*i for i in range(n)], lambda q: y+0*q, seg=seg, out=side)
    # ---- guns ----
    def fifty(s, at, long=1.0, seg='gun', d=(0, 0, 1), jacket=True, r=.021):
        """A Browning .50's barrel in its cooling jacket, from `at` forward along d."""
        a, d = A(at, float), unit(A(d, float)); n = 12 if s.hi else 5; u = unit(np.cross(d, (1, 0, .01))); f = lambda T, sw='metal', tag=7: s.w(T, sw, seg, 50, tag)
        if jacket and s.hi:
            f(tube([a, a+d*.36*long, a+d*.36*long, a+d*.375*long], [r*1.35, r*1.35, r*1.5, r*1.5], n))
            for i in range(5):
                for j in range(3): an = 2*PI*(j+.5*(i % 2))/3+.5; e = u*math.cos(an)+np.cross(d, u)*math.sin(an); c = a+d*(.05+.062*i)*long+e*r*1.36; s.w(facing(fan(c, [c+.009*(math.cos(t)*d+math.sin(t)*np.cross(e, d)) for t in np.linspace(0, 2*PI, 9)]), e), None, seg, tag=22)
        f(tube([a, a+d*(long-.05), a+d*(long-.05), a+d*long], [r*.78, r*.62, r*.95, r*.95], n)); m = a+d*(long+.001)
        if s.hi: s.w(facing(fan(m, [m+r*.55*(math.cos(t)*u+math.sin(t)*np.cross(d, u)) for t in np.linspace(0, 2*PI, 9)]), d), None, seg, tag=22)
    def mg(s, at, seg, d=-1, kind='mg15', x=0.):
        """A German gunner's hand-held gun about its trunnion, pointing along z by d: 'mg15' with its saddle drum, 'mg81z' a pair with belts, 'mgff' the short cannon."""
        c = A(at, float)+[x, 0, 0]; B_ = lambda q, z, sz, sw='gunmetal': s.w(box(c+[q[0], q[1], d*z], sz, .1), sw, seg, tag=7); n = 12 if s.hi else 5; T = lambda P, r: s.w(tube([c+[a, b, d*z] for a, b, z in P], r, n), 'metal', seg, 50, 7)
        for u in ((-.045, .045) if kind == 'mg81z' else (0,)):
            r, L = ((.030, 1.0) if kind == 'mgff' else (.017, .80)); B_((u, 0), -.16, (.058, .085, .46)); T([(u, 0, .05), (u, 0, .55*L), (u, 0, .55*L), (u, 0, L)], [r, r, r*.55, r*.5])
            if s.hi and kind != 'mgff': [T([(u, 0, z), (u, 0, z+.012)], r*1.25) for z in np.arange(.10, .52*L, .055)]
        if not s.hi: return
        if kind == 'mg15': [s.w(lathe([(0, .036), (.062, .034), (.068, .02), (.068, -.02), (.062, -.034), (0, -.036)], (0, 0, 0), 'x', 16)*[1, 1, 1]+c+[sx*.062, .045, -d*.12], 'gunmetal', seg, 50) for sx in (1, -1)]
        if kind == 'mgff': s.w(lathe([(0, .055), (.125, .052), (.13, .04), (.13, -.04), (.125, -.052), (0, -.055)], (0, 0, 0), 'y', 22)+c+[0, .105, -d*.10], 'gunmetal', seg, 50)
        B_((0, -.075), -.34, (.028, .11, .04)); B_((0, .02), -.42, (.05, .05, .08)); T([(0, .045, .30), (0, .085, .30)], .005); T([(.03*math.cos(t), .115+.03*math.sin(t), .30) for t in np.linspace(0, 2*PI, 13)], .003); T([(0, .045, -.20), (0, .10, -.20)], .005)
    def turret(s, name, at, home=0., muzzle=1.2, man=None):
        """Names a power turret: what is drawn on the piece gun_<name> turns and lifts about `at`. home: the way it lies, 0 ahead, pi astern.
        man: how her gunner sits at it, his hips from `at` (y, z ahead), scale and pose, and `fixed` if he does not turn with it; None: nobody seen."""
        s.move('gun_'+name, kind='turret', at=list(at), level=True, home=home, muzzle=muzzle, man=man)
        s.moves['glass_'+name] = dict(kind='tglass', at=list(at), level=True)
    def dome(s, name, at, prof, n=36, bars=(), rings=(), sw='frame', r=.010, sq=(1., 1.), base=None):
        """A turret's glass: a profile [(radius, height)] turned about its upright axis, squashed by sq, with bars at the bearings given and rings at heights."""
        c = A(at, float); P = A(prof, float); seg = 'gun_'+name; k = n if s.hi else 10; T = lathe([tuple(q) for q in P], (0, 0, 0), 'y', k)*[sq[0], 1, sq[1]]+c; s.put(s.W, T, 2, seg, 'none' if s.hi else 'misc:pane', 70)
        if not s.hi: return
        R = lambda h: np.interp(h, *zip(*sorted((b, a) for a, b in P))); pt = lambda a, rad, h: c+A([rad*math.sin(a)*sq[0], h, rad*math.cos(a)*sq[1]])
        for h in rings: s.w(tube([pt(a, R(h)+.003, h) for a in np.linspace(0, 2*PI, 41)], r, 6, False), sw, seg, 70)
        for a in bars: s.w(tube([pt(a, q[0]+.003, q[1]) for q in P], r, 6, False), sw, seg, 70)
    # ---- her bay ----
    def bombdoors(s, B, z0, z1, x, open=1.45): s.move('bayR', kind='door', pair=True, at=[x, float(B.low((z0+z1)/2, x)), (z0+z1)/2], axis=[0, 0, 1], open=open, level=True); s.meta['bay'] = dict(z0=z0, z1=z1, x=x)
    def well_(s, B, z0, z1, x, roof, tag=20, walls=True, step=.45):
        """Her bay as it is seen from below with the doors open: walls, roof, frames and the girder the stick hangs off."""
        if s.lod: return
        zz = np.linspace(z0, z1, max(4, int((z1-z0)/.4))); lo = A([(x, float(B.low(z, x)), z) for z in zz]); g = lambda T, a=30, tg=tag: s.h(T, None, 'bayWell', a, tg)
        g(facing(sheet(A([lo, lo*[1, 0, 1]+[0, roof, 0]])), (-1, 0, 0))); g(facing(sheet(A([[(0, roof, z) for z in zz], [(x, roof, z) for z in zz]])), (0, -1, 0)))
        for z, d in ((z0, 1), (z1, -1)): C = A([(q, float(B.low(z, q)), z) for q in np.linspace(0, x, 6)]); g(facing(sheet(A([C, C*[1, 0, 1]+[0, roof, 0]])), (0, 0, d)))
        for z in np.arange(z0+step*.6, z1-.1, step): y = float(B.low(z, x)); g(beam((x-.001, y+.02, z), (x-.001, roof, z), (-1, 0, 0), .045, .030), 38, 21); g(beam((0, roof-.001, z), (x, roof-.001, z), (0, -1, 0), .045, .035), 38, 21)
        for a in (.33, .66): g(tube([(x-.05, roof-(roof-float(B.low(z, x)))*a, z) for z in zz], .012, 6), 38, 21)
