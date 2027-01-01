"""6-inch/50 triple turret, Mark XXII and XXIII, of the Town and Crown Colony class cruisers: off a photograph aboard the Belfast, one of the Sheffield's after pair in June 1941, one of the Bermuda's going aboard in May 1942 and the arrangement sheet in the handbook; its plan off this game's own
earlier one (royalnavy.py turret6t). The middle gun stands 76 cm behind the others. The outside only."""
from rncruiser import *
from rn14 import House
GX = (-1.98, 0, 1.98); L = 6.55; BK = .76
SPEC = dict(name='6-inch/50 Mark XXIII, triple (Town and Colony classes)', category='Main battery', caliber_mm=152, bore_length_m=7.62, barrel_count=3, spacing=1.98, trunnion=(0, .55, 1.38), muzzle=L, recoil=.42, elev=(-5, 45), traverse=(-150, 150),
            view=2.2, centre=(-.2, 1.4, 1.5), ortho=18, side=(0, .7, 1.0), hero=(-6.1, 6.6, 2.9), hero2=(5.7, 6.4, 3.2), rear=(-4.9, -7.0, 3.5), show=14, clear_r=0, gap=.01, mz=1.9)
class Deep(House):
    deep = {}
    def slot(s, g, w=None, out=0):
        k = s.high; s.high = s.deep.get(g, k); o = super().slot(g, w, out); s.high = k; return o
    def pocket(s, h, g, yb, tall=.0):
        """A slot's cheeks back to a dark wall, the trough under the gun, the lip round it outside."""
        hi = not U.LOD; w = s.w; O = s.slot(g); k = 12 if hi else 5; lo = O[1:k+2]; up = O[k+2:]; n = s.nf; T = V((0, s.topp[0], s.topp[1])); D = T+s.ur*(s.deep.get(g, s.high)-w); z0 = s.low+w
        for e in (-1, 1): x = g+e*(w+.002); h.plate([V((x, s.fy(z0)-.06, z0)), V((x, T.y-.06, T.z-.02)), V((x, D.y, D.z-.05)), V((x, yb, D.z-.05)), V((x, yb, z0))], -X*e, .002)
        V_ = [p-Y*d for d in (.05, lo[0].y-yb) for p in lo]; V_ = V_[:len(lo)]+[V((p.x, yb, p.z)) for p in lo]; m = len(lo); h.add(V_, [(i, i+1, m+i+1, m+i) for i in range(m-1)]); h.plate([V((p.x, yb, p.z)) for p in lo]+[V((g-w, yb, D.z-.04)), V((g+w, yb, D.z-.04))], Y, .02, 'bore')
        L = [V((g+w+.03, 0, 0))+V((0, s.fy(z), z))+n*.004 for z in (T.z-.02, z0)]; E = s.slot(g, w+.03); P = [E[0]+n*.004]+[p+n*.004 for p in E[1:k+2]]+[E[k+2]+n*.004]; h.tube(P, .026, 7 if hi else 3); R_ = [E[0]+s.nr*.004]+[p+s.nr*.004 for p in E[:k+2:-1]]+[E[k+2]+s.nr*.004]; h.tube(R_, .026, 7 if hi else 3)
def build():
    S = SPEC; hi, T0, base, h, c, g = start(S); R = .70; rr = 3.15; ring(base, rr); Z1 = 2.34
    A = Deep([(-4.72, .70, .62, 2.24), (-4.45, 1.85, 1.68, 2.25), (-3.70, 3.10, 2.92, 2.30), (-1.20, 3.62, 3.38, 2.42), (.10, 3.64, 3.36, 2.42), (1.05, 3.50, 3.20, 2.40)], (3.45, 2.72, 2.52, Z1), GX, .33, .62, 1.55, lean=1.00); A.deep = {0: 1.72}; A.solid(h, .024, .06); h.lathe([(rr-.6, .07), (rr+.10, .07), (rr+.10, .125), (rr-.6, .125)], (0, 0, 0), Z, U.sg(88)); top = lambda x, y: A.top(x, y)
    for x in GX: A.pocket(h, x, T0.y-.92)
    for q in (-1, 1):
        at = lambda y, v, o=0: (lambda a: a[0]+a[1]*o)(A.at(q, y, v)); nn = lambda y: A.at(q, y, .5)[1]; ys = [lerp(-3.6, 2.9, i/20) for i in range(21)]
        heads(h, [top(q*(A.half(y)-.09), y) for y in [lerp(-3.6, 2.2, i/16) for i in range(17)]], lambda p: A.rn(p.y), .24, .018); heads(h, [at(y, .07) for y in ys], lambda p: nn(p.y), .24, .018); heads(h, [at(y, 1.93) for y in [lerp(-3.6, 2.2, i/16) for i in range(17)]], lambda p: nn(p.y), .24, .018); heads(h, [A.face(q*(A.toe[2]-.07), .2), A.face(q*(A.topp[2]-.06), Z1-.08)], A.nf, .24, .018)
        for y in (1.05, -1.2, -2.6): a, b = at(y, .04), at(y, 1.95); seam(h, a, b, nn(y-.02), .011); [heads(h, [at(y+e, .1), at(y+e, 1.88)], nn(y+e), .22, .017) for e in (-.08, .08)]
        # the sights' lids in the front shoulder, the rod along the side, rungs, the door, a raft on the quarter
        for y in (2.05, 1.45): F = A.frame(0, q, y, 1.62); h.box((.34, .30, .05), F, c=.012 if hi else 0); h.box((.22, .14, .008), F @ Matrix.Translation(V((0, 0, .049))), 'glass'); h.box((.40, .03, .15), F @ Matrix.Translation(V((0, .17, 0))), c=.005 if hi else 0); hi and [hexb(h, F @ V((a*.14, b*.12, .05)), nn(y), .011, .010, False) for a in (-1, 1) for b in (-1, 1)]
        P = [A.side(0, q, y, 1.78) for y in (.75, -.45)]; h.tube([P[0][0]]+[p+n*.08 for p, n in P]+[P[1][0]], .015, 6 if hi else 3, 'rail'); steps(h, at(-.85, .12), at(-.85, 1.92), nn(-.85), w=.34)
        D = A.frame(0, q, -1.95, 1.02); h.box((.70, 1.46, .05), D, c=.03 if hi else 0); h.box((.58, 1.32, .035), D @ Matrix.Translation(V((0, 0, .045))), c=.02 if hi else 0); hi and [hexb(h, D @ V((a*.32, b, .05)), D.to_3x3() @ Z, .013, .011, False) for a in (-1, 1) for b in (-.6, -.2, .2, .6)]; grab(h, D @ Matrix.Translation(V((.16, 0, .080))), .2, .06, .011)
        for y in (2.2, -3.1): lug(h, at(y, .28), nn(y), .045, .08)
        hatch(h, top(q*2.35, -1.75), .72, .72, A.rn(-1.75)); cowl(h, top(q*2.75, -.35), .13, .19); cowl(h, top(q*.95, -.55), .12, .17); [eye(h, top(q*x, y), A.rn(y), Y) for x, y in ((2.95, .4), (2.85, -2.7), (1.2, -4.1))]; louvres(h, V((q*1.25, -4.59, 1.45)), V((q*.23, -1, 0)).normalized(), .78, .52)
        rope(h, [top(q*(A.half(y)-.17), y) for y in (.3, -1.2, -2.5, -3.7, -4.35)], .60, 1.05)
        # the plate between the slots: the director sight's pair of little shutters with their handles; the guard irons below that keep the guns off the deck
        F = F_(A.face(q*.99, 1.86), A.nf, Z); h.box((.62, .38, .030), F, c=.014 if hi else 0); hi and [hexb(h, F @ V((a*.27, b*.15, .030)), A.nf, .011, .010, False) for a in (-1, 0, 1) for b in (-1, 1)]; [(h.box((.19, .20, .022), F @ Matrix.Translation(V((e*.15, -.01, .029))), c=.006 if hi else 0), h.box((.11, .10, .006), F @ Matrix.Translation(V((e*.15, -.01, .050))), 'glass'), h.box((.22, .022, .09), F @ Matrix.Translation(V((e*.15, .11, .029))), c=.004 if hi else 0)) for e in (-1, 1)]
    for x in GX:
        for e in (-.22, .22): h.plate([A.face(x+e, z)+A.nf*o for z, o in ((.16, 0), (.52, 0), (.44, .15), (.24, .20), (.16, .14))], X, .024)
        a = A.face(x, .34)+A.nf*.15; h.lathe([(0, -.25), (.055, -.25), (.055, .25), (0, .25)], a, X, U.sg(14))
    for y in (.35, -1.15, -2.75): x = A.half(y)-.05; n = A.rn(y-.01); seam(h, top(-x, y), top(x, y), n, .011); [heads(h, [top(-x+.1, y+e), top(x-.1, y+e)], n, .22, .018) for e in (-.08, .08)]
    backdoor(h, -4.725, 0, 1.10); booth(h, top(0, -3.45), .76, .76, .32); post(h, top(.95, -2.3), .52); dome(h, top(-.95, -1.9), .17, .25)
    for x in GX:
        o = T0+X*x; d = BK if x == 0 else 0; o_ = o-Y*d; shutter(g, T0, x, R,   .315, -34, 100, 'paint'); g.lathe([(0, R-.10), (.285, R-.10), (.285, R+.03), (.265, R+.05), (.22, R+.055), (0, R+.055)], o, Y, U.sg(36)); hi and bolts(g, o+Y*(R+.045), Y, .252, 12, .011, .009); rb = .222 if d else .242; g.lathe([(.18, R+.05), (rb+.012, R+.055), (rb+.008, R+.30), (rb-.012, R+.33), (.18, R+.33)], o, Y, U.sg(36), 'bloomer')
    bars = []
    for i, x in enumerate(GX):
        d = BK if x == 0 else 0; l = L-d; pr = [(.214, .5), (.220, .60), (.220, 2.05-d*.3), (.213, 2.10-d*.3), (.198, 2.14-d*.3), (.182, 3.62-d), (.176, 3.67-d), (.158, 3.71-d), (.130, l-.40), (.126, l-.30), (.139, l-.20), (.142, l-.03), (.137, l)]; bars.append(gun('Barrel_Recoil_'+'LCR'[i], T0+X*x, pr, .0762, hoops=((2.12-d*.3, .206, .03, .006), (3.69-d, .167, .03, .006))))
    return dict(apart=1, fold=1, parts=[base, h, c, g]+bars, spec=S, trunnion=T0, muzzles=[T0+V((x, L-(BK if x == 0 else 0), 0)) for x in GX], soot=(L*.92, L-.05))
