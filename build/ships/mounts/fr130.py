"""130 mm/45 quadruple turret, Modele 1932, of the Dunkerque and the Strasbourg: off a photograph down the Strasbourg's deck that holds two of them (the broad face leaning back, narrower at its foot than at its head, with a cut corner either side; the two tall slots with a pair of guns in each, black inside with a white band up the middle; the plates that lie over the slots' ends; the long rangefinder on its housing). Pitch of the guns, lift and recoil are published figures. The outside only."""
from frturret import *
def spec(name, n, hw, **kw): return dict(dict(name=name, category='Secondary battery', caliber_mm=130, bore_length_m=5.85, barrel_count=n, spacing=.55, trunnion=(0, .63, 1.85), muzzle=4.75, recoil=.42, elev=(-10, 75), traverse=(-150, 150),
            view=2.35, centre=(0, .7, 1.9), ortho=17, side=(0, .8, 1.5), hero=(-6.2, 7.4, 3.0), hero2=(5.9, 7.2, 3.3), rear=(-5.2, -7.4, 3.9), show=12, check_elev=True, clear_r=0, gap=.008, mz=1.9), **kw)
SPEC = spec('130 mm/45 quadruple turret, Modele 1932 (Dunkerque class)', 4, 3.0)
def shell(slots, hw, xf, yr):
    "the cut corner is one flat plate: where it meets flank and roof follows from its three set points"
    f, c0, c1 = V((hw, 1.28, .30)), V((xf, 2.48, .30)), V((hw-.32, 1.33, 2.74)); n = (f-c0).cross(c1-c0); at = lambda x, z: f.y-(n.x*(x-f.x)+n.z*(z-f.z))/n.y
    return Shell([(yr, .30, hw-.22, 2.56, hw-.55, 2.98), (.20, .30, hw, 2.60, hw-.40, 3.02)], (1.28, .30, hw), (hw, 2.44, at(hw, 2.44)), (at(hw-.30, 2.72), 2.72, hw-.30), slots, .50, .60, 1.03, nose=(xf, 1.33, 2.74, 2.48, hw-.32))
def turret(S, slots, hw, xf, yr, R, finder):
    hi = not U.LOD; sg = U.sg; kk = 7 if hi else 3; T0 = V(S['trunnion']); TY, TZ = T0.y, T0.z; L = S['muzzle']; base = Part('Base_Static'); h = Part('Housing_Static'); g = Part('Elev_Group', T0); bars = []; cb = .012 if hi else 0; A = shell(slots, hw, xf, yr); B = lambda n, u, p: F_(p, n, u)
    # the round platform it turns on: its lip, the dark track under, the coaming on the deck
    base.lathe([(R-.5, 0), (R-.06, 0), (R-.06, .05), (R-.14, .07), (R-.14, .13), (R-.5, .13)], (0, 0, 0), Z, sg(88)); hi and bolts(base, (0, 0, .052), Z, R-.10, 64, .016, .014)
    h.lathe([(0, .17), (R-.20, .17), (R-.02, .17), (R, .19), (R, .27), (R-.02, .30), (0, .30)], (0, 0, 0), Z, sg(88)); h.lathe([(0, .145), (R-.24, .145), (R-.24, .175), (0, .175)], (0, 0, 0), Z, sg(88), 'dark')
    if hi: [h.box((.030, .05, .035), F_(V(((R-.245)*math.cos(a), (R-.245)*math.sin(a), .15)), V((math.cos(a), math.sin(a), 0)), Z), 'dark') for a in [2*pi*i/120 for i in range(120)]]
    A.solid(h, .025)
    for x in slots:
        well(h, A, x, TY-1.08, 2.66)
        O = A.slot(x, A.w+.035); h.tube([p+(A.nf if i < len(O)//2+1 else A.nr)*.004 for i, p in enumerate(O)], .026, kk, closed=True)
        # the cleats that hold the weather cloth, up each side and over the bend
        if hi:
            for e in (-1, 1):
                for z in (1.0, 1.35, 1.70, 2.05, 2.40): p = A.face(x+e*(A.w+.10), z); h.lathe([(.030, -.01), (.030, .05), (0, .05)], p, A.nf, 9); h.tube([p+A.nf*.05, p+A.nf*.085+X*e*.05, p+A.nf*.07+X*e*.09], .013, 5)
                for y in (1.05, .72): p = A.top(x+e*(A.w+.10), y); h.lathe([(.030, -.01), (.030, .04), (0, .04)], p, A.nr, 9)
        # the plates over the slot's upper end, one behind the other
        y0 = A.topp[0]-1.06
        for i, (a, d) in enumerate(((.02, .07), (-.30, .055), (-.60, .04))): p = A.top(x, y0+a-.05); n = A.rn(y0+a-.05); h.box((A.w*2+.26, .28, d), F_(p, n, Y), c=.014 if hi else 0); hi and [hexb(h, p+X*s*(A.w+.08)+Y*t*.09+n*d, n, .016, .013, False) for s in (-1, 1) for t in (-1, 1)]
        # the curved plate that lifts with the pair, the white band up the middle of it
        C = V((0, TY, TZ)); shutter(g, C, x, .92, A.w-.035, -128, 112, 'dark'); k = 26 if hi else 9; g.bar([C+V((x, .926*math.cos(a), .926*math.sin(a))) for a in [math.radians(lerp(14, 108, i/k)) for i in range(k+1)]], lambda i: (0, math.cos(math.radians(lerp(14, 108, i/k))), math.sin(math.radians(lerp(14, 108, i/k)))), .075, .012, 'white')
        for e in (-1, 1):
            o = T0+X*(x+e*.275); g.lathe([(0, .55), (.190, .55), (.190, 1.04), (.182, 1.10), (.166, 1.12)], o, Y, sg(36), 'gun'); hi and g.lathe([(.188, .99), (.202, .995), (.202, 1.03), (.188, 1.035)], o, Y, 36, 'dark')
            r = [(.120, .50), (.158, .52), (.158, 2.05), (.150, 2.08), (.136, 3.0), (.112, L-.40), (.104, L-.22), (.104, L-.14), (.118, L-.10), (.118, L-.02), (.110, L)]
            bars.append(gun('Barrel_Recoil_'+('LLRR' if len(slots) == 2 else 'LR')[len(bars)]+(str(len(bars) % 2+1) if len(slots) == 2 else ''), o, r, .065, lip=.02)); hi and bars[-1].lathe([(.156, 2.00), (.166, 2.005), (.166, 2.04), (.152, 2.045)], o, Y, 36)
    # the face between: the sight's long hood, the rolled cloth on its brackets, the foot boards, the row of studs
    mid = 0 if len(slots) == 2 else None
    if len(slots) == 2:
        F = B(A.nf, Z, A.face(0, 2.00)); h.box((.84, .24, .05), F, c=cb); [h.box((.30, .11, .006), F @ Matrix.Translation(V((q*.20, 0, .05))), 'bore') for q in (-1, 1)]; h.box((.90, .05, .15), F @ Matrix.Translation(V((0, .14, 0))), c=cb); hi and [hexb(h, F @ V((a*.38, b*.09, .05)), A.nf, .012, .010, False) for a in (-1, 1) for b in (-1, 1)]
        p = A.face(0, 1.13)+A.nf*.16; h.lathe([(0, -.62), (.115, -.62), (.125, -.55), (.125, .55), (.115, .62), (0, .62)], p, X, sg(24), 'white')
        for e in (-.42, .42): h.lathe([(.120, e-.03), (.132, e-.03), (.132, e+.03), (.120, e+.03)], p, X, sg(24), 'dark'); h.bar([A.face(e, 1.02), A.face(e, .95)+A.nf*.16, A.face(e, 1.02)+A.nf*.30], X, .05, .014)
        hi and [h.rivet(A.face(x_, 1.42), A.nf, .026) for x_ in (-.55, -.45, -.18, -.06, .06, .18, .45, .55)]
        for z in (.62,): h.box((1.5, .20, .03), F_(A.face(0, z)+A.nf*.02+V((0, .10, 0)), Z, Y), 'tread', c=0); [h.bar([A.face(e, z-.22), A.face(e, z-.02)+V((0, .18, 0))], X, .04, .012) for e in (-.6, .6)]
        hi and [grab(h, F_(A.face(.0, z), A.nf, Z), .30, .08, .014) for z in (1.66, 2.36)]
    for q in (-1, 1):
        # the cut corner: rungs up it, its edge strap; the flank: a door, a ring of handrail, a cowl; the seam
        a, n = A.wing(); n = V((q*n.x, n.y, n.z)); f0, k0, r0 = (V((q*p.x, p.y, p.z)) for p in (A.F[-1], A.K[-1], A.R[-1])); c0, c1 = V((q*xf, 2.48, .30)), V((q*A.nose[4], 1.33, 2.74))
        seam(h, c0.lerp(c1, .03)+n*.004, c0.lerp(c1, .97)+n*.004, (n+A.nf).normalized(), .016)
        P0, P1 = f0.lerp(c0, .42)+Z*.28, k0.lerp(c1, .30)-Z*.25; up = (P1-P0).normalized(); m = 6 if hi else 3; pn = (c0-f0).cross(k0-f0).normalized(); pn = pn if pn.y > 0 else -pn
        for i in range(m): p = P0.lerp(P1, i/(m-1)); p = p-pn*(p-f0).dot(pn); grab(h, F_(p, pn, Z), .28*(1-.3*i/(m-1)), .09, .013)
        hi and [h.rivets([f0.lerp(c0, t)+Z*.09+pn*.0 for t in (.05, .95)], pn, .18, .018)]
        for y in (-.35, yr+.95): a_, b_ = A.at(q, y, .02)[0], A.at(q, y, .98)[0]; seam(h, a_, b_, X*q, .010); hi and [h.rivets([a_+Y*e+Z*.05, b_+Y*e-Z*.05], X*q, .18, .016) for e in (-.07, .07)]
        hi and h.rivets([A.at(q, y, .96)[0] for y in (1.15, yr+.1)], X*q, .17, .016); hi and h.rivets([A.at(q, y, .035)[0] for y in (1.15, yr+.1)], X*q, .17, .016)
        p, nn = A.at(q, lerp(-.35, yr+.95, .5), .45); D = F_(p, nn, Z); h.box((.70, 1.50, .035), D, c=.03 if hi else 0); h.box((.58, 1.38, .035), D @ Matrix.Translation(V((0, 0, .032))), c=.03 if hi else 0); hi and [hexb(h, D @ V((a_*.32, b_*.33, .035)), nn, .016, .020, False) for a_ in (-1, 1) for b_ in (-2, -1, 0, 1, 2)]; grab(h, D @ Matrix.Translation(V((.20, 0, .065))) @ Matrix.Rotation(pi/2, 4, 'Z'), .24, .06, .012)
        R_ = [A.at(q, y, .78)[0]+X*q*.08 for y in (1.05, -.25)]; h.tube([R_[0]-X*q*.085, *R_, R_[1]-X*q*.085], .014, kk, 'rail'); hi and h.tube([R_[0].lerp(R_[1], .5)-X*q*.085, R_[0].lerp(R_[1], .5)], .011, 5, 'rail')
        for y in (1.0, -.1, yr+.25): eye(h, A.top(q*(hw-.72), y), A.rn(y), Y, .055)
        for y0_, y1_ in ((1.28, .20), (.20, yr)): a_, b_ = A.at(q, y0_-.02, 1)[0], A.at(q, y1_+.02, 1)[0]; h.bar([a_+X*q*.002, b_+X*q*.002], V((q, 0, .25)), .05, .012)
        cowl(h, A.top(q*(hw-.95), yr+.55), .17, .26); hi and [h.rivets([A.top(q*x_, .12), A.top(q*x_, yr+.1)], Z, .2, .015) for x_ in (hw-.66,)]
        F = F_(V((q*(hw*.36), yr-.002, 1.35)), -Y, Z); h.box((.76, 1.56, .04), F, c=.03 if hi else 0); h.box((.64, 1.44, .035), F @ Matrix.Translation(V((0, 0, .038))), c=.03 if hi else 0); hi and [hexb(h, F @ V((a_*.35, b_*.34, .04)), -Y, .016, .020, False) for a_ in (-1, 1) for b_ in (-2, -1, 0, 1, 2)]; grab(h, F @ Matrix.Translation(V((.20, 0, .072))) @ Matrix.Rotation(pi/2, 4, 'Z'), .24, .06, .012)
        F = F_(V((q*(hw*.36), yr-.002, 2.36)), -Y, Z); h.box((.62, .26, .04), F, c=cb); [h.box((.52, .03, .05), F @ Matrix.Translation(V((0, -.08+.08*i, .02))), 'slat') for i in range(3 if hi else 1)]
    a_, b_ = A.top(-(hw-.45), .20), A.top(hw-.45, .20); h.bar([a_+Z*.002, b_+Z*.002], Z, .09, .012); hi and h.rivets([a_+Z*.014, b_+Z*.014], Z, .2, .016)
    for x in ((0,) if len(slots) == 2 else (-1.15, 1.15)): hatch(h, A.top(x, .0-.55), .66, .66)
    if finder:
        # the rangefinder: its housing on a round foot, the long barrel through it with bands and grab rails, the lens boxes at the ends, the feet along the roof
        y, zt = yr+1.15, A.top(0, yr+1.15).z; zr = zt+.62; H = 3.15; rr = .29; h.lathe([(0, 0), (.78, 0), (.78, .05), (.70, .07), (.70, .18), (0, .18)], (0, y, zt-.01), Z, sg(44)); hi and bolts(h, (0, y, zt+.04), Z, .74, 20, .014, .012)
        S_ = [(-.52, .16), (-.52, .96), (-.40, 1.10), (.42, 1.10), (.62, .84), (.62, .16)]; lo = lambda x, i: [V((x, y+a*(1-i)+.02, zt+b-(i*.6 if b > .2 else 0))) for a, b in S_]; loft(h, [lo(-.58, .05), lo(-.55, 0), lo(.55, 0), lo(.58, .05)]); [h.box((.34, .16, .03), F_(V((q*.26, y+.645, zt+.55)), Y, Z), c=cb) for q in (-1, 1)]; [h.box((.24, .09, .006), F_(V((q*.26, y+.675, zt+.55)), Y, Z), 'glass') for q in (-1, 1)]; hatch(h, V((0, y, zt+1.10)), .50, .50); hi and h.tube([V((-.16, y-.05, zt+1.12)), V((-.16, y-.05, zt+1.34)), V((.16, y-.05, zt+1.34)), V((.16, y-.05, zt+1.12))], .014, 6, 'rail')
        h.lathe([(0, -H), (rr-.06, -H), (rr+.02, -H+.05), (rr+.02, -H+.66), (rr-.02, -H+.70), (rr-.02, H-.70), (rr+.02, H-.66), (rr+.02, H-.05), (rr-.06, H), (0, H)], (0, y, zr), X, sg(36))
        for q in (-1, 1):
            G = F_(V((q*(H-.36), y+rr-.10, zr)), Y, Z); h.box((.46, .42, .19), G, c=.03 if hi else 0); h.box((.30, .26, .012), G @ Matrix.Translation(V((0, 0, .19))), c=0); h.box((.25, .21, .006), G @ Matrix.Translation(V((0, 0, .202))), 'glass')
            for s in (1.05, 1.65, 2.25): h.lathe([(rr-.03, s-.04), (rr+.03, s-.04), (rr+.03, s+.04), (rr-.03, s+.04)], (0, y, zr), X*q, sg(32)); hi and [hexb(h, V((q*s, y+(rr+.03)*math.cos(a), zr+(rr+.03)*math.sin(a))), V((0, math.cos(a), math.sin(a))), .014, .012, False) for a in (.6, 2.5)]
            p = [V((q*s, y+.20, zr+rr+.0)) for s in (1.20, 1.50, 1.80, 2.10)]; h.tube([p[0]-Z*.10, p[0]+Z*.06, p[-1]+Z*.06, p[-1]-Z*.10], .013, kk, 'rail'); hi and [h.tube([a-Z*.10, a+Z*.06], .010, 5, 'rail') for a in p[1:-1]]
            xs = min(1.65, hw-.75); h.box((.12, .50, zr-rr-zt+.10), F_(V((q*xs, y, zt-.01)), Z, Y), c=cb); h.box((.22, .62, .04), F_(V((q*xs, y, zt-.01)), Z, Y), c=cb)
    return dict(apart=1, fold=1, parts=[base, h, g]+bars, spec=S, trunnion=T0, muzzles=[T0+V((x+e*.275, L, 0)) for x in slots for e in (-1, 1)], soot=(L-.45, L-.02))
def build(): return turret(SPEC, (-1.5, 1.5), 3.0, 2.12, -3.05, 3.30, True)
