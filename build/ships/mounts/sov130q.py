"""130 mm four-gun turret, BL-110, of the Admiral Ushakov (Project 24), which was never built: the house to the plan and heights the game's ship has off the owner's own pictures of her, the guns, slots, sights and doors those of the BL-109A twin of the same years, traced off the Stalingrad's drawings and model.
A flat-plated house, its after corners cut, its shoulders leaning in over the guns; two slots run back along the roof, each with its two guns one over the other; a drum-shaped periscope at either shoulder. The outside only."""
from itturret import *
from sovturret import *
GX = (-.78, .78); YT, ZT = .75, 1.98; L = 6.2; DZ = .235; Z0 = .62
SPEC = dict(name='130 mm/58 four-gun turret, BL-110 (Admiral Ushakov)', category='Secondary battery', caliber_mm=130, bore_length_m=7.5, barrel_count=4, spacing=1.56, trunnion=(0, YT, ZT), muzzle=L, recoil=.50, elev=(-8, 80), traverse=(-180, 180),
            view=2.3, centre=(0, 1.5, 1.7), ortho=19, side=(0, 1.5, 2.4), hero=(-4.9, 6.2, 3.6), hero2=(4.8, 6.3, 3.7), rear=(-4.6, -5.4, 4.0), show=14, check_elev=True, clear_r=0, gap=.012, mz=2.6)
A = Kneed([(-3.15, Z0, 1.50, 2.62, 1.05, 3.34, .50), (-2.30, Z0, 2.30, 2.62, 1.70, 3.46, .30), (-.10, Z0, 2.32, 2.62, 1.74, 3.60, -.10), (2.25, Z0, 2.25, 2.62, 1.68, 3.327, -.70)], (2.95, Z0, 1.55), (2.78, 2.62), (1.98, 3.26, 1.30), GX, .33, 1.02, 1.95, kn=.12, hw=1.50)
A.mid = 1; A.qmin = .07
def scope_(h, p, n, hi):
    """A round periscope: a dark drum in a collar, open to the front."""
    h.lathe([(.46, -.03), (.46, .03), (.40, .045), (.37, .05), (.37, .16), (.34, .175), (0, .18)], p, n, U.sg(32)); hi and bolts(h, p+n*.03, n, .43, 14, .014, .012); h.lathe([(0, .17), (.29, .17), (.29, .40), (.26, .44), (0, .46)], p, n, U.sg(28)); F = F_(p+Y*.27+n*.30, Y, n); h.box((.34, .17, .05), F, c=.01 if hi else 0); h.box((.27, .11, .012), F @ Matrix.Translation(V((0, 0, .046))), 'glass', c=0); h.box((.40, .025, .11), F @ Matrix.Translation(V((0, .10, 0))), c=.005 if hi else 0); [h.box((.05, .05, .44), F_(p+X*e*.33-Y*.02, n, Y), c=.01 if hi else 0) for e in (-1, 1)]
def more(h, A, hi):
    k = 6 if hi else 3; BN = V((0, -2.72, .50)).normalized()
    for q in (-1, 1):
        scope_(h, A.top(q*1.44, 1.10), A.rn(1.1), hi)
        for v in (.06, .93, 1.90): studs(h, [A.at(q, lerp(-2.9, 2.05 if v < 1 else 1.6, i/24), v)[0] for i in range(25)], lambda p, v=v: A.at(q, p.y, v)[1], .25, .016)
        for y in (-.75, .95): [seam(h, A.at(q, y, a)[0], A.at(q, y, b)[0], A.at(q, y, (a+b)/2)[1], .010) for a, b in ((.03, .99), (1.01, 1.97))]; [studs(h, [A.at(q, y+e, v)[0] for v in (.10, .5, .92)], A.at(q, y+e, .5)[1], .24, .015) for e in (-.08, .08)]
        studs(h, [A.face(q*1.40, z) for z in (.8, 1.5, 2.4)], A.nl, .24, .015); studs(h, [A.face(q*x, .74) for x in (.1, 1.4)], A.nl, .24, .015); studs(h, [A.face(q*.30, z) for z in (.9, 1.6, 2.4)], A.nl, .24, .014)
        w = .18; y = -1.55; P = [A.at(q, y, v) for v in (.05, .98, 1.02, 1.92)]; G = [P[0][0]+P[0][1]*.11, P[1][0]+P[1][1]*.11, P[3][0]+P[3][1]*.11]; [h.tube([P[0][0]+Y*e*w, G[0]+Y*e*w, G[1]+Y*e*w, G[2]+Y*e*w, A.top(q*(A.half(y)-.28), y+e*w, .10), A.top(q*(A.half(y)-.28), y+e*w)], .015, k, 'rail') for e in (-1, 1)]; [h.tube([p-Y*w, p+Y*w], .011, k, 'rail', cap=False) for a, b in ((G[0], G[1]), (G[1], G[2])) for p in resample([a, b], .29)[1:-1]]
        p, n = A.at(q, -2.62, .48); F = F_(p, n, Z); h.box((.74, 1.55, .05), F, c=.02 if hi else 0); h.box((.62, 1.42, .085), F, c=.024 if hi else 0); grab(h, F @ Matrix.Translation(V((.22*q, 0, .085))) @ Matrix.Rotation(pi/2, 4, 'Z'), .24, .07, .012); [h.lathe([(0, -.08), (.024, -.08), (.024, .08), (0, .08)], F @ V((-q*.34, e*.50, .055)), Z, 10 if hi else 5) for e in (-1, 1)]
        hatch(h, A.top(q*.95, -1.55), .60, .60, A.rn(-1.55)); cowl(h, A.top(q*.8, -2.25), .14, .22); eye(h, A.top(q*1.5, .2), A.rn(.3), Y, .055); eye(h, A.top(q*1.3, -2.0), A.rn(-2.1), Y, .055); a = A.at(q, 1.9, .80)[0]; b = A.at(q, .3, .80)[0]; h.tube([a, a+X*q*.08, b+X*q*.08, b], .012, k, 'rail')
        F = F_(V((q*.58, A.YR+.235, 1.72)), BN, Z); h.box((.80, 1.10, .045), F, c=.016 if hi else 0); h.box((.68, .98, .075), F, c=.022 if hi else 0); [h.lathe([(0, -.07), (.022, -.07), (.022, .07), (0, .07)], F @ V((-q*.37, e*.32, .05)), Z, 10 if hi else 5) for e in (-1, 1)]; grab(h, F @ Matrix.Translation(V((q*.24, 0, .075))) @ Matrix.Rotation(pi/2, 4, 'Z'), .2, .06, .011)
    for x in GX: P = A.slot(x, A.w+.055); h.tube([p+(A.nr if p.y < A.topp[0]-.002 else A.nf if p.z > 2.62 else A.nl)*.012 for p in P], .026, k, closed=True); h.box((.72, 3.0, .02), F_(V((x, 1.1, .80)), Z, Y), 'dark', c=0)
    carve(h, (-.26, 1.55, 2.60), (.26, 3.05, 2.70), [(V((0, 3.05, 2.66)), V((0, .6, .3)))], c=.012) if 0 else None
    louvres(h, V((0, A.YR+.325, 2.55)), BN, .8, .22); lamp(h, V((.95, A.YR+.34, 2.6)), BN, hi)
def build():
    r = [(.10, .30), (.11, .31), (.11, .34), (.10, .35)]
    W = german(SPEC, A, GX, r, .01, (),
        dict(well=1.24, flare=.012, ring=(1.98, .60), lip=.8, cuff=(.60, .80, .17), drum=(1.16, -46, 126), ease=.050, curtain='white', pitch=.25, knee=False, boxes=(), peris=(), rf=None, ladder=None, lockers=(), jacks=(), skirt=None, joints=[], hatches=(), vents=(), eyes=(), seams=(-1.20,), ribs=(), cross=(), roofrail=(), domes=(), more=more))
    sg = U.sg; hi = not U.LOD; T0 = V(SPEC['trunnion']); g = W['parts'][2]; B_ = []
    for i, x in enumerate(GX):
        for j, d in enumerate((DZ, -DZ)):
            o = T0+V((x, 0, d)); b = Part('Barrel_Recoil_0%d' % (2*i+j+1), o); B_.append(b); g.lathe([(.12, 1.05), (.215, 1.05), (.215, 1.36), (.205, 1.40), (.205, 1.50), (.185, 1.52), (.12, 1.52)], o, Y, sg(32), 'bloomer'); b.lathe([(.10, 1.1), (.168, 1.1), (.168, 2.30), (.158, 2.34), (.158, 3.9), (.145, 4.0), (.108, 4.06), (.090, L-.52), (.090, L-.30), (.116, L-.20), (.116, L-.03), (.108, L), (.065, L), (.065, L-.02)], o, Y, sg(32)); b.lathe([(.065, L-.02), (.065, L-.6), (0, L-.6)], o, Y, sg(18), 'bore'); [b.lathe([(r_-.02, y-.03), (r_+.010, y-.03), (r_+.010, y+.03), (r_-.02, y+.03)], o, Y, sg(24)) for r_, y in ((.168, 2.25), (.158, 3.1), (.158, 3.86))]
    W['parts'] = [p for p in W['parts'] if not p.name.startswith('Barrel')]+B_; W['muzzles'] = [T0+V((x, L, d)) for x in GX for d in (DZ, -DZ)]; return W
