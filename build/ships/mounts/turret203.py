"""20.3 cm/50 twin turret, Model C, of the Aoba class as rebuilt, traced: the side off the photograph of the Furutaka at full speed in Sukumo Bay, 9 June 1939, her guns square to the camera, checked on the Ashigara's;
the door, ladder, slit and rangefinder heads off the Aoba where she lay at Kure in 1945; the plan off the drawing in the U.S. Naval Technical Mission's report on the Navy's mounts. The outside only."""
from trshield import *
GX = (-.95, .95); L = 8.0; F0 = .34; T0 = V((0, 1.20, F0+.96))
SPEC = dict(name='20.3 cm/50 twin, Model C (Aoba class)', category='Main battery', caliber_mm=203, bore_length_m=10.0, barrel_count=2, spacing=.95, trunnion=tuple(T0), muzzle=L, recoil=.70, elev=(-5, 40), traverse=(-150, 150),
            view=2.35, centre=(-.2, 2.2, 1.6), ortho=20, side=(0, 1.2, 1.0), hero=(-6.1, 6.2, 2.6), hero2=(5.7, 6.0, 3.0), rear=(-4.9, -7.0, 3.3), show=6, clear_r=0, gap=.01, mz=2.0)
Q = [(2.65, 0), (2.46, .78), (2.36, 1.10), (2.18, 1.42), (1.92, 1.68), (1.60, 1.87), (1.34, 1.95), (1.18, 1.97)]
PROF = [(.20, .5), (.205, .54), (.205, 2.9), (.200, 3.25), (.158, L-.5), (.150, L-.06), (.146, L)]
def build():
    hi, _t, base, h, c, g = start(SPEC); h.dome = base.dome = 4; sg = U.sg
    S = Shield(Q, 2.55, .24, (-.85, -4.02, 1.60), .16, .20, F0, GX, (.44, .18, .02)); S.solid(h); S.skin(h, hi, (.95,), (-.35, -2.0), side=(1.55, .05, -.85, -2.55))
    R = 2.40; base.lathe([(R-.4, 0), (R+.30, 0), (R+.30, .03), (R+.06, .05), (R+.06, .20), (R-.4, .20)], (0, 0, 0), Z, sg(96)); h.lathe([(R-.4, .215), (R+.02, .215), (R+.02, F0+.01), (R-.4, F0+.01)], (0, 0, 0), Z, sg(96)); hi and bolts(base, (0, 0, .032), Z, R+.19, 52, .018, .014)
    for i, x in enumerate(GX): sack(c, S, x, T0, 2.35, .43, hi, seed=i+5, sag=.24); sleeve(g, T0+X*x, 1.35, .40, 3.20, .225, hi, seed=i+5)
    va = S.v_of(F0+.95); vb = S.D[-1]
    for x in (-1.78, 0, 1.78): S.window(h, hi, x, va+(vb-va)*.46, w=.52, t=.62)
    for x in (-1.80, 1.80): p, n = S.at(S.v_of(F0+.52)); F = F_(V((x, p.y, p.z))+n*(S.OFF+S.TH), n, Z); h.box((.46, .34, .016), F, c=.005 if hi else 0); hi and [hexb(h, F @ V((a*.19, b*.13, .016)), n, .012, .010, False) for a in (-1, 1) for b in (-1, 1)]
    top = S.top; crossfinder(h, S, hi, -3.28, top(0, 0).z+.30, 3.10, a=.22, b=.18, head=(.62, 1.25, .88), legs=(.50, 1.25), lens=True)
    boxhood(h, top(0, .62), Z, .40, .44, .28); booth(h, top(0, -.9), .62, .62, .24)
    for x in (-1, 1): hatch(h, top(x*1.15, -1.55), .62, .62); boxhood(h, top(x*1.5, .55), Z, .34, .38, .22)
    cowl(h, top(.95, -2.55), .14, .18)
    for q in (-1, 1): slackrope(h, [top(q*(S.half(y, S.zr)-.10), y) for y in (.9, 0, -.9, -1.8, -2.55)], .74, (.72, .40))
    for q in (-1, 1):
        n = S.sn(q, 9); nt = S.sn(q, -9); w = lambda y, z, o=.026: S.side(q, y, F0+z)+S.sn(q, y)*o
        ladder(h, w(1.18, .10), w(1.18, 1.98), n, w=.34, step=.26, mat='rail')
        up = (S.side(q, .5, 1)-S.side(q, .5, 0)).normalized(); D = F_(w(.62, .92), n, up); A = lambda r, e: [D @ V((r*math.cos(a), .36+r*math.sin(a), e)) for a in [pi*k/8 for k in range(9)]]+[D @ V((-r, -.62, e)), D @ V((r, -.62, e))]      # a round-headed door with its coaming
        h.tube(A(.31, .012), .026, 6 if hi else 4, closed=True); h.plate(A(.285, .006), n, .016); hi and [h.box((.15, .05, .03), D @ Matrix.Translation(V((-q*.24, b, .022)))) for b in (-.42, .30)]; hi and h.tube([D @ V((q*.17, -.10, .02)), D @ V((q*.17, -.10, .08)), D @ V((q*.17, .10, .08)), D @ V((q*.17, .10, .02))], .012, 5, 'rail')
        D = F_(w(-1.30, 1.36), nt, up); h.box((.92, .22, .02), D, 'dark'); h.tube([D @ V((a, b, .012)) for a, b in ((-.47, -.10), (-.40, -.15), (.40, -.15), (.47, -.10), (.47, .12), (-.47, .12))], .018, 5 if hi else 3, closed=True); h.plate([D @ V(p) for p in ((-.50, .14, .02), (.50, .14, .02), (.47, .09, .20), (-.47, .09, .20))], D.to_3x3() @ V((0, 1, .3)), .016)      # the long slit under its hood
        for y in (1.95, -.45): lug(h, w(y, .28), n, .045, .08)
        louvres(h, w(-3.0, .95), nt, .60, .42)
        hi and [h.tube([w(a, z, .03), w(a, z, .11), w(b, z, .11), w(b, z, .03)], .015, 6, 'rail') for a, b, z in ((.05, -.75, 1.05), (2.05, 1.5, 1.05))]
    B = S.B; yb = S.taper[1]-S.bow; nb = V((0, -S.zt, S.rake)).normalized(); backdoor(h, yb+.07, 0, F0+.95, nb); [louvres(h, V((q*.95, lerp(S.taper[1], yb, .5)+.14, F0+1.55)), nb, .44, .28) for q in (-1, 1)]; [lamp(h, V((q*.52, yb+.13, F0+1.60)), nb, hi) for q in (-1, 1)]
    return finish(SPEC, base, h, c, g, GX, PROF, .1016, (), None)
