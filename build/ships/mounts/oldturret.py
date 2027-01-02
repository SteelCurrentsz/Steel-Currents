"""The earlier American 14-inch turrets: the front of each flank one curved plate that stands on the round barbette and leans in to a straight roof edge, the back
of it upright, a flat face laid well back, the roof arched across. Ports open, with the toggles for the canvas round them. The outside only."""
from flatturret import *
def stad(w, h0, h1, k, r=.15):
    """A port: round at the top, straight down the sides to a foot with small round corners."""
    b = h0-w; n = max(2, k//8); m = k-2*n; P = [(w*math.cos(a), h1+w*math.sin(a)) for a in [pi*i/(m-1) for i in range(m)]]
    return P+[(-w+r-r*math.cos(a), b+r-r*math.sin(a)) for a in [pi/2*i/(n-1) for i in range(n)]]+[(w-r+r*math.sin(a), b+r-r*math.cos(a)) for a in [pi/2*i/(n-1) for i in range(n)]]
PORT = stad
class Hull:
    """F, M, E, R: the foot, (x, y): face corner, widest place, where the curved plate ends, back corner. f, e, r: the roof's edge over F, E and R. zf, zr: how high that edge is ahead and
    behind; crown: how far the roof rises over it in the middle; tip: how far the back stands out there."""
    H0 = .12
    def __init__(s, F, M, E, R, f, e, r, zf, zr, crown, tip=0):
        s.F, s.M, s.E, s.R, s.f, s.e, s.r, s.zf, s.zr, s.crown, s.tip = F, M, E, R, f, e, r, zf, zr, crown, tip; s.YF, s.YT, s.YR = F[1], f[1], r[1]; H0 = s.H0
        s.up = V((0, s.YT-s.YF, zf-H0)).normalized(); s.nf = V((0, s.up.z, -s.up.y)); s.slant = math.hypot(s.YT-s.YF, zf-H0)
        c = [2*M[i]-.5*(F[i]+E[i]) for i in (0, 1)]; s.foot = lambda t: tuple((1-t)**2*F[i]+2*t*(1-t)*c[i]+t*t*E[i] for i in (0, 1)); s.head = lambda t: (lerp(f[0], e[0], t), lerp(f[1], e[1], t))
        N = 16; s.plan = [s.foot(i/N) for i in range(N+1)]+[R]; s.plan = s.plan+[(-x, y) for x, y in reversed(s.plan)]
    def ze(s, y): return lerp(s.zf, s.zr, max(0, min(1, (s.YT-y)/(s.YT-s.YR))))
    def w(s, y):
        a, b = (s.f, s.e) if y > s.e[1] else (s.e, s.r); return lerp(a[0], b[0], (a[1]-y)/(a[1]-b[1]))
    cr = staticmethod(lambda u: 1-u*u)     # the roof's curve across; a house with a flat roof and sloping edges puts its own here
    def top(s, x, y): return V((x, y, s.ze(y)+s.crown*s.cr(x/s.w(y))))
    def ntop(s, x, y): return V((2*s.crown*x/s.w(y)**2, 0, 1)).normalized()
    def face(s, x, v): return V((x, s.YF, s.H0))+s.up*v
    M_ = Walls.M
    def skin(s, q, t, v):
        """The flank at t (0 face corner, 1 the joint, 2 back corner) and v of the way up; its facing."""
        def P(t, v):
            a, b = (s.foot(t), s.head(t)) if t <= 1 else tuple((lerp(c[0], d[0], t-1), lerp(c[1], d[1], t-1)) for c, d in ((s.E, s.R), (s.e, s.r))); return V((q*lerp(a[0], b[0], v), lerp(a[1], b[1], v), lerp(s.H0, s.ze(b[1]), v)))
        d = .004; t0, t1 = (max(0, t-d), min(1, t+d)) if t <= 1 else (max(1.0001, t-d), min(2, t+d)); n = (P(t1, v)-P(t0, v)).cross(P(t, min(1, v+d))-P(t, max(0, v-d))).normalized(); return P(t, v), (n if n.x*q > 0 else -n)
    def frame(s, q, t, v): p, n = s.skin(q, t, v); return F_(p, n, (Z-n*n.z).normalized())
    def solid(s, h, ports, depth=.20):
        n = 14 if not U.LOD else 5; B = [V((*s.foot(i/n), s.H0)) for i in range(n+1)]+[V((*s.R, s.H0))]; T = [V((*s.head(i/n), s.ze(s.head(i/n)[1]))) for i in range(n+1)]+[V((*s.r, s.ze(s.r[1])))]; m = len(B); mir = lambda p: V((-p.x, p.y, p.z))
        VS = B+T+[mir(p) for p in B+T]; o = 2*m; bt, tp = list(range(m)), list(range(m, 2*m)); FS = [(0, o, o+m, m)]
        for i in range(m-1): FS += [(i, i+1, m+i+1, m+i), (o+i, o+i+1, o+m+i+1, o+m+i)]
        if s.tip: a = len(VS); VS += [V((0, s.R[1]-s.tip, s.H0)), V((0, s.r[1]-s.tip, s.ze(s.r[1])))]; FS += [(m-1, 2*m-1, a+1, a), (a, a+1, o+2*m-1, o+m-1)]; mb, mt = [a], [a+1]
        else: FS.append((m-1, 2*m-1, o+2*m-1, o+m-1)); mb = mt = []
        FS += [tuple(tp+mt+[o+m+i for i in range(m)][::-1]), tuple(bt+mb+[o+i for i in range(m)][::-1])]; house(h, VS, FS, .035, [(0, Walls.M(s, x), q) for x, q in ports], depth=depth)
        k = 20 if not U.LOD else 8; ys = [None]+([lerp(s.YT, s.e[1], i/4) for i in range(1, 4)]+[s.e[1]]+[lerp(s.e[1], s.YR, i/4) for i in range(1, 5)] if not U.LOD else [s.e[1], s.YR]); vs = []; sl = (s.YF-s.YT)/(s.zf-s.H0)
        for y in ys:
            for i in range(k+1):
                u = -1+2*i/k; yy = s.YT if y is None else y; x = u*s.w(yy); z = s.ze(yy)+s.crown*s.cr(u); tipd = s.tip*(1-abs(u)) if y == ys[-1] else 0; vs.append(V((x, yy-(z-s.zf)*sl if y is None else yy-tipd, z)))
            yy = s.YT if y is None else y; vs += [V((s.w(yy), yy, s.ze(yy)-.03)), V((0, yy-(s.tip if y == ys[-1] else 0), s.ze(yy)-.03)), V((-s.w(yy), yy, s.ze(yy)-.03))]
        r = k+4; h.add(vs, [(a*r+i, a*r+(i+1) % r, a*r+r+(i+1) % r, a*r+r+i) for a in range(len(ys)-1) for i in range(r)]+[tuple(range(r))[::-1], tuple((len(ys)-1)*r+i for i in range(r))])
def dress(h, W, S, GX, port, arm_at, roof, rungs=True, sights=(), rafts=(), lines=True):
    """Joints, rivets, rungs, rails, the rangefinder's ends, what stands on the roof, the door and louvres behind."""
    hi = not U.LOD; PW, P0, P1 = port; up = lambda q, t, a=.03, b=.97, off=0: [W.skin(q, t, v)[0]+W.skin(q, t, v)[1]*off for v in (a, .25, .5, .75, b)]
    for q in (-1, 1):
        # the strap down the corner of the face, the one over the joint of the two side plates, rivets in both
        a, b = W.skin(q, 0, .06)[0], W.skin(q, 0, .985)[0]; x = V((-q, 0, 0)); h.bar([a+x*.13, b+x*.13], W.nf, .24, .016); n0 = W.skin(q, .004, .5)[1]; d = (W.skin(q, .05, .5)[0]-W.skin(q, 0, .5)[0]).normalized(); t_ = (b-a).normalized(); d = (d-t_*d.dot(t_)).normalized(); h.bar([a+d*.13, b+d*.13], n0, .24, .016)
        if hi: h.rivets([a+x*.13+W.nf*.016+t_*.12, b+x*.13+W.nf*.016-t_*.12], W.nf, .26, .024); h.rivets([a+d*.13+n0*.016+t_*.12, b+d*.13+n0*.016-t_*.12], n0, .26, .024)
        J = up(q, 1.0); nj = (W.skin(q, .99, .5)[1]+W.skin(q, 1.01, .5)[1]).normalized(); h.bar([p+nj*.004 for p in J], nj, .22, .018)
        if hi:
            tj = (J[-1]-J[0]).normalized(); s_ = nj.cross(tj); [h.rivets([J[0]+s_*e*.07+nj*.020+tj*.1, J[-1]+s_*e*.07+nj*.020-tj*.1], nj, .22, .019) for e in (-1, 1)]
            for t in (.5,): L = up(q, t); seam(h, L[0], L[-1], W.skin(q, t, .5)[1], .010); [h.rivets([W.skin(q, t+e, v)[0] for v in (.05, .5, .95)], W.skin(q, t, .5)[1], .28, .022) for e in (-.022, .022)]
            h.rivets([W.skin(q, t, .955)[0] for t in [.03+.06*i for i in range(16)]], W.skin(q, .5, .9)[1], .24, .019); h.rivets([W.skin(q, 1.04+.06*i, .955)[0] for i in range(16)], W.skin(q, 1.5, .9)[1], .24, .019)
        P = [W.skin(q, 1.10, v)[0] for v in (.10, .97)]; steps(h, P[0], P[1], W.skin(q, 1.10, .5)[1], w=.36)
        y, z, out = arm_at; v = (z-W.H0)/(W.ze(y)-W.H0); t = 1+(W.E[1]-y)/(W.E[1]-W.R[1]); armo(h, W, q, t, v, out)
        for t, v in sights: sight(h, W.frame(q, t, v), .60, .50, .40, q)
        for t, v in rafts: floatr(h, W.frame(q, t, v), 1.95, 1.02, .17)
        E = [V((q*(W.w(y)-.16), y, W.top(W.w(y)-.16, y).z)) for y in (W.YT-.35, W.e[1], W.YR+.35)]; lines and stanchions(h, E, hi)
        L = [W.skin(q, t, .86)[0]+W.skin(q, t, .86)[1]*.10 for t in [.14+.08*i for i in range(10)]]; h.tube(L if hi else L[::3], .018, 7 if hi else 3, 'rail'); hi and [h.tube([p-W.skin(q, .14+.16*i, .86)[1]*.11, p], .013, 5, 'rail') for i, p in enumerate(L[::2])]
        for x, y in roof['hatches']: hatch(h, W.top(q*x, y), .78, .78, W.ntop(q*x, y))
        for x, y, r, t in roof['scopes']: (x or q > 0) and periscope(h, W.top(q*x, y), r, t)
        for x, y, r, t in roof['vents']: (x or q > 0) and cowl(h, W.top(q*x, y), r, t)
        for x, y in roof['eyes']: eye(h, W.top(q*x, y), W.ntop(q*x, y), Y)
        nb = V((q*W.tip, -W.R[0], 0)).normalized() if W.tip else -Y; yb = lambda x: W.YR-W.tip*(1-abs(x)/W.R[0]); louvres(h, V((q*1.75, yb(1.75), 1.55)), nb, .95, .62); hi and h.rivets([V((q*(W.R[0]-.16), yb(W.R[0]-.16), .3)), V((q*(W.r[0]-.16), yb(W.r[0]-.16), W.zr-.1))], nb, .28, .024)
        W.tip and q > 0 and backdoor(h, yb(.62), .62, 1.14, nb)
    W.tip or backdoor(h, W.YR, 0, 1.14)
    for y in roof['seams']:
        m = 16; P = [W.top(-W.w(y)*.97+2*W.w(y)*.97*i/m, y) for i in range(m+1)]; [h.bar([p+Z*.002 for p in P], Z, .012, .006, 'dark')]
        if hi: [h.rivets([p+Y*e for p in P], Z, .20, .017) for e in (-.09, .09)]
    booth(h, W.top(0, roof['booth']), ht=.36)
    # round each port its rim and the toggles the canvas is laced to
    for x in GX:
        O = [W.face(x, 0)+X*a+W.up*b for a, b in stad(PW+.045, P0, P1, 30 if hi else 12)]; h.tube([p+W.nf*.008 for p in O], .030, 6 if hi else 3, closed=True)
        if hi:
            for p in resample([W.face(x, 0)+X*a+W.up*b for a, b in stad(PW+.13, P0, P1, 30)], .25, closed=True):
                if all(abs(p.x-g) > PW+.06 or g == x for g in GX): h.tube([p-W.nf*.004, p+W.nf*.055], .012, 5); h.tube([p+W.nf*.058-W.up*.035, p+W.nf*.058+W.up*.035], .012, 5)
    x = W.F[0]-.2; h.box((2*x, .14, .05), F_(W.face(0, .02), -Z, Y), c=.01 if hi else 0)
def stanchions(h, P, hi, ht=.92):
    """A lifeline on thin posts along the roof's edge."""
    Q = resample(P, 1.25); [h.tube([p-Z*.01, p+Z*ht], .016, 6 if hi else 3, 'rail') for p in Q]; [h.tube([p+Z*k for p in Q], .009, 4 if hi else 3, 'rail') for k in ((.46, ht-.02) if hi else (ht-.02,))]; hi and [h.lathe([(0, 0), (.045, 0), (.045, .02), (.02, .05), (0, .05)], p, Z, 10) for p in Q]
def armo(h, W, q, t, v, out, r=.235, head=(.56, .58, .54)):
    """The rangefinder's end on these: the same tube and squared head out of the upright plate."""
    class Seat: side = staticmethod(lambda w, q_, y, z: W.skin(q_, t, v)); frame = staticmethod(lambda w, q_, y, z: W.frame(q_, t, v))
    p, _ = W.skin(q, t, v); arm(h, Seat, q, p.y, p.z, out, r, head, .80)
def throat(c, W, x, port, deep=.75):
    """What is seen past the gun in an open port: a black pocket with a back to it, nothing more."""
    PW, P0, P1 = port; n = W.nf; O = [W.face(x, 0)+X*p+W.up*q for p, q in stad(PW-.004, P0, P1, 28 if not U.LOD else 12)]; m = len(O); mid = W.face(x, (P0+P1)/2); k = lambda p, f, d: mid+(p-mid)*f+Y*-d
    j0 = [p-n*.195 for p in O]; R = [j0, [k(p, .97, .34)-Z*.05 for p in O], [k(p, .96, deep) for p in O], [k(p, 1.0, deep+.02) for p in O], [p-n*.17+(p-mid)*.004 for p in O]]; vs = [p for r in R for p in r]     # a cup with a wall, so each face of it knows its side
    c.add(vs, [(j*m+i, j*m+(i+1) % m, (j+1) % 5*m+(i+1) % m, (j+1) % 5*m+i) for j in (0, 1, 3, 4) for i in range(m)]+[tuple(2*m+i for i in range(m)), tuple(3*m+i for i in range(m))], 'bore')
def sleeve(g, o, s0, s1, r):
    """The plain round slide the gun runs back into, seen just inside the port."""
    g.lathe([(0, s0), (r, s0), (r, s1-.03), (r-.03, s1), (0, s1)], o, Y, U.sg(40), 'gun')
def turret(S, W, GX, port, prof, hoops, band, canvas, seed=51, **kw):
    hi = not U.LOD; T0 = V(S['trunnion']); base = Part('Base_Static'); h = Part('Housing_Static'); c = Part('BlastBag'); g = Part('Elev_Group', T0); bars = []; ring(base, 4.35); W.solid(h, [(x, stad(*port, 32 if hi else 14)) for x in GX]); dress(h, W, S, GX, port, **kw)
    for i, x in enumerate(GX):
        o = T0+X*x
        if canvas: w, h0, h1, out, ln, s0, r0, s1, r1 = canvas; bag(c, Walls.M(W, x), w, h0, h1, out, ln, seed=i+seed); sock(g, o, s0, r0, s1, r1, seed=i+seed); collar(g, o, s1+.03, r1-.035)
        else: throat(c, W, x, port); sleeve(g, o, .05, .62, prof[2][0]+.045)
        bars.append(gun('Barrel_Recoil_'+('LCR' if len(GX) == 3 else 'LR')[i], o, prof, .1778, hoops=hoops, band=band))
    return dict(apart=1, fold=1, parts=[base, h, c, g]+bars, spec=S, trunnion=T0, muzzles=[T0+V((x, S['muzzle'], 0)) for x in GX], soot=(S['muzzle']-1.2, S['muzzle']-.05))
