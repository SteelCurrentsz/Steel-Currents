"""14 cm/50 3rd Year Type twin gunhouse of the Yubari: the section and the breadth off Hiraga's own drawing of a twin 14 cm mounting (University of Tokyo, Kashiwa Library), the door, the light and the white canvas at the guns off the photograph of the Yubari at anchor in 1924. The outside only."""
from trshield import *
GX = (-.50, .50); L = 5.75; F0 = .22; T0 = V((0, .95, F0+1.12))
SPEC = dict(name='14 cm/50 3rd Year Type, twin (Yubari)', category='Main battery', caliber_mm=140, bore_length_m=7.235, barrel_count=2, spacing=.50, trunnion=tuple(T0), muzzle=L, recoil=.45, elev=(-5, 30), traverse=(-150, 150),
            view=2.0, centre=(0, .9, 1.3), ortho=15, side=(0, .9, 1.1), hero=(-5.7, 6.2, 2.7), hero2=(5.7, 6.0, 3.0), rear=(-4.7, -6.6, 3.3), show=10, clear_r=0, gap=.01, mz=1.7)
Q = [(2.02, 0), (1.80, .72), (1.66, 1.12), (1.52, 1.46), (1.34, 1.74), (1.10, 1.95), (.84, 2.07), (.60, 2.11)]
PROF = [(.19, .5), (.195, .54), (.195, 2.2), (.187, 2.25), (.128, L-.42), (.122, L-.30), (.136, L-.16), (.140, L-.06), (.134, L-.01), (.126, L)]
def build():
    hi, _t, base, h, c, g = start(SPEC); h.dome = base.dome = 4; sg = U.sg
    S = Shield(Q, 1.92, .26, (.30, -2.35, 1.70), .10, .10, F0, GX, (.30, .55, .02), wf=1.70, pitch=.30); S.OFF = .03; S.solid(h); S.skin(h, hi, (.70, 1.46), (-.45, -1.35), side=(.60, -.45, -1.35))
    R = 1.72; base.lathe([(R-.4, 0), (R+.20, 0), (R+.20, .03), (R+.04, .045), (R+.04, .12), (R-.4, .12)], (0, 0, 0), Z, sg(84)); h.lathe([(R-.4, .135), (R, .135), (R, F0+.01), (R-.4, F0+.01)], (0, 0, 0), Z, sg(84)); hi and bolts(base, (0, 0, .032), Z, R+.12, 40, .016, .013)
    for i, x in enumerate(GX): sack(c, S, x, T0, 1.55, .32, hi, seed=i+31, sag=.16, deep=1.1); sleeve(g, T0+X*x, 1.10, .30, 2.10, .215, hi, seed=i+31)
    va = S.v_of(F0+.95); vb = S.D[-1]; top = S.top; zr = top(0, 0).z
    for x in (-1.22, 1.22): S.window(h, hi, x, va+(vb-va)*.16, w=.38, t=.30)
    for x in (-1.0, 1.0): boxhood(h, top(x, .30), Z, .40, .44, .24)
    booth(h, top(0, -.55), .60, .70, .26); [hatch(h, top(x*.85, -1.30), .58, .58) for x in (-1, 1)]; [cowl(h, top(x*1.30, -.55), .13, .18) for x in (-1, 1)]; [eye(h, top(x*1.35, y), Z, Y, .05) for x in (-1, 1) for y in (.2, -1.8)]
    for q in (-1, 1):
        w = lambda y, z, o=.026: S.side(q, y, F0+z)+S.sn(q, y)*o; up = (S.side(q, -1, 1)-S.side(q, -1, 0)).normalized()
        D = F_(w(-1.55, 1.0), S.sn(q, -1.6), up); h.box((.62, 1.44, .03), D, c=.03 if hi else 0); h.box((.50, 1.32, .035), D @ Matrix.Translation(V((0, 0, .028))), c=.02 if hi else 0); hi and [h.box((.13, .05, .03), D @ Matrix.Translation(V((-q*.26, b, .055)))) for b in (-.48, .48)]; hi and h.tube([D @ V((q*.17, -.12, .06)), D @ V((q*.17, -.12, .11)), D @ V((q*.17, .12, .11)), D @ V((q*.17, .12, .06))], .012, 5, 'rail')
        D = F_(w(.98, 1.45), S.sn(q, 1), up); h.box((.26, .30, .02), D, c=.01 if hi else 0); h.box((.19, .22, .01), D @ Matrix.Translation(V((0, 0, .018))), 'glass'); h.box((.34, .03, .12), D @ Matrix.Translation(V((0, .17, 0))), c=.005 if hi else 0)
        ladder(h, w(-.82, .12), w(-.82, 1.95), S.sn(q, -1), w=.34, step=.27, mat='rail'); [lug(h, w(y, .24), S.sn(q, y), .045, .08) for y in (1.2, -.2)]; h.bar([w(1.7, .05), w(-2.2, .05)], S.sn(q, 0), .07, .03); slackrope(h, [top(q*(S.half(y, S.zr)-.12), y) for y in (.3, -.7, -1.7)], .74, (.72, .40)); hi and h.tube([w(.5, 1.62, .03), w(.5, 1.62, .10), w(-.55, 1.62, .10), w(-.55, 1.62, .03)], .014, 6, 'rail')
    nb = V((0, -1, .05)).normalized(); yb = S.taper[1]-S.bow; [louvres(h, V((x, yb+.06, F0+1.5)), nb, .50, .34) for x in (-.85, .85)]; backdoor(h, yb-.0, 0, F0+.95, nb)
    return finish(SPEC, base, h, c, g, GX, PROF, .070, (), None)
