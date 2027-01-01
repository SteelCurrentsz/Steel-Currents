"""20.3 cm/50 twin turret, Model E, of the Takao class, traced off two photographs at once: the Takao's forward turrets off Yokosuka on 20 March 1932, from ahead, and the Chokai's Nos. 2 and 3 turrets at Yokosuka on 18 June 1938,
from the side (one house fitted to all three, tkj.py); the plan and the gun's reach checked on the ships' general arrangement drawing and the U.S. Naval Technical Mission's sketch of the mount. The outside only."""
from trshield import *
GX = (-.95, .95); L = 8.0; F0 = .34; T0 = V((0, 1.20, F0+1.02))
SPEC = dict(name='20.3 cm/50 twin, Model E (Takao class)', category='Main battery', caliber_mm=203, bore_length_m=10.0, barrel_count=2, spacing=.95, trunnion=tuple(T0), muzzle=L, recoil=.70, elev=(-5, 55), traverse=(-150, 150),
            view=2.6, centre=(-.2, 1.7, 1.6), ortho=20, side=(0, 1.2, 1.0), hero=(-6.1, 6.2, 2.6), hero2=(5.7, 6.0, 3.0), rear=(-4.9, -7.0, 3.3), show=6, clear_r=0, gap=.01, mz=2.0)
Q = [(2.90, 0), (2.85, .55), (2.75, 1.05), (2.60, 1.42), (2.41, 1.69), (2.12, 1.94), (1.80, 2.09), (1.45, 2.17)]
PROF = [(.20, .5), (.205, .54), (.205, 2.9), (.200, 3.25), (.158, L-.5), (.150, L-.06), (.146, L)]
def build():
    hi, _t, base, h, c, g = start(SPEC); h.dome = base.dome = 4; sg = U.sg
    S = Shield(Q, 2.92, .34, (-1.20, -5.50, 2.14), .14, .46, F0, GX, (.46, .36, .02), wf=2.52, bk=(1, .87, .71, .53, .33, .11), mid=1.02, pitch=.285); S.solid(h); S.skin(h, hi, (.16, 1.10), (-.60, -3.0), side=(.75, -1.20, -3.35))
    for x in GX: S.sheet(h, x-.497, x+.497, .038, S.slots()[0]-.02, hi)
    R = 2.50; base.lathe([(R-.4, 0), (R+.30, 0), (R+.30, .03), (R+.06, .05), (R+.06, .20), (R-.4, .20)], (0, 0, 0), Z, sg(96)); h.lathe([(R-.4, .215), (R+.02, .215), (R+.02, F0+.01), (R-.4, F0+.01)], (0, 0, 0), Z, sg(96)); hi and bolts(base, (0, 0, .032), Z, R+.19, 52, .018, .014)
    for i, x in enumerate(GX): sack(c, S, x, T0, 2.10, .43, hi, seed=i, mat='canvas', sag=.26, deep=1.5); sleeve(g, T0+X*x, 1.35, .39, 3.25, .222, hi, seed=i, mat='canvas')
    va = S.v_of(F0+1.10); vb = S.D[-1]
    for x in (-1.80, 0, 1.80): S.window(h, hi, x, va+(vb-va)*.50, w=.62, t=.86)
    top = S.top; zf = F0+2.17; trunkfinder(h, S, hi, -5.0, -3.62, -2.97, F0+1.93, zf+.24, F0+2.90, 3.52)
    # on the roof, off the plan: the trainer's hood behind the middle port, a mushroom cowl, a long ventilator set askew, hatches forward of the rangefinder, jackstays
    boxhood(h, top(0, .45), Z, .66, 1.15, .22); cowl(h, top(0, -.95), .17, .20)
    D = Matrix.Translation(top(1.05, -1.75)) @ Matrix.Rotation(math.radians(48), 4, 'Z'); h.box((1.45, .46, .20), D @ Matrix.Translation(V((0, 0, .10))), c=.07 if hi else 0); hi and [h.box((.03, .48, .21), D @ Matrix.Translation(V((e, 0, .105))), c=.004) for e in (-.42, 0, .42)]
    hatch(h, top(-1.15, -2.0), .62, .62)
    for q in (-1, 1):
        n = S.sn(q, 9); w = lambda y, z, o=.026: S.side(q, y, F0+z)+S.sn(q, y)*o
        ladder(h, w(-.72, .06), w(-.72, 2.16), n, w=.34, step=.27, mat='rail'); lug(h, top(q*1.75, 1.0), Z, .05, .10); lug(h, top(q*1.55, -2.55), Z, .05, .10)
        if hi:
            e = lambda y: top(q*(S.half(y, S.zr)-.16), y); P = [e(1.1), e(-1.2), e(-2.7)]; h.tube([P[0], P[0]+Z*.10, P[1]+Z*.10, P[2]+Z*.10, P[2]], .012, 5, 'rail'); [h.tube([p, p+Z*.10], .010, 4, 'rail') for p in (e(.35), e(-.45), P[1], e(-1.95))]
        for y in (1.9, -2.9): lug(h, w(y, .30), S.sn(q, y), .045, .08)
    # the back: a door under a ledge to port of the middle, as the Chokai's shows, with a lamp over it, louvres high up on the other side
    B = S.B; nB = len(B)//2
    for q in (-1,):
        a, b = (B[2], B[3]) if q < 0 else (B[nB-3], B[nB-2]); m_ = (a+b)/2; f = (b-a).normalized(); nb = V((-q*abs(f.y), -abs(f.x), 0)).normalized() if 0 else f.cross(Z).normalized(); nb = nb if nb.y < 0 else -nb; E = F_(V((m_.x, m_.y, F0+1.0))+nb*.01+Y*(S.rake*1.0/S.zt), nb, Z); hh, ww = 1.42, .62
        h.box((ww+.10, hh+.12, .03), E @ Matrix.Translation(V((.0, 0, .010))), c=.02 if hi else 0); h.box((ww, hh, .05), E @ Matrix.Translation(V((.0, 0, .035))), c=.03 if hi else 0)
        h.box((ww+.24, .03, .16), E @ Matrix.Translation(V((0, hh/2+.12, .07)))); hi and [h.box((.13, .05, .03), E @ Matrix.Translation(V((-ww/2+.02, e, .07)))) for e in (-.5, 0, .5)]; hi and h.tube([E @ V((.22, -.12, .06)), E @ V((.22, -.12, .13)), E @ V((.22, .12, .13)), E @ V((.22, .12, .06))], .012, 5, 'rail'); lamp(h, E @ V((0, hh/2+.30, .0)), nb, hi)
    a, b = B[nB-4], B[nB-3]; m_ = (a+b)/2; nb = (b-a).cross(Z).normalized(); nb = nb if nb.y < 0 else -nb
    for z in (1.62,): louvres(h, V((m_.x, m_.y+S.rake*z/S.zt, F0+z)), nb, .52, .36)
    return finish(SPEC, base, h, c, g, GX, PROF, .1016, (), None)
