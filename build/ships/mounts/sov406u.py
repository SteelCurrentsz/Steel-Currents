"""406 mm triple turret of the Admiral Ushakov (a battleship of the Project 24 studies, never laid down): the house to the plan and heights the game's ship has off the owner's own pictures of her, the guns and the fittings those of the real 406 mm/50 B-37 and the Navy's turrets of her years, traced for the Sovetsky Soyuz.
A long house of flat plates, each leaning in, a sloped face, white bags drawn over the guns where they leave it. The outside only."""
from itturret import *
from sovturret import *
GX = (-2.67, 0, 2.67); L = 13.3
SPEC = dict(name='406 mm/50 triple turret of the Admiral Ushakov', category='Main battery', caliber_mm=406, bore_length_m=20.72, barrel_count=3, spacing=2.67, trunnion=(0, 5.35, 3.2), muzzle=L, recoil=1.46, elev=(-2, 45), traverse=(-150, 150),
            view=4.7, centre=(-.3, 4.6, 2.6), ortho=48, side=(0, 3.4, 2.4), hero=(-9.4, 11.8, 6.0), hero2=(9.0, 12.0, 6.4), rear=(-8.6, -11.4, 6.8), show=10, check_elev=True, clear_r=0, gap=.02, mz=3.6)
Z0 = 1.40; lo = [(-8.6, 4.55), (-7.9, 4.78), (-2.6, 6.15), (1.2, 6.40), (4.6, 6.10), (7.6, 4.90)]; tp = [(-8.0, 3.75), (-7.4, 3.88), (-2.4, 5.10), (1.0, 5.40), (4.0, 5.15), (6.2, 4.30)]; zr = [5.07, 5.10, 5.40, 5.42, 5.37, 5.22]
A = Raked([(a[0], Z0, a[1], 3.05, b[1], z, b[0]-a[0]) for a, b, z in zip(lo, tp, zr)], (9.10, Z0, 3.80), (lerp(3.80, 3.58, 1.65/3.72), 3.05), (7.30, 5.12, 3.58), GX, .78, 2.28, 1.34, kn=1.0)
def more(h, A, hi):
    k = 7 if hi else 3
    h.lathe([(3.0, .36), (5.86, .36), (5.86, 1.28), (5.98, 1.32), (5.98, 1.42), (3.0, 1.42)], (0, 0, 0), Z, U.sg(112))
    for i in range(24): t = 2*pi*(i+.5)/24; u = V((math.cos(t), math.sin(t), 0)); h.plate([u*5.84+Z*.38, u*5.97+Z*1.30, u*5.84+Z*1.30], Z.cross(u), .03)
    for q in (-1, 1):
        for v in (.06, 1.93): studs(h, [A.at(q, lerp(-8.2, 7.0 if v < 1 else 5.7, i/32), v)[0] for i in range(33)], lambda p, v=v: A.at(q, p.y, v)[1], .46, .034)
        for y in (-5.4, -2.5, 1.1, 4.3): (p, n), (r_, _) = A.at(q, y, .02), A.at(q, y, .995); seam(h, p, r_, n, .016); (p, n), (r_, _) = A.at(q, y, 1.005), A.at(q, y, 1.98); seam(h, p, r_, n, .016); [studs(h, [A.at(q, y+e, v)[0] for v in (.10, .5, .9)], n, .46, .030) for e in (-.15, .15)]; [studs(h, [A.at(q, y+e, v)[0] for v in (1.1, 1.5, 1.85)], n, .46, .030) for e in (-.15, .15)]
        # the irons up her flank, a hand line under the roof's edge, the folded stage and ladder
        for z_ in [i*.30 for i in range(1, 12)]: p, n = A.at(q, 2.3, min(1.95, 2*z_/3.9)); s = n.cross(Z).normalized(); h.tube([p+s*.21, p+s*.21+n*.12, p-s*.21+n*.12, p-s*.21], .017, k, 'rail')
        P = [A.at(q, lerp(-7.6, -2.9, i/8), 1.72) for i in range(9)]; h.tube([p+n*.09 for p, n in P], .018, k, 'rail'); [h.tube([p, p+n*.09], .014, k, 'rail', cap=False) for p, n in P[::2]]
        a, n = A.at(q, -.6, 1.02); f = V((0, 1, 0)); o = n.copy(); o.z = 0; o.normalize(); h.box((1.2, .62, .05), F_(a+o*.30, Z, f), 'tread', c=0); [h.bar([a+f*e+Z*-.02+o*.60, a+f*e-Z*.55+o*.02], f, .05, .05) for e in (-.5, .5)]; R0 = [a+f*.58+o*.02, a+f*.58+o*.60, a-f*.58+o*.60]
        for z_ in (.5, .95): h.tube([p+Z*z_ for p in R0], .017, k, 'rail')
        [h.tube([p, p+Z*.95], .018, k, 'rail', cap=False) for p in R0]; b0, b1 = a-f*.60+o*.06, a-f*1.9-Z*1.45+o*.34
        for e in (0, .5): h.bar([b0+o*e, b1+o*e], o, .12, .035)
        for i in range(6): c_ = b0.lerp(b1, (i+.5)/6)+o*.25; h.box((.20, .50, .03), F_(c_, Z, f), 'tread', c=0)
        h.tube([b0+o*.52+Z*.95, b1+o*.52+Z*.9], .017, k, 'rail'); h.tube([b1+o*.52, b1+o*.52+Z*.9], .017, k, 'rail')
        studs(h, [A.face(q*(lerp(3.80, 3.58, (z-Z0)/3.72)-.15), z) for z in [lerp(1.7, 4.95, i/7) for i in range(8)]], A.nf, .44, .036); [studs(h, [A.face(q*(2.67/2+2.67*j)+e*.20, z) for z in [lerp(1.75, 4.9, i/8) for i in range(9)]], A.nf, .42, .030) for j in (0,) for e in (-1, 1)]
        periscope(h, A.top(q*4.35, 3.1), A.rn(3.1), hi); periscope(h, A.top(q*2.6, 5.4), A.rn(5.4), hi)
        hatch(h, A.top(q*1.0, -3.6), .85, .85, A.rn(-3.6)); hatch(h, A.top(q*2.9, .4), .85, .85, A.rn(.4)); cowl(h, A.top(q*2.9, -6.6), .24, .32); cowl(h, A.top(q*1.6, 1.9), .20, .28)
        for x, y in ((3.3, 5.6), (4.2, -1.4), (3.2, -7.3)): eye(h, A.top(q*x, y), A.rn(y), Y, .09)
        F = F_(V((q*1.7, -8.60+.60*(1.0/3.67), 2.55)), V((0, -3.67, .60)).normalized(), Z); h.box((.86, 1.75, .05), F, c=.03 if hi else 0); h.box((.72, 1.60, .10), F, c=.03 if hi else 0); grab(h, F @ Matrix.Translation(V((.24*q, 0, .10))) @ Matrix.Rotation(pi/2, 4, 'Z'), .30, .08, .015); [h.lathe([(0, -.10), (.032, -.10), (.032, .10), (0, .10)], F @ V((-q*.40, e*.56, .07)), Z, 12 if hi else 6) for e in (-1, 1)]
        for i in range(10): z_ = 1.75+.33*i; yb = -8.60+.60*(z_-Z0)/3.67; h.tube([V((q*3.2-.2, yb, z_)), V((q*3.2-.2, yb-.13, z_)), V((q*3.2+.2, yb-.13, z_)), V((q*3.2+.2, yb, z_))], .017, k, 'rail')
    for x in (-1.9, 1.9): a, b = A.top(x, 5.8, .03), A.top(x, -7.3, .03); h.bar([a, b], Z, .09, .02)
    for y in (3.4, -2.2, -5.4): w_ = A.half(y)-.30 if hasattr(A, 'half') else 3.5; h.bar([A.top(-w_, y, .03), A.top(w_, y, .03)], Z, .09, .02)
    b0, b1 = A.top(0, -7.9), A.top(0, -7.9); louvres(h, V((0, -8.17, 4.15)), (0, -1, 0), 1.5, .55)
def build():
    r = [(.50, .40), (.62, .55), (.62, 5.0), (.585, 5.08), (.510, 9.0), (.487, 9.08), (.345, L-.95), (.338, L-.42), (.370, L-.28), (.370, L-.05), (.355, L)]
    return german(SPEC, A, GX, r, .203, ((5.04, .610, .06, .009), (9.04, .500, .05, .008), (L-.165, .366, .17, .008)),
        dict(ring=(5.98, .36), lip=3.0, cuff=(1.95, 3.05, .655), drum=(1.62, -36, 100), ease=.03, curtain='white', band=.05, bandw=.12, pitch=.46, knee=False, boxes=(), peris=(), rf=None, ladder=None, lockers=(), jacks=(), skirt=None, joints=[], hatches=(), vents=(), eyes=(), seams=(), ribs=(), cross=(), roofrail=(), domes=(), more=more))
