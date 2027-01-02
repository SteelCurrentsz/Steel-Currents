"""100 mm/56 twin turret, MK-14, of the Sovetsky Soyuz and the Kronshtadt (MZ-16 her sister mounting), never fitted: traced off her published drawings of it (side, plan, ahead, behind), the gun off the B-34 that was made.
A house as wide as its ring, upright to the height of the guns and leaning in above all round but aft, where its back is one plain curve; two slots that run over the face's edge and back along the roof, because the guns point nearly straight up; an oval hood either side on the face, one sight on the roof to starboard, one pair of doors in the port flank. The outside only."""
from itturret import *
from sovturret import *
GX = (-.385, .385); L = 5.03; Z0 = .35; YT, ZT = .37, 1.64
SPEC = dict(name='100 mm/56 twin turret, MK-14 (Sovetsky Soyuz)', category='Dual-purpose battery', caliber_mm=100, bore_length_m=5.6, barrel_count=2, spacing=.77, trunnion=(0, YT, ZT), muzzle=L, recoil=.55, elev=(-8, 85), traverse=(-180, 180),
            view=1.9, centre=(0, 1.1, 1.4), ortho=14, side=(0, 1.2, 2.0), hero=(-4.2, 5.2, 2.9), hero2=(4.1, 5.3, 3.0), rear=(-4.0, -4.6, 3.3), show=14, check_elev=True, clear_r=0, gap=.012, mz=2.2)
arc = lambda x: .08-math.sqrt(2.74**2-x*x); ZR = 2.72
A = Kneed([(arc(x), Z0, x, 1.86, x, ZR) for x in (.30, .66, 1.00, 1.30, 1.56, 1.76, 1.86)]+[(-1.63, Z0, 2.19, 1.86, 1.89, ZR, -.20), (-1.0, Z0, 2.20, 1.86, 1.89, ZR), (.06, Z0, 2.20, 1.86, 1.89, ZR)], (2.19, Z0, 2.19), (2.07, 1.86), (1.55, ZR, 1.89), GX, .262, 1.14, 1.40, kn=.12, hw=2.15)
A.qmin = .07
def oval(h, q, hi):
    """The layer's hood on the face: an oval socket, the brow over it, a slit looking ahead."""
    p = A.face(q*1.28, 1.37); n = A.nl; u = (Z-n*n.z).normalized(); s = n.cross(u); k = 28 if hi else 10; E = lambda a, b, d: [p+s*a*math.cos(t)+u*b*math.sin(t)+n*d for t in [2*pi*i/k for i in range(k)]]; loft(h, [E(.27, .22, -.02), E(.27, .22, .035), E(.225, .18, .05), E(.215, .17, .17), E(.17, .13, .21)]); hi and [hexb(h, p+s*.248*math.cos(t)+u*.20*math.sin(t)+n*.035, n, .012, .010, False) for t in [2*pi*i/12 for i in range(12)]]; F = F_(p+n*.205, n, u); h.box((.20, .10, .012), F, 'bore', c=0); h.box((.17, .07, .016), F, 'glass', c=0); h.box((.30, .025, .13), F_(p+n*.11+u*.155, n, u), c=.006 if hi else 0); h.box((.14, .17, .12), F_(p-s*q*-.30+n*.01, n, u), c=.014 if hi else 0)
def doors(h, hi):
    """The pair of doors standing proud of the port flank, the vent under them."""
    x = -2.21; F = F_((x, 0, 0), -X, Z); M = lambda y, z, d: F @ Matrix.Translation(V((F.inverted() @ V((x, y, z))).to_tuple()[:2]+(d,))); ym, zm, w, t = -.135, 1.28, 1.90, 1.24; h.box((w, t, .07), M(ym, zm, 0), c=.014 if hi else 0)
    for e in (-1, 1):
        yc = ym+e*w*.25; h.box((w*.5-.05, t-.09, .06), M(yc, zm, .065), c=.018 if hi else 0); [h.lathe([(0, -.075), (.022, -.075), (.022, .075), (0, .075)], V((x-.095, ym+e*(w*.5-.02), z)), Z, 10 if hi else 5) for z in (zm-.42, zm, zm+.42)]; a = V((x-.125, ym+e*.10, zm)); h.tube([a-Z*.12, a-Z*.12-X*.06, a+Z*.12-X*.06, a+Z*.12], .011, 6 if hi else 3, 'rail')
        if hi: [h.tube([V((x-.13, yc-.28, z)), V((x-.13, yc+.28, z))], .012, 5, 'rail') for z in (zm-.38, zm+.38)]; [h.rivets([V((x-.125, yc-.38, z)), V((x-.125, yc+.38, z))], -X, .11, .009) for z in (zm-.54, zm+.54)]
    h.box((.44, .30, .07), M(.34, .50, 0), c=.014 if hi else 0); louvres(h, V((x-.075, .34, .50)), (-1, 0, 0), .34, .20); h.tube([V((x, ym-w*.5, zm+t*.5+.05)), V((x-.06, ym-w*.5, zm+t*.5+.05)), V((x-.06, ym+w*.5, zm+t*.5+.05)), V((x, ym+w*.5, zm+t*.5+.05))], .012, 6 if hi else 3, 'rail')
def more(h, A, hi):
    k = 6 if hi else 3
    for q in (-1, 1):
        oval(h, q, hi)
        for v in (.06, 1.06, 1.93): studs(h, [A.at(q, lerp(-1.55 if v < 1 else -1.6, [2.0, 1.95, 1.45][int(v*1.01) if v < 1.5 else 2], i/16), v)[0] for i in range(17)], lambda p, v=v: A.at(q, p.y, v)[1], .22, .014)
        for y in (.95, -1.0): [seam(h, A.at(q, y, a)[0], A.at(q, y, b)[0], A.at(q, y, (a+b)/2)[1], .009) for a, b in ((.03, .98), (1.02, 1.97)) if q > 0 or a > 1 or y < 0]; [studs(h, [A.at(q, y+e, v)[0] for v in (1.10, 1.5, 1.88)], A.at(q, y+e, 1.5)[1], .2, .013) for e in (-.07, .07)]
        studs(h, [A.face(q*x, .46) for x in (.1, 2.05)], A.nl, .24, .014); studs(h, [A.face(q*lerp(2.07, 1.81, (z-1.95)/.7), z) for z in (1.95, 2.3, 2.62)], A.nf, .2, .014); studs(h, [A.face(q*2.07, z) for z in (.55, 1.1, 1.78)], A.nl, .2, .014)
        F = F_((q*.37, arc(.37), 1.59), -Y, Z); h.box((.42, .40, .045), F, c=.012 if hi else 0); h.box((.34, .32, .07), F, c=.016 if hi else 0); h.lathe([(0, -.14), (.018, -.14), (.018, .14), (0, .14)], F @ V((q*.20, 0, .06)), Z, 10 if hi else 5); grab(h, F @ Matrix.Translation(V((0, 0, .07))), .16, .05, .009)
        P = [V((q*x, arc(x), 0)) for x in (.05, .5, 1.0, 1.45, 1.80)]; [studs(h, [p+Z*z for p in P], lambda p: V((p.x, p.y-.08, 0)).normalized(), .22, .014) for z in (.47, 2.60)]; [h.tube([V((q*(x+e), arc(x+e), z)) for e, z in ((0, .5),)]+[V((q*x, arc(x), .5))], .01, 3, 'rail') for x in ()]
        for z in [.62+.30*i for i in range(7)]:
            c, d = V((q*1.18, arc(1.18), z)), V((q*1.50, arc(1.50), z)); n = V((1.34*q, arc(1.34)-.08, 0)).normalized(); h.tube([c, c+n*.10, d+n*.10, d], .012, k, 'rail')                                        # irons up the back
        hatch(h, A.top(q*.85, -1.2), .62, .62, Z); cowl(h, A.top(q*1.45, -.55), .13, .22); eye(h, A.top(q*1.65, 1.2), Z, Y, .05); eye(h, A.top(q*1.5, -1.6), Z, Y, .05); h.tube([A.at(q, 1.5, 1.45)[0], A.at(q, 1.5, 1.45)[0]+A.at(q, 1.5, 1.45)[1]*.07, A.at(q, .5, 1.45)[0]+A.at(q, .5, 1.45)[1]*.07, A.at(q, .5, 1.45)[0]], .012, k, 'rail')
        rope(h, [A.top(q*1.80, y) for y in (-1.5, -.55, .4)], .55, .9) if 0 else None
    [h.box((.60, 2.5, .02), F_(V((x, .72, .60)), Z, Y), 'dark', c=0) for x in GX]; doors(h, hi); p = A.top(1.50, .70); h.lathe([(.28, -.03), (.28, .03), (.23, .045), (.21, .05), (.20, .12), (0, .125)], p, Z, U.sg(28)); hi and bolts(h, p+Z*.03, Z, .255, 12, .012, .010); case(h, (1.36, .44, ZR+.10), (1.64, .92, ZR+.38), c=.05); F = F_(p+Y*.22+Z*.25, Y, Z); h.box((.22, .17, .03), F, c=.008 if hi else 0); h.box((.17, .12, .012), F @ Matrix.Translation(V((0, 0, .03))), 'glass', c=0); h.box((.30, .022, .12), F @ Matrix.Translation(V((0, .12, 0))), c=.005 if hi else 0); h.lathe([(0, 0), (.055, 0), (.055, .10), (0, .10)], p+V((-.14, -.10, .24)), -X, U.sg(16))      # the one sight, looking ahead
    h.box((3.3, .030, .05), F_(V((0, -.55, ZR)), Z, Y), c=0) if 0 else None; lamp(h, V((0, arc(0)-.005, 2.25)), (0, -1, 0), hi)
def build():
    r = [(.16, .30), (.205, .55), (.205, 1.86), (.150, 2.00), (.150, 2.34), (.098, 2.37), (.092, 3.40), (.072, L-.30), (.072, L-.16), (.092, L-.10), (.092, L-.02), (.086, L)]
    return german(SPEC, A, GX, r, .050, ((1.78, .205, .05, .005), (2.20, .152, .05, .004), (L-.055, .092, .05, .003)),
        dict(well=.86, flare=.03, ring=(2.22, .34), lip=.8, cuff=(.94, 1.30, .213), drum=(.95, -40, 118), ease=.008, curtain='paint', pitch=.22, knee=False, boxes=(), peris=(), rf=None, ladder=None, lockers=(), jacks=(), skirt=None, joints=[], hatches=(), vents=(), eyes=(), seams=(-.50,), ribs=(), cross=(), roofrail=(), domes=(), more=more))
