"""8-inch/55 triple turret of the Baltimore and Oregon City classes, traced: both forward turrets in a photograph aboard USS Rochester in 1954 fitted as one house (the marks land within a pixel), lengths and heights off the Bureau of Ordnance's
catalogue sheet; net racks and the back off a photograph of USS Baltimore at Mare Island in October 1944. The outside only."""
from cruiserkit import *
from usold import Seen, House3, soft
GX = (-1.70, 0, 1.70); L = 8.573
SPEC = dict(name='8-inch/55 triple (Baltimore class)', category='Main battery', caliber_mm=203, bore_length_m=11.18, barrel_count=3, spacing=1.70, trunnion=(0, 1.88, 1.377), muzzle=L, recoil=.81, elev=(-2, 41), traverse=(-150, 150),
            view=2.7, centre=(-.2, 3.0, 1.8), ortho=23, side=(0, 1.6, 1.2), hero=(-6.1, 6.2, 2.9), hero2=(5.7, 6.0, 3.2), rear=(-4.9, -7.0, 3.3), show=10, clear_r=0, gap=.02, mz=2.5)
W = Seen(House3([(2.668, 3.53), (3.64, .82), (3.50, -6.096)], [(2.881, 1.86), (3.328, 0), (3.34, -6.096)], .02, .12, 2.869, .12, -5.5, lip=.06))
RACK = True; ROOF = None
PROF = [(.318, .55), (.322, .60), (.320, 2.95), (.314, 2.99), (.302, 3.01), (.264, 4.6), (.222, 6.4), (.194, 8.0), (.196, L-.36), (.203, L-.26), (.203, L-.05), (.198, L)]
def build():
    hi = not U.LOD; S = SPEC; T0 = V(S['trunnion']); base = Part('Base_Static'); h = Part('Housing_Static'); c = Part('BlastBag'); g = Part('Elev_Group', T0); bars = []; ring(base, 3.32); PW, P0, P1 = port = (.46, 1.22, 2.45); H = W.H
    W.solid(h, GX, port, hi); h.lathe([(2.6, .09), (3.52, .09), (3.52, .15), (2.6, .15)], (0, 0, 0), Z, U.sg(80)); hi and [hexb(h, V((3.46*math.sin(a), 3.46*math.cos(a), .15)), Z, .018, .016, False) for a in [-1.0+.1*i for i in range(21)]]
    for q in (-1, 1):
        pr = lambda y, z, w='rs': W.side(w, q, y, z); n = pr(-2, 1.5)[1]
        q < 0 and ear(h, W.frame('fs', q, 1.05, 1.62), .19, .30); p, _ = pr(-5.0, 2.05); rfarm(h, p, n, q, .92, .32)
        for y in (-1.35, -3.25): seam(h, pr(y, .2)[0], pr(y, H-.05)[0], n, .010); hi and [h.rivets([pr(y+e, .3)[0], pr(y+e, H-.12)[0]], n, .24, .019) for e in (-.08, .08)]
        a, b = pr(-1.72, .35)[0], pr(-1.72, H-.05)[0]; steps(h, a, b, n, w=.34)
        if RACK: rack(h, pr(-2.1, .52)[0], pr(-4.3, .52)[0], n); rack(h, pr(-2.1, 1.20)[0], pr(-4.3, 1.20)[0], n)
        hoopr(h, [W.top(q*3.14, y) for y in (-.3, -1.8)], .24); hoopr(h, [W.top(q*3.16, y) for y in (-2.1, -4.3)], .24); louvres(h, V((q*2.2, -6.115, 1.9)), -Y, .9, .60); hi and h.rivets([V((q*3.22, -6.12, .3)), V((q*3.22, -6.12, H-.15))], -Y, .26, .022)
    ROOF and ROOF(h, W, hi)
    across(h, W, (-.6, -2.4, -4.2), hi)
    for x in (-2.70, -.90, .90, 2.70): stub(h, W.top(x, .70), .21, .50)
    for x in (-.935, .935): ladder(h, W.face(x, .24), W.face(x, W.slant-.02), W.nf, w=.35, top=V((0, -1, 0)), mat='paint')
    hi and h.rivets([W.face(x, .10) for x in (-2.3, 2.3)], W.nf, .12, .014); eyes_(h, [W.top(x, 1.72) for x in (-2.7, 2.7)], Z, .30); h.box((4.7, .14, .05), F_(W.face(0, .02), -Z, Y), c=.01 if hi else 0)
    periscope(h, W.top(0, -4.75), .11, .95); [hatch(h, W.top(q*1.9, -1.55), .80, .80) for q in (-1, 1)]; hatch(h, W.top(0, -3.3), .80, .80); [cowl(h, W.top(q*2.5, -5.4), .17, .26) for q in (-1, 1)]; [eye(h, W.top(q*x, y), Z, Y) for q in (-1, 1) for x, y in ((2.9, -.6), (2.9, -5.7))]
    backdoor(h, -6.125, 0, 1.25); [steps(h, V((q*.95, -6.12, .4)), V((q*.95, -6.12, H-.1)), -Y, w=.34) for q in (1,)]
    soft(S, W, GX, c, g, bars, (.66, 1.27, 2.24), .64, (1.28, .37), (1.93, .315), PROF, .1016, ((2.98, .318, .025, .006), (L-.44, .193, .025, .005)), 81, 2.1)
    return done(S, base, h, c, g, bars, GX)
