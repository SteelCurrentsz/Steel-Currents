"""6-inch/50 twin turret, Mark XXI, of the Leander class cruisers (Ajax, Achilles), traced off photographs: the Achilles's own Y turret as it stands at Devonport, New Zealand; the Apollo's two from right ahead in 1938; the Hobart's from the side in 1943. The guns stand 2.13 m apart. The outside only."""
from cutturret import *
GX = (-1.065, 1.065); L = 5.95; H0, H = .34, 2.50; Y0 = .62
SPEC = dict(name='6-inch/50 Mark XXI, twin (Leander class: Ajax)', category='Main battery', caliber_mm=152, bore_length_m=7.62, barrel_count=2, spacing=1.065, trunnion=(0, Y0, 1.42), muzzle=L, recoil=.42, elev=(-5, 60), traverse=(-150, 150),
            view=2.1, centre=(-.2, 1.6, 1.5), ortho=17, side=(0, .9, 1.2), hero=(-5.9, 6.4, 2.5), hero2=(5.6, 6.2, 3.0), rear=(-4.7, -6.6, 3.4), show=20, clear_r=0, gap=.01, mz=1.9)
foot = [(0, 2.42), (1.30, 2.40)]+arc(1.46, 1.28, 1.14, 1.10, .25, pi/2, 7)+[(2.62, .2), (2.62, -.7)]+arc(0, -.9, 2.60, 2.30, pi/2+.10, pi, 10)
roof = [(0, 2.16), (1.20, 2.14)]+arc(1.28, 1.16, 1.02, .98, .25, pi/2, 7)+[(2.32, .2), (2.32, -.7)]+arc(0, -.9, 2.30, 2.02, pi/2+.10, pi, 10)
W = Cut(foot, roof, H0, H, (2.20, 1.02), .74, [(x, .38) for x in GX], .98, -.05)
def build():
    S = SPEC; hi, T0, base, h, c, g = start(S); sg = U.sg; R = .70
    base.lathe([(1.9, 0), (2.42, 0), (2.42, .05), (2.36, .07), (2.36, .18), (1.9, .18)], (0, 0, 0), Z, sg(88)); hi and bolts(base, (0, 0, .05), Z, 2.39, 48, .012, .012)
    h.lathe([(2.15, .15), (2.28, .15), (2.34, H0+.03), (2.10, H0+.03)], (0, 0, 0), Z, sg(80)); W.solid(h); W.lips(h, .10, .035, 'bloomer')
    h.tube(W.ring(0, out=-.0), .016, 5 if hi else 3); [h.rivets(W.ring(v), lambda p: V((p.x, p.y+.3, .4)).normalized(), .15, .015) for v in (.035, .97)]; E = [p for p in W.cut if p.z < H-.01]; c_ = sum(W.cut, V())/len(W.cut)
    E = sorted(E, key=lambda p: math.atan2(p.x, -(p.z-c_.z))); h.rivets([p.lerp(c_, .055)+W.nf*.0 for p in E], W.nf, .15, .016); h.tube([p for p in E], .012, 5 if hi else 3)
    h.rivets([V((x, W.YT-.07, H)) for x in (-1.9, -1.60)], Z, .15, .015); [h.rivets([V((q*a, W.YT-.08, H)) for a in (1.58, 2.1)], Z, .15, .015) for q in (-1, 1)]; h.rivets([V((a, W.YT-.08, H)) for a in (-.52, .52)], Z, .15, .015)
    # between the slots: the two plates with their hinged shutters, each under a pair of clips
    for q in (-1, 1):
        F = F_(W.face(q*.285, 1.86), W.nf, W.uf); h.box((.44, .98, .035), F, c=.012 if hi else 0); G = lambda u, v, z=.035: F @ Matrix.Translation(V((u, v, z)))
        for v in (.24, -.16): h.box((.30, .22, .030), G(0, v), c=.008 if hi else 0); h.tube([F @ V((-.15, v+.13, .060)), F @ V((.15, v+.13, .060))], .016, 7 if hi else 3); [h.box((.045, .10, .055), G(e*.10, v+.10), c=0) for e in (-1, 1)]; h.tube([F @ V((-.07, v-.05, .065)), F @ V((-.07, v-.05, .10)), F @ V((.07, v-.05, .10)), F @ V((.07, v-.05, .065))], .010, 5 if hi else 3, 'dark')
        hi and [hexb(h, F @ V((a*.19, b, .035)), W.nf, .012, .010, False) for a in (-1, 1) for b in (-.44, -.30, .02, .40)]
        # the guard arm below each slot that keeps the gun off the deck ahead
        x = q*1.065; y0 = 2.42; h.box((.30, .24, .14), F_((x, W.fy(W.low)-.02, W.low-.16), W.nf, W.uf), 'bloomer', c=.02 if hi else 0); h.bar([V((x, W.fy(W.low-.25)+.03, W.low-.22)), V((x, y0+.05, .52)), V((x, y0+.03, .16))], Y, .11, .07); h.box((.24, .18, .09), F_((x, 2.37, .56), Y, Z), c=.015 if hi else 0); h.lathe([(0, 0), (.075, 0), (.075, .09), (0, .09)], (x, y0+.02, .16), Y, sg(18))
        # her side: laps, rungs, a rail, the door, the sight that looks out of a lidded box
        strapwall(h, W, q, -.72); strapwall(h, W, q, .95); rail_rungs(h, W, q, -1.25); D, n = W.wall(q, -.05, .48); M = F_(D, n, Z-n*n.z); h.box((.72, 1.42, .05), M, c=.03 if hi else 0); h.box((.60, 1.28, .03), M @ Matrix.Translation(V((0, 0, .045))), c=.02 if hi else 0); hi and [hexb(h, M @ V((a*.33, b, .05)), n, .013, .011, False) for a in (-1, 1) for b in (-.6, -.2, .2, .6)]; grab(h, M @ Matrix.Translation(V((.18, 0, .075))), .2, .06, .011)
        p, n = W.wall(q, 1.45, .36); peephood(h, F_(p-n*.02, n, Z-n*n.z), .30, .30, .26)
        P = [W.wall(q, y, .90) for y in (.45, -.55)]; h.tube([P[0][0], P[0][0]+P[0][1]*.08, P[1][0]+P[1][1]*.08, P[1][0]], .014, 6 if hi else 3, 'rail')
        cowl(h, V((q*1.72, -.25, H)), .13, .20); hatch(h, V((q*.95, -1.55, H)), .70, .70); eye(h, V((q*2.0, .55, H)), Z, Y, .07); eye(h, V((q*1.45, -2.2, H)), Z, Y, .07); rope(h, [V((q*2.20, y, H)) for y in (.1, -.7)]+[V((q*1.9, -1.85, H)), V((q*1.1, -2.6, H))], .60, 1.1)
    for y in (-.62, -1.95): w = 2.2 if y > -1 else 1.85; h.bar([V((-w, y, H)), V((w, y, H))], Z, .15, .014); [h.rivets([V((-w+.06, y+e, H+.014)), V((w-.06, y+e, H+.014))], Z, .16, .014) for e in (-.045, .045)]
    booth(h, V((0, -.95, H)), .62, .56, .26); post(h, V((.55, -.9, H)), .40); dome(h, V((-.6, -.95, H)), .15, .2); backdoor(h, -3.165, 0, 1.28, V((0, -1, .13)).normalized())
    for x in GX:
        o = T0+X*x; shutter(g, T0, x, R, .345, -16, 100, 'bloomer'); g.lathe([(0, R-.12), (.27, R-.12), (.27, R+.03), (.25, R+.05), (0, R+.05)], o, Y, sg(36)); hi and bolts(g, o+Y*(R+.045), Y, .245, 12, .011, .009); g.lathe([(.17, R+.03), (.245, R+.03), (.240, R+.26), (.222, 1.95), (.222, 2.02), (.17, 2.03)], o, Y, sg(40), 'bloomer')
    pr = [(.19, .5), (.208, .60), (.206, 2.05), (.196, 2.10), (.186, 3.9), (.176, 4.0), (.156, L-.40), (.150, L-.30), (.160, L-.20), (.160, L-.03), (.154, L)]; bars = [gun('Barrel_Recoil_'+'LR'[i], T0+X*x, pr, .0762, hoops=((3.95, .181, .03, .005),)) for i, x in enumerate(GX)]
    return dict(apart=1, fold=1, parts=[base, h, c, g]+bars, spec=S, trunnion=T0, muzzles=[T0+V((x, L, 0)) for x in GX], soot=(L*.92, L-.05))
