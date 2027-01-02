"""180 mm/57 triple turret, MK-3-180, of the Kirov and Maxim Gorky classes, traced off photographs: the Kirov's own two forward turrets as they stand in St Petersburg, from ahead and from off her starboard bow, and a sister's pair from right ahead during the war. Three cameras and one house fitted together
(trace/so180.py; the third photograph fell on the house that the first two gave): the round house of bent plates, wider at its foot than its ring, the one broad opening for three guns in one cradle under a curtain of pale canvas, their stepped sleeves, a ladder either side, the round hoods with a pair of windows, the rangefinder's square windows standing out of her after flanks. The guns' length over all, lift and recoil are published figures, their pitch is the class's. The outside only."""
from itturret import *
from sovturret import *
GX = (-.82, 0, .82); L = 7.82
SPEC = dict(name='180 mm/57 triple turret, MK-3-180 (Kirov class)', category='Main battery', caliber_mm=180, bore_length_m=10.26, barrel_count=3, spacing=.82, trunnion=(0, .90, 1.65), muzzle=L, recoil=.60, elev=(-4, 48), traverse=(-150, 150),
            view=2.45, centre=(-.2, 1.3, 1.6), ortho=22, side=(0, .8, 1.1), hero=(-6.2, 7.4, 3.3), hero2=(6.0, 7.2, 3.7), rear=(-5.4, -7.4, 4.0), show=10, check_elev=True, clear_r=0, gap=.008, mz=2.2)
class House(Broad, Raked): pass
Z0 = .40; zr = lambda y: 2.91+.05*(2.04-y)
A = House([(fy, Z0, fx, 1.3, rx, zr(ry), ry-fy) for fy, fx, ry, rx in ((-5.00, 1.35, -4.78, 1.10), (-4.62, 2.15, -4.38, 1.70), (-3.90, 2.68, -3.62, 2.08), (-2.60, 3.18, -2.38, 2.40), (-1.10, 3.42, -1.16, 2.56), (.32, 3.45, -.14, 2.57), (1.60, 3.13, .96, 2.35), (2.36, 2.95, 1.62, 2.22), (2.79, 2.79, 1.99, 2.13))],
    (2.90, Z0, 2.22), (lerp(2.22, 1.85, .36), 1.3), (2.04, 2.91, 1.85), (0,), 1.255, 1.11, .90, kn=1.0, r=.34); A.mid = 2
def more(h, A, hi):
    k = 7 if hi else 3
    for q in (-1, 1):
        rfbox(h, q, -3.84, 2.50, 1.90, 3.88, .54, .69, .10, False); F = F_((q*3.56, -3.30, 2.76), Y, Z); M = lambda a, b, d: F @ Matrix.Translation(V((a, b, d))); h.box((.46, .70, .012), M(0, 0, 0), 'bore', c=0); h.box((.40, .62, .010), M(0, 0, .010), 'glass', c=0)   # the rangefinder's box and its square window
        [h.box((.07, .84, .070), M(e*.265, 0, 0), c=.020 if hi else 0) for e in (-1, 1)]; [h.box((.60, .07, .070), M(0, e*.385, 0), c=.020 if hi else 0) for e in (-1, 1)]; hi and [hexb(h, F @ V((e*.265, v*.33, .070)), Y, .013, .011, False) for e in (-1, 1) for v in (-1, -.33, .33, 1)]
        for z_ in (2.20, 2.55, 2.90): h.tube([V((q*3.88, -3.98, z_)), V((q*3.95, -3.98, z_)), V((q*3.95, -3.68, z_)), V((q*3.88, -3.68, z_))], .012, k, 'rail')
        hood2(h, A.top(q*1.92, 1.25), Y, .28, .46); studs(h, [A.face(q*1.345, z) for z in (1.20, 2.80)], A.nf, .155, .016)                    # the hoods; the bolts down either side of the opening
        for y in (-2.2, -.9, .55): (p, n), (r_, _) = A.at(q, y, .04), A.at(q, y, .98); seam(h, p, r_, n, .010); (p, n), (r_, _) = A.at(q, y, 1.02), A.at(q, y, 1.97); seam(h, p, r_, n, .010)
        for v in (.05, 1.94): studs(h, [A.at(q, y_, v)[0] for y_ in [lerp(-4.3, 2.4 if v < 1 else 1.7, i/24) for i in range(25)]], lambda p, v=v: A.at(q, p.y, v)[1], .22, .016)
        P = [A.face(q*.90+.19*math.cos(a), .70+.20*math.sin(a) if math.sin(a) < 0 else .70+.36*math.sin(a))+A.nf*.03 for a in [lerp(-pi-.9, .9, i/18) for i in range(19)]]; h.tube(P, .018, k, 'dark')                  # the loops hung under the opening
    ladderface(h, A, 1.62, .52, 2.84, w=.30); ladderface(h, A, -1.78, .52, 2.84, w=.28)
    for x, y in ((.95, -.6), (-.95, -2.6)): hatch(h, A.top(x, y), .76, .76, A.rn(y))
    for x, y, r in ((0, -1.1, .16), (1.3, -3.2, .14), (-1.35, .1, .13)): cowl(h, A.top(x, y), r, r*1.3)
    for x, y in ((1.9, .3), (-1.9, .3), (1.2, -4.2), (-1.2, -4.2)): eye(h, A.top(x, y), A.rn(y), Y, .06)
    F = F_(V((-.55, A.YR, 1.45)), -Y, Z); h.box((.80, 1.55, .035), F, c=.03 if hi else 0); h.box((.68, 1.42, .06), F, c=.03 if hi else 0); grab(h, F @ Matrix.Translation(V((.24, 0, .06))) @ Matrix.Rotation(pi/2, 4, 'Z'), .26, .06, .012); [h.box((.05, .12, .10), F @ Matrix.Translation(V((-.36, e, 0)))) for e in (-.5, .5)]; louvres(h, V((.55, A.YR-.005, 1.9)), (0, -1, 0), .62, .46)
def build():
    r = [(.205, .30), (.250, .38), (.250, 2.10), (.238, 2.16), (.222, 3.60), (.204, 3.64), (.178, 5.9), (.140, L-.34), (.138, L-.18), (.150, L-.14), (.150, L-.03), (.144, L)]; T0 = V(SPEC['trunnion'])
    W_ = german(SPEC, A, (0,), r, .090, ((2.13, .245, .024, .005), (3.62, .213, .022, .004)),
        dict(guns=GX, curtain='canvas', ring=(3.38, .38), lip=1.4, cuff=(1.36, 1.80, .252), drum=(1.18, -60, 76), band=.05, bandw=.12, pitch=.22, knee=False, boxes=(), peris=(), rf=None, ladder=None, lockers=(), jacks=(), skirt=None, joints=[], hatches=(), vents=(), eyes=(), seams=(-2.38, -.14), ribs=(), cross=(), roofrail=(), domes=(), more=more))
    h, c, g = (next(p for p in W_['parts'] if p.name == n) for n in ('Housing_Static', 'BlastBag', 'Elev_Group')); hi = not U.LOD
    lozenge(g, T0, GX, 1.32, .385); sleeves(g, T0, GX, 1.35, 2.08, .372, .275); k = 12 if hi else 5                                         # the folds of the curtain over the guns
    for i in range(9 if hi else 0): x = lerp(-1.08, 1.08, i/8); g.tube([T0+V((x+.03*math.sin(3*t+i), 1.186*math.cos(t), 1.186*math.sin(t))) for t in [lerp(.48, 1.34, j/k) for j in range(k+1)]], .016, 5, 'canvas')
    return W_
