"""152 mm/57 twin turret, MK-4, of the Sovetsky Soyuz and the Kronshtadt, never fitted: traced off her published drawings of it (side, plan, ahead, behind), the gun off photographs of the 152 mm B-38 in the cruisers' turrets and ashore.
A house nearly as wide as it is long, its flanks swelling round the ring and leaning in, a face that stands upright to the guns' underside and lies back above, two tall slots, a domed periscope on either shoulder, two pairs of doors filling the back. The outside only."""
from itturret import *
from sovturret import *
GX = (-.725, .725); L = 7.71; Z0 = .35; YT, ZT = 1.60, 1.75
SPEC = dict(name='152 mm/57 twin turret, MK-4 (Sovetsky Soyuz)', category='Secondary battery', caliber_mm=152, bore_length_m=8.69, barrel_count=2, spacing=1.45, trunnion=(0, YT, ZT), muzzle=L, recoil=.55, elev=(-5, 45), traverse=(-150, 150),
            view=2.5, centre=(0, 1.6, 1.5), ortho=21, side=(0, 1.6, 1.6), hero=(-5.4, 6.9, 3.4), hero2=(5.2, 7.0, 3.6), rear=(-4.8, -6.2, 4.0), show=12, check_elev=True, clear_r=0, gap=.015, mz=2.5)
zr = lambda y: 3.04 if y < .04 else lerp(3.04, 2.91, (y-.04)/2.46)
R_ = [(-4.25, 2.45), (-3.5, 2.60), (-2.7, 2.77), (-1.4, 2.79), (0, 2.77), (.8, 2.62), (1.64, 2.40)]
H_ = [(-4.25, 2.46), (-3.55, 2.62), (-2.85, 2.79), (-1.45, 3.00), (0, 3.13), (1.0, 2.96), (1.95, 2.66)]
A = Kneed([(hy, Z0, hw, 1.54, rw, zr(ry), ry-hy) for (hy, hw), (ry, rw) in zip(H_, R_)], (3.15, Z0, 2.08), (3.15, 1.54), (2.50, 2.91, 2.08), GX, .39, 1.17, .36, kn=1.0)
def dooo(h, x0, x1, z0, z1, hi):
    """A pair of doors in one frame: hinges outboard, a dog and a pull on each leaf."""
    F = F_((0, A.YR, 0), -Y, Z); M = lambda x, z, d: F @ Matrix.Translation(V((-x, z, d))); xm, zm, w, t = (x0+x1)/2, (z0+z1)/2, x1-x0, z1-z0; h.box((w, t, .05), M(xm, zm, 0), c=.012 if hi else 0)
    for e in (-1, 1):
        xc = xm+e*w*.25; h.box((w*.5-.055, t-.10, .055), M(xc, zm, .045), c=.018 if hi else 0); h.tube([F @ V((-(xc+e*(w*.25-.10)), z, .10)) for z in (z0+.14, z1-.14)], .010, 5 if hi else 3, 'rail') if 0 else None
        [h.lathe([(0, -.075), (.022, -.075), (.022, .075), (0, .075)], F @ V((-(xm+e*(w*.5-.02)), z, .07)), Z, 10 if hi else 5) for z in (z0+.22, zm, z1-.22)]; grab(h, M(xm+e*.10, zm, .10) @ Matrix.Rotation(pi/2, 4, 'Z'), .24, .06, .011)
        if hi: [h.tube([F @ V((-(xc+e*.34), z, .10)), F @ V((-(xc-e*.30), z, .10))], .012, 5, 'rail') for z in (z0+.30, z1-.30)]; h.rivets([F @ V((-(xc+a*(w*.25-.06)), z0+.075 if b < 0 else z1-.075, .10)) for a in (-1, 1) for b in (-1,)], -Y, .11, .009); h.rivets([F @ V((-(xc+a*(w*.25-.06)), z1-.075, .10)) for a in (-1, 1)], -Y, .11, .009)
def more(h, A, hi):
    k = 6 if hi else 3
    for q in (-1, 1):
        for y in (-2.85, 0, .98): [seam(h, A.at(q, y+o0, a)[0], A.at(q, y+o1, b)[0], A.at(q, y, (a+b)/2)[1], .011) for a, b, o0, o1 in ((.03, .98, 0, 0), (1.02, 1.97, 0, 0))]; [studs(h, [A.at(q, y+e, v)[0] for v in (.08, .5, .94)], A.at(q, y+e, .5)[1], .27, .018) for e in (-.09, .09)]; [studs(h, [A.at(q, y+e, v)[0] for v in (1.06, 1.5, 1.93)], A.at(q, y+e, 1.5)[1], .27, .018) for e in (-.09, .09)]
        for v in (.06, 1.94): studs(h, [A.at(q, lerp(-4.1, 2.95 if v < 1 else 2.35, i/24), v)[0] for i in range(25)], lambda p, v=v: A.at(q, p.y, v)[1], .28, .020)
        studs(h, [A.face(q*1.98, z) for z in (.5, 1.0, 1.45)], A.nl, .28, .020); studs(h, [A.face(q*1.98, z) for z in (1.64, 2.2, 2.8)], A.nf, .28, .020); studs(h, [A.face(x, .47) for x in (q*.06, q*1.9)], A.nl, .30, .020)
        p = A.top(q*2.26, .49); n = A.rn(.49); h.lathe([(.46, -.03), (.46, .03), (.40, .045), (.36, .05), (.345, .13), (.325, .145), (0, .15)], p, n, U.sg(32)); hi and bolts(h, p+n*.03, n, .43, 14, .013, .011); dome(h, p+Z*.10, .215, .48); F = F_(p+Y*.19+Z*.33, Y, Z); h.box((.20, .17, .05), F, c=.01 if hi else 0); h.box((.145, .115, .010), F @ Matrix.Translation(V((0, 0, .05))), 'glass', c=0); h.box((.24, .020, .10), F @ Matrix.Translation(V((0, .10, 0))), c=.004 if hi else 0)      # the periscope's dome on its collar
        dooo(h, *sorted((q*.14, q*2.27)), 1.04, 2.45, hi)
        [h.box((.42, .26, .05), F_((q*.72, A.YR, z), -Y, Z), c=.012 if hi else 0) for z in (.50, .83)]; louvres(h, V((q*.72, A.YR-.045, .83)), (0, -1, 0), .30, .17); louvres(h, V((q*.72, A.YR-.045, .50)), (0, -1, 0), .30, .17)
        (a, n), (b, _) = A.at(q, -1.9, .05), A.at(q, -1.9, 1.95); w = .18; T_ = lambda e, o: A.top(q*(A.half(-1.9)-.30), -1.9+e*w, o); [h.tube([a+Y*e*w, a+n*.11+Y*e*w, b+n*.11+Y*e*w, T_(e, .10), T_(e, 0)], .015, k, 'rail') for e in (-1, 1)]; [h.tube([p-Y*w, p+Y*w], .011, k, 'rail', cap=False) for p in resample([a+n*.11, b+n*.11], .29)[1:-1]]
        hatch(h, A.top(q*1.1, -1.0), .66, .66, A.rn(-1.0)); cowl(h, A.top(q*1.75, -2.9), .15, .24); eye(h, A.top(q*2.35, -3.5), A.rn(-3.5), Y, .06); eye(h, A.top(q*1.7, 1.6), A.rn(1.6), Y, .06); lamp(h, V((q*2.36, A.YR, 2.72)), (0, -1, 0), hi)
        h.tube([A.at(q, -3.6, 1.5)[0], A.at(q, -3.6, 1.5)[0]+X*q*.08, A.at(q, -2.5, 1.5)[0]+X*q*.08, A.at(q, -2.5, 1.5)[0]], .012, k, 'rail')
    y = -1.05; h.box((.52, .30, .09), F_(A.top(0, .7), A.rn(.7), Y), c=.02 if hi else 0); studs(h, [V((lerp(-2.3, 2.3, i/10), A.YR, 2.93)) for i in range(11)], -Y, .28, .018)
    h.box((4.5, .34, .025), F_(V((0, A.YR-.17, Z0+.01)), Z, Y), 'tread', c=0)
def build():
    f = lambda y: y-YT; r = [(.235, .30), (.276, .40), (.276, f(3.10)), (.172, f(5.33)), (.160, f(5.36)), (.126, f(8.95)), (.124, L-.34), (.140, L-.20), (.140, L-.03), (.132, L)]
    return german(SPEC, A, GX, r, .076, ((f(5.345), .172, .035, .006), (L-.115, .139, .08, .004)),
        dict(ring=(3.08, .34), lip=1.1, cuff=(.78, 1.36, .300), drum=(.74, -44, 78), ease=.02, curtain='bloomer', band=.05, bandw=.09, pitch=.28, knee=False, boxes=(), peris=(), rf=None, ladder=None, lockers=(), jacks=(), skirt=None, joints=[], hatches=(), vents=(), eyes=(), seams=(-1.55,), ribs=(), cross=(), roofrail=(), domes=(), more=more))
