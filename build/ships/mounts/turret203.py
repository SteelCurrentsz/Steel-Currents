"""20.3 cm/50 twin turret, Model C, of the Aoba class as rebuilt, traced off two photographs at once (aoj.py): the Aoba's No. 2 turret where she lay at Kure in 1945, and both forward turrets from the side off the Furutaka at full
speed in Sukumo Bay, 9 June 1939; the door, ladder, slit and rangefinder heads off the Aoba; the plan as the Takao's. The outside only."""
from trshield import *
GX = (-.95, .95); L = 8.0; F0 = .34; T0 = V((0, 1.20, F0+.96))
SPEC = dict(name='20.3 cm/50 twin, Model C (Aoba class)', category='Main battery', caliber_mm=203, bore_length_m=10.0, barrel_count=2, spacing=.95, trunnion=tuple(T0), muzzle=L, recoil=.70, elev=(-5, 40), traverse=(-150, 150),
            view=2.5, centre=(-.2, 1.9, 1.5), ortho=20, side=(0, 1.2, 1.0), hero=(-6.1, 6.2, 2.6), hero2=(5.7, 6.0, 3.0), rear=(-4.9, -7.0, 3.3), show=6, clear_r=0, gap=.01, mz=2.0)
Q = [(2.64, 0), (2.50, .55), (2.38, 1.00), (2.23, 1.34), (2.02, 1.62), (1.76, 1.82), (1.50, 1.93), (1.30, 1.97)]
PROF = [(.20, .5), (.205, .54), (.205, 2.9), (.200, 3.25), (.158, L-.5), (.150, L-.06), (.146, L)]
def build():
    hi, _t, base, h, c, g = start(SPEC); h.dome = base.dome = 4; sg = U.sg
    S = Shield(Q, 2.80, .24, (-1.0, -4.95, 2.15), .14, .42, F0, GX, (.45, .34, .02), wf=2.45, bk=(1, .87, .71, .53, .33, .11), pitch=.27); S.solid(h); S.skin(h, hi, (.16, .97), (-.45, -2.5), side=(1.05, .38, -1.0, -2.96, -4.05))
    for x in GX: S.sheet(h, x-.487, x+.487, .038, S.slots()[0]-.02, hi)
    R = 2.45; base.lathe([(R-.4, 0), (R+.30, 0), (R+.30, .03), (R+.06, .05), (R+.06, .20), (R-.4, .20)], (0, 0, 0), Z, sg(96)); h.lathe([(R-.4, .215), (R+.02, .215), (R+.02, F0+.01), (R-.4, F0+.01)], (0, 0, 0), Z, sg(96)); hi and bolts(base, (0, 0, .032), Z, R+.19, 52, .018, .014)
    for i, x in enumerate(GX): sack(c, S, x, T0, 2.05, .43, hi, seed=i+5, sag=.24, deep=1.5); sleeve(g, T0+X*x, 1.35, .39, 3.10, .222, hi, seed=i+5)
    va = S.v_of(F0+.95); vb = S.D[-1]
    for x in (-1.78, 0, 1.78): S.window(h, hi, x, va+(vb-va)*.46, w=.52, t=.62)
    for x in (-1.80, 1.80): p, n = S.at(S.v_of(F0+.52)); F = F_(V((x, p.y, p.z))+n*(S.OFF+S.TH), n, Z); h.box((.46, .34, .016), F, c=.005 if hi else 0); hi and [hexb(h, F @ V((a*.19, b*.13, .016)), n, .012, .010, False) for a in (-1, 1) for b in (-1, 1)]
    top = S.top; crossfinder(h, S, hi, -4.35, top(0, 0).z+.30, 3.00, a=.22, b=.18, head=(.62, 1.25, .88), legs=(.50, 1.25), lens='end')
    boxhood(h, top(0, .62), Z, .40, .44, .28); booth(h, top(0, -1.2), .62, .62, .24)
    for x in (-1, 1): hatch(h, top(x*1.15, -2.05), .62, .62)
    cowl(h, top(.0, -2.75), .14, .18)
    if hi:
        for q in (-1, 1): e = lambda y: top(q*(S.half(y, S.zr)-.16), y); P = [e(1.0), e(-1.0), e(-3.2)]; h.tube([P[0], P[0]+Z*.10, P[1]+Z*.10, P[2]+Z*.10, P[2]], .012, 5, 'rail'); [h.tube([p, p+Z*.10], .010, 4, 'rail') for p in (e(.3), e(-.4), P[1], e(-2.1))]
    for q in (-1, 1):
        n = S.sn(q, 9); nt = S.sn(q, -9); w = lambda y, z, o=.026: S.side(q, y, F0+z)+S.sn(q, y)*o
        ladder(h, w(.70, .10), w(.70, 1.98), n, w=.34, step=.26, mat='rail')
        up = (S.side(q, .5, 1)-S.side(q, .5, 0)).normalized(); D = F_(w(-.05, .86), n, up); A = lambda r, e: [D @ V((r*math.cos(a), .36+r*math.sin(a), e)) for a in [pi*k/8 for k in range(9)]]+[D @ V((-r, -.62, e)), D @ V((r, -.62, e))]      # a round-headed door with its coaming
        h.tube(A(.31, .012), .026, 6 if hi else 4, closed=True); h.plate(A(.285, .006), n, .016); hi and [h.box((.15, .05, .03), D @ Matrix.Translation(V((-q*.24, b, .022)))) for b in (-.42, .30)]; hi and h.tube([D @ V((q*.17, -.10, .02)), D @ V((q*.17, -.10, .08)), D @ V((q*.17, .10, .08)), D @ V((q*.17, .10, .02))], .012, 5, 'rail')
        D = F_(w(-2.28, 1.34), nt, up); h.box((.92, .22, .02), D, 'dark'); h.tube([D @ V((a, b, .012)) for a, b in ((-.47, -.10), (-.40, -.15), (.40, -.15), (.47, -.10), (.47, .12), (-.47, .12))], .018, 5 if hi else 3, closed=True); h.plate([D @ V(p) for p in ((-.50, .14, .02), (.50, .14, .02), (.47, .09, .20), (-.47, .09, .20))], D.to_3x3() @ V((0, 1, .3)), .016)      # the long slit under its hood
        for y in (1.95, -3.4): lug(h, w(y, .28), S.sn(q, y), .045, .08)
    B = S.B; nB = len(B)//2
    for q in (-1,):
        a, b = (B[2], B[3]) if q < 0 else (B[nB-3], B[nB-2]); m_ = (a+b)/2; f = (b-a).normalized(); nb = V((-q*abs(f.y), -abs(f.x), 0)).normalized() if 0 else f.cross(Z).normalized(); nb = nb if nb.y < 0 else -nb; E = F_(V((m_.x, m_.y, F0+.90))+nb*.01+Y*(S.rake*.90/S.zt), nb, Z); hh, ww = 1.34, .60
        h.box((ww+.10, hh+.12, .03), E @ Matrix.Translation(V((.0, 0, .010))), c=.02 if hi else 0); h.box((ww, hh, .05), E @ Matrix.Translation(V((.0, 0, .035))), c=.03 if hi else 0)
        h.box((ww+.24, .03, .16), E @ Matrix.Translation(V((0, hh/2+.12, .07)))); hi and [h.box((.13, .05, .03), E @ Matrix.Translation(V((-ww/2+.02, e, .07)))) for e in (-.5, 0, .5)]; hi and h.tube([E @ V((.22, -.12, .06)), E @ V((.22, -.12, .13)), E @ V((.22, .12, .13)), E @ V((.22, .12, .06))], .012, 5, 'rail'); lamp(h, E @ V((0, hh/2+.30, .0)), nb, hi)
    a, b = B[nB-4], B[nB-3]; m_ = (a+b)/2; nb = (b-a).cross(Z).normalized(); nb = nb if nb.y < 0 else -nb
    for z in (1.48,): louvres(h, V((m_.x, m_.y+S.rake*z/S.zt, F0+z)), nb, .52, .36)
    return finish(SPEC, base, h, c, g, GX, PROF, .1016, (), None)
