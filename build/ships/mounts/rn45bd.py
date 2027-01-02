"""4.5-inch/45 twin between-deck mounting, Mark II, of the Illustrious and Implacable classes and the Renown, traced off photographs: two of the Renown's from her bridge (the plan, the drum the guns share, the roof's round edge), the Victorious's from the flight deck (the height, the slope, the roller path's rim), the Indomitable's from the air.
A low round house with a broad slanting shoulder; one wide gap ahead with both guns in it, 97 cm apart, and a curved shield that lifts with them. The outside only."""
from cutturret import *
GX = (-.4826, .4826); L = 4.35; H0, H = .10, 1.42; Y0 = .30; HW = .86; R0, R1, ZS = 2.30, 1.58, .42
SPEC = dict(name='4.5-inch/45 twin between-deck mounting (Illustrious, Implacable, Renown)', category='Secondary battery', caliber_mm=113, bore_length_m=5.08, barrel_count=2, spacing=.4826, trunnion=(0, Y0, .74), muzzle=L, recoil=.46, elev=(-5, 80), traverse=(-120, 120),
            view=1.7, centre=(-.1, 1.0, .9), ortho=13, side=(0, .7, .7), hero=(-4.9, 5.4, 2.4), hero2=(4.7, 5.2, 2.7), rear=(-3.9, -5.4, 3.0), show=25, clear_r=0, gap=.01, mz=1.5)
def build():
    S = SPEC; hi, T0, base, h, c, g = start(S); sg = U.sg; RS = .64; N = 84 if hi else 36
    base.lathe([(2.0, 0), (2.56, 0), (2.56, .06), (2.50, .09), (2.40, .09), (2.40, .05), (2.0, .05)], (0, 0, 0), Z, sg(96)); hi and bolts(base, (0, 0, .09), Z, 2.47, 60, .014, .014); base.lathe([(0, .04), (2.3, .04), (2.3, .06), (0, .06)], (0, 0, 0), Z, sg(64), 'dark')
    PR = [(R0-.02, .07), (R0, .10), (R0-.03, ZS), (R0-.05, ZS+.03), (R1+.05, H-.035), (R1, H)]                 # the wall's line: a short upright foot, the long slope, the roof's eased edge
    rad = lambda z: next(lerp(a[0], b[0], (z-a[1])/(b[1]-a[1])) for a, b in zip(PR, PR[1:]) if a[1] <= z <= b[1]); YB = -.40
    A = lambda r: math.asin(HW/r); K = len(PR); VS = []; FS = []; M = N
    for r, z in PR: VS += [V((r*math.sin(a), r*math.cos(a), z)) for a in [lerp(A(r), 2*pi-A(r), i/M) for i in range(M+1)]]
    m = M+1; FS += [(k*m+i, k*m+i+1, k*m+m+i+1, k*m+m+i) for k in range(K-1) for i in range(M)]; n0 = len(VS); VS += [V((-HW, YB, H)), V((HW, YB, H))]; L_ = [(K-1)*m+i for i in range(m)]+[n0, n0+1]
    for t in tessellate_polygon([[VS[i] for i in L_]]): FS.append(tuple(L_[i] for i in t))
    h.add(VS, FS)
    for q in (-1, 1):                                                                            # the gap's two dark cheeks, a lip up their edges
        C = [V((q*HW, math.sqrt(r*r-HW*HW), z)) for r, z in PR]; h.plate(C+[V((q*HW, YB, H)), V((q*HW, YB, .07))], -X*q, .02, 'paint'); P = C+[V((q*HW, YB, H))]; h.tube(P, .020, 6 if hi else 3); hi and h.rivets([p-X*q*.0+V((q*.055, 0, 0)) for p in C[2:]]+[V((q*(HW+.055), YB, H))], lambda p: V((0, .6, .8)) if p.y > 1.2 else Z, .15, .012)
        for y in (.95, -.30): u, v = V((q*HW, y, .9)), None
        # the shoulder: sights' lids, the folding plates standing at the slope's foot, rungs, hatches
        fr = lambda a, z, o=0: F_(V((q*rad(z)*math.sin(a), rad(z)*math.cos(a), z))+V((q*math.sin(a)*.81, math.cos(a)*.81, .58))*o, V((q*math.sin(a)*.81, math.cos(a)*.81, .58)), V((-q*math.sin(a)*.58, -math.cos(a)*.58, .81)))
        F = fr(.72, .98); h.box((.34, .36, .05), F, c=.02 if hi else 0); h.box((.22, .22, .012), F @ Matrix.Translation(V((0, 0, .046))), 'glass'); h.box((.38, .03, .14), F @ Matrix.Translation(V((0, .17, 0))), c=.006 if hi else 0)
        for a in (1.35, 2.35): F = fr(a, .92); h.box((.16, .36, .11), F, c=.02 if hi else 0); [h.box((.24, .05, .05), F @ Matrix.Translation(V((0, e*.12, 0))), c=.008 if hi else 0) for e in (-1, 1)]
        for a in (1.72, 2.70):                                                                   # the sloping doors with their round-cornered frames
            F = fr(a, .90); rr = [(cx+.07*math.cos(t), cy+.07*math.sin(t)) for cx, cy, t0 in ((.22, .32, 0), (-.22, .32, pi/2), (-.22, -.32, pi), (.22, -.32, 1.5*pi)) for t in [t0+pi/2*i/4 for i in range(5)]]; h.tube([F @ V((u, v, .016)) for u, v in rr], .018, 5 if hi else 3, closed=True); h.plate([F @ V((u*.94, v*.94, .022)) for u, v in rr], F.to_3x3() @ Z, .02); grab(h, F @ Matrix.Translation(V((.1, 0, .022))), .16, .05, .010)
        for k in range(3): F = fr(2.03, .60+.26*k); h.tube([F @ V(p) for p in ((-.17, 0, -.01), (-.17, 0, .10), (.17, 0, .10), (.17, 0, -.01))], .012, 6 if hi else 3, 'rail')
        cowl(h, V((q*1.15, -.55, H)), .12, .17); eye(h, V((q*1.22, .55, H)), Z, Y, .06); eye(h, V((q*.9, -1.12, H)), Z, Y, .06); h.tube([V((q*1.05, .15, H-.01)), V((q*1.05, .15, H+.09)), V((q*1.05, -.25, H+.09)), V((q*1.05, -.25, H-.01))], .012, 6 if hi else 3, 'rail')
    h.add([V((a*HW, YB+.004, z)) for a, z in ((-1, .07), (1, .07), (1, H-.01), (-1, H-.01))], [(0, 1, 2, 3)], 'bore'); h.add([V((a*HW, y, .085)) for a, y in ((-1, YB), (1, YB), (1, 2.0), (-1, 2.0))], [(0, 1, 2, 3)], 'dark'); h.bar([V((-HW, YB-.05, H)), V((HW, YB-.05, H))], Z, .12, .018)
    foot = [V((r*math.sin(a), r*math.cos(a), z)) for r, z in ((R0+.004, .16),) for a in [lerp(A(r)+.04, 2*pi-A(r)-.04, i/90) for i in range(91)]]; h.rivets(foot, lambda p: V((p.x, p.y, 0)).normalized(), .15, .012); h.rivets([V((1.50*math.sin(a), 1.50*math.cos(a), H)) for a in [lerp(.68, 2*pi-.68, i/80) for i in range(81)]], Z, .14, .012)
    for s in (-1, 1): h.tube([V((s*(r+.002)*math.sin(1.12), (r+.002)*math.cos(1.12), z)) for r, z in PR[1:]], .008, 4, 'dark')
    for q in (-1, 1): h.box((.62, .50, .035), F_((q*.36, -.95, H), Z, Y), c=.015 if hi else 0); h.box((.54, .42, .03), F_((q*.36, -.95, H+.03), Z, Y), c=.012 if hi else 0); h.tube([V((q*.36-.26, -.70, H+.045)), V((q*.36+.26, -.70, H+.045))], .018, 6 if hi else 3, 'dark'); grab(h, F_((q*.36, -1.05, H+.06), Z, Y), .2, .05, .010)
    # what lifts: the curved shield across the gap, its two halves joined between the guns; each gun's round boss
    k = 24 if hi else 10; Aa = [math.radians(lerp(-34, 132, i/k)) for i in range(k+1)]; w = HW-.03; vs = [T0+V((e*w, r*math.cos(a), r*math.sin(a))) for r in (RS, RS-.05) for a in Aa for e in (-1, 1)]; mm = 2*(k+1); f = []
    for i in range(k): a = 2*i; f += [(a, a+1, a+3, a+2), (mm+a+1, mm+a, mm+a+2, mm+a+3), (a+1, mm+a+1, mm+a+3, a+3), (mm+a, a, a+2, mm+a+2)]
    g.add(vs, f+[(0, mm, mm+1, 1), (mm-2, mm-1, 2*mm-1, 2*mm-2)]); [g.tube([T0+V((e*(w-.02), (RS+.004)*math.cos(a), (RS+.004)*math.sin(a))) for a in Aa], .012, 5 if hi else 3) for e in (-1, 1)]; g.bar([T0+V((0, RS*math.cos(a), RS*math.sin(a))) for a in Aa[2:]], lambda i: V((0, math.cos(Aa[2:][i]), math.sin(Aa[2:][i]))), .14, .016)
    hi and [g.rivet(T0+V((e, (RS+.014)*math.cos(a), (RS+.014)*math.sin(a))), V((0, math.cos(a), math.sin(a))), .010) for e in (-.045, .045) for a in Aa[2::1]]
    for x in GX: o = T0+X*x; g.lathe([(0, RS-.15), (.20, RS-.15), (.20, RS+.02), (.185, RS+.05), (.165, RS+.06), (.165, RS+.16), (.150, RS+.18), (0, RS+.18)], o, Y, sg(32)); hi and bolts(g, o+Y*(RS+.045), Y, .182, 10, .010, .008)
    pr = [(.11, .5), (.134, .60), (.132, 1.62), (.124, 1.66), (.118, 1.72), (.102, 2.6), (.082, L-.30), (.080, L-.22), (.092, L-.14), (.092, L-.02), (.088, L)]; bars = [gun('Barrel_Recoil_'+'LR'[i], T0+X*x, pr, .0565, hoops=((1.64, .128, .03, .008),)) for i, x in enumerate(GX)]
    return dict(apart=1, fold=1, parts=[base, h, c, g]+bars, spec=S, trunnion=T0, muzzles=[T0+V((x, L, 0)) for x in GX], soot=(L*.92, L-.05))
