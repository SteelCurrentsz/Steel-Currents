"""The American turrets made of flat plates that all lean in: a lozenge on the ground, widest over the middle, its face laid well back, the roof falling
a little to the front. One set of walls solved from its outline; what hangs on them off the photographs each script names. The outside only."""
from bigturret import *
def plane(p, n): n = V(n).normalized(); return n, n.dot(V(p))
def meet(a, b, c):
    """Where three planes cross."""
    (n1, d1), (n2, d2), (n3, d3) = a, b, c; return (n2.cross(n3)*d1+n3.cross(n1)*d2+n1.cross(n2)*d3)/n1.dot(n2.cross(n3))
def lean(a, b, inn, H):
    """The plate that stands on a-b and leans `inn` toward the middle by height H."""
    a, b = V(a), V(b); d = (b-a).normalized(); q = V((-d.y, d.x, 0)); q = q if q.dot(-(a+b)/2) > 0 else -q; n = d.cross(q*inn+Z*H).normalized(); return plane(a, n if n.dot(q) < 0 else -n)
class Walls:
    """fore, mid, aft: (x, y) of its three corners on the ground, starboard; df, dr: how far the fore and after plates lean in; roof: (YT, ZT) the face's head, (YB, H) where the
    roof goes level; tip: how far the back comes to a point."""
    def __init__(s, fore, mid, aft, df, dr, roof, H0=.12, tip=0, under=None):
        (YT, ZT), (YB, H) = roof; s.H0, s.H, s.YT, s.ZT, s.YB, s.YR, s.tip, s.under = H0, H, YT, ZT, YB, aft[1], tip, under; g = lambda p: V((*p, H0)); F, K, R = g(fore), g(mid), g(aft); s.YF = fore[1]
        s.up = V((0, YT-s.YF, ZT-H0)).normalized(); s.nf = V((0, s.up.z, -s.up.y)); s.slant = math.hypot(YT-s.YF, ZT-H0); face = plane(F, s.nf); s.fs, s.rs = lean(F, K, df, H-H0), lean(K, R, dr, H-H0)
        s.ra = (Z, H); s.rf = plane((0, YT, ZT), V((0, H-ZT, YT-YB))); back = plane(R, V((tip, -aft[0], 0)) if tip else -Y); s.back = back
        f, k, p, r = meet(face, s.fs, s.rf), meet(s.fs, s.rs, s.rf), meet(s.rs, s.rf, s.ra), meet(s.rs, back, s.ra); R1 = meet(s.rs, back, (Z, H0+under[1])) if under else R; s.P = dict(F=F, K=K, R=R1, f=f, k=k, p=p, r=r); s.U = meet(s.rs, plane((0, under[0], 0), Y), (Z, H0)) if under else None; s.plan = [(fore[0], fore[1]), mid, aft, (-aft[0], aft[1]), (-mid[0], mid[1]), (-fore[0], fore[1])]
    def solid(s, h, ports, chamfer=.04, depth=.20):
        """ports: [(x, outline)], the outline measured along and up the face."""
        N = list(s.P); VS = [s.P[n] for n in N]+[V((-s.P[n].x, s.P[n].y, s.P[n].z)) for n in N]; i = {n: N.index(n) for n in N}; j = {n: i[n]+len(N) for n in N}; rf = [i['r'], j['r']]; fl = [i['R'], j['R']]; bk = [(i['R'], i['r'], j['r'], j['R'])]
        ku = [], []; mid = []; lo = [i['R'], j['R']]
        if s.under: u = len(VS); VS += [s.U, V((-s.U.x, s.U.y, s.U.z))]; ku = [u], [u+1]
        if s.tip: a = len(VS); VS += [V((0, s.cen(s.P['R'].z), s.P['R'].z)), V((0, s.cen(s.H), s.H))]; bk = [(i['R'], i['r'], a+1, a), (a, a+1, j['r'], j['R'])]; rf = [i['r'], a+1, j['r']]; lo = [i['R'], a, j['R']]
        fl = [[i['F'], i['K'], *(ku[0] or lo[:1]), *([] if s.under else lo[1:-1]), *(ku[1] or lo[-1:]), j['K'], j['F']]]+([[*ku[0], *lo, *ku[1]]] if s.under else [])
        FS = [(i['F'], j['F'], j['f'], i['f'])]+[tuple(m[c] for c in 'FKkf') for m in (i, j)]+[(m['K'], *e, m['R'], m['r'], m['p'], m['k']) for m, e in ((i, ku[0]), (j, ku[1]))]+bk+[(i['f'], i['k'], i['p'], j['p'], j['k'], j['f']), (i['p'], *rf, j['p'])]+[tuple(f) for f in fl]
        house(h, VS, FS, chamfer, [(0, s.M(x), o) for x, o in ports], depth=depth)
    def cen(s, z): n, d = s.back; return (d-n.z*z)/n.y
    def face(s, x, v): return V((x, s.YF, s.H0))+s.up*v
    def M(s, x): u, n, o = s.up, s.nf, s.face(x, 0); return Matrix(((1, 0, 0, o.x), (0, u.y, n.y, o.y), (0, u.z, n.z, o.z), (0, 0, 0, 1)))
    def side(s, w, q, y, z):
        """The point on the fore ('fs') or after ('rs') plate at y and z, and how that plate faces. q: which side."""
        n, d = getattr(s, w); x = (d-n.y*y-n.z*z)/n.x; return V((q*x, y, z)), V((q*n.x, n.y, n.z))
    def frame(s, w, q, y, z): p, n = s.side(w, q, y, z); t = (Z-n*n.z).normalized(); return F_(p, n, t)
    def top(s, x, y): return V((x, y, s.H if y <= s.YB else lerp(s.H, s.ZT, (y-s.YB)/(s.YT-s.YB))))
    def edge(s, q, i=0.0):
        """The roof's edge, face corner to back corner, drawn in by i."""
        P = s.P; L = [P['f'], P['k'], P['p'], P['r']]; c = V((0, (P['f'].y+P['r'].y)/2, 0)); O = []
        ins = lambda a, b: (lambda d: V((-d.y, d.x, 0)) if V((-d.y, d.x, 0)).dot(c-a) > 0 else V((d.y, -d.x, 0)))((V((b.x-a.x, b.y-a.y, 0))).normalized())
        for m, p in enumerate(L):
            if m == 0: n = ins(L[0], L[1]); u = V((0, -1, 0)); 
            elif m == 1: n, u = ins(L[0], L[1]), ins(L[1], L[2])
            elif m == 2: n = u = ins(L[1], L[2])
            else: n, u = ins(L[2], L[3]), V((0, 1, 0))
            den = 1+n.dot(u); o = (n+u)*(i/den) if den > .05 else n*i; x, y = p.x+o.x, p.y+o.y; w = s.top(x, y); O.append(V((q*w.x, w.y, w.z)))
        return O
def straps(h, W, q, hi):
    """The joints of the plates, the rows of rivet heads beside them."""
    P = {k: V((q*v.x, v.y, v.z)) for k, v in W.P.items()}; nf, nr = V((q*W.fs[0].x, W.fs[0].y, W.fs[0].z)), V((q*W.rs[0].x, W.rs[0].y, W.rs[0].z))
    zc = lambda p, t, z: p+t*((z-p.z)/t.z); lo, up = W.H0+.06, lambda b: b.z-.06
    for a, b, n, o in ((P['F'], P['f'], nf, P['K']), (P['K'], P['k'], nf, P['F']), (P['K'], P['k'], nr, P['R']), (P['R'], P['r'], nr, P['K'])):
        t = (b-a).normalized(); d = (o-a); d = (d-t*d.dot(t)).normalized(); cl = lambda e, m=0: [zc(a+d*e, t, lo+m), zc(a+d*e, t, up(b))]; A, B = cl(.30); seam(h, A, B, n, .011)
        if hi: h.rivets(cl(.10, .05), n, .30, .026); h.rivets(cl(.20, .20), n, .30, .026)
    if hi:
        for i, st in ((.13, .17), (.24, .17)):
            E = W.edge(q, i); [h.rivets([a+(b-a).normalized()*.1, b-(b-a).normalized()*.1], n, st, .017) for a, b, n in ((E[0], E[1], W.rf[0]), (E[1], E[2], W.rf[0]), (E[2], E[3], Z)) if (b-a).length > .4]
    E = W.edge(q, .31); [seam(h, a, b, n, .010) for a, b, n in ((E[0], E[1], W.rf[0]), (E[1], E[2], W.rf[0]), (E[2], E[3], Z)) if (b-a).length > .2]
def across(h, W, ys, hi):
    """The seams athwart the roof, a row of rivets either side."""
    for y in ys:
        x = max(abs(a.x+(b.x-a.x)*(y-a.y)/(b.y-a.y)) for a, b in zip(W.edge(1, .33), W.edge(1, .33)[1:]) if min(a.y, b.y) <= y <= max(a.y, b.y)); n = Z if y <= W.YB else W.rf[0]; seam(h, W.top(-x, y), W.top(x, y), n, .010)
        if hi: [h.rivets([W.top(-x+.1, y+e), W.top(x-.1, y+e)], n, .19, .016) for e in (-.09, .09)]
def toprail(h, W, q, i=.42, ht=.17, upto=.97):
    """The rod on short posts that runs round the roof a foot in from the edge."""
    E = W.edge(q, i); E[0] = E[0].lerp(E[1], .05); E[-1] = E[-2].lerp(E[-1], upto); jackstay(h, E, Z, .62, ht, .013)
def floatr(h, F, w=2.15, t=1.12, r=.19):
    """A Carley float lashed to the wall: the fat ring, its lashings and grab line, the slatted floor on its netting, the two brackets it sits in."""
    hi = not U.LOD; k = 7 if hi else 3; a, b = w/2-r, t/2-r; c = b*.96; z = r+.07
    O = [F @ V((e*(a-c)+c*math.cos(p), c*math.sin(p), z)) for e, p0 in ((1, -pi/2), (-1, pi/2)) for p in [p0+pi*i/k for i in range(k+1)]]; h.tube(O, r, 12 if hi else 6, 'canvas', closed=True); n = F.to_3x3() @ Z
    if hi:
        Q = resample(O, .30, closed=True); m = len(Q); C = F @ V((0, 0, z))
        for i, p in enumerate(Q):
            t_ = (Q[(i+1) % m]-Q[i-1]).normalized(); u = t_.cross(n); h.tube([p+(u*math.cos(g)+n*math.sin(g))*(r+.006) for g in [2*pi*j/10 for j in range(10)]], .011, 4, 'dark', closed=True)
        G = []
        for i, p in enumerate(Q): u = (Q[(i+1) % m]-Q[i-1]).normalized().cross(n); u = u if u.dot(p-C) > 0 else -u; nx = Q[(i+1) % m]; G += [p+(u*.75+n*.66)*(r+.012), (p+nx)/2+(u*.80+n*.3)*(r+.03)-F.to_3x3() @ Y*.03]
        h.tube(G, .009, 4, 'dark', closed=True)
    L = a-.02; m = 4 if hi else 3
    for i in range(m): y = lerp(-c+r+.10, c-r-.10, i/(m-1)); h.box((2*(L-.10-abs(y)*.25), .095, .028), F @ Matrix.Translation(V((0, y, z-.06))), 'wood', c=.006 if hi else 0)
    hi and [h.box((.07, 2*c-r*1.5, .030), F @ Matrix.Translation(V((x, 0, z-.095))), 'wood', c=.005) for x in (-.42, 0, .42)]
    for x in (-w*.24, w*.24):
        h.bar([F @ V((x, -t/2-.16, -.01)), F @ V((x, -t/2-.05, .02)), F @ V((x, -t/2-.035, z*1.1)), F @ V((x, -t/2+.06, 2*r+.10))], F.to_3x3() @ X, .016, .085); h.bar([F @ V((x, t/2+.14, -.01)), F @ V((x, t/2+.03, .05)), F @ V((x, t/2+.02, z)), F @ V((x, t/2-.16, 2*r+.09))], F.to_3x3() @ X, .012, .05, 'dark')
def arm(h, W, q, y, z, out=1.75, r=.30, head=(.62, .74, .70), fl=1.02):
    """The rangefinder's end: a stout tube out of the after plate through a bolted square flange, then its squared head with the window looking ahead."""
    hi = not U.LOD; p, n = W.side('rs', q, y, z); F = W.frame('rs', q, y, z); h.box((fl, fl, .07), F, c=.02 if hi else 0); hi and [hexb(h, F @ V((a*(fl/2-.07), b*(fl/2-.07), .07)), n, .024, .022, False) for a in (-1, -.33, .33, 1) for b in (-1, -.33, .33, 1) if max(abs(a), abs(b)) == 1]
    ax = X*q; o = V((0, y, z)); x0 = abs(p.x)-.4; x1 = abs(p.x)+out; h.lathe([(0, x0), (r+.08, x0), (r+.08, x0+.62), (r+.03, x0+.66), (r, x0+.70), (r, x1-.12), (r+.05, x1-.10), (r+.05, x1), (0, x1)], o, ax, U.sg(36)); a, b, c = head
    G = F_((q*(x1+a/2-.02), y+.02, z), Y, Z); M = G @ Matrix.Translation(V((0, 0, -b/2))); h.box((a, c, b), M, c=.05 if hi else .03)
    h.box((a*.78, c*.60, .030), G @ Matrix.Translation(V((0, 0, b/2))), c=.008 if hi else 0); h.box((a*.60, c*.42, .010), G @ Matrix.Translation(V((0, 0, b/2+.028))), 'glass'); hi and [hexb(h, G @ V((a*.35*i, c*.26*j, b/2+.030)), Y, .012, .011, False) for i in (-1, 1) for j in (-1, 0, 1)]
    h.box((a*.86, .16, .03), G @ Matrix.Translation(V((0, c*.36, b/2+.06))), c=0); C = F_((q*(x1+a-.02), y+.02, z), ax, Z); h.lathe([(0, 0), (.25, 0), (.25, .035), (.20, .05), (0, .05)], C.translation, ax, U.sg(28)); hi and bolts(h, C.translation+ax*.035, ax, .225, 10, .012, .010)
    h.plate([V((q*(x0+.5), y-.014, z-.55)), V((q*(x1-.05), y-.014, z-r+.02)), V((q*(x0+.5), y-.014, z-r+.02))], Y, .028)
def hood(h, W, q, w, y, z, L=1.0, r=.27):
    """A sight's hood: half a round barrel let into the plate, open and square cut ahead, run out to nothing behind."""
    hi = not U.LOD; k = 12 if hi else 6; p, n = W.side(w, q, y, z); F = W.frame(w, q, y, z); u = F.to_3x3() @ X; u = u if u.y > 0 else -u; v = F.to_3x3() @ Y; vs = []
    R = [(L/2, r, .16), (L/2, r-.05, .16), (L/2-.20, r-.05, .15), (L/2, r, .16)] ; A = [pi*i/k for i in range(k+1)]
    ring = lambda s, r_, d: [p+u*s+v*(r_*math.cos(a))+n*(d+r_*math.sin(a)) for a in A]+[p+u*s-v*r_-n*.03, p+u*s+v*r_-n*.03]
    a, b, c = ring(L/2, r, .14), ring(-L/2, r*.92, -.20), ring(L/2, r-.045, .14); d = ring(L/2-.16, r-.045, .14); m = len(a); vs = d+c+a+b; h.add(vs, [(j*m+i, j*m+(i+1) % m, j*m+m+(i+1) % m, j*m+m+i) for j in range(3) for i in range(m)]+[tuple(range(m))]); g = ring(L/2-.155, r-.05, .14); h.add(g, [tuple(range(m))], 'glass')
def laced(g, o, s0, s1, r, turns=7, mat='bloomer'):
    """The canvas wrapped on round the gun and laced with a rope that winds along it."""
    hi = not U.LOD; k = 40 if hi else 16; m = 9 if hi else 3; vs = []; rnd = random.Random(int(o.x*10)); ph = [rnd.uniform(0, 6.28) for _ in range(3)]
    for j in range(m):
        t = j/(m-1); y = lerp(s0, s1, t)
        for i in range(k): a = 2*pi*i/k; e = .007*math.sin(7*a+ph[0]+5*t)+.005*math.sin(11*a+ph[1]-8*t); vs.append(o+V(((r+e)*math.cos(a), y, (r+e)*math.sin(a))))
    g.add(vs, [(j*k+i, j*k+(i+1) % k, j*k+k+(i+1) % k, j*k+k+i) for j in range(m-1) for i in range(k)]+[tuple(range(k))[::-1], tuple((m-1)*k+i for i in range(k))], mat)
    if hi: n = turns*22; g.tube([o+V(((r+.014)*math.cos(2*pi*turns*i/n), lerp(s0+.05, s1-.05, i/n), (r+.014)*math.sin(2*pi*turns*i/n))) for i in range(n+1)], .013, 5, 'dark')
    for s in (s0+.03, s1-.03): g.lathe([(r-.01, s-.03), (r+.022, s-.03), (r+.022, s+.03), (r-.01, s+.03)], o, Y, U.sg(44), 'dark')
def backdoor(h, yr, x=0, z=1.35, n=None):
    """The door in the back: its frame, its leaf on two hinges, the clips round it."""
    hi = not U.LOD; n = V(n or (0, -1, 0)).normalized(); D = F_((x, yr, z), n, Z); h.box((.86, 1.72, .05), D, c=.03 if hi else 0); h.box((.72, 1.56, .04), D @ Matrix.Translation(V((0, 0, .045))), c=.02 if hi else 0)
    if hi: [h.lathe([(0, -.08), (.03, -.08), (.03, .08), (0, .08)], D @ V((-.44, y, .06)), Z, 9) for y in (-.55, .55)]; [grab(h, D @ Matrix.Translation(V((.24, y, .085))), .2, .06, .011) for y in (-.35, .35)]; [hexb(h, D @ V((sx*.395, y, .05)), n, .015, .014, False) for sx in (-1, 1) for y in (-.7, -.35, 0, .35, .7)]
def louvres(h, p, n, w=1.0, t=.70):
    hi = not U.LOD; G = F_(p, n, Z); h.box((w, t, .045), G, c=.01 if hi else 0); m = 6 if hi else 2; [h.box((w-.14, .07, .012), G @ Matrix.Translation(V((0, y, .05))) @ Matrix.Rotation(.5, 4, 'X'), 'dark') for y in ([lerp(-t/2+.09, t/2-.09, i/(m-1)) for i in range(m)])]
def booth(h, p, w=.98, l=1.02, ht=.40):
    """The officer's low hood on the roof, glazed ahead and to the sides."""
    hi = not U.LOD; p = V(p); B = F_(p, Z, Y); h.box((w, l, .07), B, c=.02 if hi else 0); h.box((w-.12, l-.12, ht), B, c=.07 if hi else .04); h.box((.56, .13, .012), F_(p+Y*(l/2-.059)+Z*ht*.68, Y, Z), 'glass'); [h.box((.40, .11, .012), F_(p+X*q*(w/2-.059)+Z*ht*.68, X*q, Z), 'glass') for q in (-1, 1)]
