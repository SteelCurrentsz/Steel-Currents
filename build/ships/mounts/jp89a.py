"""12.7 cm/40 Type 89 twin, model A1, on its open mounting, as the Nagato, Fuso, Ise, Kongo and Takao classes and the carriers had it: off five photographs of ones left ashore (from her port bow on a coral island, from her starboard bow with the breech cover on, from the port quarter with the guns up, one at Balikpapan close to from ahead, one at Roi in 1964).
The layers' cab stands out to port on its bracket, rounded over, two lights in its face; the motor house to starboard in three tiers; the bent fender between them; over each gun its two round-nosed cylinders. The guns 68 cm apart, the trunnions 2.2 m up. The outside only: breeches are plain solids."""
from jphouse import *
from rnopen import tray
from jpha import arc
GX = (-.34, .34); L = 3.85; T0 = V((0, .30, 2.20)); BORE = .0635; DK = .20
def PROF(L): return [(.10, .30), (.150, .30), (.150, .62), (.160, .63), (.158, 1.00), (.143, 1.86), (.135, 1.875), (.101, L-.26), (.100, L-.19), (.112, L-.10), (.113, L-.03), (.106, L)]
def spec(cover): return dict(name='12.7 cm/40 Type 89 twin, model A1'+(', breech cover' if cover else ''), category='Dual-purpose', caliber_mm=127, bore_length_m=5.284, barrel_count=2, spacing=.34, trunnion=tuple(T0), muzzle=L, recoil=.45, elev=(-8, 90), traverse=(-180, 180),
            view=1.55, centre=(0, .75, 1.85), ortho=13, side=(0, .7, 1.7), hero=(4.9, 5.9, 3.6), hero2=(-5.0, 5.9, 3.0), rear=(3.6, -6.0, 4.0), show=8, check_elev=True, clear_r=0, gap=.004, mz=1.7)
SPEC = spec(False)
def sub(P, a, b):
    """The stretch of the line P between lengths a and b along it."""
    P = [V((0, *p)) for p in P]; s = [0]
    for p, q in zip(P, P[1:]): s.append(s[-1]+(q-p).length)
    at = lambda t: next((P[i].lerp(P[i+1], (t-s[i])/(s[i+1]-s[i])) for i in range(len(P)-1) if t <= s[i+1]+1e-9), P[-1]); b = min(b, s[-1]); return [(p.y, p.z) for p in [at(a)]+[P[i] for i in range(len(P)) if a+1e-6 < s[i] < b-1e-6]+[at(b)]]
def shell(h, P, x0, x1, t=.02, mat='paint'):
    """A bent plate: the line P (y, z), drawn from x0 to x1, t thick on its left hand going along it."""
    n = len(P); N = []
    for i in range(n): a = P[max(i-1, 0)]; b = P[min(i+1, n-1)]; d = V((0, b[0]-a[0], b[1]-a[1])).normalized(); N.append((-d.z, d.y))
    Q = [(p[0]+m[0]*t, p[1]+m[1]*t) for p, m in zip(P, N)]; vs = [V((x, *p)) for x in (x0, x1) for p in P+Q]; k = 2*n; f = []
    for i in range(n-1): f += [(i, i+1, k+i+1, k+i), (n+i, k+n+i, k+n+i+1, n+i+1), (i, n+i, n+i+1, i+1), (k+i, k+i+1, k+n+i+1, k+n+i)]
    h.add(vs, f+[(0, k, k+n, n), (n-1, 2*n-1, k+2*n-1, k+n-1)], mat)
def on(P, x, s, flip=1):
    """A frame on the bent plate, its z out of it, s along."""
    a, b = sub(P, max(s-.02, 0), s+.02)[0], sub(P, max(s-.02, 0), s+.02)[-1]; d = V((0, b[0]-a[0], b[1]-a[1])).normalized(); p = V((x, (a[0]+b[0])/2, (a[1]+b[1])/2)); return F_(p, V((0, d.z, -d.y))*flip, d)
def build(cover=False):
    S = spec(cover); hi, _t, base, h, c, g = start(S); sg = U.sg; h.dome = base.dome = 4; kk = 7 if hi else 3; cb = .02 if hi else 0; M = lambda x, y, z: T0+V((x, y, z)); q9 = 9 if hi else 4
    base.lathe([(.4, 0), (1.45, 0), (1.45, .09), (1.42, .10), (.4, .10)], (0, 0, 0), Z, sg(96)); h.lathe([(0, .11), (1.42, .11), (1.44, .12), (1.44, .185), (1.42, DK), (0, DK)], (0, 0, 0), Z, sg(96)); hi and bolts(h, (0, 0, DK+.001), Z, 1.37, 40, .012, .010)
    # the fender between the guns' cheeks, its hatch to starboard, the irons up its port edge, the two guide rails over its brow
    FP = [(.96, DK), (.945, .50), (.905, .82), (.84, 1.10), (.75, 1.34), (.655, 1.51), (.59, 1.575)]; FP = [(p.y, p.z) for p in spline([V((0, *p)) for p in FP], 3 if hi else 1)]; x0, x1 = -.60, .60; ln = sum(math.dist(a, b) for a, b in zip(FP, FP[1:]))
    shell(h, sub(FP, 0, .45), x0, x1); shell(h, sub(FP, .45, 1.13), x0, -.02); shell(h, sub(FP, .45, 1.13), .50, x1); shell(h, sub(FP, 1.13, ln), x0, x1)
    h.box((.56, .70, .020), on(FP, .24, .79), c=cb); [h.bar([on(FP, .24, .79) @ V((a, b, .019)), on(FP, .24, .79) @ V((-a, -b, .019))], on(FP, .24, .79).to_3x3() @ Z, .032, .014) for a, b in ((.24, .31), (.24, -.31))]; hi and [h.lathe([(0, -.05), (.016, -.05), (.016, .05), (0, .05)], on(FP, e, .79+b) @ V((0, 0, .02)), Z, 8) for e in (-.05, .53) for b in (-.25, .25)]
    for s in (.18, .42, .66, .90, 1.14, 1.38): grabs(h, on(FP, -.44, s), 1, .24, .06)
    for x in (-.22, .06): h.bar([on(FP, x, s) @ V((0, 0, -.004)) for s in [lerp(1.16, ln-.02, i/6) for i in range(7)]], X, .018, .045) if False else h.bar([on(FP, x, s) @ V((0, 0, 0)) for s in [lerp(1.16, ln-.02, i/6) for i in range(7)]], lambda i, x=x: on(FP, x, lerp(1.16, ln-.02, i/6)).to_3x3() @ Z, .030, .040)
    hi and [h.rivets([on(FP, x, s) @ V((0, 0, 0)) for s in [lerp(.05, ln-.05, i/14) for i in range(15)]], lambda p: V((0, .8, .6)) if p.z > 1.5 else Y, .11, .010) for x in (-.575, .575)]
    F = on(FP, .50, 1.33); h.box((.13, .09, .05), F, c=cb)
    # her cheeks: a curved horn to each trunnion, standing on the carriage's side plates
    for q in (-1, 1):
        a = q*.605; P = [(-.50, DK), (-.47, 1.20), (-.34, 1.50), (-.10, 1.68), (.08, 1.80), (.15, 1.98), (.165, 2.22), (.22, 2.33), (.30, 2.36), (.38, 2.33), (.435, 2.22), (.44, 2.08), (.48, 1.88), (.56, 1.66), (.655, 1.52), (.76, 1.34), (.85, 1.10), (.915, .82), (.955, .50), (.97, DK)]; h.plate([V((a+q*.045, *p)) for p in P], X*q, .045); hi and h.tube([V((a+q*.045, *p)) for p in P[1:13]], .010, 6)
        h.lathe([(0, 0), (.115, 0), (.115, .035), (.08, .050), (.08, .085), (.055, .10), (0, .10)], V((a+q*.045, T0.y, T0.z)) if q > 0 else V((a+q*.045, T0.y, T0.z)), X*q, sg(28)) if q > 0 else h.lathe([(0, 0), (.115, 0), (.115, .010), (0, .010)], V((a+q*.045, T0.y, T0.z)), X*q, sg(28)); q > 0 and hi and bolts(h, V((a+.082, T0.y, T0.z)), X, .10, 8, .011, .010)
    h.plate([V((x, -.46, z)) for x, z in ((-.58, DK), (.58, DK), (.58, .95), (.34, .80), (-.34, .80), (-.58, .95))], -Y, .02); h.box((1.10, .80, .18), F_(V((0, .05, DK)), Z, Y), c=cb); [h.lathe([(0, 0), (.10, 0), (.10, .08), (.06, .11), (0, .11)], V((x, .22, DK+.18)), Z, sg(20)) for x in (-.3, .3)]
    # starboard: the motor house, three tiers, each a little smaller below, its top rolled over, two ventilators on it
    bx0, bx1 = .665, 1.52; top = [(.60, 1.08), (.605, 1.22)]+[(.10+.505*math.cos(t), 1.22+.50*math.sin(t)) for t in [lerp(.18, pi/2, i/q9) for i in range(q9+1)]]+[(-.05, 1.715), (-.22, 1.64), (-.30, 1.48), (-.30, 1.08)]; n = len(top); w_ = bx1-bx0
    h.add([V((x, *p)) for x in (bx0, bx1) for p in top], [(i, n+i, n+(i+1) % n, (i+1) % n) for i in range(n)]+[tuple(range(n)), tuple(range(2*n-1, n-1, -1))])
    for (z0, z1, a, b) in ((.60, 1.08, .030, 0), (.12, .60, .075, .035)): vs = [V((x, y, z)) for z, e in ((z0, a), (z1, b)) for x, y in ((bx0, -.30+e), (bx1-e, -.30+e), (bx1-e, .60-e), (bx0, .60-e))]; h.add(vs, [(0, 3, 2, 1), (4, 5, 6, 7)]+[(i, (i+1) % 4, 4+(i+1) % 4, 4+i) for i in range(4)])
    for z, e in ((1.08, .006), (.60, .034)): P = [V((bx0, .60-e+.008, z)), V((bx1-e+.008, .60-e+.008, z)), V((bx1-e+.008, -.30+e-.008, z)), V((bx0, -.30+e-.008, z))]; h.tube(P, .018, kk); hi and h.rivets([p-Z*.035 for p in P[:3]], lambda p: Y if p.y > .5 else X, .09, .008)
    xm = bx0+.46; [grabs(h, F_(V((xm, y, z)), Y, Z), 1, .26, .065) for y, z in ((.600, 1.18), (.595, .94), (.585, .74), (.560, .46), (.540, .26))]; [grabs(h, F_(V((xm, .10+.505*math.cos(t), 1.22+.50*math.sin(t))), V((0, math.cos(t), math.sin(t))), V((0, -math.sin(t), math.cos(t)))), 1, .26, .065) for t in (.55, 1.05)]
    for x, y in ((.92, -.02), (1.24, -.02)): h.lathe([(0, 0), (.085, 0), (.085, .045), (.135, .050), (.135, .085), (.11, .105), (0, .115)], V((x, y, 1.700)), Z, sg(30)); hi and h.tube([V((x-.05, y, 1.81)), V((x-.05, y, 1.84)), V((x+.05, y, 1.84)), V((x+.05, y, 1.81))], .009, 6, 'rail')
    # between house and fender: the deck lamp and its dials on a pipe
    px = .72; pipe = [V((px, .82, z)) for z in (.52, .74, 1.02, 1.28)]; h.tube(pipe+[V((px, .74, 1.38)), V((px-.09, .66, 1.46))], .013, kk, 'rail'); h.lathe([(0, 0), (.055, 0), (.055, .05), (.035, .06), (.035, .09), (0, .09)], V((px, .82, 1.27)), Z, sg(18)); h.lathe([(0, 0), (.045, 0), (.05, .06), (0, .07)], V((px, .82, .60)), Z, sg(16)); h.box((.15, .13, .09), F_(V((px, .78, .98)), Y, Z), c=cb); [h.lathe([(0, 0), (.032, 0), (.032, .010), (0, .010)], V((px+e, .87, .98)), Y, sg(14), 'white') for e in (-.036, .036)]; h.bar([V((.63, .80, .70)), V((px, .80, .70))], Z, .03, .02); h.bar([V((.63, .78, 1.10)), V((px, .80, 1.10))], Z, .03, .02)
    # port: the layers' cab
    nv, nr = len(h.v), len(h.riv)
    xi, xo = -.672, -1.72; CP = [(.62, 1.35), (.625, 2.0), (.615, 2.50)]+[(-.08+.695*math.cos(t), 2.55+.90*math.sin(t)) for t in [lerp(.08, pi/2, i/(12 if hi else 6)) for i in range(13 if hi else 7)]]+[(-.40, 3.425), (-.62, 3.36)]; CP = CP; lc = sum(math.dist(a, b) for a, b in zip(CP, CP[1:])); wa, wb = .66, 1.78; cols = [(xi, -.93, 0), (-.93, -1.265, 1), (-1.265, -1.345, 0), (-1.345, -1.665, 1), (-1.665, xo, 0)]
    for a, b, win in cols:
        if win: top_ = wb if a < -1.3 else wb+.34; shell(h, sub(CP, 0, wa), b, a, .02); shell(h, sub(CP, top_, lc), b, a, .02)
        else: shell(h, CP, b, a, .02)
    for x, w in ((-.915, .05), (-1.305, .09), (-1.685, .05)): h.bar([on(CP, x, s).translation for s in [lerp(.02, lc-.02, i/30) for i in range(31)]], lambda i, x=x: on(CP, x, lerp(.02, lc-.02, i/30)).to_3x3() @ Z, w, .010); hi and [h.rivets([on(CP, x+e, s) @ V((0, 0, .010)) for s in [lerp(.05, lc-.05, i/30) for i in range(31)]], lambda p: (V((0, .7, 0))+Z*max(0, (p.z-2.5))).normalized(), .085, .009) for e in ((-.03, .03) if w > .06 else (0,))]
    for s in (.25, .52, .79, 1.06, 1.33, 1.60, 1.87, 2.14): grabs(h, on(CP, -.80, s), 1, .19, .06)
    F = on(CP, -1.10, 2.42); h.box((.34, .30, .05), F, c=.04 if hi else 0); [h.tube([V((x-.10, y, z)), V((x-.10, y, z+.10)), V((x+.10, y, z+.10)), V((x+.10, y, z))], .011, kk, 'rail') for x, y, z in ((-.80, -.30, 3.42), (-1.50, -.30, 3.42))]
    side = CP[:]+[(-.62, 1.35)]; h.plate([V((xo, *p)) for p in side], -X, .018); hi and h.rivets(inset([V((xo, *p)) for p in side], -X, .05), -X, .11, .010, closed=True); h.tube([V((xo, *p)) for p in side], .012, kk, closed=True)
    for a, b in (((-.52, 3.12), (.34, 2.06)), ((-.56, 2.50), (.36, 1.42))): h.bar([V((xo-.002, *a)), V((xo-.002, *b))], -X, .035, .040)
    [grabs(h, F_(V((xo, -.47, z)), -X, Z), 1, .20, .055) for z in (1.62, 1.90, 2.18, 2.46, 2.74, 3.02)]
    inn = sub(CP, 1.35, lc)+[(-.62, 3.02), (-.30, 2.98), (.10, 2.86), (.40, 2.62)]; h.plate([V((xi, *p)) for p in inn], X, .018)
    h.plate([V((xi, .62, 1.35)), V((xo, .62, 1.35)), V((xo, -.62, 1.35)), V((xi, -.62, 1.35))], Z, .03, 'tread'); ring_ = lambda cx, cz, r: [V((cx+r*math.cos(t), .56, cz+r*math.sin(t))) for t in [2*pi*i/(20 if hi else 10) for i in range(20 if hi else 10)]]
    h.plate([V((-.655, .56, 1.32)), V((xo+.02, .56, 1.32)), V((xo+.02, .56, 1.24)), V((-.655, .56, .42))], Y, .02, holes=[ring_(-.86, 1.00, .125), ring_(-1.20, 1.13, .105)]); [h.lathe([(r, 0), (r+.018, 0), (r+.018, .008), (r, .008)], V((cx, .56, cz)), Y, sg(20)) for cx, cz, r in ((-.86, 1.00, .125), (-1.20, 1.13, .105))]
    h.plate([V((-.655, -.50, 1.32)), V((xo+.02, -.50, 1.32)), V((xo+.02, -.50, 1.24)), V((-.655, -.50, .42))], -Y, .02); h.plate([V((xo+.02, .56, 1.245)), V((xo+.02, -.50, 1.245)), V((-.655, -.50, .425)), V((-.655, .56, .425))], V((-.61, 0, -.79)), .016); h.tube([V((-.655, .56, .42)), V((xo+.02, .56, 1.24)), V((xo+.02, -.50, 1.24)), V((-.655, -.50, .42))], .014, kk); h.bar([V((-.655, .05, .46)), V((-.655, .05, 1.30))], X, .10, .03)
    # in the cab: two men's sights, wheels and seats
    for x, big in ((-.98, 1), (-1.46, 0)):
        h.box((.26, .30, .62), F_(V((x, .22, 1.35)), Z, Y), c=cb); h.lathe([(0, 0), (.12, 0), (.12, .10), (.08, .14), (0, .14)], V((x, .22, 1.97)), Z, sg(22)); wheel(h, V((x, -.02, 2.02)), V((0, -.9, .45)), .17, 4); h.tube([V((x, .20, 2.06)), V((x, .24, 2.34))], .035, kk); [scope(h, V((x+e, .25, 2.42)), l=.46, r=.034) for e in ((-.055, .055) if big else (0,))]; h.bar([V((x-.09, .22, 2.35)), V((x+.09, .22, 2.35))], Z, .10, .03); pad(h, V((x, -.34, 1.78)), post=1.35, a=.16, rest=.22); h.lathe([(0, 0), (.05, 0), (.05, .012), (0, .012)], V((x+.05, .065, 1.84)), -Y, sg(16), 'white')
    for i in range(nv, len(h.v)): h.v[i] = h.v[i]-Z*.20
    h.riv[nr:] = [(r_[0]-Z*.20, *r_[1:]) for r_ in h.riv[nr:]]
    # behind, the plate with the round hole by the starboard gun, its rail, and the arms that hold it off the motor house
    hp = [V((.98+.13*math.cos(t), -.86, 1.66+.13*math.sin(t))) for t in [2*pi*i/20 for i in range(20)]]; h.plate([V((.78, -.86, 1.42)), V((1.20, -.86, 1.42)), V((1.20, -.86, 1.92)), V((.78, -.86, 1.92))], -Y, .02, holes=[hp]); h.box((.42, .20, .02), F_(V((.99, -.76, 1.42)), Z, Y)); h.tube([V((1.18, -.87, 1.92)), V((1.18, -.87, 2.30)), V((.92, -.87, 2.30)), V((.92, -.87, 1.92))], .013, kk, 'rail'); [h.tube([V((x, -.86, 1.44)), V((x, -.28, 1.44))], .020, kk) for x in (.82, 1.16)]; [h.tube([V((x, -.80, 1.42)), V((x, -.27, .98))], .016, kk) for x in (.82, 1.16)]; h.box((.40, .46, .016), F_(V((.99, -.52, 1.455)), Z, Y), 'tread', c=0)
    # what lifts: the yoke, each gun's slide with its flanges, two cylinders above it and the pair below between them
    g.lathe([(0, -.598), (.10, -.598), (.10, .598), (0, .598)], T0, X, sg(24)); [g.lathe([(.10, -.03), (.16, -.03), (.16, .03), (.10, .03)], T0+X*x, X, sg(24)) for x in (-.56, .56)]
    sb = lambda a, b, mat='paint', c_=.015: g.box((b[0]-a[0], b[1]-a[1], b[2]-a[2]), F_(M((a[0]+b[0])/2, (a[1]+b[1])/2, a[2]), Z, Y), mat, c=c_ if hi else 0)
    sb((-.11, -.60, -.225), (.11, .28, .10)); sb((-.57, -.62, -.235), (.57, -.30, -.15)); sb((-.57, -.02, -.33), (.57, .16, -.20))
    for i, x in enumerate(GX):
        s_ = -1 if i == 0 else 1; o = T0+X*x
        g.lathe([(.14, -.66), (.222, -.66), (.222, -.52), (.205, -.50), (.205, -.20), (.235, -.19), (.235, -.13), (.205, -.12), (.205, .20), (.24, .21), (.24, .27), (.205, .28), (.205, .38), (.165, .40), (.14, .40)], o, Y, sg(40)); hi and [bolts(g, o+Y*y, Y*n_, .222, 14, .011, .010) for y, n_ in ((.27, 1),)]
        hi and [g.box((.016, .24, .034), F_(o+V((.168*math.cos(t), .52, .168*math.sin(t))), V((math.cos(t), 0, math.sin(t))), Y), 'paint') for t in [2*pi*j/18 for j in range(18)]]; g.lathe([(.150, .62), (.180, .62), (.190, .635), (.190, .66), (.165, .675), (.150, .675)], o, Y, sg(36))
        sb((x-.235, -.72, .12), (x+.235, .12, .245)); sb((x-.20, -.86, .245), (x+.20, -.60, .30)); sb((x-.15, -.58, .245), (x+.15, -.26, .33)); sb((x-.225, -.72, -.25), (x+.225, -.42, .12)) if False else None
        for e, y1 in ((s_*.115, 1.36), (-s_*.235, 1.28)):
            p = o+V((e, 0, .335)); ya = -.34; g.lathe([(0, ya), (.092, ya), (.092, ya+.10), (.082, ya+.11), (.082, .10), (.088, .105), (.088, .15), (.082, .155), (.082, y1-.22), (.086, y1-.215), (.086, y1-.19), (.080, y1-.18)]+[(.080*math.cos(t)**.8, y1-.18+.18*math.sin(t)) for t in [pi/2*j/(7 if hi else 3) for j in range(1, 8 if hi else 4)]], p, Y, sg(28)); sb((x+e-.085, -.30, .24), (x+e+.085, -.16, .36)); sb((x+e-.085, .02, .24), (x+e+.085, .09, .36)); hi and g.lathe([(0, 0), (.035, 0), (.035, .035), (.022, .05), (0, .05)], p+V((0, -.18, .078)), Z, 12)
        # the loading tray outboard of the breech, the rammer's arm over it
        tray(g, lambda a, y, z: o+V((a, y, z)), s_*.10*0, -1.62, -1.20, -.02, .085) if False else tray(g, lambda a, y, z: o+V((a, y, z)), s_*.145, -1.50, -.86, .22, .080); g.bar([M(x+s_*.20, -.70, .16), M(x+s_*.20, -1.42, .16)], X*s_, .05, .03); g.tube([M(x+s_*.16, -.66, .30), M(x+s_*.16, -.98, .42), M(x+s_*.02, -1.06, .42)], .018, kk, 'dark')
    for e in (-.085, .085): p = M(e, 0, -.30); g.lathe([(0, -.50), (.060, -.50), (.060, .86), (.075, .865), (.075, .93), (.060, .94), (.060, 1.0), (.038, 1.005), (.038, 1.03), (0, 1.03)], p, Y, sg(22)); hi and g.lathe([(0, 0), (.018, 0), (.018, .012), (0, .012)], p+Y*1.03, Y, 6, 'dark')
    # the light frame over the breeches, the starboard arm out to the fuze setter's rod
    if not cover:
        zt = .425; fr = [M(-.50, -.34, zt), M(.50, -.34, zt), M(.50, -1.02, zt), M(-.50, -1.02, zt)]; g.tube(fr, .016, kk, 'rail', closed=True); [g.tube([M(x, -.34, .36), M(x, -.34, zt)], .016, kk, 'rail') for x in (-.50, .50)]; [g.tube([M(x, -.70, .24), M(x, -1.02, zt)], .014, kk, 'rail') for x in (-.50, .50)]; g.tube([M(0, -.34, zt), M(0, -1.02, zt)], .012, kk, 'rail'); [g.bar([M(x-.10, -.44, zt+.012), M(x+.10, -.92, zt+.012)], Z, .035, .012, 'rail') for x in (-.26, .26)]; [(sb((x-.05, -.92, zt+.02), (x+.05, -.80, zt+.07), 'dark')) for x in (-.26, .26)]
    else:
        CV = [(.34, -.16), (.345, .30), (.31, .44), (.22, .54), (.08, .595), (-.10, .61), (-.62, .60), (-1.10, .53)]; CV = [(p.y, p.z) for p in spline([V((0, *p)) for p in CV], 3 if hi else 1)]; W3 = [(T0.y+a, T0.z+b) for a, b in CV]; lv = sum(math.dist(a, b) for a, b in zip(W3, W3[1:])); cut = .30
        shell(g, sub(W3, .62, lv), -.585, .585, .016); [shell(g, sub(W3, 0, .62), a, b, .016) for a, b in ((-.585, -.552), (-.345+.0, -.335), (-.01, .01), (.335, .345), (.552, .585))]
        for q in (-1, 1): g.plate([M(q*.585, *p) for p in CV]+[M(q*.585, -1.10, .28), M(q*.585, -.62, .10), M(q*.585, -.20, -.16)], X*q, .014)
        g.bar([on(W3, 0, s).translation for s in [lerp(.64, lv-.02, i/12) for i in range(13)]], lambda i: on(W3, 0, lerp(.64, lv-.02, i/12)).to_3x3() @ Z, .06, .010); hi and [g.rivets([on(W3, x, s) @ V((0, 0, .010 if abs(x) < .1 else 0)) for s in [lerp(.66, lv-.04, i/12) for i in range(13)]], lambda p: Z, .09, .009) for x in (-.02, .02, -.56, .56)]
        for x in (-.28, .28): F = on(W3, x, .92); g.box((.24, .17, .016), F, c=.01 if hi else 0); hi and [g.lathe([(0, -.03), (.011, -.03), (.011, .03), (0, .03)], F @ V((e, .085, .014)), X, 8) for e in (-.08, .08)]
    A = M(.568, -.30, .20); g.bar([A, M(.568, -.98, .20)], X, .09, .020); g.bar([M(.57, -.96, .20), M(.80, -1.02, .20)], Z, .05, .04) if False else None; g.lathe([(0, 0), (.05, 0), (.05, .024), (0, .024)], M(.568, -.95, .20), X, sg(18)); arc(g, T0, .18, .36, 205, 290, .035)
    bars = finish(S, base, h, c, g, GX, PROF(L), BORE, (), None)
    for b, x in zip(bars['parts'][-2:], GX):
        o = T0+X*x; s_ = 1 if x > 0 else -1; b.box((.40, .36, .44), F_(o+V((0, -.92, -.23)), Z, Y), c=.03 if hi else 0); b.lathe([(.05, -.80), (.135, -.80), (.135, -.30), (.05, -.30)], o, Y, sg(32)); b.box((.24, .016, .30), F_(o+V((0, -1.105, -.15)), Z, Y), 'gun', c=0); b.lathe([(0, 0), (.10, 0), (.10, .012), (.06, .03), (0, .03)], o-Y*1.11, -Y, sg(24), 'gun'); b.bar([o+V((s_*.21, -.92, .06)), o+V((s_*.235, -1.02, -.12))], X*s_, .045, .025, 'dark')
    return bars
