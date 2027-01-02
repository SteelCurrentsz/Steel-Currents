"""8-inch/50 twin turret, Mark I, of the County class cruisers, traced off photographs: the Australia's A and B turrets from the quay at New York in 1932, a County's from ahead in 1944, one in the maker's shop at Elswick with its roof off. Three cameras and one house fitted together
(trace/coj.py); a pair lifted to seventy degrees for the slots' upper ends. The outside only."""
from rncruiser import *
GX = (-1.067, 1.067); L = 7.98; EL = (-3, 70)
SPEC = dict(name='8-inch/50 Mark I, twin (County class)', category='Main battery', caliber_mm=203, bore_length_m=10.16, barrel_count=2, spacing=1.067, trunnion=(0, .92, 1.17), muzzle=L, recoil=.61, elev=EL, traverse=(-150, 150),
            view=2.35, centre=(-.2, 1.8, 1.5), ortho=20, side=(0, .9, 1.0), hero=(-6.1, 6.2, 3.0), hero2=(5.7, 6.0, 3.2), rear=(-4.9, -7.0, 3.4), show=12, clear_r=0, gap=.01, mz=2.0)
FACE = [(2.79, .10), (2.730, .70), (2.699, .975), (2.668, 1.124), (2.626, 1.262), (2.573, 1.39), (2.51, 1.508), (2.437, 1.616), (2.352, 1.714), (2.257, 1.802), (2.151, 1.881), (2.034, 1.949), (1.906, 2.008), (1.767, 2.058), (1.617, 2.098), (1.456, 2.128), (.78, 2.233), (.406, 2.291), (-.643, 2.453)]
PW = .385
def build():
    S = SPEC; hi, T0, base, h, c, g = start(S); R = .93; rr = 3.02; ring(base, rr)
    H = Bonnet((2.79, .10), (2.72, .82), (-.643, 2.453), [(2.79, 1.88), (2.0, 2.29), (1.20, 2.68), (.35, 3.09), (-.9, 3.24), (-2.4, 3.24), (-4.2, 2.86), (-5.41, 2.49)], [(1.65, -5.70), (.85, -5.86), (0, -5.92)], GX, PW, S['trunnion'], EL, .40, lean=.43, Qs=FACE)
    ix = lambda p: min(range(len(H.Q)), key=lambda i: (H.Q[i].yz-V(p)).length if False else math.hypot(H.Q[i].y-p[0], H.Q[i].z-p[1])); H.i0, H.i1 = ix(FACE[1]), ix((.78, 2.233)); H.solid(h); H.pockets(h, R, .34, PW); h.lathe([(rr-.6, .07), (rr+.12, .07), (rr+.12, .125), (rr-.6, .125)], (0, 0, 0), Z, U.sg(88)); top = lambda x, y: H.top(x, y)
    v0 = H.D[H.i0]; k = 7 if hi else 3
    for x in GX:                                                                       # the slot's round foot: its two lower corners filled in
        for q in (-1, 1):
            A = [pi/2*i/k for i in range(k+1)]; P = [(PW*math.sin(a), PW*(1-math.cos(a))) for a in A]
            for (u0, w0), (u1, w1) in zip(P, P[1:]): (p0, n0), (p1, n1) = H.at(v0+w0), H.at(v0+w1); e = PW+.012; pts = [V((x+q*u0, p0.y, p0.z)), V((x+q*e, p0.y, p0.z)), V((x+q*e, p1.y, p1.z)), V((x+q*u1, p1.y, p1.z))]; h.plate([p+n0*.002 for p in pts], n0, .13)
            h.bar([V((x+q*u, H.at(v0+w)[0].y, H.at(v0+w)[0].z))+H.at(v0+w)[1]*.014 for u, w in P], lambda i: H.at(v0+P[i][1])[1], .035, .03)
        hi and [hexb(h, V((x+u, H.at(v0-.12)[0].y, H.at(v0-.12)[0].z)), H.at(v0-.12)[1], .026, .022, False) for u in (-.30, 0, .30)]
    for q in (-1, 1):
        sd = lambda y, z: H.side(0, q, y, z); near = lambda p: min(zip(H.Q, H.N), key=lambda a: abs(a[0].y-p.y)+abs(a[0].z-p.z))[1]
        # bolts round the face's edge, where its plate laps the side's, and along the roof's
        ed = resample([V((q*(H.half(p.y, p.z)-.07), p.y, p.z)) for p in H.Q], .17); heads(h, ed, near, .17, .020); heads(h, [top(q*(H.half(y)-.09), y) for y in [lerp(-.8, -5.3, i/16) for i in range(17)]], Z, .20, .018)
        heads(h, [sd(y, .18)[0] for y in [lerp(2.6, -5.3, i/24) for i in range(25)]], lambda p: sd(p.y, .2)[1], .26, .017)
        for y in (-.9, -4.2): a, b = sd(y, .14), sd(y, 2.38); seam(h, a[0], b[0], a[1], .009)
        F = H.frame(0, q, .52, 1.29); n = F.to_3x3() @ Z; u = F.to_3x3() @ X; u = u if u.y > 0 else -u; h.lathe([(.26, -.03), (.26, .025), (.215, .04), (.215, .05), (0, .05)], F.translation, n, U.sg(26)); hi and bolts(h, F.translation+n*.025, n, .237, 10, .012, .011)      # the sighting port: a round-ended casting standing out, its window ahead
        ou = F_(F.translation, n, Z); h.box((.34, .30, .50), ou, c=.07 if hi else 0); h.box((.36, .32, .04), ou @ Matrix.Translation(V((0, 0, .50))), c=.02 if hi else 0); w_ = F_(F.translation+u*.168+n*.36, u, n); h.box((.20, .20, .02), w_, 'dark'); h.box((.15, .15, .008), w_ @ Matrix.Translation(V((0, 0, .019))), 'glass')
        y0, y1, xo, zt, ht = -3.53, -4.94, 3.70, 2.452, .56; ym = (y0+y1)/2; b_ = (y0-y1)/2; h.add([V((q*x, y, z)) for x, zl in ((2.3, zt-ht), (xo, zt-ht+.03)) for y, z in ((y0, zl), (y0, zt), (y1, zt), (y1, zl))], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)])      # the rangefinder's arm
        h.box((2*b_-.08, ht-.08, .025), F_((q*xo, ym, zt-ht/2+.01), X*q, Z), c=.01 if hi else 0); G = F_((q*(xo-.28), y0, zt-ht*.5), Y, Z); h.box((.38, .36, .05), G, c=.01 if hi else 0); h.box((.27, .25, .010), G @ Matrix.Translation(V((0, 0, .046))), 'glass'); h.box((1.0, .20, .025), F_((q*3.15, y0+.07, zt-ht-.01), -Z, Y)); hi and h.rivets([V((q*2.7, y0-.08, zt)), V((q*(xo-.06), y0-.08, zt))], Z, .16, .014)
        steps(h, sd(-5.15, .22)[0], sd(-5.15, 2.30)[0], sd(-5.15, 1.2)[1], w=.34); post(h, top(q*1.95, -.02 if q > 0 else .12), .46); eye(h, top(q*2.3, -1.1), Z, Y); eye(h, top(q*2.0, -5.0), Z, Y); hatch(h, top(q*1.3, -2.1), .74, .74)
        h.lathe([(.21, -.02), (.21, .03), (.18, .05), (.16, .05), (.15, .035), (0, .035)], top(q*2.15, -1.9), Z, U.sg(24))
    for y in (-.78, -3.2): x = H.half(y)-.06; seam(h, top(-x, y), top(x, y), Z, .010); [heads(h, [top(-x+.1, y+e), top(x-.1, y+e)], Z, .22, .018) for e in (-.08, .08)]
    p, n = H.at(v0+.95); eye(h, V((0, p.y, p.z)), n, X, .06); cowl(h, top(0, -4.3), .18, .22); backdoor(h, -5.912, 0, 1.15); louvres(h, V((1.25, -5.79, 1.5)), V((.20, -1, 0)).normalized(), .6, .5); louvres(h, V((-1.25, -5.79, 1.5)), V((-.20, -1, 0)).normalized(), .6, .5)
    for x in GX: o = T0+X*x; shutter(g, T0, x, R, PW-.015, -42, 104, 'paint'); g.lathe([(0, R-.10), (.345, R-.10), (.345, R+.03), (.325, R+.05), (.30, R+.055), (0, R+.055)], o, Y, U.sg(40)); hi and bolts(g, o+Y*(R+.045), Y, .322, 14, .011, .010)
    prof = [(.285, .8), (.292, 1.0), (.284, 3.44), (.276, 3.48), (.250, 3.52), (.232, 4.6), (.180, 7.0), (.172, L-.40), (.170, L-.34), (.184, L-.32), (.184, L-.03), (.178, L)]
    return finish(S, base, h, c, g, GX, prof, .1016, ((3.46, .278, .035, .007),), None)
