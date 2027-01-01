"""20.3 cm/50 twin turret, Model E, of the Takao class, traced: the camera was worked out for the photograph of the Takao's forward turrets off Yokosuka on 20 March 1932 (two dozen marks on No. 1 turret),
the house's side off one of the Chokai at Yokosuka in June 1938, the plan off the arrangement drawing in the U.S. Naval Technical Mission's report on the Navy's mounts. The outside only."""
from trshield import *
GX = (-.95, .95); L = 8.0; F0 = .34; T0 = V((0, 1.20, F0+1.04))
SPEC = dict(name='20.3 cm/50 twin, Model E (Takao class)', category='Main battery', caliber_mm=203, bore_length_m=10.0, barrel_count=2, spacing=.95, trunnion=tuple(T0), muzzle=L, recoil=.70, elev=(-5, 55), traverse=(-150, 150),
            view=2.35, centre=(-.2, 2.2, 1.7), ortho=20, side=(0, 1.2, 1.0), hero=(-6.1, 6.2, 2.6), hero2=(5.7, 6.0, 3.0), rear=(-4.9, -7.0, 3.3), show=6, clear_r=0, gap=.01, mz=2.0)
Q = [(2.72, 0), (2.60, 1.00), (2.53, 1.24), (2.40, 1.50), (2.20, 1.76), (1.94, 1.97), (1.62, 2.11), (1.30, 2.17)]
PROF = [(.20, .5), (.205, .54), (.205, 2.9), (.200, 3.25), (.158, L-.5), (.150, L-.06), (.146, L)]
def build():
    hi, _t, base, h, c, g = start(SPEC); h.dome = base.dome = 4; sg = U.sg
    S = Shield(Q, 2.70, .30, (-.85, -4.35, 1.66), .30, .22, F0, GX, (.44, .20, .02)); S.solid(h); S.skin(h, hi, (.165, 1.07), (-.55, -2.35), side=(.95, -.85, -2.9))
    R = 2.45; base.lathe([(R-.4, 0), (R+.30, 0), (R+.30, .03), (R+.06, .05), (R+.06, .20), (R-.4, .20)], (0, 0, 0), Z, sg(96)); h.lathe([(R-.4, .215), (R+.02, .215), (R+.02, F0+.01), (R-.4, F0+.01)], (0, 0, 0), Z, sg(96)); hi and bolts(base, (0, 0, .032), Z, R+.19, 52, .018, .014)
    for i, x in enumerate(GX): sack(c, S, x, T0, 2.35, .43, hi, seed=i); sleeve(g, T0+X*x, 1.35, .40, 3.30, .225, hi, seed=i)
    va = S.v_of(F0+1.07); vb = S.D[-1]
    for x in (-1.80, 0, 1.80): S.window(h, hi, x, va+(vb-va)*.50, w=.60, t=.84)
    # the rangefinder athwart the roof
    top = S.top; crossfinder(h, S, hi, -.20, top(0, 0).z+.17, 3.16)
    # on the roof: the sighting hoods forward, hatches, a cowl, the lifting eyes, lifelines on light stanchions
    for x in (-1.45, 1.45): boxhood(h, top(x, .72), Z, .36, .40, .24)
    boxhood(h, top(0, .74), Z, .40, .44, .28)
    for x in (-1, 1): hatch(h, top(x*1.05, -2.75), .62, .62)
    cowl(h, top(.0, -3.4), .16, .21)
    for q in (-1, 1): slackrope(h, [top(q*(S.half(y, S.zr)-.10), y) for y in (1.0, .25)], .74, (.72, .40)); slackrope(h, [top(q*(S.half(y, S.zr)-.10), y) for y in (-1.1, -2.1, -3.1, -4.0)], .74, (.72, .40))
    for q in (-1, 1):
        n = S.sn(q, 9); nt = S.sn(q, -9); w = lambda y, z, o=.026: S.side(q, y, F0+z)+S.sn(q, y)*o
        ladder(h, w(.42, .10), w(.42, 2.2), n, w=.34, step=.27, mat='rail')
        zd = 1.05; D = F_(w(-3.55, zd), nt, Z); h.box((.72, 1.50, .035), D, c=.03 if hi else 0); h.box((.60, 1.38, .035), D @ Matrix.Translation(V((0, 0, .032))), c=.02 if hi else 0); hi and [h.box((.13, .05, .03), D @ Matrix.Translation(V((-q*.30, b, .062)))) for b in (-.5, .5)]; hi and h.tube([D @ V((q*.20, -.12, .07)), D @ V((q*.20, -.12, .12)), D @ V((q*.20, .12, .12)), D @ V((q*.20, .12, .07))], .012, 5, 'rail')
        for y in (1.9, -.5): lug(h, w(y, .30), n, .045, .08)
        louvres(h, w(-1.75, 1.60), nt, .62, .42)
        hi and [h.tube([w(a, z, .03), w(a, z, .11), w(b, z, .11), w(b, z, .03)], .015, 6, 'rail') for a, b, z in ((.1, -.75, 1.25), (1.75, .75, 1.25))]
    B = S.B; yb = S.taper[1]-S.bow; nb = V((0, -S.zt, S.rake)).normalized(); backdoor(h, yb+.13, 0, F0+1.05, nb); [louvres(h, V((q*.95, lerp(S.taper[1], yb, .5)+.27, F0+1.72)), nb, .44, .30) for q in (-1, 1)]; [lamp(h, V((q*.52, yb+.24, F0+1.75)), nb, hi) for q in (-1, 1)]
    return finish(SPEC, base, h, c, g, GX, PROF, .1016, (), None)
