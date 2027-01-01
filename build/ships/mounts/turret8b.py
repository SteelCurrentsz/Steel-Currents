"""8-inch/55 triple turret of the Baltimore and Oregon City classes: the outside sizes off the sheet in the Navy's mount catalogue, its plates, hoods, ladders and net racks off a photograph of the
Baltimore at Mare Island in October 1944 and one aboard the Rochester in 1954. The outside only."""
from cruiserkit import *
GX = (-1.70, 0, 1.70); L = 8.56
SPEC = dict(name='8-inch/55 triple (Baltimore class)', category='Main battery', caliber_mm=203, bore_length_m=11.18, barrel_count=3, spacing=1.70, trunnion=(0, 1.88, 1.38), muzzle=L, recoil=.81, elev=(-5, 41), traverse=(-150, 150),
            view=2.7, centre=(-.2, 3.0, 1.8), ortho=23, side=(0, 1.6, 1.2), hero=(-6.1, 6.2, 2.9), hero2=(5.7, 6.0, 3.2), rear=(-4.9, -7.0, 3.3), show=10, clear_r=0, gap=.02, mz=2.5)
W = Walls((2.46, 3.53), (3.50, 1.22), (3.46, -6.10), .02, .005, ((1.94, 2.84), (-.6, 2.87)), tip=.02)
def build():
    hi = not U.LOD; S = SPEC; T0 = V(S['trunnion']); base = Part('Base_Static'); h = Part('Housing_Static'); c = Part('BlastBag'); g = Part('Elev_Group', T0); bars = []; ring(base, 3.32); PW, P0, P1 = port = (.44, 1.12, 2.18); H = W.H
    W.solid(h, [(x, stad(PW, P0, P1, 32 if hi else 14)) for x in GX]); h.lathe([(2.6, .09), (3.52, .09), (3.52, .15), (2.6, .15)], (0, 0, 0), Z, U.sg(80)); hi and [hexb(h, V((3.46*math.sin(a), 3.46*math.cos(a), .15)), Z, .018, .016, False) for a in [-1.0+.1*i for i in range(21)]]
    for q in (-1, 1):
        straps(h, W, q, hi); pr = lambda y, z, w='rs': W.side(w, q, y, z); n = pr(-2, 1.5)[1]
        ear(h, W.frame('fs', q, 2.05, 1.74), .20, .42); ear(h, W.frame('rs', q, .55, 1.70), .20, .42); p, _ = pr(-5.0, 2.05); rfarm(h, p, n, q, .92, .32)
        for y in (-1.35, -3.25): seam(h, pr(y, .2)[0], pr(y, H-.05)[0], n, .010); hi and [h.rivets([pr(y+e, .3)[0], pr(y+e, H-.12)[0]], n, .24, .019) for e in (-.08, .08)]
        a, b = pr(-1.72, .35)[0], pr(-1.72, H-.05)[0]; steps(h, a, b, n, w=.34); rack(h, pr(-2.1, .52)[0], pr(-4.3, .52)[0], n); rack(h, pr(-2.1, 1.20)[0], pr(-4.3, 1.20)[0], n)
        hoopr(h, [W.top(q*3.36, y) for y in (.6, -1.5)], .24); hoopr(h, [W.top(q*3.36, y) for y in (-2.1, -4.3)], .24); louvres(h, V((q*2.2, -6.115, 1.9)), -Y, .9, .60); hi and h.rivets([V((q*3.30, -6.11, .3)), V((q*3.30, -6.11, H-.15))], -Y, .26, .022)
    across(h, W, (-.6, -2.4, -4.2), hi)
    for x in (-2.72, -.90, .90, 2.72): stub(h, W.top(x, 1.28), .22, .50)
    for x in (-.85, .85): ladder(h, W.face(x, .22), W.face(x, W.slant-.02), W.nf, w=.28, top=V((0, -1, 0)), mat='paint')
    eyes_(h, [W.face(x, .13) for x in (-2.3, 2.3)], W.nf, .30); eyes_(h, [W.top(x, 1.80) for x in (-2.9, 2.9)], Z, .30); h.box((4.7, .14, .05), F_(W.face(0, .02), -Z, Y), c=.01 if hi else 0)
    periscope(h, W.top(0, -4.75), .11, .95); [hatch(h, W.top(q*1.9, -1.55), .80, .80) for q in (-1, 1)]; hatch(h, W.top(0, -3.3), .80, .80); [cowl(h, W.top(q*2.5, -5.4), .17, .26) for q in (-1, 1)]; [eye(h, W.top(q*x, y), Z, Y) for q in (-1, 1) for x, y in ((3.0, .9), (3.0, -5.7))]
    backdoor(h, -6.125, 0, 1.25); [steps(h, V((q*.95, -6.12, .4)), V((q*.95, -6.12, H-.1)), -Y, w=.34) for q in (1,)]
    guns(S, W, GX, c, g, bars, port, (.68, 1.12, 2.20, .58, .26, .62, .62, 1.72, .415), [(.352, .55), (.356, .60), (.356, 2.60), (.350, 2.65), (.332, 2.68), (.318, 3.70), (.300, 4.05), (.295, 4.09), (.278, 4.12), (.232, 6.0), (.196, 7.7), (.190, L-.42), (.196, L-.36), (.205, L-.26), (.205, L-.05), (.200, L)], .1016, ((2.63, .353, .03, .006), (4.08, .295, .025, .005), (L-.44, .191, .025, .005)), (1.86, 2.56, .356), 81)
    return done(S, base, h, c, g, bars, GX)
