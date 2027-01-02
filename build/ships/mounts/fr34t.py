"""340 mm/45 triple turret, Modele 1912, of the Lorraine: off the yard's own cross section of her turret (walls that lean in, a roof flat over the middle and falling to the sides), her after turrets in a photograph from her quarterdeck (the one long curved flank, the back leaning forward, the big canvas on the guns, the rangefinder's barrel across the back of the roof) and two more of the class. She carried two guns to a turret; the game's ship has three, so the same house is a gun wider. The outside only."""
from oldturret import *
GX = (-1.95, 0, 1.95); L = 11.20
SPEC = dict(name='340 mm/45 triple turret, Modele 1912 (Lorraine)', category='Main battery', caliber_mm=340, bore_length_m=15.3, barrel_count=3, spacing=1.95, trunnion=(0, 1.15, 1.12), muzzle=L, recoil=1.10, elev=(-5, 23), traverse=(-150, 150),
            view=3.3, centre=(-.3, 3.4, 1.6), ortho=27, side=(0, 1.4, 1.2), hero=(-7.2, 7.6, 3.1), hero2=(7.2, 7.6, 3.3), rear=(-6.4, -8.2, 3.7), show=11, check_elev=True, clear_r=0, gap=.01, mz=2.9)
W = Hull((3.55, 2.70), (4.60, .35), (4.55, -2.30), (3.30, -7.05), (3.25, 1.75), (4.00, -1.95), (2.85, -6.35), 2.16, 2.20, .25, .34); W.cr = lambda u: min(1, (1-abs(u))/.50)
PORT_ = (.60, .74, 2.24)
def build():
    S = SPEC; hi = not U.LOD; sg = U.sg; T0 = V(S['trunnion']); base = Part('Base_Static'); h = Part('Housing_Static'); c = Part('BlastBag'); g = Part('Elev_Group', T0); bars = []; cb = .01 if hi else 0
    ring(base, 4.55); W.solid(h, [(x, stad(*PORT_, 32 if hi else 14)) for x in GX])
    for q in (-1, 1):
        # the strap down the corner of the face, rivets either side; the joint of the long curved plate; rows of rivets along head and foot
        a, b = W.skin(q, 0, .06)[0], W.skin(q, 0, .985)[0]; x = V((-q, 0, 0)); h.bar([a+x*.13, b+x*.13], W.nf, .24, .016); n0 = W.skin(q, .004, .5)[1]; t_ = (b-a).normalized(); d = (W.skin(q, .05, .5)[0]-W.skin(q, 0, .5)[0]).normalized(); d = (d-t_*d.dot(t_)).normalized(); h.bar([a+d*.13, b+d*.13], n0, .24, .016)
        if hi: h.rivets([a+x*.13+W.nf*.016+t_*.12, b+x*.13+W.nf*.016-t_*.12], W.nf, .26, .024); h.rivets([a+d*.13+n0*.016+t_*.12, b+d*.13+n0*.016-t_*.12], n0, .26, .024)
        for t in (.50, 1.0, 1.55):
            J = [W.skin(q, t, v)[0] for v in (.03, .25, .5, .75, .97)]; nj = (W.skin(q, max(0, t-.01), .5)[1]+W.skin(q, min(2, t+.01), .5)[1]).normalized()
            if t == 1.0: h.bar([p+nj*.004 for p in J], nj, .20, .016); tj = (J[-1]-J[0]).normalized(); s_ = nj.cross(tj); hi and [h.rivets([J[0]+s_*e*.065+nj*.018+tj*.1, J[-1]+s_*e*.065+nj*.018-tj*.1], nj, .22, .019) for e in (-1, 1)]
            else: seam(h, J[0], J[-1], nj, .010); hi and [h.rivets([W.skin(q, t+e, v)[0] for v in (.06, .5, .94)], nj, .24, .019) for e in (-.022, .022)]
        if hi:
            for v, st in ((.945, .24), (.055, .24)): h.rivets([W.skin(q, .05+.06*i, v)[0] for i in range(16)], W.skin(q, .5, .9)[1], st, .019); h.rivets([W.skin(q, 1.04+.06*i, v)[0] for i in range(16)], W.skin(q, 1.5, .9)[1], st, .019)
        # the roof plate standing a little proud round the edge
        P = [W.skin(q, t, 1)[0] for t in [i/12 for i in range(13)]+[1.5, 2.0]]; h.tube([p+Z*.005 for p in P] if hi else [p+Z*.005 for p in P[::4]], .032, 6 if hi else 3)
        # rungs up the side, a handrail along it, its stand-offs
        A = [W.skin(q, 1.20, v)[0] for v in (.10, .96)]; steps(h, A[0], A[1], W.skin(q, 1.20, .5)[1], w=.38)
        ts = [.12+.085*i for i in range(11)]+[1.30+.11*i for i in range(6)]; R = [W.skin(q, t, .52)[0]+W.skin(q, t, .52)[1]*.09 for t in ts]
        for K in (R[:11], R[11:]): h.tube(K if hi else K[::5], .017, 7 if hi else 3, 'rail')
        hi and [h.tube([r-W.skin(q, t, .52)[1]*.10, r], .012, 5, 'rail') for t, r in list(zip(ts, R))[::2]]
        # the lines laced to eyes for the canvas at the corner
        hi and [grab(h, W.frame(q, t, v), .30, .07, .013) for t, v in ((.06, .42), (.06, .66))]
        # the sights' slots low in the wall, each under its little brow
        for t, v in ((.17, .60),): G = W.frame(q, t, v); h.box((.46, .26, .05), G, c=.02 if hi else 0); h.box((.34, .13, .006), G @ Matrix.Translation(V((0, -.01, .05))), 'bore'); h.box((.50, .05, .13), G @ Matrix.Translation(V((0, .12, .02))), c=cb); hi and [hexb(h, G @ V((sx*.20, sy*.095, .05)), W.skin(q, t, v)[1], .013, .012, False) for sx in (-1, 1) for sy in (-1, 1)]
        for x, y in ((1.45, -2.3), (1.50, -4.5)): hatch(h, W.top(q*x, y), .74, .74, W.ntop(q*x, y) if abs(x/W.w(y)) > .5 else Z)
        for x, y, r, t in ((2.55, .35, .16, .36), (2.45, -3.3, .18, .30)): cowl(h, W.top(q*x, y), r, t) if y < 0 else periscope(h, W.top(q*x, y), r, t)
        for x, y in ((1.2, .9), (2.9, -2.6), (1.9, -5.7)): eye(h, W.top(q*x, y), Z, Y)
        # lifelines round the roof
        E = [V((q*(W.w(y)-.18), y, W.top(W.w(y)-.18, y).z)) for y in (1.2, -1.95, -4.9)]; stanchions(h, E, hi)
    # the back: leans forward, comes out to a blunt point; the two doors, louvres between
    zz = lambda x, z: V((x, lerp(W.R[1], W.r[1], (z-W.H0)/(W.zr-W.H0))-W.tip*(1-abs(x)/lerp(W.R[0], W.r[0], (z-W.H0)/(W.zr-W.H0))), z))
    for q in (-1, 1):
        x = q*1.55; p = zz(x, 1.08); nb = (zz(x+.05, 1.08)-zz(x-.05, 1.08)).cross(zz(x, 1.3)-zz(x, .9)).normalized(); nb = nb if nb.y < 0 else -nb; up = (Z-nb*nb.z).normalized(); D = F_(p, nb, up); h.box((.84, 1.44, .05), D, c=.03 if hi else 0); h.box((.70, 1.30, .04), D @ Matrix.Translation(V((0, 0, .045))), c=.02 if hi else 0)
        if hi: [h.lathe([(0, -.08), (.03, -.08), (.03, .08), (0, .08)], D @ V((-.43, y, .06)), up, 9) for y in (-.46, .46)]; grab(h, D @ Matrix.Translation(V((.24, .05, .085))), .22, .06, .011); [hexb(h, D @ V((sx*.385, y, .05)), nb, .015, .014, False) for sx in (-1, 1) for y in (-.60, -.3, 0, .3, .60)]
        p = zz(q*.50, 1.25); G = F_(p, nb, up); h.box((.62, .52, .045), G, c=cb); m = 6 if hi else 2; [h.box((.50, .055, .012), G @ Matrix.Translation(V((0, y, .05))) @ Matrix.Rotation(.5, 4, 'X'), 'dark') for y in ([lerp(-.19, .19, i/(m-1)) for i in range(m)])]
        if hi: A, B = zz(q*2.75, .28), zz(q*2.58, W.zr-.10); h.rivets([A, B], nb, .26, .020)
    # the rangefinder: a fat barrel across the back of the roof on two feet, squared ends with their windows
    yr, zr, rr = -5.45, W.top(0, -5.45).z+.40, .33; xr = 2.95; h.lathe([(0, -xr), (rr+.05, -xr), (rr+.05, -xr+.16), (rr, -xr+.18), (rr, xr-.18), (rr+.05, xr-.16), (rr+.05, xr), (0, xr)], (0, yr, zr), X, sg(36))
    for q in (-1, 1):
        for s in (1.0, 1.9): h.box((.16, .82, zr-W.top(s, yr).z+.06), F_((q*s, yr, W.top(s, yr).z-.05), Z, Y), c=cb); h.lathe([(rr+.005, s-.06), (rr+.035, s-.06), (rr+.035, s+.06), (rr+.005, s+.06)], (0, yr, zr), X*q, sg(32)); hi and [hexb(h, V((q*s, yr+e*.33, zr+.005)), Z, .024, .022, False) for e in (-1, 1)]
        G = F_((q*(xr-.36), yr+.20, zr), Y, Z); h.box((.56, .50, .20), G, c=.03 if hi else 0); h.box((.40, .32, .012), G @ Matrix.Translation(V((0, 0, .20))), c=0); h.box((.34, .26, .006), G @ Matrix.Translation(V((0, 0, .212))), 'glass'); hi and bolts(h, V((q*xr, yr, zr)), X*q, rr-.03, 12, .013, .012)
    # the roof's joints, the officer's hood, a canvas roll lashed down
    for y in (.6, -1.4, -3.4):
        m = 24; xw = W.w(y)*.965; P = [W.top(-xw+2*xw*i/m, y) for i in range(m+1)]; h.bar([p+Z*.002 for p in P], Z, .012, .006, 'dark'); hi and [h.rivets([p+Y*e for p in P], Z, .20, .017) for e in (-.09, .09)]
    booth(h, W.top(0, -1.0), w=1.05, l=1.10, ht=.38)
    for x in GX:
        O = [W.face(x, 0)+X*a+W.up*b for a, b in stad(PORT_[0]+.045, PORT_[1], PORT_[2], 30 if hi else 12)]; h.tube([p+W.nf*.008 for p in O], .030, 6 if hi else 3, closed=True)
        if hi:
            for p in resample([W.face(x, 0)+X*a+W.up*b for a, b in stad(PORT_[0]+.13, PORT_[1], PORT_[2], 30)], .25, closed=True):
                if all(abs(p.x-k) > PORT_[0]+.06 or k == x for k in GX) and (p-W.face(x, 0)).dot(W.up) < W.slant-.04: h.tube([p-W.nf*.004, p+W.nf*.055], .012, 5); h.tube([p+W.nf*.058-W.up*.035, p+W.nf*.058+W.up*.035], .012, 5)
    # the guns: the canvas fat over the port, drawn in on the barrel, the long taper, the step, the muzzle's swell
    w, h0, h1, out, ln, s0, r0, s1, r1 = .74, .86, 2.20, .80, .28, 1.50, .54, 2.45, .505; prof = [(.450, .40), (.458, .45), (.458, 3.55), (.450, 3.60), (.425, 3.64), (.405, 5.40), (.398, 5.44), (.380, 5.48), (.300, 9.60), (.272, L-.85), (.272, L-.55), (.300, L-.38), (.306, L-.28), (.306, L-.06), (.298, L)]
    for i, x in enumerate(GX):
        o = T0+X*x; bag(c, Walls.M(W, x), w, h0, h1, out, ln, seed=i+340); sock(g, o, s0, r0, s1, r1, seed=i+340); collar(g, o, s1+.03, r1-.035); bars.append(gun('Barrel_Recoil_'+'LCR'[i], o, prof, .170, hoops=((3.56, .452, .035, .007), (5.43, .400, .03, .006), (L-.58, .272, .03, .006)), band=(1.80, 2.45, .458)))
    return dict(apart=1, fold=1, parts=[base, h, c, g]+bars, spec=S, trunnion=T0, muzzles=[T0+V((x, L, 0)) for x in GX], soot=(L-1.2, L-.05))
