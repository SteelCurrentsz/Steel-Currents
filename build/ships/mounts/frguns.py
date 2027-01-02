"""What the French destroyers' and cruisers' open-backed guns share: a shield of few flat plates, its face in two slopes round the gun slot, the upper corners cut, the flanks' rear edge raked; the carriage brackets, gear boxes, wheels, seats and lockers behind it as plain solids. The outside only."""
from gerturret import *
from smallguns import *
def panel(h, P, out, t=.018):
    """A flat plate off its outside outline (split in two where four corners do not lie in one plane)."""
    P = [V(p) for p in P]; n = (P[1]-P[0]).cross(P[2]-P[0]).normalized(); n = n if n.dot(V(out)) > 0 else -n
    if len(P) == 4 and abs((P[3]-P[0]).dot(n)) > .002: panel(h, P[:3], out, t); panel(h, [P[0], P[2], P[3]], out, t); return n
    h.plate(P, n, t); return n
class OpenShield:
    """zf, zb, zk, zt: heights of the foot, the break in the face, the cut corner's foot and the roof's front edge; face: (y at the foot, y at the break, y at the top); w: half widths (foot, corner's foot, roof); ya, zr: the roof's rear edge; rear: the flank's rear edge [(y, z)] from foot to corner;
    slots: their middles; sw: a slot's half width; zs: the slot's foot; notch: how far back a slot runs over the roof, or None."""
    def __init__(s, **k): s.__dict__.update(k); s.nl = V((0, s.zb-s.zf, s.face[0]-s.face[1])).normalized(); s.nu = V((0, s.zt-s.zb, s.face[1]-s.face[2])).normalized(); s.nr = V((0, s.zt-s.zr, s.face[2]-s.ya)).normalized(); s.nr = s.nr if s.nr.z > 0 else -s.nr
    def fy(s, z): a, b, c = s.face; return lerp(a, b, (z-s.zf)/(s.zb-s.zf)) if z <= s.zb else lerp(b, c, (z-s.zb)/(s.zt-s.zb))
    def hx(s, z): return lerp(s.w[0], s.w[1], (z-s.zf)/(s.zk-s.zf)) if z <= s.zk else lerp(s.w[1], s.w[2], (z-s.zk)/(s.zt-s.zk))
    def nf(s, z): return s.nl if z <= s.zb else s.nu
    def edge(s, y): return next((lerp(b, d, (a-y)/(a-c)) for (a, b), (c, d) in zip(s.rear, s.rear[1:]) if a > c and c <= y <= a), s.zf)
    def f(s, x, z, o=0): return V((x, s.fy(z), z))+s.nf(z)*o
    def side(s, q, y, z): n = V((q*(s.zk-s.zf), 0, s.w[0]-s.w[1])).normalized(); return V((q*lerp(s.w[0], s.w[1], (z-s.zf)/(s.zk-s.zf)), y, z)), n
    def roof(s, x, y): return V((x, y, lerp(s.zt, s.zr, (s.face[2]-y)/(s.face[2]-s.ya))))
    def draw(s, h, rv=.115):
        hi = not U.LOD; k = 12 if hi else 5; kk = 7 if hi else 3; r = .014; a = s.sw; sl = sorted(s.slots, reverse=True); U_ = lambda x, o=0, e=0: [s.f(x+(a+e)*math.cos(t), s.zs+a+(a+e)*math.sin(t), o) for t in [-pi*i/k for i in range(k+1)]]
        low = [s.f(s.hx(s.zf), s.zf), s.f(s.hx(s.zb), s.zb)]
        for x in sl: low += [s.f(x+a, s.zb)]+U_(x)+[s.f(x-a, s.zb)]
        low += [s.f(-s.hx(s.zb), s.zb), s.f(-s.hx(s.zf), s.zf)]; h.plate(low, s.nl, .018)
        E = [s.hx(s.zb)]+[x+e*a for x in sl for e in (1, -1)]+[-s.hx(s.zb)]
        for i in range(0, len(E), 2):
            p, q = E[i], E[i+1]; Q = [(q, s.zb), (p, s.zb)]; Q += [(s.w[1], s.zk), (s.w[2], s.zt)] if i == 0 else [(p, s.zt)]; Q += [(-s.w[2], s.zt), (-s.w[1], s.zk)] if i+2 == len(E) else [(q, s.zt)]; h.plate([s.f(x, z) for x, z in Q], s.nu, .018)
        yt = s.face[2]; R = [s.roof(s.w[2], yt), s.roof(s.w[2], s.ya), s.roof(-s.w[2], s.ya), s.roof(-s.w[2], yt)]; yn = s.notch
        if yn is not None: [R.extend([s.roof(x-a, yt), s.roof(x-a, yn), s.roof(x+a, yn), s.roof(x+a, yt)]) for x in sl[::-1]]
        h.plate(R, s.nr, .018); n = s.nr
        for x in sl: L = [s.f(x+a+.03, s.zt-.03, .003), s.f(x+a+.03, s.zb, .005)]+U_(x, .003, .03)+[s.f(x-a-.03, s.zb, .005), s.f(x-a-.03, s.zt-.03, .003)]; L = L if yn is None else [s.roof(x+a+.03, yn-.03)+n*.004, s.roof(x+a+.03, yt)+n*.004]+L+[s.roof(x-a-.03, yt)+n*.004, s.roof(x-a-.03, yn-.03)+n*.004]; h.tube(L, .013, 5 if hi else 3, closed=yn is not None)
        for q in (-1, 1):
            sd = lambda y, z: s.side(q, y, z)[0]; ns = s.side(q, 0, s.zf)[1]; P = [sd(s.fy(s.zf), s.zf), sd(s.fy(s.zb), s.zb), sd(s.fy(s.zk), s.zk)]+[sd(y, z) for y, z in s.rear[::-1]]; panel(h, P, ns); yk, zk = s.rear[-1]; C = [sd(s.fy(s.zk), s.zk), s.roof(q*s.w[2], yt), s.roof(q*s.w[2], s.ya), sd(yk, zk)]; nc = panel(h, C, (q, 0, 1))
            h.tube(P, r, kk, closed=True); h.tube(C, r, kk, closed=True); h.tube([s.f(q*s.hx(s.zb), s.zb, .002), s.f(sl[0 if q > 0 else -1]+q*(a+.03), s.zb, .002)], .008, kk)
            # the irons that stiffen it within, the lip along its foot and its raked rear edge
            e = V((-q*.02, 0, 0)); h.bar([sd(y, z)+e+Y*.02 for y, z in s.rear], (-q, 0, 0), .05, .016); [h.bar([sd(v, s.edge(v)+.05)+e, sd(v, min(s.zk, s.zk+(zk-s.zk)*.5)-.03)+e, s.roof(q*s.w[2], v)+e*1.2-Z*.03, s.roof(0 if yn is None or v < yn else q*(abs(sl[0])+a+.06), v)-Z*.045], lambda i: (-q, 0, -.3*i), .05, .030) for v in s.ribs]; h.tube([s.roof(q*s.w[2], s.ya), s.roof(0, s.ya)], r, kk)
            if hi:
                I = lambda P, d: [lerp_in(p, P, d) for p in P]; h.rivets(I(P, .05), ns, rv, .009, closed=True); h.rivets(I(C, .05), nc, rv, .009, closed=True); h.rivets([s.f(q*(s.hx(s.zf)-.05), s.zf+.05), s.f(q*(s.hx(s.zb)-.05), s.zb-.05), s.f(q*(abs(sl[0])+a+.08), s.zb-.05)], s.nl, rv, .009); h.rivets([s.f(q*(abs(sl[0])+a+.08), s.zb+.05), s.f(q*(s.hx(s.zb)-.05), s.zb+.05)], s.nu, rv, .009); h.rivets([s.f(q*(s.w[1]-.05), s.zk), s.f(q*(s.w[2]-.03), s.zt-.05), s.f(q*(abs(sl[0])+a+.08), s.zt-.05)], s.nu, rv, .009); h.rivets([s.roof(q*(s.w[2]-.05), yt-.05), s.roof(q*(s.w[2]-.05), s.ya+.05), s.roof(q*.05, s.ya+.05)], n, rv, .009)
def lerp_in(p, P, d): c = sum(P, V((0, 0, 0)))/len(P); return p+(c-p).normalized()*d*1.35
def port(h, s, x, z, w, t, lid=1):
    """A sight port in the face: its frame, the dark of it, the lid thrown up over it."""
    hi = not U.LOD; F = F_(s.f(x, z), s.nf(z), Z); M = lambda a, b, c: F @ Matrix.Translation(V((a, b, c))); h.box((w, t, .006), M(0, 0, 0), 'bore', c=0); [h.box((.03, t+.06, .028), M(e*(w/2+.012), 0, 0), c=.005 if hi else 0) for e in (-1, 1)]; [h.box((w+.05, .03, .028), M(0, e*(t/2+.012), 0), c=.005 if hi else 0) for e in (-1, 1)]
    if lid: h.box((w+.04, t*.9, .018), M(0, t/2+.03+t*.45, .012), c=.005 if hi else 0); h.lathe([(0, -w/2), (.014, -w/2), (.014, w/2), (0, w/2)], F @ V((0, t/2+.03, .028)), X, U.sg(8)); hi and [hexb(h, F @ V((i*w*.4, t/2+.03+t*.45+j*t*.33, .030)), s.nf(z), .010, .009, False) for i in (-1, 1) for j in (-1, 1)]; grab(h, M(0, t/2+.03+t*.5, .030), .14, .035, .007)
def door(h, s, q, y, z, w, t):
    """A hinged door in the flank, its clips and handle."""
    hi = not U.LOD; p, n = s.side(q, y, z); F = F_(p, n, Z); e = 1 if (F.to_3x3() @ X).y > 0 else -1; h.box((w, t, .020), F, c=.006 if hi else 0); hi and [h.lathe([(0, -.06), (.016, -.06), (.016, .06), (0, .06)], F @ V((e*(w/2+.015), v*t*.34, .016)), Z, 8) for v in (-1, 1)]; [h.box((.035, .11, .022), F @ Matrix.Translation(V((-e*(w/2-.02), v*t*.36, .018))), c=.005 if hi else 0) for v in (-1, 0, 1)]; grab(h, F @ Matrix.Translation(V((-e*w*.28, .03, .020))) @ Matrix.Rotation(pi/2, 4, 'Z'), .16, .045, .009)
def treads(h, s, q, y, z0, z1, w=.30): hi = not U.LOD; m = max(2, round((z1-z0)/.33)); [grab(h, F_(*s.side(q, y, lerp(z0, z1, i/m)), Z), w, .07, .011) for i in range(m+1)]
def carriage(h, T, xb, zf, fl, out=.22, hub=.10, glass=True):
    """The two brackets the gun hangs between, the gear cases, the layer's and trainer's wheels, telescopes and seats on either side. xb: the bracket's place; zf: its foot; fl: the floor; out: how far the stations stand off."""
    hi = not U.LOD; sg = U.sg
    for q in (-1, 1):
        p = lambda x, y, z: V((q*x, y, z)); d = T.z-zf; C = [(T.y+.38, zf), (T.y+.24, T.z-.20), (T.y+.13, T.z+.09), (T.y-.13, T.z+.09), (T.y-.24, T.z-.20), (T.y-.42, zf)]; h.plate([p(xb, a, b) for a, b in C], X*q, .035); h.bar([p(xb-.015, a, b) for a, b in C[:3]], lambda i: (0, .9, .3), .07, .012); h.bar([p(xb-.015, a, b) for a, b in C[3:]], lambda i: (0, -.9, .3), .07, .012); h.lathe([(0, -.03), (hub, -.03), (hub, .02), (hub*.75, .03), (0, .03)], V((q*xb, T.y, T.z)), X*q, sg(20)); hi and bolts(h, V((q*xb, T.y, T.z))+X*q*.020, X*q, hub*.87, 8, .008, .008)
        x = xb+out; a_, b_ = sorted((q*(x-.10), q*(x+.12))); case(h, (a_, T.y+.16, fl), (b_, T.y+.50, fl+.62), c=.02, bolted=(0, -1, 0)); h.bar([p(xb, T.y+.30, zf+.25), p(x, T.y+.32, fl+.50)], Z, .09, .08); case(h, (a_, T.y+.24, fl+.62), (b_, T.y+.44, fl+.92), c=.02, bolted=(0, -1, 0)); wheel(h, p(x, T.y+.10, fl+.42), -Y, .15, 4); wheel(h, p(xb+.07, T.y+.30, fl+.50), X*q, .13, 4)
        zs = T.z+.10; glass and (h.tube([p(x, T.y+.34, fl+.92), p(x, T.y+.36, zs)], .024, sg(10)), scope(h, p(x, T.y+.40, zs+.03), l=.36, r=.032)); pad(h, p(x+.02, T.y-.34, fl+.46), post=fl, a=.17, rest=.26)
def locker(h, q, x, y, z, w, d, t): hi = not U.LOD; a, b = sorted((q*(x-w/2), q*(x+w/2))); case(h, (a, y-d/2, z), (b, y+d/2, z+t), c=.02, bolted=(0, -1, 0)); hi and grab(h, F_((q*x, y-d/2, z+t*.6), -Y, Z), .14, .04, .008)
