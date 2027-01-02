"""46 cm/45 triple turret of the Yamato and Musashi: the outline off the side view in the Naval Technical Mission's report on the mounting, its plates, sights and the brows over the ports off the photograph of the
Yamato fitting out at Kure in September 1941. The outside only."""
from jdetail import *
GX = (-3.05, 0, 3.05); L = 16.10
SPEC = dict(name='46 cm/45 Type 94, triple (Yamato class)', category='Main battery', caliber_mm=460, bore_length_m=20.7, barrel_count=3, spacing=3.05, trunnion=(0, 4.20, 1.66), muzzle=L, recoil=1.43, elev=(-5, 45), traverse=(-150, 150),
            view=4.35, centre=(-.4, 5.4, 2.2), ortho=40, side=(0, 3.0, 1.6), hero=(-6.2, 6.4, 2.9), hero2=(5.8, 6.2, 3.2), rear=(-5.0, -7.2, 3.3), show=12, clear_r=0, gap=.02, mz=3.0)
W = Facets([(4.75, 6.95), (6.70, 3.10), (6.62, -6.60), (4.90, -11.10)], (1.45, 1.20, 1.05, .55), ((3.62, 2.98), (-5.20, 3.96)), 3.50)
LAD, GUS, FW = (-1.52, 1.52), (-4.2, -1.98, -1.06, 1.06, 1.98, 4.2), 9.1       # the ladders up the face, its gussets, the breadth of the step at its foot
def build():
    S = SPEC; hi, T0, base, h, c, g = start(S); h.dome = base.dome = 4; covered(W); footing(base, h, W, 6.35, hi); PW, P0, P1 = .96, 1.52, 3.10; YS = (1.6, -.9, -3.1, -5.2, -7.4, -9.4)
    W.solid(h, [(x, stad(PW, P0, P1, 34 if hi else 14)) for x in GX], chamfer=.05); h.lathe([(5.4, .102), (6.44, .102), (6.44, .16), (5.4, .16)], (0, 0, 0), Z, U.sg(88)); yr = W.YR; slabs(h, W, hi); keys(h, W, hi, step=.52); roofplates(h, W, YS, hi, cuts=(1.62,))
    for q in (-1, 1):
        sight2(h, W.frame(0, q, 4.55, 1.72), .24, .86); sight2(h, W.frame(1, q, .30, 1.86), .21, .74); sight2(h, W.frame(1, q, -3.6, 1.86), .19, .66)
        for y in (-.9, -5.0): a, b = W.side(1, q, y, .28)[0], W.side(1, q, y, W.top(0, y).z-.46)[0]; n = W.side(1, q, y, 1)[1]; h.bar([a, b], n, .20, .020); hi and [h.rivets([a+Y*e+n*.02, b+Y*e+n*.02], n, .40, .022) for e in (-.06, .06)]
        p, n = W.side(1, q, -2.25, .25); ladder(h, p, W.side(1, q, -2.25, W.top(0, -2.25).z-.10)[0], n, w=.42, mat='rail')
        rfhead(h, q, -8.55, 2.18, [(4.2, 1.24, .80), (6.9, 1.22, .78), (7.55, 1.12, .70), (8.02, 1.06, .64)], r=.30, face=(1.20, .98), flange=(5.35, 1.38, .94)); E = W.edge(q, .48); E[0] = E[0].lerp(E[1], .08); E[-1] = E[-2].lerp(E[-1], .95); rope(h, E, .80, 1.5)
        for y in (-9.9, -6.9, .9): lug(h, *W.side(W.which(y), q, y, .55), .075, .17)
        hi and h.tube([W.side(1, q, y, .95)[0]+W.side(1, q, y, .95)[1]*.10 for y in (2.2, -1.7)], .022, 7, 'rail'); hi and [h.tube([W.side(1, q, y, .95)[0], W.side(1, q, y, .95)[0]+W.side(1, q, y, .95)[1]*.10], .018, 6, 'rail') for y in (2.2, .9, -.5, -1.7)]
        ladder(h, V((q*2.9, yr, .35)), V((q*2.9, yr+.45, 3.1)), W.back[0], w=.42, mat='rail'); hi and [h.box((.10, .22, .10), F_(W.top(q*(W.edge(1, .7)[2].x-.25), y), W.roofn(y), Y), c=.02) for y in (.4, -2.2, -4.4)]
    for x in GX: colander(h, W, x, 1.08, 3.50, .58); hi and [hexb(h, W.M(x) @ V((a, b, 0)), W.nf, .030, .034, False) for a, b in resample2(stad(PW+.15, P0, P1, 40), .58)]
    for x in LAD: ladder(h, W.face(x, .40), W.face(x, W.slant-.05), W.nf, w=.36, mat='rail')
    for x in GUS: gusset(h, W, x, .62, .46)
    h.box((FW, .46, .045), F_(W.face(0, .03)+Y*.23, Z, Y), c=.01 if hi else 0); h.box((FW, .07, .09), F_(W.face(0, .03)+Y*.450, Y, Z), c=.01 if hi else 0)
    for x, y in ((-3.9, 2.0), (-1.55, 2.55), (1.55, 2.55), (3.9, 2.0)): dome(h, W.top(x, y), .32, .44)
    for q in (-1, 1): hatch(h, W.top(q*2.9, -3.9), .95, .95, W.rf[0]); cowl(h, W.top(q*2.3, -10.0), .28, .36); cowl(h, W.top(q*4.5, -1.9), .22, .30); eye(h, W.top(q*4.4, .6), W.rf[0], Y); q > 0 and periscope(h, W.top(0, -.2), .17, .44); locker_(h, W.top(q*3.1, -8.2), .55, .95, .42); hi and h.tube([W.top(q*2.2, .9)+Z*.06, W.top(q*2.2, -2.9)+Z*.06], .022, 6, 'rail')
    booth(h, W.top(0, -6.3), 1.15, 1.25, .46); backdoor(h, yr+.16, 0, 1.30, W.back[0]); [louvres(h, V((q*1.7, yr+.24, 1.75)), W.back[0], 1.0, .8) for q in (-1, 1)]
    n = V(W.back[0]).normalized(); o = W.G[-1]; zt = W.T[-1].z; xx = W.G[-1].x; at = lambda x, z: (V((x, (n.dot(o)-n.z*z)/n.y, z)), n); rearwall(h, at, [q*x for x in (.95, 2.45, xx*.86) for q in (-1, 1)], W.H0+.06, zt-.05, hi, rails=((.95, 3.25, xx*.80), (.95, -3.25, -xx*.80)), lines=((zt-.16, -xx*.96, xx*.96), (W.H0+.10, -xx*.98, xx*.98))); [lamp(h, at(q*1.25, zt-.5)[0], n, hi) for q in (-1, 1)]
    bagged(c, g, W, S, GX, (1.06, 1.60, 2.86, .85, .30, 1.15, .86, 2.75, .835), 11, 5)
    r = [(.775, .9), (.780, .96), (.780, 3.20), (.765, 3.26), (.712, 6.68), (.690, 6.74), (.640, 8.2), (.520, 12.2), (.442, L-1.1), (.430, L-.66), (.436, L-.46), (.470, L-.34), (.478, L-.28), (.478, L-.07), (.462, L)]
    return finish(S, base, h, c, g, GX, r, .230, ((6.71, .702, .05, .010), (L-.72, .434, .03, .006)), None)
def locker_(h, p, w, l, t): hi = not U.LOD; h.box((w, l, t), F_(p, Z, Y), c=.03 if hi else 0); hi and [h.box((.05, .09, .03), F_(p+V((w/2, v*l*.3, t*.72)), X, Z), c=.006) for v in (-1, 1)]; hi and grab(h, F_(p+Z*t, Z, Y), .2, .05, .010)
def resample2(P, step): return [(p.x, p.y) for p in resample([V((a, b, 0)) for a, b in P], step, closed=True)]
