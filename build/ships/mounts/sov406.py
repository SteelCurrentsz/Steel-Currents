"""406 mm/50 triple turret, MK-1, of the Sovetsky Soyuz, which was never fitted: traced off the published drawings of her (the turret's own outline from the side, her plan, side, bow and stern views, A. M. Vasilyev and A. B. Morin) and, for the gun, off photographs of the one B-37 that was made, on its range mounting near Leningrad in 1940 and as it stands today.
The house is long and low: a face laid back by thirteen degrees, a roof that climbs aft to its joint and then runs level, flanks that lean far in and swell to thirteen metres, drawn in again aft, the rangefinder's armoured boxes high on either after flank. The outside only."""
from itturret import *
from sovturret import *
GX = (-2.70, 0, 2.70); L = 13.9
SPEC = dict(name='406 mm/50 triple turret, MK-1 (Sovetsky Soyuz)', category='Main battery', caliber_mm=406, bore_length_m=20.72, barrel_count=3, spacing=2.70, trunnion=(0, 4.27, 1.84), muzzle=L, recoil=1.46, elev=(-2, 45), traverse=(-150, 150),
            view=4.4, centre=(-.3, 3.6, 2.2), ortho=42, side=(0, 1.8, 1.8), hero=(-9.6, 11.8, 5.6), hero2=(9.2, 12.0, 6.0), rear=(-8.4, -11.4, 6.8), show=10, check_elev=True, clear_r=0, gap=.02, mz=3.3)
Z0 = .35
A = Raked([(-9.0, Z0, 3.60, 1.7, 3.60, 4.36), (-8.75, Z0, 3.76, 1.7, 3.63, 4.43), (-6.9, Z0, 4.86, 1.7, 4.00, 4.43), (-4.9, Z0, 6.02, 1.7, 4.34, 4.43), (-3.25, Z0, 6.42, 1.7, 4.46, 4.43), (-1.1, Z0, 6.60, 1.7, 4.50, 4.235), (1.0, Z0, 6.47, 1.7, 4.42, 4.045), (3.0, Z0, 5.92, 1.7, 4.25, 3.865), (4.86, Z0, 5.10, 1.7, 4.02, 3.70)],
    (6.99, Z0, 4.02), (lerp(4.02, 3.82, 1.35/3.105), 1.7), (6.25, 3.455, 3.82), GX, .69, 1.02, 1.28, kn=1.0)
def more(h, A, hi):
    k = 7 if hi else 3
    for q in (-1, 1):
        case(h, (min(q*3.0, q*6.74), -4.90, 3.27), (max(q*3.0, q*6.74), -2.60, 4.47), c=.07)                                                                           # the rangefinder's box, its window between two cheeks
        F = F_((q*6.02, -2.60, 3.86), Y, Z); M = lambda a, b, d: F @ Matrix.Translation(V((a, b, d))); h.box((.86, .72, .012), F, 'bore', c=0); h.box((.74, .60, .014), F, 'glass', c=0); [h.box((.10, 1.02, .30), M(e*.50, 0, 0), c=.02 if hi else 0) for e in (-1, 1)]; h.box((1.20, .09, .34), M(0, .48, 0), c=.02 if hi else 0); h.box((1.20, .08, .16), M(0, -.48, 0), c=.02 if hi else 0)
        hi and [hexb(h, V((q*6.74, y, z)), X*q, .026, .020, False) for y in (-4.7, -4.1, -3.4, -2.8) for z in (3.40, 4.28)]
        [h.tube([V((q*6.74, -3.95, z)), V((q*6.85, -3.95, z)), V((q*6.85, -3.55, z)), V((q*6.74, -3.55, z))], .016, k, 'rail') for z in (3.55, 3.85, 4.15)]
        for v in (.06, 1.93): studs(h, [A.at(q, lerp(-8.6, 6.0 if v < 1 else 5.3, i/30), v)[0] for i in range(31)], lambda p, v=v: A.at(q, p.y, v)[1], .46, .034)
        for y in (-5.9, -1.9, 2.0): (p, n), (r_, _) = A.at(q, y, .02), A.at(q, y, .995); seam(h, p, r_, n, .016); (p, n), (r_, _) = A.at(q, y, 1.005), A.at(q, y, 1.98); seam(h, p, r_, n, .016); [studs(h, [A.at(q, y+e, v)[0] for v in (.10, .5, .9)], n, .46, .030) for e in (-.15, .15)]; [studs(h, [A.at(q, y+e, v)[0] for v in (1.1, 1.5, 1.85)], n, .46, .030) for e in (-.15, .15)]
        (a, n), (b, _) = A.at(q, .55, .05), A.at(q, .55, 1.97); u = (b-a).normalized(); s = n.cross(u).normalized(); w = .20; [h.tube([a+s*e*w, a+s*e*w+n*.13+u*.06, b+s*e*w+n*.13, A.top(q*(A.half(.55)-.35), .55+e*w, .12), A.top(q*(A.half(.55)-.35), .55+e*w)], .020, k, 'rail') for e in (-1, 1)]; [h.tube([p-s*w, p+s*w], .014, 5 if hi else 3, 'rail', cap=False) for p in resample([a+n*.13, b+n*.13], .30)[1:-1]]                          # up the flank on to the roof
        studs(h, [A.face(q*(lerp(4.02, 3.82, (z-Z0)/3.1)-.17), z) for z in [lerp(.6, 3.25, i/6) for i in range(7)]], A.nf, .44, .036); studs(h, [A.face(q*x, .58) for x in (.2, 1.35, 2.7, 3.7)], A.nf, .44, .036)
        periscope(h, A.top(q*3.35, 1.55), A.rn(1.55), hi); hatch(h, A.top(q*2.5, -6.1), 1.0, 1.0, A.rn(-6.1)); cowl(h, A.top(q*2.0, -4.0), .26, .34); cowl(h, A.top(q*3.0, -7.9), .22, .30)
        for x, y in ((3.3, 4.2), (3.9, -1.4), (3.2, -8.2)): eye(h, A.top(q*x, y), A.rn(y), Y, .09)
        for x, z, t in ((q*2.55, 1.55, 1.9),): F = F_(V((x, A.YR, z)), -Y, Z); h.box((1.02, t, .05), F, c=.03 if hi else 0); h.box((.86, t-.16, .10), F, c=.03 if hi else 0); grab(h, F @ Matrix.Translation(V((.30*q, 0, .10))) @ Matrix.Rotation(pi/2, 4, 'Z'), .30, .08, .015); [h.lathe([(0, -.10), (.032, -.10), (.032, .10), (0, .10)], F @ V((-q*.46, e*t*.32, .07)), Z, 12 if hi else 6) for e in (-1, 1)]
    for x in (-1.35, 1.35): ladderface(h, A, x, .52, 3.38, w=.38)
    periscope(h, A.top(0, .60), A.rn(.6), hi)
    h.box((2.60, 1.42, .44), F_(V((0, A.YR, 1.39)), -Y, Z), c=.05 if hi else 0); [h.box((1.16, 1.20, .04), F_(V((x, A.YR-.44, 1.39)), -Y, Z), c=.03 if hi else 0) for x in (-.62, .62)]; hi and [hexb(h, V((a, A.YR-.44, z)), -Y, .028, .022, False) for a in (-1.24, 0, 1.24) for z in (.78, 1.2, 1.6, 2.0)]                       # the armoured door block at her back, its step under it
    F = F_(V((0, A.YR-.30, .42)), Z, Y); h.box((2.9, .62, .035), F, 'tread', c=0); [h.tube([V((x, A.YR, .05)), V((x, A.YR-.58, .41))], .024, k, 'rail') for x in (-1.3, 0, 1.3)]
    louvres(h, V((1.0*0, A.YR-.005, 3.35)), (0, -1, 0), 1.6, .60); P = [V((e*3.3, A.YR, 3.0)) for e in (-1, 1)]; [lamp(h, V((q*1.55, A.YR, 3.1)), (0, -1, 0), hi) for q in (-1, 1)]
    studs(h, [V((lerp(-3.4, 3.4, i/14), A.YR, 4.18)) for i in range(15)], -Y, .5, .034); studs(h, [V((lerp(-3.4, 3.4, i/14), A.YR, .50)) for i in range(15)], -Y, .5, .034)
def build():
    r = [(.50, .40), (.60, .55), (.60, 4.88), (.575, 4.95), (.505, 9.32), (.485, 9.38), (.338, L-.95), (.334, L-.42), (.366, L-.28), (.366, L-.05), (.352, L)]
    return german(SPEC, A, GX, r, .203, ((4.915, .590, .06, .009), (9.35, .497, .05, .008), (L-.165, .362, .17, .008)),
        dict(ring=(6.72, .34), lip=2.2, cuff=(1.66, 2.66, .628), drum=(1.42, -36, 100), ease=.03, curtain='bloomer', band=.05, bandw=.12, pitch=.46, knee=False, boxes=(), peris=(), rf=None, ladder=None, lockers=(), jacks=(), skirt=None, joints=[], hatches=(), vents=(), eyes=(), seams=(-3.25, -6.95, .15), ribs=((-3.2, 4.7, 1.45, 1.35),), cross=(), roofrail=(), domes=(), more=more))
