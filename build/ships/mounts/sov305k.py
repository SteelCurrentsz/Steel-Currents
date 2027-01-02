"""305 mm/54 triple turret, MK-15, of the Kronshtadt and the Sevastopol, which were never finished: traced off her own drawings (the long section through the turret, a copy of the builder's side and plan of the ship, and the published perspective of her bow, A. M. Vasilyev and A. B. Morin).
A long low house: a face laid far back with the guns in tall round-footed slots, two ladders up it between them, a roof that climbs to a joint and runs level aft, flanks that lean in and swell over the ring, the rangefinder's square boxes flush with the roof. The outside only."""
from itturret import *
from sovturret import *
GX = (-2.40, 0, 2.40); YT, ZT = 2.84, 1.40; L = 12.23; Z0 = .35
SPEC = dict(name='305 mm/54 triple turret, MK-15 (Kronshtadt class)', category='Main battery', caliber_mm=305, bore_length_m=16.47, barrel_count=3, spacing=2.40, trunnion=(0, YT, ZT), muzzle=L, recoil=1.1, elev=(-3, 45), traverse=(-150, 150),
            view=4.0, centre=(-.3, 2.6, 1.8), ortho=36, side=(0, 1.4, 1.5), hero=(-8.6, 10.6, 5.0), hero2=(8.3, 10.8, 5.4), rear=(-7.6, -10.4, 6.2), show=10, check_elev=True, clear_r=0, gap=.02, mz=2.8)
S_ = [(-8.2, 3.30, 3.30, 3.47), (-7.2, 4.24, 3.53, 3.47), (-5.95, 5.50, 3.82, 3.47), (-4.6, 5.90, 4.00, 3.47), (-3.2, 6.05, 4.08, 3.47), (-.2, 6.02, 4.10, 3.21), (1.0, 5.86, 4.02, 3.105), (2.6, 5.15, 3.82, 2.965)]
A = Raked([(y, Z0, f, 1.55, r, z) for y, f, r, z in S_], (5.80, Z0, 3.58), (lerp(3.58, 3.55, .48), 1.55), (4.0, 2.845, 3.55), GX, .62, .66, .70, kn=1.0)
def more(h, A, hi):
    k = 7 if hi else 3
    for q in (-1, 1):
        case(h, (min(q*2.6, q*6.68), -5.20, 2.38), (max(q*2.6, q*6.68), -2.80, 3.50), c=.06); F = F_((q*5.95, -2.80, 2.96), Y, Z); M = lambda a, b, d: F @ Matrix.Translation(V((a, b, d))); h.box((.50, .74, .05), F, c=.02 if hi else 0); h.box((.34, .58, .012), M(0, 0, .046), 'bore', c=0); h.box((.28, .50, .014), M(0, 0, .046), 'glass', c=0); h.box((.62, .05, .22), M(0, .42, 0), c=.01 if hi else 0)
        (p, n), (r_, _) = A.at(q, -2.9, 1.6), A.at(q, -5.1, 1.6); h.plate([V((q*6.55, -2.86, 2.38)), V((q*(p.x*q-.05), -2.86, 2.38)), V((q*(A.at(1, -2.86, 1)[0].x-.02), -2.86, 1.75))], Y, .05)
        hi and [hexb(h, V((q*6.68, y, z)), X*q, .024, .018, False) for y in (-5.0, -4.3, -3.7, -3.0) for z in (2.5, 3.36)]; [h.tube([V((q*6.68, -4.2, z)), V((q*6.78, -4.2, z)), V((q*6.78, -3.8, z)), V((q*6.68, -3.8, z))], .016, k, 'rail') for z in (2.62, 2.92, 3.22)]
        for v in (.06, 1.94): studs(h, [A.at(q, lerp(-7.9, 5.5 if v < 1 else 3.8, i/30), v)[0] for i in range(31)], lambda p, v=v: A.at(q, p.y, v)[1], .44, .030)
        for y in (-5.95, -1.4, 1.3): (p, n), (r_, _) = A.at(q, y, .02), A.at(q, y, .995); seam(h, p, r_, n, .014); (p, n), (r_, _) = A.at(q, y, 1.005), A.at(q, y, 1.98); seam(h, p, r_, n, .014); [studs(h, [A.at(q, y+e, v)[0] for v in (.10, .5, .9)], n, .44, .027) for e in (-.14, .14)]; [studs(h, [A.at(q, y+e, v)[0] for v in (1.1, 1.5, 1.85)], n, .44, .027) for e in (-.14, .14)]
        (a, n), (b, _) = A.at(q, -.3, .05), A.at(q, -.3, 1.97); w = .19; [h.tube([a+Y*e*w, a+n*.12+Y*e*w, b+n*.12+Y*e*w, A.top(q*(A.half(-.3)-.32), -.3+e*w, .11), A.top(q*(A.half(-.3)-.32), -.3+e*w)], .018, k, 'rail') for e in (-1, 1)]; [h.tube([p-Y*w, p+Y*w], .013, 5 if hi else 3, 'rail', cap=False) for p in resample([a+n*.12, b+n*.12], .29)[1:-1]]
        studs(h, [A.face(q*3.42, z) for z in [lerp(.55, 2.7, i/5) for i in range(6)]], A.nf, .42, .032); studs(h, [A.face(q*x, .52) for x in (.2, 1.2, 2.4, 3.3)], A.nf, .42, .032)
        periscope(h, A.top(q*2.55, -2.35), A.rn(-2.35), hi); hatch(h, A.top(q*2.1, -6.3), .92, .92, A.rn(-6.3)); cowl(h, A.top(q*1.5, -4.6), .22, .30); cowl(h, A.top(q*2.5, -7.4), .18, .26)
        for x, y in ((3.0, 2.2), (3.6, -1.5), (2.8, -7.7)): eye(h, A.top(q*x, y), A.rn(y), Y, .08)
        for x in (1.20-.42, 1.20+.42): h.bar([A.face(q*x, .62), A.face(q*x, 2.80)], A.nf, .10, .03); hi and studs(h, [A.face(q*x, .74, .03), A.face(q*x, 2.7, .03)], A.nf, .30, .018)
        ladderface(h, A, q*1.20, .50, 2.78, w=.40); lamp(h, V((q*1.5, A.YR, 2.7)), (0, -1, 0), hi); louvres(h, V((q*2.45, A.YR-.005, 2.85)), (0, -1, 0), .9, .46)
        F = F_(V((q*2.35, A.YR, 1.45)), -Y, Z); h.box((.96, 1.75, .05), F, c=.03 if hi else 0); h.box((.80, 1.6, .09), F, c=.03 if hi else 0); grab(h, F @ Matrix.Translation(V((.28*q, 0, .09))) @ Matrix.Rotation(pi/2, 4, 'Z'), .28, .08, .014); [h.lathe([(0, -.10), (.030, -.10), (.030, .10), (0, .10)], F @ V((-q*.43, e*.56, .06)), Z, 12 if hi else 6) for e in (-1, 1)]
    h.box((2.3, 2.05, .16), F_(V((0, A.YR, 1.35)), -Y, Z), c=.04 if hi else 0); [h.box((1.04, 1.86, .05), F_(V((x, A.YR-.155, 1.35)), -Y, Z), c=.03 if hi else 0) for x in (-.55, .55)]; hi and [hexb(h, V((a, A.YR-.16, z)), -Y, .024, .020, False) for a in (-1.1, 0, 1.1) for z in (.5, .95, 1.4, 1.85, 2.25)]; F = F_(V((0, A.YR-.20, .40)), Z, Y); h.box((2.6, .42, .03), F, 'tread', c=0)
    studs(h, [V((lerp(-3.1, 3.1, i/12), A.YR, 3.28)) for i in range(13)], -Y, .46, .030); studs(h, [V((lerp(-3.1, 3.1, i/12), A.YR, .47)) for i in range(13)], -Y, .46, .030)
def build():
    f = lambda y: y-YT; r = [(.40, .40), (.49, .55), (.49, f(7.05)), (.47, f(7.10)), (.385, f(9.55)), (.365, f(9.60)), (.262, L-.80), (.258, L-.36), (.288, L-.24), (.288, L-.04), (.276, L)]
    return german(SPEC, A, GX, r, .1525, ((f(7.06), .480, .05, .008), (f(9.57), .374, .05, .007), (L-.14, .284, .15, .007)),
        dict(ring=(5.95, .34), lip=2.0, cuff=(1.34, 2.20, .515), drum=(1.22, -40, 84), ease=.03, curtain='bloomer', band=.05, bandw=.12, pitch=.44, knee=False, boxes=(), peris=(), rf=None, ladder=None, lockers=(), jacks=(), skirt=None, joints=[], hatches=(), vents=(), eyes=(), seams=(-3.2, -6.0), ribs=((-3.1, 3.2, 1.25, 1.22),), cross=(), roofrail=(), domes=(), more=more))
