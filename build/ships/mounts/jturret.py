"""The Imperial Navy's big turrets: a house of flat plates, each with a lean of its own, any number of them down a side, the roof falling to the front from a crease and a little to the rear behind it; its
rangefinder's ends, the iron brows over the gun ports, sights, rails and ladders. The outside only: what is behind a plate is a plain solid."""
from cruiserkit import *
class Facets(Walls):
    """foot: the starboard corners on the ground (x, y), face to rear; inn: how far each plate between them leans in by the roof, then the back; roof: (YT, ZT) the face's head, (YB, H) the crease, HR the
    roof's height over the rear foot."""
    def __init__(s, foot, inn, roof, HR, H0=.12):
        (YT, ZT), (YB, H) = roof; s.H0, s.H, s.YT, s.ZT, s.YB, s.YR, s.HR = H0, H, YT, ZT, YB, foot[-1][1], HR; s.YF = foot[0][1]; G = [V((*p, H0)) for p in foot]; s.up = V((0, YT-s.YF, ZT-H0)).normalized(); s.nf = V((0, s.up.z, -s.up.y)); s.slant = math.hypot(YT-s.YF, ZT-H0)
        face = plane(G[0], s.nf); s.L = [lean(a, b, i, H-H0) for a, b, i in zip(G, G[1:], inn)]; s.fs, s.rs = s.L[0], s.L[-1]; s.rf = plane((0, YT, ZT), V((0, H-ZT, YT-YB))); m = (H-HR)/(YB-s.YR); s.m = m; s.ra = plane((0, YB, H), V((0, -m, 1))); s.back = plane(G[-1], V((0, -(H-H0), inn[-1])))
        T = [meet(face, s.L[0], s.rf)]; s.brk = None
        for i in range(len(s.L)):
            e = s.L[i+1] if i+1 < len(s.L) else s.back; t = meet(s.L[i], e, s.rf); t = t if t.y > YB else meet(s.L[i], e, s.ra)
            if T[-1].y > YB+1e-6 and t.y <= YB: s.brk = i; s.p = meet(s.L[i], s.rf, s.ra)
            T.append(t)
        s.G, s.T = G, T; s.P = dict(F=G[0], f=T[0], k=T[1], r=T[-1], R=G[-1], p=s.p); s.plan = [(p.x, p.y) for p in G]+[(-p.x, p.y) for p in reversed(G)]
    def solid(s, h, ports, chamfer=.04, depth=.20):
        n = len(s.G); one = s.G+s.T+[s.p]; VS = one+[V((-p.x, p.y, p.z)) for p in one]; k = len(one); pi_ = 2*n; FS = [(0, k, k+n, n)]; up = []
        for i in range(n): up.append(n+i); i == s.brk and up.append(pi_)
        a = up.index(pi_)
        for o in (0, k):
            for i in range(n-1): FS.append(tuple(o+j for j in ((i, i+1, n+i+1, pi_, n+i) if i == s.brk else (i, i+1, n+i+1, n+i))))
        FS += [(n-1, 2*n-1, k+2*n-1, k+n-1), tuple(up[:a+1])+tuple(k+j for j in reversed(up[:a+1])), tuple(up[a:])+tuple(k+j for j in reversed(up[a:])), tuple(range(n))+tuple(k+j for j in reversed(range(n)))]
        house(h, VS, FS, chamfer, [(0, s.M(x), o) for x, o in ports], depth=depth)
    def side(s, w, q, y, z):
        n, d = getattr(s, w) if isinstance(w, str) else s.L[w]; x = (d-n.y*y-n.z*z)/n.x; return V((q*x, y, z)), V((q*n.x, n.y, n.z))
    def which(s, y): return next((i for i in range(len(s.L)) if s.G[i+1].y <= y), len(s.L)-1)
    def top(s, x, y): return V((x, y, lerp(s.H, s.ZT, (y-s.YB)/(s.YT-s.YB)) if y > s.YB else s.H+(y-s.YB)*s.m))
    def roofn(s, y): n = (s.rf if y > s.YB else s.ra)[0]; return n
    def edge(s, q, i=0.0):
        L = list(s.T); L.insert(s.brk+1, s.p); c = V((0, (s.YT+s.YR)/2, 0)); O = []
        def nr(a, b): d = V((b.x-a.x, b.y-a.y, 0)).normalized(); n = V((-d.y, d.x, 0)); return n if n.dot(V((c.x-a.x, c.y-a.y, 0))) > 0 else -n
        for m, p in enumerate(L):
            n = nr(L[m-1], p) if m else nr(L[0], L[1]); u = nr(p, L[m+1]) if m < len(L)-1 else V((0, 1, 0)); u = V((0, -1, 0)) if m == 0 else u; o = (n+u)*(i/max(.3, 1+n.dot(u))); w = s.top(p.x+o.x, p.y+o.y); O.append(V((q*w.x, w.y, w.z)))
        return O
def joints(h, W, q, hi, rows=(.10, .20)):
    """The plates' corners down the side: a dark joint, a row of rivet heads on either side; along the roof's edge two rows more."""
    n = len(W.G)
    for i in range(n):
        for j, o in ((i-1, i-1), (i, i+1)):
            if not 0 <= j < len(W.L): continue
            a, b, oth = W.G[i], W.T[i], W.G[o]; nn = W.L[j][0]; t = (b-a).normalized(); d = (oth-a); d = (d-t*d.dot(t)).normalized(); F = lambda p: V((q*p.x, p.y, p.z)); N = V((q*nn.x, nn.y, nn.z)); z = lambda e, lo: [F((a+d*e)+t*((v-(a+d*e).z)/t.z)) for v in (lo, b.z-.08)]
            seam(h, *z(.30, W.H0+.06), N, .012); hi and [h.rivets(z(e, W.H0+.12), N, .30, .026) for e in rows]
    if hi:
        for i in (.13, .25): E = W.edge(q, i); [h.rivets([a+(b-a).normalized()*.1, b-(b-a).normalized()*.1], W.roofn((a.y+b.y)/2), .17, .018) for a, b in zip(E, E[1:]) if (b-a).length > .4]
    E = W.edge(q, .33); [seam(h, a, b, W.roofn((a.y+b.y)/2), .010) for a, b in zip(E, E[1:]) if (b-a).length > .2]
def seams(h, W, ys, hi):
    for y in ys:
        E = W.edge(1, .33); x = max(abs(a.x+(b.x-a.x)*(y-a.y)/(b.y-a.y)) for a, b in zip(E, E[1:]) if min(a.y, b.y) <= y <= max(a.y, b.y)); n = W.roofn(y-.01); seam(h, W.top(-x, y), W.top(x, y), n, .011)
        if hi: [h.rivets([W.top(-x+.1, y+e), W.top(x-.1, y+e)], n, .21, .018) for e in (-.10, .10)]
def rsec(x, yc, zc, a, b, r, k):
    """A rounded oblong across x: half depth a, half height b."""
    return [V((x, yc+cy+r*math.cos(t), zc+cz+r*math.sin(t))) for cy, cz, t0 in ((a-r, b-r, 0), (-a+r, b-r, pi/2), (-a+r, -b+r, pi), (a-r, -b+r, 1.5*pi)) for t in [t0+pi/2*i/k for i in range(k+1)]]
def loft(h, R, mat='paint', caps=True):
    m = len(R[0]); h.add([p for r in R for p in r], [(j*m+i, j*m+(i+1) % m, j*m+m+(i+1) % m, j*m+m+i) for j in range(len(R)-1) for i in range(m)]+([tuple(range(m))[::-1], tuple((len(R)-1)*m+i for i in range(m))] if caps else []), mat)
def earbox(h, q, yc, zc, S, r=.28, flange=None, win=(.95, .70)):
    """An end of the big rangefinder: a long round-cornered trunk drawn in toward its end, studded cap, hooded window ahead. S: [(x, half depth, half height)]."""
    hi = not U.LOD; k = 5 if hi else 2; loft(h, [rsec(q*x, yc, zc, a, b, min(r, a*.9, b*.9), k) for x, a, b in S]+[rsec(q*(S[-1][0]+.05), yc, zc, S[-1][1]-.06, S[-1][2]-.06, r*.8, k)]); x1, a1, b1 = S[-1]
    if hi: [hexb(h, p, X*q, .018, .016, False) for p in resample(rsec(q*(x1+.05), yc, zc, a1-.14, b1-.14, r*.6, 3), .24, closed=True)]; [h.tube(rsec(q*x, yc, zc, lerp(S[0][1], a1, (x-S[0][0])/(x1-S[0][0]))+.01, lerp(S[0][2], b1, (x-S[0][0])/(x1-S[0][0]))+.01, r, 3), .022, 5, closed=True) for x in (S[0][0]+(x1-S[0][0])*.45,)]
    if flange: x, a, b = flange; loft(h, [rsec(q*(x+d), yc, zc, a, b, r*1.1, k) for d in (-.3, .07)]); hi and [hexb(h, p, X*q, .019, .018, False) for p in resample(rsec(q*(x+.07), yc, zc, a-.06, b-.06, r, 3), .26, closed=True)]
    w, t = win; c = V((q*(x1-w*.62), yc+a1*.985, zc+.02)); G = F_(c, Y, Z); h.box((w, t, .09), G, c=.02 if hi else 0); h.box((w*.78, t*.70, .012), G @ Matrix.Translation(V((0, 0, .09))), 'glass'); h.box((w+.10, .05, .24), G @ Matrix.Translation(V((0, t/2+.03, 0))), c=.01 if hi else 0); hi and [hexb(h, G @ V((i*w*.45, j*t*.43, .09)), Y, .012, .010, False) for i in (-1, -.33, .33, 1) for j in (-1, 1)]
def brow(h, W, x, w, v, d=.30, holes=4):
    """The bent iron shield standing over a gun port at the roof's edge, holed like a colander."""
    hi = not U.LOD; n, u = W.nf, W.up; o = W.face(x, v); k = 9 if hi else 4; A = [lerp(.12*pi, .88*pi, i/k) for i in range(k+1)]; P = [o+X*w*math.cos(a)+u*w*.55*math.sin(a) for a in A]; h.bar(P, lambda i: u, .02, .02) if False else None
    vs = [p+n*e+u*(.10*(e > 0)) for e in (-.03, d) for p in P]+[p+n*e+u*(.10*(e > 0)+.022) for e in (-.03, d) for p in P]; m = k+1; h.add(vs, [f for i in range(k) for f in ((2*m+i, 2*m+i+1, 3*m+i+1, 3*m+i), (i+1, i, m+i, m+i+1), (m+i, 3*m+i, 3*m+i+1, m+i+1), (i, i+1, 2*m+i+1, 2*m+i))]+[(0, 2*m, 3*m, m), (k, m+k, 3*m+k, 2*m+k)], 'dark')
    if hi: [h.lathe([(0, .0), (.045, .0), (.045, .004), (0, .004)], (P[i]+P[i+1])/2+n*d*e+u*(.10*e+.026), ((P[i]+P[i+1])/2-o+u*.3).normalized(), 10, 'bore') for i in range(1, k-1) for e in (.33, .72)]
def dome(h, p, r=.30, ht=.34, look=Y):
    """A sight's low round hood on the roof, its slit ahead, a lip round its foot."""
    hi = not U.LOD; p = V(p); h.lathe([(r*1.22, -.04), (r*1.22, .03), (r*1.05, .045), (r, ht*.55), (r*.90, ht*.82), (r*.62, ht*.97), (0, ht)], p, Z, U.sg(28)); hi and bolts(h, p+Z*.03, Z, r*1.13, 10, .013, .011); d = V(look); h.box((r*1.05, ht*.34, .05), F_(p+d*(r-.045)+Z*ht*.50, d, Z), c=.01 if hi else 0); h.box((r*.85, ht*.18, .006), F_(p+d*(r+.006)+Z*ht*.50, d, Z), 'glass')
def rope(h, P, ht=.82, step=1.05, wires=2):
    """Thin stanchions round the roof with wire between."""
    hi = not U.LOD; Q = [V(p) for p in P]; R = resample(Q, step); [h.lathe([(.05, 0), (.05, .03), (.018, .05), (.014, ht), (.024, ht+.012), (0, ht+.03)], p, Z, 7 if hi else 4, 'rail') for p in R]; [h.tube([p+Z*(ht*(j+1)/wires-.01) for p in Q], .0085, 4 if hi else 3, 'rail') for j in range(wires)]
def bags(c, g, W, S, GX, B, seed, mat='canvas'):
    """The white canvas round the gun roots."""
    w, h0, h1, out, ln, s0, r0, s1, r1 = B; T0 = V(S['trunnion'])
    for i, x in enumerate(GX): bag(c, W.M(x), w, h0, h1, out, ln, seed=i+seed, mat=mat); o = T0+X*x; sock(g, o, s0, r0, s1, r1, seed=i+seed, mat=mat); collar(g, o, s1+.03, r1-.035)
def finish(S, base, h, c, g, GX, prof, bore, hoops, band):
    T0 = V(S['trunnion']); L = S['muzzle']; n = {3: 'LCR', 2: 'LR'}.get(len(GX)) or ['0%d' % (i+1) for i in range(len(GX))]; bars = [gun('Barrel_Recoil_'+n[i], T0+X*x, prof, bore, hoops=hoops, band=band) for i, x in enumerate(GX)]; return dict(apart=1, fold=1, parts=[base, h, c, g]+bars, spec=S, trunnion=T0, muzzles=[T0+V((x, L, 0)) for x in GX], soot=(L*.92, L-.05))
def start(S): return not U.LOD, V(S['trunnion']), Part('Base_Static'), Part('Housing_Static'), Part('BlastBag'), Part('Elev_Group', V(S['trunnion']))
