"""46 cm/45 triple turret of the Yamato and Musashi: the outline off the side view in the Naval Technical Mission's report on the mounting, its plates, sights and the brows over the ports off the photograph of the
Yamato fitting out at Kure in September 1941. The outside only."""
from jturret import *
GX = (-3.05, 0, 3.05); L = 16.10
SPEC = dict(name='46 cm/45 Type 94, triple (Yamato class)', category='Main battery', caliber_mm=460, bore_length_m=20.7, barrel_count=3, spacing=3.05, trunnion=(0, 4.20, 1.66), muzzle=L, recoil=1.43, elev=(-5, 45), traverse=(-150, 150),
            view=4.35, centre=(-.4, 5.4, 2.2), ortho=40, side=(0, 3.0, 1.6), hero=(-6.2, 6.4, 2.9), hero2=(5.8, 6.2, 3.2), rear=(-5.0, -7.2, 3.3), show=12, clear_r=0, gap=.02, mz=3.0)
W = Facets([(4.75, 6.95), (6.70, 3.10), (6.62, -6.60), (4.90, -11.10)], (1.45, 1.20, 1.05, .55), ((3.62, 2.98), (-5.20, 3.96)), 3.50)
def build():
    S = SPEC; hi, T0, base, h, c, g = start(S); ring(base, 6.35); PW, P0, P1 = .96, 1.52, 3.10
    W.solid(h, [(x, stad(PW, P0, P1, 34 if hi else 14)) for x in GX], chamfer=.05); h.lathe([(5.4, .07), (6.52, .07), (6.52, .15), (5.4, .15)], (0, 0, 0), Z, U.sg(110)); yr = W.YR
    for q in (-1, 1):
        joints(h, W, q, hi); ear(h, W.frame(0, q, 4.55, 1.62), .30, .55); ear(h, W.frame(1, q, .30, 1.72), .27, .46); ear(h, W.frame(1, q, -3.6, 1.72), .24, .42)
        for y in (-.9, -5.0): a, b = W.side(1, q, y, .25)[0], W.side(1, q, y, W.top(0, y).z-.12)[0]; n = W.side(1, q, y, 1)[1]; seam(h, a, b, n, .012); hi and [h.rivets([a+Y*e, b+Y*e], n, .30, .026) for e in (-.10, .10)]
        p, n = W.side(1, q, -2.25, .35); steps(h, p, W.side(1, q, -2.25, W.top(0, -2.25).z-.12)[0], n, w=.42)
        earbox(h, q, -8.55, 2.18, [(4.2, 1.24, .80), (6.9, 1.22, .78), (7.75, 1.10, .68), (8.02, 1.04, .62)], r=.34, win=(1.15, .74)); E = W.edge(q, .46); E[0] = E[0].lerp(E[1], .08); E[-1] = E[-2].lerp(E[-1], .95); rope(h, E, .78, 1.25)
        for y in (-9.9, -6.9, .9): lug(h, *W.side(W.which(y), q, y, .55))
        hi and h.tube([W.side(1, q, y, .82)[0]+W.side(1, q, y, .82)[1]*.10 for y in (2.4, -1.9)], .022, 7, 'rail'); hi and [h.tube([W.side(1, q, y, .82)[0], W.side(1, q, y, .82)[0]+W.side(1, q, y, .82)[1]*.10], .018, 6, 'rail') for y in (2.4, 1.0, -.5, -1.9)]
        steps(h, V((q*2.9, yr, .35))+W.back[0]*0, V((q*2.9, yr+.45, 3.1)), W.back[0], w=.42)
    seams(h, W, (1.6, -.9, -3.1, -5.2, -7.4, -9.4), hi); hi and [h.rivets([W.top(x, 3.2), W.top(x, -4.9)], W.rf[0], .24, .018) for x in (-1.52, 1.52)]; [seam(h, W.top(x, 3.4), W.top(x, -5.1), W.rf[0], .011) for x in (-1.62, 1.62)]
    for x in GX: brow(h, W, x, 1.06, 3.62, .34); hi and [hexb(h, W.M(x) @ V((a, b, 0)), W.nf, .026, .024, False) for a, b in resample2(stad(PW+.14, P0, P1, 40), .36)]
    for x in (-1.52, 1.52): a, b = W.face(x, .25), W.face(x, W.slant-.05); steps(h, a, b, W.nf, w=.40)
    h.box((8.6, .18, .06), F_(W.face(0, .03), -Z, Y), c=.01 if hi else 0)
    for x, y in ((-3.9, 2.0), (-1.55, 2.55), (1.55, 2.55), (3.9, 2.0)): dome(h, W.top(x, y), .30, .40)
    for q in (-1, 1): hatch(h, W.top(q*2.7, -3.9), .95, .95, W.rf[0]); cowl(h, W.top(q*3.9, -6.3), .28, .36); cowl(h, W.top(q*1.5, -9.9), .28, .36); cowl(h, W.top(q*4.6, -1.9), .22, .30); eye(h, W.top(q*4.4, .6), W.rf[0], Y); eye(h, W.top(q*3.6, -9.8), W.ra[0], Y); periscope(h, W.top(q*1.1, -.2), .17, .44)
    booth(h, W.top(0, -6.3), 1.15, 1.25, .46); cowl(h, W.top(0, -3.6), .30, .36); hatch(h, W.top(0, -8.4), .95, .95, W.ra[0]); backdoor(h, yr+.16, 0, 1.30, W.back[0]); [louvres(h, V((q*1.7, yr+.24, 1.75)), W.back[0], 1.0, .8) for q in (-1, 1)]
    bags(c, g, W, S, GX, (1.06, 1.60, 2.86, .85, .30, 1.15, 1.06, 2.75, .855), 11)
    r = [(.800, .9), (.806, .96), (.806, 3.9), (.800, 3.95), (.780, 3.98), (.705, 6.72), (.700, 6.76), (.580, 6.80), (.540, 9.2), (.475, 12.5), (.425, L-.7), (.420, L-.10), (.412, L)]
    return finish(S, base, h, c, g, GX, r, .230, ((3.93, .801, .05, .009), (6.72, .706, .05, .009), (L-.72, .426, .035, .007)), (2.80, 3.86, .806))
def resample2(P, step): return [(p.x, p.y) for p in resample([V((a, b, 0)) for a, b in P], step, closed=True)]
