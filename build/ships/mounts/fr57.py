"""57 mm/60 twin gun house, Modele 1951: off a photograph from ahead of the Jean Bart's (the two halves with the open channel between them, the face that falls steeply and then runs out to a low toe, the tall cut corner, the pale sleeves and black barrels) and two looking down on them (the hood of the layer's sight on its plate, the panels over the back of the channel, the bevelled back). Length, lift and pitch of the guns are published figures or measured off those. The outside only."""
from frturret import *
L = 3.35; T0 = V((0, .42, 1.48)); GX = (-.24, .24); HW, CW = 1.78, .52; ZF = .16; ZR = 2.28
SPEC = dict(name='57 mm/60 twin gun house, Modele 1951', category='Anti-aircraft', caliber_mm=57, bore_length_m=3.42, barrel_count=2, spacing=.48, trunnion=tuple(T0), muzzle=L, recoil=.30, elev=(-8, 90), traverse=(-180, 180),
            view=1.75, centre=(0, .5, 1.5), ortho=13.5, side=(0, .6, 1.4), hero=(-6.0, 7.4, 3.0), hero2=(5.9, 7.2, 3.2), rear=(-5.0, -7.0, 4.2), show=15, check_elev=True, clear_r=0, gap=.006, mz=1.4)
YA = .62; YT = 2.02; XT = .92                                                            # where the flank ends, the toe, how wide the toe is
P = [(YA, ZR), (1.20, 1.36), (YT, .82), (YT, ZF)]; BK = [(-1.16, ZR), (-1.78, 1.62), (-1.78, ZF)]
xo = lambda y: HW if y <= YA else lerp(HW, XT, (y-YA)/(YT-YA))
def prof(y):
    "height of the roof, the face and the back at y"
    Q = [(a, b) for a, b in BK[1::-1]+P[:3]]
    for (a, b), (c, d) in zip(Q, Q[1:]):
        if a <= y <= c: return lerp(b, d, (y-a)/(c-a)), V((0, b-d, c-a)).normalized()
    return ZR, V((0, 0, 1))
def half(h, q):
    Y_ = [BK[2], BK[1], BK[0], *P]; n = len(Y_); O = [V((q*xo(y), y, z)) for y, z in Y_]; I = [V((q*CW, y, z)) for y, z in Y_]; VS = O+I; flank = [0, 1, 2, 3]; f = V((q*HW, YA, ZF)); VS.append(f); c = 2*n
    FS = [(i, i+1, n+i+1, n+i) for i in range(n-1)]+[(0, 1, 2, 3, c), (3, 4, 5, 6, c), tuple(range(n, 2*n))[::-1], (0, c, 6, n+6, n)]; house(h, VS, FS, .022)
def build():
    hi = not U.LOD; sg = U.sg; kk = 7 if hi else 3; base = Part('Base_Static'); h = Part('Housing_Static'); g = Part('Elev_Group', T0); bars = []; cb = .010 if hi else 0; M = lambda x, y, z: T0+V((x, y, z))
    base.lathe([(1.35, 0), (2.06, 0), (2.06, .045), (1.98, .06), (1.98, .09), (1.35, .09)], (0, 0, 0), Z, sg(80)); hi and bolts(base, (0, 0, .047), Z, 2.02, 52, .013, .012)
    h.lathe([(0, .10), (1.95, .10), (1.95, ZF+.01), (0, ZF+.01)], (0, 0, 0), Z, sg(80)); hi and bolts(h, (0, 0, ZF+.01), Z, 1.90, 48, .012, .010)
    for q in (-1, 1): half(h, q)
    # the channel between the halves: its floor, its plain dark back, and the roof behind the guns in three panels, each on its own frame
    h.box((2*CW+.02, 3.1, .05), F_((0, .30, ZF), Z, Y), 'dark', c=0); h.plate([V((x, -.62, z)) for x, z in ((-CW-.01, ZF), (CW+.01, ZF), (CW+.01, ZR-.03), (-CW-.01, ZR-.03))], Y, .03, 'dark'); h.box((2*CW+.02, .08, .70), F_((0, YT-.05, ZF), Z, Y), c=cb); h.box((2*CW+.02, .60, .035), F_((0, YT-.32, .62), Z, Y), 'tread', c=0)
    y0 = -.44; h.box((2*CW+.03, -BK[0][0]+y0, .06), F_((0, (BK[0][0]+y0)/2, ZR-.065), Z, Y), c=0); a, b = V((0, BK[0][0], ZR)), V((0, BK[1][0], BK[1][1])); n = V((0, a.z-b.z, 0))+Z*0; n = V((0, -(a.z-b.z), a.y-b.y)).normalized(); h.box((2*CW+.03, (a-b).length+.01, .05), F_((a+b)/2-n*.056, n, (a-b).normalized()), c=0); h.box((2*CW+.03, .05, BK[1][1]-ZF), F_((0, BK[1][0]+.022, ZF), Z, Y), c=0)
    for q in (-1, 1): h.box((.44, .58, .045), F_((q*.25, -.80, ZR-.005), Z, Y), c=cb); hi and [hexb(h, V((q*.25+e*.18, -.80+f*.25, ZR+.04)), Z, .013, .011, False) for e in (-1, 1) for f in (-1, 1)]; hi and grab(h, F_((q*.25, -.80, ZR+.04), Z, Y), .18, .05, .010)
    k = 20 if hi else 7; h.box((1.02, .05, .11), F_((0, y0+.01, ZR-.05), Z, Y), c=cb)
    for q in (-1, 1):
        p = lambda x, y, z: V((q*x, y, z))
        # the lip along the channel, its cleats for the weather cloth; the joint of the cut corner
        E = [p(CW+.03, y, z) for y, z in [BK[0]]+P[:3]]; h.tube(E, .022, kk)
        if hi:
            for y in (-.95, -.62, -.28, .06, .40, .80, 1.02, 1.28, 1.52, 1.78): z, n = prof(y); c = p(CW+.13, y, z); u = n.cross(X).normalized(); h.lathe([(.022, -.01), (.022, .035), (0, .035)], c, n, 8); h.tube([c+n*.032, c+n*.065-X*q*.045, c+n*.05-X*q*.085], .010, 5)
        seam(h, p(HW, YA+.0, ZF+.05), p(HW, YA, ZR-.04), V((q, .5, 0)).normalized(), .012); pn = V((q*(YT-YA), HW-XT, 0)).normalized(); A = [p(xo(y), y, z) for y, z in P[:3]]
        for a, b in zip(A, A[1:]): h.bar([a+pn*.002-Z*.03, b+pn*.002-Z*.03], pn, .05, .012)
        # rungs up the face, the low grab on the corner plate, a seam up it
        for y in (.72, .84, 1.00, 1.42, 1.72): z, n = prof(y); grab(h, F_(p(lerp(CW, xo(y), .62), y, z), n, V((0, n.z, -n.y))), .22, .07, .011)
        m = lambda t, z: p(lerp(HW, XT, t), lerp(YA, YT, t), z)+pn*.002; seam(h, m(.22, ZF+.05), m(.22, .62), pn, .010); hi and h.rivets([m(.03, ZF+.06), m(.97, ZF+.06)], pn, .16, .014); hi and h.rivets([p(HW, YA-.06, ZF+.06), p(HW, -1.70, ZF+.06)], X*q, .17, .014); hi and h.rivets([p(HW, YA-.06, ZR-.06), p(HW, -1.05, ZR-.06)], X*q, .17, .014)
        # the flank: the gunner's door with its clips, a handrail, a small cowl; the back: louvres
        D = F_(p(HW, -.42, 1.20), X*q, Z); h.box((.74, 1.62, .035), D, c=.03 if hi else 0); h.box((.62, 1.50, .03), D @ Matrix.Translation(V((0, 0, .032))), c=.03 if hi else 0); hi and [hexb(h, D @ V((a_*.34, b_*.36, .035)), X*q, .015, .018, False) for a_ in (-1, 1) for b_ in (-2, -1, 0, 1, 2)]; grab(h, D @ Matrix.Translation(V((.20*q, 0, .06))) @ Matrix.Rotation(pi/2, 4, 'Z'), .24, .06, .012)
        H_ = [p(HW, y, 1.98)+X*q*.07 for y in (.45, -1.0)]; h.tube([H_[0]-X*q*.075, *H_, H_[1]-X*q*.075], .013, kk, 'rail'); hi and h.tube([H_[0].lerp(H_[1], .5)-X*q*.075, H_[0].lerp(H_[1], .5)], .010, 5, 'rail')
        louvres(h, p(1.14, BK[1][0], 1.05), -Y, .74, .56); z, n = prof(-1.42); hatch(h, p(1.14, -1.42, z), .46, .46, n)
        for y in (.42, -1.02): eye(h, p(HW-.16, y, ZR), Z, Y, .045)
        # the roof over the gunner: a plate with hinges; to starboard the sight's hood, a half barrel open ahead; to port a low lid and a cowl
        c = p(1.16, -.28, ZR); h.box((.88, .96, .030), F_(c, Z, Y), c=.012 if hi else 0); [h.box((.10, .07, .05), F_(c+p(.43, e*.30, 0), Z, Y), c=.008 if hi else 0) for e in (-1, 1)]; hi and [hexb(h, c+p(a_*.38, b_*.21, .03), Z, .012, .010, False) for a_ in (-1, 1) for b_ in (-2, -1, 1, 2)]
        if q > 0:
            r = .20; A_ = [pi*i/k for i in range(k+1)]; R0 = lambda y, r_, s=1: [c+V((r_*math.cos(a), y, .03+s*(r_*math.sin(a)+.10*min(1, math.sin(a)*4)))) for a in A_]; S_ = [R0(.34, r), R0(.10, r), R0(-.18, r*.94, .80), R0(-.42, r*.7, .12)]; I_ = [R0(.34, r-.022), R0(.02, r-.022)]; loft(h, S_[:1]+S_[1:], cap=False) if 'cap' in loft.__code__.co_varnames else loft(h, S_); h.plate([v-Y*.012 for v in R0(.345, r-.02)], Y, .008, 'bore'); h.tube(R0(.34, r-.004), .016, kk); h.box((.60, .05, .07), F_(c+V((0, .30, .03)), Z, Y), c=cb); [h.plate([c+V((e*r, .30, .03)), c+V((e*(r+.16), .24, .03)), c+V((e*r, .04, .03)), c+V((e*r, .20, .17))], X*e, .014) for e in (-1, 1)]
        else: h.lathe([(.25, .03), (.25, .075), (.21, .095), (0, .105)], c+Y*.12, Z, sg(32)); hi and bolts(h, c+Y*.12+Z*.075, Z, .23, 10, .010, .008); cowl(h, c+V((.05, -.30, .03)), .11, .17)
    # --- what lifts: the curved shield that fills the channel, a plain case, the two pale sleeves in their collars, the twin springs' housings either side
    shutter(g, T0, 0, .70, CW-.035, -104, 96, 'dark'); g.lathe([(0, -CW+.04), (.17, -CW+.04), (.17, CW-.04), (0, CW-.04)], T0, X, sg(28)); g.box((.86, .30, .20), F_(M(0, .62, 0), Y, Z), c=.02 if hi else 0); hi and [hexb(g, M(e*.38, .82, f*.10), Y, .016, .014, False) for e in (-1, 1) for f in (-1, 1)]
    for i, x in enumerate(GX):
        o = T0+X*x; q = (-1, 1)[i]; g.lathe([(0, .80), (.145, .80), (.145, .86), (.125, .88), (.125, 1.28), (.140, 1.29), (.140, 1.36), (.105, 1.38)], o, Y, sg(34), 'paint'); hi and bolts(g, o+Y*.86, Y, .135, 10, .010, .009)
        for s in (-.60, .60): w = o+V((q*.17, 0, s*.14)); g.lathe([(0, .82), (.034, .82), (.034, 1.62), (.024, 1.64), (.024, 1.70), (0, 1.70)], w, Y, sg(16), 'dark'); hi and [g.lathe([(.034, a), (.040, a+.005), (.040, a+.02), (.034, a+.025)], w, Y, 14, 'dark') for a in [.86+.08*j for j in range(9)]]
        g.box((.10, .24, .05), F_(M(x+q*.13, 1.24, 0), Y, Z), 'dark', c=.006 if hi else 0)
        r = [(.060, .84), (.084, .86), (.084, 1.58), (.080, 1.60), (.076, 2.60), (.070, 2.62), (.064, L-.36), (.064, L-.32), (.079, L-.30), (.079, L-.03), (.070, L)]; bar = gun('Barrel_Recoil_'+'LR'[i], o, r, .0285, lip=.012); bar.mats = ['dark' if m_ in ('gun', 'paint') else m_ for m_ in bar.mats]; bars.append(bar)
        if hi:
            for a in (1.58, 2.60): bar.lathe([(.07, a-.02), (.090, a-.018), (.090, a+.018), (.07, a+.02)], o, Y, 28, 'dark')
            [bar.lathe([(.016, 0), (.016, .004), (0, .004)], o+V((.0785*math.cos(a), L-.18+e*.06, .0785*math.sin(a))), V((math.cos(a), 0, math.sin(a))), 8, 'bore') for a in [2*pi*j/8 for j in range(8)] for e in (-1, 1)]
    return dict(apart=1, fold=1, parts=[base, h, g]+bars, spec=SPEC, trunnion=T0, muzzles=[T0+V((x, L, 0)) for x in GX], soot=(L-.3, L-.01))
