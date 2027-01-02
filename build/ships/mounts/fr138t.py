"""138.6 mm/50 triple turret of the Lorraine: no such turret was built, so it is the twin turret of the Mogador a gun wider, off the maker's own side elevation of that one (walls upright to the height of the trunnions and sloping in above, the long cut corner, the straight face, the bevelled back, the door in the flank, the commander's hood) and a photograph of her forward ones. The outside only."""
from frturret import *
GX = (-1.33, 0, 1.33); L = 5.65; TY = .05; HW = 2.90; XF = 1.98; YC = -.80; T0 = V((0, TY, 1.80)); ZF = .37; ZP = .81
SPEC = dict(name='138.6 mm/50 triple turret (Lorraine)', category='Secondary battery', caliber_mm=139, bore_length_m=6.93, barrel_count=3, spacing=1.33, trunnion=tuple(T0), muzzle=L, recoil=.50, elev=(-10, 30), traverse=(-150, 150),
            view=2.25, centre=(0, 1.0, 1.6), ortho=16.5, side=(0, .6, 1.4), hero=(-6.2, 7.4, 3.0), hero2=(5.9, 7.2, 3.3), rear=(-5.2, -7.4, 3.9), show=10, check_elev=True, clear_r=0, gap=.008, mz=1.9)
XK = lerp(HW, XF, (1.08+.80)/(1.957+.80)); _a, _b, _c = V((HW, YC, 1.80)), V((XK, 1.08, 2.30)), V((2.16, YC, 2.63)); _n = (_b-_a).cross(_c-_a); XR = HW-(_n.y*(.916-YC)+_n.z*(2.58-1.80))/_n.x     # the long sloping plate is flat: the roof's forward corner follows
A = Shell([(-2.86, ZP, HW-.10, 1.80, HW-.34, 2.14), (-2.31, ZP, HW-.02, 1.80, 2.10, 2.69), (YC, ZP, HW, 1.80, 2.16, 2.63)], (1.957, ZP, XF), (XK, 2.30), (.916, 2.58, XR), GX, .285, 1.28, .16)
def build():
    hi = not U.LOD; sg = U.sg; kk = 7 if hi else 3; base = Part('Base_Static'); h = Part('Housing_Static'); c = Part('BlastBag'); g = Part('Elev_Group', T0); bars = []; cb = .012 if hi else 0
    base.lathe([(1.9, 0), (2.56, 0), (2.56, .05), (2.46, .07), (1.9, .07)], (0, 0, 0), Z, sg(80)); hi and bolts(base, (0, 0, .052), Z, 2.51, 56, .015, .013); h.lathe([(0, .08), (2.40, .08), (2.40, .10), (2.36, .11), (2.36, ZF+.01), (0, ZF+.01)], (0, 0, 0), Z, sg(80))
    # the plinth all round under the walls, then the walls
    O = [(HW-.10, -2.86), (HW-.02, -2.31), (HW, YC), (XF, 1.957)]; O = O+[(-x, y) for x, y in O[::-1]]; h.plate([V((x*1.004, y*1.004, ZP+.005)) for x, y in O], Z, ZP-ZF+.01); A.solid(h, .025)
    nose = lambda q, t, z: V((q*lerp(HW, XF, t), lerp(YC, 1.957, t), z)); pn = lambda q: V((q*(1.957-YC), HW-XF, 0)).normalized()
    for x in GX:
        well(h, A, x, -.72, 2.50); O_ = A.slot(x, A.w+.05); h.tube([p+(A.nf if i < len(O_)//2+1 else A.nr)*.004 for i, p in enumerate(O_)], .030, kk, closed=True)
        hi and [hexb(h, A.face(x+e*(A.w+.13), z), A.nf, .018, .016, False) for e in (-1, 1) for z in (1.25, 1.50, 1.75, 2.00, 2.25)]
    for q in (-1, 1):
        # joints and rivets: the plinth's top, the knee, the cut corner's two edges
        for t0, t1 in ((.02, .98),): hi and h.rivets([nose(q, t0, ZP-.07)+pn(q)*.008, nose(q, t1, ZP-.07)+pn(q)*.008], pn(q), .20, .018); hi and h.rivets([nose(q, t0, ZP+.08), nose(q, t1, ZP+.08)], pn(q), .20, .018)
        hi and h.rivets([V((q*HW*1.004, YC-.1, ZP-.07)), V((q*(HW-.02)*1.004, -2.2, ZP-.07))], X*q, .20, .018)
        a, b = V((q*HW, YC, ZP)), V((q*HW, YC, 1.80)); seam(h, a, b, (X*q+pn(q)).normalized(), .012); a, b = V((q*HW, YC, 1.80)), V((q*XK, 1.08, 2.30)); seam(h, a.lerp(b, .02), a.lerp(b, .98), (pn(q)+Z*.5).normalized(), .012); a, b = V((q*(HW-.02), -2.31, 1.80)), V((q*HW, YC, 1.80)); seam(h, a, b, V((q, 0, .4)).normalized(), .012)
        a, b = V((q*HW, YC, 1.80)), V((q*2.16, YC, 2.63)); seam(h, a, b, V((q*.8, 0, .7)).normalized(), .012); a, b = V((q*(HW-.02), -2.31, ZP)), V((q*(HW-.02), -2.31, 1.78)); seam(h, a, b, X*q, .012)
        # the door in the flank, its heavy frame and the brow over it, as on the drawing; the step under it
        yd, zd, w, ht = -1.52, 1.04, .94, 1.26
        D = F_(V((q*HW, yd, zd)), X*q, Z); h.box((w+.16, ht+.10, .05), D, c=.02 if hi else 0); h.box((w, ht-.04, .05), D @ Matrix.Translation(V((0, 0, .045))), c=.02 if hi else 0); h.box((w+.30, .05, .13), D @ Matrix.Translation(V((0, ht/2+.07, 0))), c=cb); hi and [hexb(h, D @ V((a_*(w/2+.045), b_*(ht/2-.10)/2, .05)), X*q, .016, .018, False) for a_ in (-1, 1) for b_ in (-2, -1, 0, 1, 2)]; grab(h, D @ Matrix.Translation(V((.30*q, 0, .095))) @ Matrix.Rotation(pi/2, 4, 'Z'), .26, .06, .012); [h.lathe([(0, -.09), (.030, -.09), (.030, .09), (0, .09)], D @ V((-.46*q, b_*.40, .07)), Z, sg(10)) for b_ in (-1, 1)]
        h.box((.20, .80, .025), F_(V((q*(HW+.10), yd, ZF-.02)), Z, Y), 'tread', c=0); [h.bar([V((q*(HW+.02), yd+e*.3, ZF+.18)), V((q*(HW+.18), yd+e*.3, ZF-.01))], Y, .03, .010) for e in (-1, 1)]
        # the sight's port in the cut corner under its brow, rungs beside it, a handrail over it
        G = F_(nose(q, .42, 1.52), pn(q), Z); h.box((.50, .30, .05), G, c=cb); h.box((.36, .16, .006), G @ Matrix.Translation(V((0, 0, .05))), 'bore'); h.box((.56, .05, .15), G @ Matrix.Translation(V((0, .17, 0))), c=cb); hi and [hexb(h, G @ V((a_*.21, b_*.115, .05)), pn(q), .013, .012, False) for a_ in (-1, 1) for b_ in (-1, 1)]
        [grab(h, F_(nose(q, .16, z), pn(q), Z), .30, .09, .014) for z in ((.62, .92, 1.22, 1.52, 1.80) if hi else (.62, 1.22, 1.80))]
        P0, P1 = V((q*(HW-.03), -.95, 1.84)), V((q*(HW-.03), -2.15, 1.84)); u = V((q*.75, 0, .66)); h.tube([P0, P0+u*.10, P1+u*.10, P1], .014, kk, 'rail'); hi and h.tube([P0.lerp(P1, .5), P0.lerp(P1, .5)+u*.10], .010, 5, 'rail')
        for x, y in ((1.95, .55), (1.85, -1.9)): eye(h, A.top(q*x, y), A.rn(y), Y, .055)
        hatch(h, A.top(q*1.15, -1.55), .66, .66, A.rn(-1.5)); cowl(h, A.top(q*1.62, -.30), .15, .24); periscope(h, A.top(q*.62, .05), .12, .30)
        hi and h.rivets([A.top(q*(A.half(y)-.09), y) for y in (.75, YC, -2.2)], Z, .20, .016)
        F = F_(V((q*1.05, -2.864, 1.32)), -Y, Z); h.box((.72, 1.40, .04), F, c=.03 if hi else 0); h.box((.60, 1.28, .035), F @ Matrix.Translation(V((0, 0, .038))), c=.03 if hi else 0); hi and [hexb(h, F @ V((a_*.33, b_*.31, .04)), -Y, .016, .020, False) for a_ in (-1, 1) for b_ in (-2, -1, 0, 1, 2)]; grab(h, F @ Matrix.Translation(V((.18, 0, .072))) @ Matrix.Rotation(pi/2, 4, 'Z'), .24, .06, .012); louvres(h, V((q*2.05, -2.864, 1.35)), -Y, .70, .50)
    for y in (YC,): a, b = A.top(-2.1, y), A.top(2.1, y); h.bar([a+Z*.002, b+Z*.002], Z, .08, .012); hi and h.rivets([a+Z*.014, b+Z*.014], Z, .2, .016)
    # the commander's hood: four sloping sides and a flat top on a thick plate, slits in it all round
    zc = A.top(0, -.72).z-.01; h.box((.88, .76, .045), F_((0, -.72, zc), Z, Y), c=cb); loft(h, [[V((a*w, -.72+b*d, z)) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for w, d, z in ((.38, .335, zc+.03), (.19, .17, zc+.27))]); hi and [hexb(h, V((a*.40, -.72+b*.34, zc+.045)), Z, .014, .012, False) for a in (-1, 0, 1) for b in (-1, 1)]; h.box((.26, .06, .006), F_(V((0, -.72+.262, zc+.145)), V((0, .24, .165)).normalized(), Z), 'bore'); [h.box((.20, .06, .006), F_(V((e*.295, -.72, zc+.145)), V((e*.24, 0, .19)).normalized(), Z), 'bore') for e in (-1, 1)]
    for i, x in enumerate(GX):
        o = T0+X*x; r = [(.150, .78), (.215, .80), (.215, 2.20), (.208, 2.23), (.190, 2.26), (.176, 3.5), (.150, L-.20), (.146, L-.14), (.166, L-.12), (.166, L-.01), (.160, L)]; bars.append(gun('Barrel_Recoil_'+'LCR'[i], o, r, .0695, lip=.02)); dressed(c, g, A, T0, x, (.28, 1.02, 2.50, 1.90, .315, 1.80, .30, 2.22, .235), i+5, 'bloomer'); g.lathe([(0, .25), (.19, .25), (.19, .80), (0, .80)], o, Y, sg(24), 'dark'); shutter(g, T0, x, .46, .25, -50, 84, 'dark')
    return dict(apart=1, fold=1, parts=[base, h, c, g]+bars, spec=SPEC, trunnion=T0, muzzles=[T0+V((x, L, 0)) for x in GX], soot=(L-.5, L-.02))
