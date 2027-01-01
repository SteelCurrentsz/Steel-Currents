"""8-inch/50 twin turret, Mark I, of the County class cruisers: its plan off the sheet of the gun house in the Admiralty's handbook, its curved face and deep gun slots off photographs of three in the maker's shop, of the Australia's forward pair in 1932 and 1944 and of a pair lifted to 70 degrees.
The outside only."""
from rncruiser import *
GX = (-1.067, 1.067); L = 8.34; EL = (-3, 70)
SPEC = dict(name='8-inch/50 Mark I, twin (County class)', category='Main battery', caliber_mm=203, bore_length_m=10.16, barrel_count=2, spacing=1.067, trunnion=(0, .62, 1.10), muzzle=L, recoil=.61, elev=EL, traverse=(-150, 150),
            view=2.35, centre=(-.2, 1.8, 1.5), ortho=20, side=(0, .9, 1.0), hero=(-6.1, 6.2, 3.0), hero2=(5.7, 6.0, 3.2), rear=(-4.9, -7.0, 3.4), show=12, clear_r=0, gap=.01, mz=2.0)
def build():
    S = SPEC; hi, T0, base, h, c, g = start(S); R = .98; rr = 2.95; ring(base, rr)
    H = Bonnet((3.02, .10), (2.98, .78), (.32, 2.24), [(3.02, 1.92), (2.45, 2.30), (1.80, 2.62), (1.10, 2.85), (.35, 2.97), (-.6, 2.98), (-2.4, 2.90), (-4.4, 2.72), (-5.55, 2.50)], [(2.20, -5.98), (1.35, -6.24), (0, -6.36)], GX, .43, S['trunnion'], EL, .40, lean=.24, soft=.50, soft2=.68); H.solid(h); H.pockets(h, R, .24); h.lathe([(rr-.6, .07), (rr+.12, .07), (rr+.12, .125), (rr-.6, .125)], (0, 0, 0), Z, U.sg(88)); top = lambda x, y: H.top(x, y)
    for q in (-1, 1):
        sd = lambda y, z: H.side(0, q, y, z)
        # bolts along the roof's edge and down the front corner, the joints of her side plates, the foot's row
        ys = [lerp(.9, -5.3, i/20) for i in range(21)]; heads(h, [top(q*(H.half(y)-.10), y) for y in ys], Z, .24, .018); heads(h, [V((q*(H.half(p.y, p.z)-.08), p.y, p.z)) for p in H.Q], lambda p: min(zip(H.Q, H.N), key=lambda a: abs(a[0].y-p.y)+abs(a[0].z-p.z))[1], .20, .018); heads(h, [sd(y, .20)[0] for y in [lerp(2.9, -5.4, i/24) for i in range(25)]], lambda p: sd(p.y, .2)[1], .24, .018); heads(h, [sd(y, 2.10)[0] for y in [lerp(.8, -5.4, i/20) for i in range(21)]], lambda p: sd(p.y, 2.)[1], .24, .018)
        for y in (.35, -2.4): a, b = sd(y, .16), sd(y, 2.18); seam(h, a[0], b[0], a[1], .011); [heads(h, [sd(y+e, .2)[0], sd(y+e, 2.1)[0]], a[1], .20, .017) for e in (-.07, .07)]
        peephood(h, H.frame(0, q, .66, 1.46)); rfend(h, H, q, -3.75, 1.78, 3.50, .58, .36); steps(h, sd(-4.85, .22)[0], sd(-4.85, 2.16)[0], sd(-4.85, 1.2)[1], w=.36)
        for y0, y1 in ((.15, -.75), (-2.0, -2.95)): P = [sd(y, 1.80) for y in (y0, y1)]; h.tube([P[0][0]]+[p+n*.09 for p, n in P]+[P[1][0]], .015, 6 if hi else 3, 'rail')
        for y in (2.0, -5.1): lug(h, *sd(y, .42), .045, .08)
        D = H.frame(0, q, -1.35, 1.00); h.box((.72, 1.50, .05), D, c=.03 if hi else 0); h.box((.60, 1.36, .035), D @ Matrix.Translation(V((0, 0, .045))), c=.02 if hi else 0); hi and [hexb(h, D @ V((a*.33, b, .05)), D.to_3x3() @ Z, .013, .011, False) for a in (-1, 1) for b in (-.60, -.2, .2, .60)]; grab(h, D @ Matrix.Translation(V((.16, 0, .080))), .2, .06, .011) if q > 0 else None
        post(h, top(q*1.95, .30), .52); hatch(h, top(q*1.25, -1.75), .74, .74); cowl(h, top(q*2.15, -2.9), .16, .22); eye(h, top(q*2.2, .55), Z, Y); eye(h, top(q*2.2, -5.0), Z, Y); louvres(h, V((q*1.55, -6.205, 1.55)), V((q*.30, -1, 0)).normalized(), .8, .55)
        # the layer's little ports between the slots, their lids thrown back
        x = q*.30; v = 1.55; p, n = H.at(v); F = F_(V((x, p.y, p.z)), n, Z); h.box((.34, .26, .045), F, c=.01 if hi else 0); h.box((.24, .14, .008), F @ Matrix.Translation(V((0, 0, .044))), 'glass'); h.box((.38, .03, .14), F @ Matrix.Translation(V((0, .15, 0))), c=.005 if hi else 0)
    for y in (-.45, -2.15, -3.9): x = H.half(y)-.06; seam(h, top(-x, y), top(x, y), Z, .011); [heads(h, [top(-x+.1, y+e), top(x-.1, y+e)], Z, .22, .018) for e in (-.08, .08)]
    for v in [.30+.27*i for i in range(7)]: p, n = H.at(v); h.tube([V((a, p.y, p.z))+n*b for a, b in ((-.16, -.01), (-.16, .10), (.16, .10), (.16, -.01))], .012, 6 if hi else 3, 'rail') if v < 1.3 or v > 1.9 else None
    booth(h, top(0, -3.0), .8, .8, .34); dome(h, top(0, .45), .18, .26); backdoor(h, -6.352, 0, 1.12); rope(h, [top(x, y) for x, y in [(H.half(y)-.18, y) for y in (.2, -.6, -2.4, -4.4, -5.45)]], .62, 1.1); rope(h, [top(-x, y) for x, y in [(H.half(y)-.18, y) for y in (.2, -.6, -2.4, -4.4, -5.45)]], .62, 1.1)
    for x in GX: o = T0+X*x; shutter(g, T0, x, R, .41, -54, 112, 'paint'); g.lathe([(0, R-.10), (.385, R-.10), (.385, R+.03), (.365, R+.05), (.315, R+.055), (0, R+.055)], o, Y, U.sg(40)); hi and bolts(g, o+Y*(R+.045), Y, .35, 14, .012, .010); g.lathe([(.29, R+.05), (.322, R+.055), (.318, R+.34), (.300, R+.37), (.29, R+.37)], o, Y, U.sg(40), 'bloomer')
    prof = [(.290, .8), (.296, 1.0), (.296, 2.95), (.288, 3.00), (.262, 3.04), (.232, 4.6), (.176, 7.2), (.170, L-.42), (.168, L-.36), (.180, L-.34), (.180, L-.03), (.174, L)]
    return finish(S, base, h, c, g, GX, prof, .1016, ((2.98, .288, .035, .007), (L-.35, .172, .03, .006)), None)
