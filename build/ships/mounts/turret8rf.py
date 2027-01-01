"""8-inch/55 Mark 16 triple turret of the Des Moines, Salem and Newport News, traced: both forward turrets in a photograph taken aboard USS Salem in 1998 fitted as one house (most marks land within two pixels), lengths and heights off the
Bureau of Ordnance's catalogue sheet; the rafts along the flanks off the Des Moines's drawings. The outside only."""
from cruiserkit import *
from usold import Seen, House3, soft
GX = (-2.16, 0, 2.16); L = 10.10
SPEC = dict(name='8-inch/55 Mark 16, triple (Des Moines class)', category='Main battery', caliber_mm=203, bore_length_m=11.18, barrel_count=3, spacing=2.16, trunnion=(0, 1.562, 1.377), muzzle=L, recoil=.71, elev=(-2, 41), traverse=(-150, 150),
            view=3.0, centre=(-.2, 3.4, 1.9), ortho=26, side=(0, 1.8, 1.3), hero=(-6.1, 6.2, 2.9), hero2=(5.7, 6.0, 3.2), rear=(-4.9, -7.0, 3.3), show=10, clear_r=0, gap=.02, mz=2.8)
W = Seen(House3([(3.326, 4.058), (4.467, -1.23), (4.08, -5.944)], [(3.376, 2.247), (4.149, -1.09), (3.92, -5.944)], .03, .12, 2.838, .12, -5.3, lip=.08, yb=-3.25, za=2.61))
PROF = [(.262, .60), (.268, .65), (.268, 2.70), (.262, 3.2), (.240, 5.0), (.200, 7.4), (.158, 9.6), (.160, L-.24), (.167, L-.20), (.167, L-.04), (.162, L)]
def build():
    hi = not U.LOD; S = SPEC; T0 = V(S['trunnion']); base = Part('Base_Static'); h = Part('Housing_Static'); c = Part('BlastBag'); g = Part('Elev_Group', T0); bars = []; ring(base, 4.12); PW, P0, P1 = port = (.56, 1.05, 2.60); H = W.H
    W.solid(h, GX, port, hi); yb = lambda x: W.cen(1)+.03*abs(x)/4.02
    for q in (-1, 1):
        pr = lambda y, z, w='rs': W.side(w, q, y, z); n = pr(-2, 1.5)[1]
        ear(h, W.frame('fs', q, -.35, 2.12), .20, .42); ear(h, W.frame('fs', q, -.35, 1.52), .20, .42)
        a, b = pr(-.92, .30)[0], W.side('rs', q, -.92, W.top(0, -.92).z-.03)[0]; ladder(h, a, b, n, w=.40, top=V((-q, 0, 0)), mat='paint')
        for y in (-2.15, -3.55, -4.95): floatr(h, W.frame('rs', q, y, 1.38) @ Matrix.Rotation(pi/2, 4, 'Z'), 2.05, 1.12, .18)                    # three rafts on end along each side
        for y in (-1.45, -4.25): seam(h, pr(y, .2)[0], pr(y, W.top(0, y).z-.05)[0], n, .010)
        hoopr(h, [W.top(q*(W.P['k'].x-.24), y) for y in (-.55, -2.2)], .24); hoopr(h, [W.top(q*3.86, y) for y in (-3.0, -5.2)], .24); louvres(h, V((q*2.5, yb(2.5)-.002, 1.75)), -Y, 1.0, .66); hi and h.rivets([V((q*3.86, yb(3.86), .3)), V((q*3.80, yb(3.8), H-.15))], -Y, .28, .024)
        for y in (-.6, -5.4): lug(h, pr(y, .55)[0], n)
    across(h, W, (1.3, -.5, -2.3, -4.2), hi)
    eyes_(h, [W.top(x, 2.12) for x in (-3.2, 3.2)], W.rf[0], .36); hi and h.rivets([W.face(x, .10) for x in (-3.0, 3.0)], W.nf, .12, .014); h.box((6.3, .14, .05), F_(W.face(0, .02), -Z, Y), c=.01 if hi else 0)
    for x in GX: eyes_(h, [W.face(x, 0)+X*a+W.up*b for a, b in stad(.64, .54, 2.60, 30)], W.nf, .30)
    for x in (-1.3, 1.3): periscope(h, W.top(x, -3.3), .11, .92)
    # the boom lying along the roof in its two crutches, hatches, ventilators, lifting eyes
    a, b = W.top(-.55, -5.4)+Z*.34, W.top(-.55, .9)+Z*.34; h.tube([a, b], .075, 14 if hi else 6); h.lathe([(.11, 0), (.11, .10), (0, .11)], b, Y, U.sg(18)); [h.bar([W.top(-.55-.14, y), W.top(-.55-.13, y)+Z*.30, W.top(-.55+.13, y)+Z*.25, W.top(-.55+.14, y)], Y, .05, .014) for y in (-4.5, -1.9, .2)]; h.lathe([(.16, 0), (.16, .10), (.10, .14), (.10, .44), (0, .46)], W.top(-.55, -5.4), Z, U.sg(22))
    [hatch(h, W.top(q*2.3, -2.9), .82, .82) for q in (-1, 1)]; hatch(h, W.top(.75, -4.9), .82, .82); [cowl(h, W.top(q*3.0, -5.2), .19, .28) for q in (-1, 1)]; [eye(h, W.top(q*x, y), Z if y < -3.6 else W.rf[0], Y) for q in (-1, 1) for x, y in ((3.3, .6), (3.3, -4.5))]
    backdoor(h, yb(0)-.006, 0, 1.22); steps(h, V((1.02, yb(1)-.002, .4)), V((1.02, yb(1)-.002, H-.1)), -Y, w=.36)
    soft(S, W, GX, c, g, bars, (.54, .54, 2.60), .62, (2.36, .47), (2.56, .455), PROF, .1016, ((L-.26, .159, .02, .005),), 91, 1.8, .24, (2.66, .125, .42))
    return done(S, base, h, c, g, bars, GX)
