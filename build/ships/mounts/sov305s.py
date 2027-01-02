"""305 mm/61 triple turret, SM-31, of the Stalingrad, which was never finished: traced off the builders' side and plan of her (April 1953) and off photographs of the big official model of her in the Central Naval Museum, St Petersburg.
A wide low house of plain plates with no step anywhere: a face laid back at sixty degrees, its slots running well on to the roof with a raised lip round each, a roof that falls forward from a joint over the ring, flanks that lean in and run together aft, the rangefinder's wedge-shaped boxes on the after flanks with their windows looking past the face, two round periscope hoods. The outside only."""
from itturret import *
from sovturret import *
GX = (-2.38, 0, 2.38); YT, ZT = 2.75, 1.70; L = 14.75; Z0 = .35
SPEC = dict(name='305 mm/61 triple turret, SM-31 (Stalingrad)', category='Main battery', caliber_mm=305, bore_length_m=18.6, barrel_count=3, spacing=2.38, trunnion=(0, YT, ZT), muzzle=L, recoil=1.0, elev=(-4, 50), traverse=(-150, 150),
            view=4.2, centre=(-.3, 3.0, 1.9), ortho=40, side=(0, 1.9, 1.6), hero=(-9.0, 11.6, 5.4), hero2=(8.7, 11.8, 5.8), rear=(-8.2, -11.0, 6.6), show=10, check_elev=True, clear_r=0, gap=.02, mz=3.0)
S_ = [(-8.95, 3.20, 2.44, 3.58), (-6.7, 4.35, 3.46, 3.58), (-3.8, 5.80, 4.54, 3.58), (-.15, 6.02, 4.76, 3.58), (.54, 5.98, 4.74, 3.58), (2.55, 5.45, 4.42, 3.31)]
A = Raked([(y, Z0, f, 1.75, r, z) for y, f, r, z in S_], (5.66, Z0, 3.72), (lerp(3.72, 3.68, .5), 1.75), (4.02, 3.11, 3.66), GX, .66, .66, 1.05, kn=1.0)
A.arcs = 12
def wedge(h, q, hi):
    """The rangefinder's box: a wedge in plan, square aft, its slanted fore side carrying the window."""
    z0, z1 = 2.34, 3.50; P = [(3.3, -6.62), (6.74, -6.62), (6.74, -5.72), (5.15, -3.72), (3.3, -3.72)]; n = len(P); VS = [V((q*x, y, z1-(.0 if x < 6 else .02))) for x, y in P]+[V((q*x, y, z0+(.16 if x > 6 else 0))) for x, y in P]; house(h, VS, [tuple(range(n)), tuple(range(n, 2*n))]+[(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)], .06)
    a, b = V((q*6.74, -5.72, 0)), V((q*5.15, -3.72, 0)); d = (b-a).normalized(); nn = V((-d.y, d.x, 0)); nn = nn if nn.y > 0 else -nn; c = a.lerp(b, .42)+Z*2.98; F = F_(c, nn, Z); M = lambda x, y, z: F @ Matrix.Translation(V((x, y, z))); h.box((1.26, .74, .05), F, c=.02 if hi else 0); h.box((1.02, .52, .012), M(0, 0, .046), 'bore', c=0); h.box((.96, .46, .014), M(0, 0, .046), 'glass', c=0); h.box((1.34, .05, .24), M(0, .41, 0), c=.01 if hi else 0); [h.box((.06, .66, .12), M(e*.58, 0, .04), c=.01 if hi else 0) for e in (-1, 1)]; hi and [hexb(h, M(x, y, .05) @ V((0, 0, 0)), nn, .022, .016, False) for x in (-.54, 0, .54) for y in (-.315, .315)]
    k = 7 if hi else 3; [h.tube([V((q*6.72, -6.4, z)), V((q*6.83, -6.4, z)), V((q*6.83, -6.0, z)), V((q*6.72, -6.0, z))], .016, k, 'rail') for z in (2.72, 3.02, 3.32)]
    for y in (-6.45, -4.6): h.plate([V((q*(A.at(1, y, 1.3)[0].x-.05), y, z0+.02)), V((q*(5.0 if y > -5 else 6.3), y, z0+.05)), V((q*(A.at(1, y, 1)[0].x-.02), y, 1.72))], Y, .05)
    R = [V((q*x, y, z1+.45)) for x, y in ((6.6, -5.8), (6.6, -6.5), (5.0, -6.5))]; h.tube(R, .016, k, 'rail'); h.tube([p-Z*.22 for p in R], .012, k, 'rail'); [h.tube([p, p-Z*.47], .016, k, 'rail') for p in R]                    # a rail over its after end
def more(h, A, hi):
    k = 7 if hi else 3
    for q in (-1, 1):
        wedge(h, q, hi)
        for v in (.06, 1.94): studs(h, [A.at(q, lerp(-8.6, 5.3 if v < 1 else 3.8, i/30), v)[0] for i in range(31)], lambda p, v=v: A.at(q, p.y, v)[1], .46, .030)
        for y in (-3.85, -.2, 2.5): (p, n), (r_, _) = A.at(q, y, .02), A.at(q, y, .995); seam(h, p, r_, n, .015); (p, n), (r_, _) = A.at(q, y, 1.005), A.at(q, y, 1.98); seam(h, p, r_, n, .015); [studs(h, [A.at(q, y+e, v)[0] for v in (.10, .5, .9)], n, .46, .028) for e in (-.15, .15)]; [studs(h, [A.at(q, y+e, v)[0] for v in (1.1, 1.5, 1.85)], n, .46, .028) for e in (-.15, .15)]
        (a, n), (b, _) = A.at(q, -1.6, .05), A.at(q, -1.6, 1.97); w = .19; tp = lambda e, o: A.top(q*(A.half(-1.6)-.32), -1.6+e*w, o); [h.tube([a+Y*e*w, a+n*.12+Y*e*w, b+n*.12+Y*e*w, tp(e, .11), tp(e, 0)], .018, k, 'rail') for e in (-1, 1)]; [h.tube([p-Y*w, p+Y*w], .013, 5 if hi else 3, 'rail', cap=False) for p in resample([a+n*.12, b+n*.12], .29)[1:-1]]
        studs(h, [A.face(q*3.52, z) for z in [lerp(.55, 2.95, i/5) for i in range(6)]], A.nf, .44, .032); studs(h, [A.face(q*x, .50) for x in (.2, 1.2, 2.4, 3.4)], A.nf, .44, .032)
        x = q*3.62; y = 1.55; p = A.top(x, y); n = A.rn(y); h.lathe([(.44, -.03), (.44, .03), (.38, .05), (.33, .055), (.33, .20), (.31, .215), (0, .22)], p, n, U.sg(32)); hi and bolts(h, p+n*.03, n, .41, 14, .018, .016); dome(h, p+Z*.16, .30, .42); F = F_(p+Y*.27+Z*.34, Y, Z); h.box((.34, .24, .06), F, c=.012 if hi else 0); h.box((.25, .16, .012), F @ Matrix.Translation(V((0, 0, .055))), 'glass', c=0); h.box((.40, .03, .15), F @ Matrix.Translation(V((0, .14, 0))), c=.006 if hi else 0)
        hatch(h, A.top(q*1.9, -6.9), .92, .92, A.rn(-6.9)); hatch(h, A.top(q*2.6, -1.3), .86, .86, A.rn(-1.3)); cowl(h, A.top(q*1.1, -4.9), .22, .30); cowl(h, A.top(q*3.2, -3.9), .20, .28)
        for x, y in ((3.3, 3.1), (4.2, -.9), (2.1, -8.4)): eye(h, A.top(q*x, y), A.rn(y), Y, .085)
        for i in range(8): z = .62+.30*i; p = A.face(q*1.19, z); h.tube([p-X*.18, p-X*.18+A.nf*.10, p+X*.18+A.nf*.10, p+X*.18], .014, k, 'rail')
        lamp(h, V((q*1.3, A.YR, 2.8)), (0, -1, 0), hi); louvres(h, V((q*1.95, A.YR-.005, 2.95)), (0, -1, 0), .7, .50)
        F = F_(V((q*2.0, A.YR, 1.40)), -Y, Z); h.box((.96, 1.75, .05), F, c=.03 if hi else 0); h.box((.80, 1.6, .09), F, c=.03 if hi else 0); grab(h, F @ Matrix.Translation(V((.28*q, 0, .09))) @ Matrix.Rotation(pi/2, 4, 'Z'), .28, .08, .014); [h.lathe([(0, -.10), (.030, -.10), (.030, .10), (0, .10)], F @ V((-q*.43, e*.56, .06)), Z, 12 if hi else 6) for e in (-1, 1)]
    h.box((2.1, 2.2, .26), F_(V((0, A.YR, 1.85)), -Y, Z), c=.05 if hi else 0); [h.box((.94, 2.0, .05), F_(V((x, A.YR-.255, 1.85)), -Y, Z), c=.03 if hi else 0) for x in (-.5, .5)]; hi and [hexb(h, V((a, A.YR-.26, z)), -Y, .024, .020, False) for a in (-1.0, 0, 1.0) for z in (.95, 1.4, 1.85, 2.3, 2.8)]
    P = A.top(0, .05); h.lathe([(.16, 0), (.16, .05), (.07, .10), (.055, .9), (.035, 1.0), (.022, 2.4), (0, 2.4)], P, Z, U.sg(14))                                  # the foot of her whip aerial, as the model has it
    for x in GX:                                                                     # the raised lip round each slot
        P = A.slot(x, A.w+.10); m = len(P)//2; P = [p+(A.nf if i <= m else A.nr)*.03 for i, p in enumerate(P)]; h.tube(P, .055, 8 if hi else 4, closed=True)
def build():
    f = lambda y: y-YT; c = f(11.9); r = [(.50, .40), (.60, .55), (.60, f(5.4)), (.435, c-.06), (.46, c-.05), (.46, c+.10), (.345, c+.14), (.262, L-.75), (.262, L-.34), (.312, L-.22), (.312, L-.04), (.298, L)]
    return german(SPEC, A, GX, r, .1525, ((f(8.6), .522, .06, .006), (L-.13, .308, .13, .007)),
        dict(well=1.2, flare=.03, ring=(5.93, .34), lip=2.0, cuff=(1.24, 2.30, .622), drum=(1.20, -44, 128), ease=.03, curtain='canvas', band=.05, bandw=.12, pitch=.46, knee=False, boxes=(), peris=(), rf=None, ladder=None, lockers=(), jacks=(), skirt=None, joints=[], hatches=(), vents=(), eyes=(), seams=(.54, -3.85, -6.7), ribs=((.64, 3.2, 1.2, 1.2), (-8.8, .44, 0, 0)), cross=(), roofrail=(), domes=(), more=more))
