"""5.25-inch/50 twin dual-purpose turret, Mark I, of the King George V class, near enough the Dido class's Mark II: off a photograph of one on the King George V at Sydney in 1945 and one down on a row of them in the makers' shop in March 1941; its sizes off this game's own earlier one
(royalnavy.py qf525). The outside only."""
from rncruiser import *
GX = (-1.22, 1.22); L = 6.10; EL = (-5, 70)
SPEC = dict(name='5.25-inch/50 Mark I, twin (King George V and Dido classes)', category='Secondary battery', caliber_mm=133, bore_length_m=6.67, barrel_count=2, spacing=1.22, trunnion=(0, .15, 2.06), muzzle=L, recoil=.61, elev=EL, traverse=(-150, 150),
            view=1.75, centre=(-.2, 1.2, 1.75), ortho=15, side=(0, .6, 1.0), hero=(-6.1, 6.6, 2.9), hero2=(5.7, 6.4, 3.2), rear=(-4.9, -7.0, 3.6), show=14, clear_r=0, gap=.008, mz=1.5)
ZB = .50; H_ = 2.98
def rlid(h, p, r=.30):
    """A round hatch: its lid on a coaming, the clips all round it."""
    hi = not U.LOD; h.lathe([(r*1.12, -.01), (r*1.12, .09), (r, .10), (r*.98, .135), (r*.90, .15), (0, .165)], p, Z, U.sg(32)); hi and [(h.box((.05, .11, .05), F_(V(p)+V((math.cos(a), math.sin(a), 0))*r*1.10+Z*.085, Z, (math.cos(a), math.sin(a), 0)), c=.008), hexb(h, V(p)+V((math.cos(a), math.sin(a), 0))*r*1.12+Z*.135, Z, .016, .02, False)) for a in [2*pi*i/8 for i in range(8)]]
def build():
    S = SPEC; hi, T0, base, h, c, g = start(S); R = .76; w = .36
    base.lathe([(1.7, 0), (2.34, 0), (2.34, .035), (2.26, .045), (2.18, .06), (2.18, .40), (2.20, .41), (2.20, .45), (1.7, .45)], (0, 0, 0), Z, U.sg(88)); hi and bolts(base, (0, 0, .04), Z, 2.30, 40, .016, .014); h.lathe([(1.7, .455), (2.24, .455), (2.24, ZB+.02), (1.7, ZB+.02)], (0, 0, 0), Z, U.sg(88)); hi and [base.rivet(V((2.18*math.cos(a), 2.18*math.sin(a), z)), (math.cos(a), math.sin(a), 0), .016) for a in [2*pi*i/64 for i in range(64)] for z in (.12, .34)]
    Q = [(2.10, ZB), (2.16, 1.02), (2.04, 2.08), (1.02, 2.88), (-.22, H_)]
    H = Bonnet((2.1, ZB), (2.1, 1.9), (-.22, H_), [(2.16, 1.70), (1.74, 2.06), (1.05, 2.33), (.25, 2.42), (-.50, 2.38), (-1.15, 2.20)], [(1.80, -1.76), (1.24, -2.22), (.62, -2.48), (0, -2.58)], GX, w, S['trunnion'], EL, .30, lean=.20, H0=ZB, Qs=Q); H.solid(h, .07, .022); H.pockets(h, R, 1.02); top = lambda x, y: H.top(x, y)
    for q in (-1, 1):
        sd = lambda y, z: H.side(0, q, y, z); ys = [lerp(1.9, -1.1, i/14) for i in range(15)]
        heads(h, [sd(y, ZB+.10)[0] for y in ys], lambda p: sd(p.y, ZB+.1)[1], .18, .015); heads(h, [sd(y, 2.80)[0] for y in [lerp(.8, -1.1, i/10) for i in range(11)]], lambda p: sd(p.y, 2.8)[1], .18, .015); heads(h, [top(q*(H.half(y)-.09), y) for y in [lerp(-.25, -1.1, i/6) for i in range(7)]], Z, .18, .015)
        for y in (.98, -.78): a, b = sd(y, ZB+.06), sd(y, 2.80); seam(h, a[0], b[0], a[1], .010); [heads(h, [sd(y+e, ZB+.12)[0], sd(y+e, 2.72)[0]], a[1], .18, .014) for e in (-.065, .065)]
        # outside each gun the cheek: a studded cover low on it, the sight's sloping hood high up, a handle between
        y = 1.50; F = H.frame(0, q, y, .92); h.box((.52, .46, .035), F, c=.02 if hi else 0); hi and [h.rivet(F @ V((a*.21, b*.17, .035)), F.to_3x3() @ Z, .024) for a in (-1, -.33, .33, 1) for b in (-1, 0, 1)]
        G = H.frame(0, q, 1.15, 2.34); h.box((.44, .36, .17), G, c=.03 if hi else 0); h.box((.50, .42, .03), G @ Matrix.Translation(V((0, .03, .165))) @ Matrix.Rotation(-.16, 4, 'X'), c=.01 if hi else 0); hi and [h.lathe([(0, -.05), (.018, -.05), (.018, .05), (0, .05)], G @ V((a*.16, .215, .16)), G.to_3x3() @ X, 8) for a in (-1, 1)]; grab(h, H.frame(0, q, 1.35, 1.62), .20, .055, .010)
        D = H.frame(0, q, .18, 1.42); h.box((.64, 1.34, .045), D, c=.03 if hi else 0); h.box((.52, 1.20, .035), D @ Matrix.Translation(V((0, 0, .040))), c=.02 if hi else 0); hi and [h.box((.06, .11, .03), D @ Matrix.Translation(V((a*.29, b, .040))), c=.006) for a in (-1, 1) for b in (-.52, -.17, .17, .52)]; grab(h, D @ Matrix.Translation(V((.14, 0, .075))), .2, .06, .011)
        steps(h, sd(-.48, ZB+.1)[0], sd(-.48, 2.88)[0], sd(-.48, 1.6)[1], w=.32); P = [sd(y, 2.48) for y in (.62, .0)]; h.tube([P[0][0]]+[p+n*.08 for p, n in P]+[P[1][0]], .014, 6 if hi else 3, 'rail'); lug(h, *sd(1.9, .80), .04, .07); lug(h, *sd(-1.05, .80), .04, .07)
        # round the back: a studded plate, ventilators' louvres, a rod
        n = V((q*.55, -.55, 0)).normalized(); louvres(h, V((q*1.50, -1.985, 1.72)), V((q*.46, -.56, 0)).normalized(), .62, .50); rlid(h, top(q*.92, -1.12), .28); cowl(h, top(q*1.72, -.72), .12, .17); eye(h, top(q*1.9, -.35), Z, Y); eye(h, top(q*1.0, -1.85), Z, Y); rope(h, [top(q*x, y) for x, y in ((2.06, -.30), (1.98, -.95), (1.62, -1.58), (1.08, -2.02), (.45, -2.28))], .55, .85)
        x = q*.50; p, n = H.at(.95); v = .30; h.box((.46, .40, .030), F_(V((x*.62, H.at(.42)[0].y, H.at(.42)[0].z)), H.at(.42)[1], Z), c=.02 if hi else 0); hi and [h.rivet(F_(V((x*.62, H.at(.42)[0].y, H.at(.42)[0].z)), H.at(.42)[1], Z) @ V((a*.18, b*.15, .030)), H.at(.42)[1], .022) for a in (-1, -.33, .33, 1) for b in (-1, 1)]
    # between the guns: three little ports with their lids hooked up, a pair of rods below, the sloping plate's seams and its cradle for the boom
    for x in (-.48, 0, .48):
        p, n = H.at(1.28); F = F_(V((x, p.y, p.z)), n, Z); h.box((.30, .30, .035), F, c=.012 if hi else 0); h.box((.20, .18, .006), F @ Matrix.Translation(V((0, -.02, .034))), 'glass'); h.box((.28, .26, .022), F @ Matrix.Translation(V((0, .16, .05))) @ Matrix.Rotation(1.05, 4, 'X'), c=.006 if hi else 0); [h.tube([F @ V((a*.16, -.15, .03)), F @ V((a*.16, -.15, .08)), F @ V((a*.16, .12, .08)), F @ V((a*.16, .12, .03))], .009, 5 if hi else 3, 'rail') for a in (-1, 1)]; hi and [hexb(h, F @ V((a*.12, b*.12, .035)), n, .010, .009, False) for a in (-1, 1) for b in (-1, 1)]
    for v in (1.72, 2.62): p, n = H.at(v); seam(h, V((-.80, p.y, p.z)), V((.80, p.y, p.z)), n, .010); [heads(h, [V((-.74, 0, 0))+(lambda a: V((0, a.y, a.z)))(H.at(v+e)[0]), V((.74, 0, 0))+(lambda a: V((0, a.y, a.z)))(H.at(v+e)[0])], H.at(v+e)[1], .18, .015) for e in (-.07, .07)]
    p, n = H.at(2.28); F = F_(V((-.30, p.y, p.z)), n, X); h.box((.20, .34, .05), F, c=.012 if hi else 0); h.box((.07, .30, .10), F @ Matrix.Translation(V((0, 0, .045))), c=.02 if hi else 0)
    for y in (-.42, -1.62): x = H.half(y)-.06 if y > -1.2 else 1.72; seam(h, top(-x, y), top(x, y), Z, .010); [heads(h, [top(-x+.1, y+e), top(x-.1, y+e)], Z, .18, .015) for e in (-.07, .07)]
    booth(h, top(0, -.95), .70, .66, .32); post(h, top(.0, -.15), .48); backdoor(h, -2.588, 0, 1.52)
    for x in GX: o = T0+X*x; shutter(g, T0, x, R, w-.02, -50, 112, 'bloomer'); g.lathe([(0, R-.08), (.315, R-.08), (.315, R+.03), (.295, R+.05), (.245, R+.055), (0, R+.055)], o, Y, U.sg(36)); hi and bolts(g, o+Y*(R+.045), Y, .282, 12, .011, .009); g.lathe([(.18, R+.05), (.262, R+.055), (.256, R+.36), (.235, R+.40), (.18, R+.40)], o, Y, U.sg(36), 'bloomer'); g.lathe([(0, R+.02), (.055, R+.02), (.055, R+.50), (.035, R+.53), (0, R+.53)], o+V((.24, 0, .16)), Y, U.sg(14))
    prof = [(.212, .6), (.220, .80), (.214, 2.42), (.206, 2.47), (.184, 2.51), (.170, 3.60), (.164, 3.65), (.146, 3.69), (.112, L-.42), (.108, L-.36), (.128, L-.34), (.130, L-.03), (.125, L)]
    return finish(S, base, h, c, g, GX, prof, .0667, ((2.49, .198, .03, .006), (3.67, .155, .03, .006), (L-.35, .110, .025, .006)), None)
