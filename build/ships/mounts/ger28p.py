"""28 cm/52 triple turret, Drh LC/28, of the Deutschland, the Admiral Scheer and the Admiral Graf Spee, traced off photographs: the Scheer's forward turret from her port bow with the guns up (NH 104024) and the Deutschland's from above with her roof going on, one house and two cameras fitted together (trace/spj.py); the Luetzow's face from close ahead for the slots and the sight ports.
A long low house whose flanks widen aft, its roof rising from the face to a crest abreast the guns' pivots and falling again behind, the rangefinder's round-ended arms out of its slopes. The outside only."""
from gerturret import *
GX = (-2.75, 0, 2.75); L = 10.9
SPEC = dict(name='28 cm/52 triple turret, Drh LC/28 (Deutschland class)', category='Main battery', caliber_mm=283, bore_length_m=13.9, barrel_count=3, spacing=2.75, trunnion=(0, 2.60, 1.30), muzzle=L, recoil=.90, elev=(-8, 40), traverse=(-145, 145),
            view=3.2, centre=(-.3, 2.4, 1.5), ortho=28, side=(0, 1.8, 1.2), hero=(-5.9, 7.2, 2.6), hero2=(5.6, 7.0, 3.0), rear=(-5.0, -7.4, 3.3), show=12, check_elev=True, clear_r=0, gap=.01, mz=2.4)
A = Shell([(-6.21, .41, 5.02, 2.11, 4.05, 2.98), (.05, .41, 4.46, 2.13, 3.64, 3.595)], (4.66, .41, 3.98), (4.06, 2.13), (4.24, 2.24, 4.02), GX, .53, .60, 1.02)
def more(h, A, hi):
    for q in (-1, 1):
        [plug(h, A.at(q, y, v)[0], A.at(q, y, v)[1], .040) for y, v in ((4.06, .93), (4.14, .76), (4.22, .60), (4.31, .43), (4.40, .26), (4.48, .10))]; [plug(h, A.at(q, -6.05, v)[0], A.at(q, -6.05, v)[1], .040) for v in (.93, .72, .50, .28, .08)]
        [hi and h.rivet(*A.at(q, y, 1.22), .030) for y in [lerp(-6.0, 3.5, i/19) for i in range(20)] if abs(y+3.15) > 1.1]; P = [A.at(q, lerp(-6.0, 3.6, i/10), 1.17) for i in range(11)]; seam(h, P[0][0], P[-1][0], P[5][1], .010)
        [hi and h.rivet(*A.at(q, y, .10), .030) for y in [lerp(-2.2, 3.2, i/14) for i in range(15)]]; (a, n), (b, _) = A.at(q, -2.4, .035), A.at(q, 3.6, .035); h.bar([a, b], n, .20, .030)                                                                       # the bolted strip along the foot before her ladder
        seam(h, A.at(q, .05, 1.02)[0], A.at(q, .05, 1.98)[0], A.at(q, -.1, 1.5)[1], .012)
        # the periscope out of the slope, its foot faired into the plate, its bent lid standing open
        p, n = A.at(q, -.30, 1.46); h.lathe([(.245, -.50), (.235, .70), (.20, .74), (0, .74)], p, Z, U.sg(28)); F = F_(p+Z*.47+Y*.215, Y, Z); h.box((.34, .24, .05), F, 'bore', c=0); h.box((.30, .18, .056), F, 'glass', c=0); u = (Z-n*n.z).normalized(); s_ = n.cross(u); ring = [p+n*.012+(s_*math.cos(t)*.46+u*(math.sin(t)*.58-.12)) for t in [lerp(pi*1.05, pi*1.95, i/14) for i in range(15)]]; h.tube(ring, .022, 6 if hi else 3)
        o = p+Y*.34+Z*.20+n*.10; h.plate([o+V((q*.05*math.cos(t)*0, .17*math.cos(t), .0))+u*.13*math.sin(t)+n*.06*math.cos(t) for t in [2*pi*i/16 for i in range(16)]], n, .02)
        hatch(h, A.top(q*1.5, -2.4), .80, .80, A.rn(-2.4)); cowl(h, A.top(q*2.7, -4.9), .20, .28); cowl(h, A.top(q*1.1, -.9), .18, .24); eye(h, A.top(q*3.0, -1.6), A.rn(-1.6), Y, .07); eye(h, A.top(q*3.1, -5.6), A.rn(-5.6), Y, .07)
        for x, z, t in ((q*2.9, 1.25, 1.25),): F = F_(V((x, A.YR, z)), -Y, Z); h.box((.80, t, .05), F, c=.03 if hi else 0); h.box((.68, t-.14, .09), F, c=.03 if hi else 0); grab(h, F @ Matrix.Translation(V((.22*q, 0, .09))) @ Matrix.Rotation(pi/2, 4, 'Z'), .24, .07, .013); [h.lathe([(0, -.08), (.026, -.08), (.026, .08), (0, .08)], F @ V((-q*.37, e*t*.32, .06)), Z, 12 if hi else 6) for e in (-1, 1)]
    for x in GX: hi and [h.rivet(p+A.nr*.004, A.nr, .028) for p in resample([p for p in A.slot(x, A.w+.10) if p.y < A.topp[0]-.05], .28)]
    louvres(h, V((0, A.YR-.005, 2.35)), (0, -1, 0), 1.8, .55)
def build():
    r = [(.300, .5), (.352, .7), (.352, 5.80), (.318, 5.87), (.232, L-.50), (.214, L-.42), (.214, L-.03), (.206, L)]
    return german(SPEC, A, GX, r, .1415, ((5.82, .356, .035, .003),),
        dict(ring=(4.75, .36), lip=2.0, cuff=(1.2, 2.3, .385), drum=(1.08, -34, 96), ease=.03, curtain='bloomer', boxes=((1.375, 1.50, 1.05, .34),), peris=(), rf=(-3.15, 2.76, 5.70, 1.02, .60, .42), rfback=False, ladder=-1.9, lockers=(), jacks=(), knee=False, joints=[],
             hatches=(), vents=(), eyes=(), seams=(-4.2, -2.0), ribs=(), cross=(), door=(.70, 1.25, 1.05), more=more))
