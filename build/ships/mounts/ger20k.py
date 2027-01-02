"""The 2 cm C/30 and C/38 and the naval pedestals they stood on; where they were drawn from is told in ger20s.py and ger20t.py. The outside only, every casing a plain solid."""
from smallguns import *
from sovturret import *
L = 1.50
def gun20(g, o, name, sg, hi, kind='c38', side=-1, roll=0.0):
    """One gun: the ribbed receiver, its magazine out of its side, the grip, the barrel with its trumpet."""
    kk = 6 if hi else 3; M = Matrix.Translation(o) @ Matrix.Rotation(roll, 4, 'Y'); P = lambda x, y, z: M @ V((x, y, z)); B = lambda x0, x1, y0, y1, z0, z1, m='paint', c=.006: g.box((x1-x0, y1-y0, z1-z0), M @ Matrix.Translation(V(((x0+x1)/2, (y0+y1)/2, z0))), m, c=c if hi else 0)
    B(-.042, .042, -.62, .06, -.060, .050); B(-.034, .034, -.72, -.62, -.045, .045, 'dark'); g.lathe([(0, .06), (.046, .06), (.046, .24), (.040, .26), (.040, .36), (.030, .375), (0, .375)], P(0, 0, 0), Y, sg(20)); B(-.050, .050, -.34, -.10, -.066, -.030); g.lathe([(0, -.66), (.020, -.66), (.020, .02), (.026, .03), (.026, .10), (0, .10)], P(0, 0, .072), Y, sg(12)); g.lathe([(0, -.45), (.016, -.45), (.016, .0), (0, .0)], P(-side*.042, 0, -.045), Y, sg(10), 'dark')
    if hi: [B(-.046, .046, y-.006, y+.006, -.063, .053, c=0) for y in (-.58, -.50, -.42, -.05, .02)]; [hexb(g, P(q*.042, y, z), (M.to_3x3() @ X)*q, .006, .004, False) for q in (-1, 1) for y in (-.54, -.46, -.38, -.02) for z in (-.04, .03)]
    # the magazine: curved and flat, lying out of its side
    m = 7 if hi else 3; ln = .30 if kind == 'c30' else .27; Q = [(lerp(0, ln, i/m), -.05*(i/m)**2) for i in range(m+1)]; n = M.to_3x3() @ Z; g.plate([P(side*(.040+a), -.17+b, .028) for a, b in Q]+[P(side*(.040+a), -.27+b, .028) for a, b in Q[::-1]], n, .050, 'dark'); hi and [g.bar([P(side*(.040+a), y+b, .029) for a, b in Q], n, .012, .005, 'dark') for y in (-.195, -.22, -.245)]; B(*sorted((side*.040, side*.085)), -.285, -.155, -.035, .040)
    g.bar([P(0, -.52, -.06), P(0, -.56, -.125)], M.to_3x3() @ X, .035, .025, 'dark') if not roll else None
    b = Part(name, o); R = [(.012, .36), (.026, .36), (.026, .46), (.022, .48), (.0165, L-.20), (.0165, L-.16), (.030, L-.01), (.031, L), (.027, L), (.014, L-.13), (.010, L-.15), (.010, L-.25), (0, L-.25)] if kind == 'c38' else [(.012, .36), (.028, .36), (.028, .52), (.024, .54), (.018, .95), (.016, L-.17), (.022, L-.165), (.022, L-.03), (.019, L), (.013, L), (.010, L-.05), (.010, L-.25), (0, L-.25)]
    b.lathe(R[:-3], o, Y, sg(20), 'gun'); b.lathe(R[-4:], o, Y, sg(14), 'bore'); hi and kind == 'c30' and [b.lathe([(0, 0), (.005, 0), (.005, .002), (0, .002)], o+V((.0222*math.cos(a), L-.06-.035*i, .0222*math.sin(a))), V((math.cos(a), 0, math.sin(a))), 6, 'bore') for i in range(3) for a in (0, pi/2, pi, 1.5*pi)]
    return b
def ringsight(g, c, hi, rr=.10):
    n = 28 if hi else 12; [g.tube([c+V((r*math.cos(t), 0, r*math.sin(t))) for t in [2*pi*i/n for i in range(n)]], .0035, 5 if hi else 3, 'dark', closed=True) for r in (rr, rr*.62, rr*.26)]; [g.tube([c+V((rr*.26*math.cos(t), 0, rr*.26*math.sin(t))), c+V((rr*math.cos(t), 0, rr*math.sin(t)))], .003, 4 if hi else 3, 'dark') for t in (0, pi/2, pi, 1.5*pi)]
def single(SPEC, kind):
    hi, T0, base, h, c, g = start(SPEC); sg = U.sg; kk = 6 if hi else 3; YT, ZT = T0.y, T0.z
    base.lathe([(0, 0), (.40, 0), (.40, .018), (.37, .022), (.34, .04), (.155, .74), (.15, .76), (.15, .84), (0, .84)], (0, 0, 0), Z, sg(48)); hi and bolts(base, (0, 0, .018), Z, .385, 12, .012, .010); hi and base.tube([V((0, .345, .045)), V((0, .157, .74))], .007, 5)
    base.box((.14, .10, .17), F_(V((.0, .30, .22)), V((0, .5, .15)), Z), 'paint', c=.01 if hi else 0); hi and [hexb(base, V((.34*math.cos(a), .34*math.sin(a), .05)), V((math.cos(a), math.sin(a), .3)), .010, .008, False) for a in [2*pi*i/8+.2 for i in range(8)]]
    # the raising wheel on the pedestal's side with its shaft
    w = V((-.30, -.05, .78)); base.lathe([(0, 0), (.07, 0), (.07, .06), (.04, .07), (.04, .16), (0, .16)], V((-.13, -.05, .78)), -X, sg(22)); wheel(base, w, -X, .21, 4); base.lathe([(0, 0), (.018, 0), (.022, .05), (.016, .10), (0, .10)], w+V((-.01, .15, .15)), -X, sg(10), 'wood')
    # the rack of ready magazines, a fan of curved cases on the cone behind
    k = 6 if hi else 4
    for i in range(k): a = lerp(.15, 1.15, i/(k-1)); d = V((math.cos(a), -math.sin(a), 0)); t = Z.cross(d); r = lambda z: lerp(.365, .17, (z-.02)/.70); base.plate([d*(r(z)+.035)+t*(s*.030)+Z*z+t*(.05*math.sin((z-.12)/.34*pi)) for s, z in [(-1, z) for z in (.14, .24, .34, .44, .52)]+[(1, z) for z in (.52, .44, .34, .24, .14)]], d, .028, 'dark')
    hi and [base.tube([V(((lerp(.365, .17, (z-.02)/.70)+.045)*math.cos(a), -(lerp(.365, .17, (z-.02)/.70)+.045)*math.sin(a), z)) for a in [lerp(0, 1.3, i/10) for i in range(11)]], .009, 5) for z in (.13, .50)]
    # the head that turns: its bell, the post, the fork
    h.lathe([(.0, .845), (.155, .845), (.190, .80), (.190, .83), (.165, .88), (.13, .91), (.125, 1.0), (.09, 1.03), (.085, 1.40), (0, 1.40)], (0, 0, 0), Z, sg(40)); hi and bolts(h, (0, 0, .91), Z, .115, 8, .008, .008)
    for q in (-1, 1): h.plate([V((q*.084, y, z)) for y, z in ((.06, 1.38), (.07, 1.43), (-.20, 1.63), (-.25, 1.635), (-.285, 1.60), (-.28, 1.55), (-.085, 1.38))], X*q, .016); h.lathe([(0, 0), (.034, 0), (.034, .014), (.02, .022), (0, .022)], V((q*.084, YT, ZT)), X*q, sg(16))
    h.box((.19, .15, .03), Matrix.Translation(V((0, -.005, 1.385))), c=.008 if hi else 0); h.lathe([(.08, 1.20), (.105, 1.205), (.105, 1.235), (.08, 1.24)], (0, 0, 0), Z, sg(28))
    # --- what lifts: the gun, the two shoulder pieces on their bent pipes, the ring sight on its arm
    g.lathe([(0, -.050), (.022, -.050), (.022, .050), (0, .050)], T0, X, sg(14)); b = gun20(g, T0, 'Barrel_Recoil_L', sg, hi, kind)
    for q in (-1, 1):
        P = spline([T0+V((q*.045, -.44, -.03)), T0+V((q*.15, -.56, -.06)), T0+V((q*.21, -.74, -.05)), T0+V((q*.21, -.90, .02))], 4 if hi else 1); g.tube(P, .014, kk, 'dark'); A = [lerp(-1.1, 1.1, i/8) for i in range(9)]; S = [T0+V((q*.21, -.84-.10*math.cos(a), .02+.15*math.sin(a))) for a in A]; g.bar(S, lambda i: (0, math.cos(A[i]), -math.sin(A[i])), .09, .022, 'dark')
    g.tube([T0+V((0, -.30, .09)), T0+V((0, -.30, .19)), T0+V((0, .0, .22)), T0+V((0, .05, .24))], .009, kk, 'dark'); ringsight(g, T0+V((0, .05, .34)), hi); g.lathe([(0, 0), (.010, 0), (.010, .03), (0, .03)], T0+V((0, -.30, .19)), Z, 8, 'dark')
    h.dome = base.dome = 4
    return dict(apart=1, parts=[base, h, g, b], spec=SPEC, trunnion=T0, muzzles=[T0+Y*L], soot=(L-.2, L-.005))
def twin(SPEC):
    hi, T0, base, h, c, g = start(SPEC); sg = U.sg; kk = 6 if hi else 3; gx = .15; YT, ZT = T0.y, T0.z
    base.lathe([(0, 0), (.42, 0), (.42, .025), (.40, .032), (.26, .035), (.245, .05), (.145, .78), (.14, .80), (.14, .86), (0, .86)], (0, 0, 0), Z, sg(48)); hi and bolts(base, (0, 0, .032), Z, .36, 12, .016, .014)
    h.lathe([(0, .865), (.15, .865), (.16, .88), (.16, .95), (.11, .98), (.10, 1.02), (.095, 1.36), (0, 1.36)], (0, 0, 0), Z, sg(36)); h.box((.60, .18, .035), Matrix.Translation(V((0, .02, 1.345))), c=.01 if hi else 0)
    for q in (-1, 1): h.plate([V((q*.285, y, z)) for y, z in ((-.065, 1.36), (.105, 1.36), (.105, 1.42), (-.19, ZT+.055), (-.25, ZT+.06), (-.295, ZT+.02), (-.28, ZT-.05))], X*q, .020); h.lathe([(0, 0), (.040, 0), (.040, .016), (.022, .026), (0, .026)], V((q*.285, YT, ZT)), X*q, sg(18)); h.bar([V((q*.09, .02, 1.22)), V((q*.25, .02, 1.345))], Y, .06, .02)
    # the two long legs of the gunner's brace, the seatless trainer's bar behind
    for q in (-1, 1): h.tube([V((q*.05, -.12, .92)), V((q*.10, -.30, .62)), V((q*.20, -.52, .22))], .020, kk); h.bar([V((q*.15, -.50, .22)), V((q*.25, -.50, .22))], Z, .12, .02, 'tread')
    h.tube([V((.05, .05, .93)), V((.30, .08, .95)), V((.62, .05, .96))], .016, kk); h.lathe([(0, 0), (.030, 0), (.045, .03), (.040, .08), (0, .09)], V((.62, .05, .96)), V((1, -.1, 0)), sg(12), 'rail')
    # --- what lifts: the cradle's plate with a gun either side, the brass deflector between, the shoulder yoke, the sight on its braced arm
    g.lathe([(0, -.262), (.026, -.262), (.026, .262), (0, .262)], T0, X, sg(14)); g.box((.44, .50, .022), Matrix.Translation(T0+V((0, -.22, -.095))), c=.006 if hi else 0); g.box((.10, .30, .11), Matrix.Translation(T0+V((0, -.02, -.07))), c=.015 if hi else 0); [g.box((.10, .09, .035), Matrix.Translation(T0+V((q*gx, y, -.085))), c=.006 if hi else 0) for q in (-1, 1) for y in (-.40, -.02)]
    bars = [gun20(g, T0+X*-gx, 'Barrel_Recoil_L', sg, hi, 'c38', -1), gun20(g, T0+X*gx, 'Barrel_Recoil_R', sg, hi, 'c38', -1, pi/2)]
    g.box((.50, .05, .05), Matrix.Translation(T0+V((0, -.60, -.115))), c=.008 if hi else 0); g.box((.20, .025, .11), Matrix.Translation(T0+V((0, -.635, -.115))), 'dark', c=.006 if hi else 0); [g.bar([T0+V((q*.10, -.44, -.09)), T0+V((q*.10, -.60, -.11))], X, .03, .03) for q in (-1, 1)]
    for q in (-1, 1): P = spline([T0+V((q*.22, -.60, -.11)), T0+V((q*.24, -.72, -.12)), T0+V((q*.22, -.86, -.06))], 4 if hi else 1); g.tube(P, .014, kk, 'dark'); A = [lerp(-1.1, 1.1, i/8) for i in range(9)]; g.bar([T0+V((q*.22, -.80-.10*math.cos(a), -.03+.14*math.sin(a))) for a in A], lambda i: (0, math.cos(A[i]), -math.sin(A[i])), .09, .022, 'dark')
    s = T0+V((.50, -.02, .19)); g.tube([T0+V((.25, .04, .0)), s+Z*-.02], .013, kk) if 0 else None; g.plate([T0+V((x, y, .075)) for x, y in ((.13, -.10), (.235, -.10), (.235, .06), (.13, .06))], Z, .016); [g.tube([T0+V((.21, y, .09)), s+V((0, y*.3, -.05))], .011, kk) for y in (-.09, .05)]; g.tube([T0+V((.22, -.02, .09)), s+V((0, 0, -.09))], .011, kk); g.tube([s-Z*.11, s-Z*.01], .014, kk); ringsight(g, s+V((0, .03, .09)), hi, .09); g.box((.04, .10, .025), Matrix.Translation(s-Z*.02), 'dark', c=.005 if hi else 0)
    h.dome = base.dome = 4
    return dict(apart=1, parts=[base, h, g]+bars, spec=SPEC, trunnion=T0, muzzles=[T0+V((q*gx, L, 0)) for q in (-1, 1)], soot=(L-.16, L-.005))
