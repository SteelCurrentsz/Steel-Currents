"""130 mm/58 twin turret, BL-109A, of the Stalingrad, which was never finished: traced off the builders' side and plan of her (April 1953) and off photographs of the big official model of her in the Central Naval Museum, St Petersburg.
An eight-sided house with upright walls and a plain flat roof falling forward, its after edge cut down; two narrow slots running two thirds of the way back along the roof, because the guns point nearly straight up; a drum-shaped periscope either side of them; the guns in long thick sleeves. The outside only."""
from itturret import *
from sovturret import *
GX = (-.475, .475); YT, ZT = .10, 1.95; L = 6.65; Z0 = .35; ZR = lambda y: 3.11-.133*(y+2.5)
SPEC = dict(name='130 mm/58 twin turret, BL-109A (Stalingrad)', category='Dual-purpose battery', caliber_mm=130, bore_length_m=7.5, barrel_count=2, spacing=.95, trunnion=(0, YT, ZT), muzzle=L, recoil=.50, elev=(-8, 83), traverse=(-180, 180),
            view=2.2, centre=(0, 1.3, 1.6), ortho=18, side=(0, 1.3, 2.4), hero=(-4.9, 6.2, 3.6), hero2=(4.8, 6.3, 3.7), rear=(-4.6, -5.4, 4.0), show=14, check_elev=True, clear_r=0, gap=.012, mz=2.6)
A = Kneed([(-3.58, Z0, 1.60, 2.05, 1.48, 2.54, .06), (-2.52, Z0, 1.97, 2.05, 1.86, ZR(-2.50), .02), (-1.60, Z0, 2.30, 2.05, 2.19, ZR(-1.60)), (1.98, Z0, 2.30, 2.05, 2.19, ZR(1.93), -.05)], (2.50, Z0, 1.44), (2.44, 2.05), (2.10, ZR(2.10), 1.50), GX, .276, 1.24, 2.62, kn=1.0, hw=1.44)
A.mid = 1; A.qmin = .07
def scope_(h, p, n, hi):
    """A round periscope: a dark drum in a collar, open to the front."""
    h.lathe([(.46, -.03), (.46, .03), (.40, .045), (.37, .05), (.37, .16), (.34, .175), (0, .18)], p, n, U.sg(32)); hi and bolts(h, p+n*.03, n, .43, 14, .014, .012); h.lathe([(0, .17), (.29, .17), (.29, .40), (.26, .44), (0, .46)], p, n, U.sg(28)); F = F_(p+Y*.27+n*.30, Y, n); h.box((.34, .17, .05), F, c=.01 if hi else 0); h.box((.27, .11, .012), F @ Matrix.Translation(V((0, 0, .046))), 'glass', c=0); h.box((.40, .025, .11), F @ Matrix.Translation(V((0, .10, 0))), c=.005 if hi else 0); [h.box((.05, .05, .44), F_(p+X*e*.33-Y*.02, n, Y), c=.01 if hi else 0) for e in (-1, 1)]
def more(h, A, hi):
    k = 6 if hi else 3
    for q in (-1, 1):
        scope_(h, A.top(q*1.60, .92), A.rn(.5), hi)
        for v in (.06, 1.90): studs(h, [A.at(q, lerp(-3.4, 2.38 if v < 1 else 2.0, i/24), v)[0] for i in range(25)], lambda p, v=v: A.at(q, p.y, v)[1], .25, .016)
        for y in (.3,): [seam(h, A.at(q, y, a)[0], A.at(q, y, b)[0], A.at(q, y, (a+b)/2)[1], .010) for a, b in ((.03, .99), (1.01, 1.97))]; [studs(h, [A.at(q, y+e, v)[0] for v in (.10, .5, .92)], A.at(q, y+e, .5)[1], .24, .015) for e in (-.08, .08)]
        studs(h, [A.face(q*1.34, z) for z in (.55, 1.2, 1.9)], A.nl, .24, .015); studs(h, [A.face(q*x, .46) for x in (.1, 1.3)], A.nl, .24, .015)
        (a, n), (b, _) = A.at(q, -.9, .05), A.at(q, -.9, 1.94); w = .18; tp = lambda e, o: A.top(q*(A.half(-.9)-.28), -.9+e*w, o); [h.tube([a+Y*e*w, a+n*.11+Y*e*w, b+n*.11+Y*e*w, tp(e, .10), tp(e, 0)], .015, k, 'rail') for e in (-1, 1)]; [h.tube([p-Y*w, p+Y*w], .011, k, 'rail', cap=False) for p in resample([a+n*.11, b+n*.11], .29)[1:-1]]
        p, n = A.at(q, -2.55, .42); F = F_(p, n, Z); h.box((.80, 1.55, .05), F, c=.02 if hi else 0); h.box((.68, 1.42, .085), F, c=.024 if hi else 0); grab(h, F @ Matrix.Translation(V((.24*q, 0, .085))) @ Matrix.Rotation(pi/2, 4, 'Z'), .24, .07, .012); [h.lathe([(0, -.08), (.024, -.08), (.024, .08), (0, .08)], F @ V((-q*.37, e*.50, .055)), Z, 10 if hi else 5) for e in (-1, 1)]                  # the crew's doors in the after corners
        hatch(h, A.top(q*1.25, -1.35), .62, .62, A.rn(-1.35)); cowl(h, A.top(q*1.2, -2.2), .14, .22); eye(h, A.top(q*1.95, 1.7), A.rn(1.5), Y, .055); eye(h, A.top(q*1.75, -2.2), A.rn(-2.2), Y, .055); h.tube([A.at(q, 1.5, 1.2)[0], A.at(q, 1.5, 1.2)[0]+X*q*.08, A.at(q, .6, 1.2)[0]+X*q*.08, A.at(q, .6, 1.2)[0]], .012, k, 'rail')
        F = F_(V((q*.62, A.YR, 1.35)), -Y, Z); h.box((.86, 1.0, .045), F, c=.016 if hi else 0); h.box((.74, .88, .075), F, c=.022 if hi else 0); [h.lathe([(0, -.07), (.022, -.07), (.022, .07), (0, .07)], F @ V((-q*.40, e*.30, .05)), Z, 10 if hi else 5) for e in (-1, 1)]; grab(h, F @ Matrix.Translation(V((q*.26, 0, .075))) @ Matrix.Rotation(pi/2, 4, 'Z'), .2, .06, .011)
    for x in GX: P = A.slot(x, A.w+.055); m = next(i for i, p in enumerate(P) if p.z > 2.05 and p.x < x and i > 6); h.tube([p+(A.nr if p.y < 2.10 else A.nf if p.z > 2.05 else A.nl)*.012 for p in P], .026, k, closed=True); h.box((.60, 3.0, .02), F_(V((x, .60, .86)), Z, Y), 'dark', c=0)
    louvres(h, V((0, A.YR-.005, 2.15)), (0, -1, 0), .9, .26); lamp(h, V((1.2, A.YR, 2.1)), (0, -1, 0), hi)
def build():
    f = lambda y: y-YT; r = [(.16, .30), (.215, .55), (.215, f(3.0)), (.19, f(3.06)), (.19, f(4.7)), (.170, f(4.84)), (.112, f(4.90)), (.092, L-.52), (.092, L-.30), (.118, L-.20), (.118, L-.03), (.110, L)]
    return german(SPEC, A, GX, r, .065, ((f(3.9), .190, .05, .005), (f(4.72), .190, .05, .006), (L-.115, .117, .07, .004)),
        dict(well=.95, flare=.03, ring=(2.10, .34), lip=.8, cuff=(.89, 1.35, .223), drum=(.885, -46, 128), ease=.050, curtain='paint', pitch=.25, knee=False, boxes=(), peris=(), rf=None, ladder=None, lockers=(), jacks=(), skirt=None, joints=[], hatches=(), vents=(), eyes=(), seams=(-1.60,), ribs=(), cross=(), roofrail=(), domes=(), more=more))
