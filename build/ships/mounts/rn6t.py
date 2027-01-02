"""6-inch/50 triple turret, Mark XXIII, of the Town and Crown Colony class cruisers, traced off photographs: the Belfast's A turret as she lies in London, the Bermuda's going aboard in May 1942 with its roof off. Two cameras and one house fitted together (trace/bej.py).
The roof rises a little to the middle; the middle gun stands 76 cm behind the others. The outside only."""
from rncruiser import *
from rn14 import House
from gerturret import plug
GX = (-1.98, 0, 1.98); L = 6.42; BK = .76
SPEC = dict(name='6-inch/50 Mark XXIII, triple (Town and Colony classes)', category='Main battery', caliber_mm=152, bore_length_m=7.62, barrel_count=3, spacing=1.98, trunnion=(0, .54, 1.32), muzzle=L, recoil=.42, elev=(-5, 45), traverse=(-150, 150),
            view=2.2, centre=(-.2, 1.4, 1.5), ortho=18, side=(0, .7, 1.0), hero=(-6.1, 6.6, 2.9), hero2=(5.7, 6.4, 3.2), rear=(-4.9, -7.0, 3.5), show=14, clear_r=0, gap=.01, mz=1.9)
class Deep(House):
    deep = {}
    def slot(s, g, w=None, out=0):
        k = s.high; s.high = s.deep.get(g, k); o = super().slot(g, w, out); s.high = k; return o
    def pocket(s, h, g, yb, tall=.0):
        """A slot's cheeks back to a dark wall, the trough under the gun, the lip round it outside."""
        hi = not U.LOD; w = s.w; O = s.slot(g); k = 12 if hi else 5; lo = O[1:k+2]; up = O[k+2:]; n = s.nf; T = V((0, s.topp[0], s.topp[1])); D = T+s.ur*(s.deep.get(g, s.high)-w); z0 = s.low+w
        for e in (-1, 1): x = g+e*(w+.002); h.plate([V((x, s.fy(z0)-.06, z0)), V((x, T.y-.06, T.z-.02)), V((x, D.y, D.z-.05)), V((x, D.y-.02, D.z-.24)), V((x, yb, D.z-.24)), V((x, yb, z0))], -X*e, .002)
        V_ = [p-Y*d for d in (.05, lo[0].y-yb) for p in lo]; V_ = V_[:len(lo)]+[V((p.x, yb, p.z)) for p in lo]; m = len(lo); h.add(V_, [(i, i+1, m+i+1, m+i) for i in range(m-1)]); h.plate([V((p.x, yb, p.z)) for p in lo]+[V((g-w, yb, D.z-.23)), V((g+w, yb, D.z-.23))], Y, .02, 'bore')
        L = [V((g+w+.03, 0, 0))+V((0, s.fy(z), z))+n*.004 for z in (T.z-.02, z0)]; E = s.slot(g, w+.03); P = [E[0]+n*.004]+[p+n*.004 for p in E[1:k+2]]+[E[k+2]+n*.004]; h.tube(P, .026, 7 if hi else 3); R_ = [E[0]+s.nr*.004]+[p+s.nr*.004 for p in E[:k+2:-1]]+[E[k+2]+s.nr*.004]; h.tube(R_, .026, 7 if hi else 3)
def cross(h, xs, ys):
    """Cut the house's plates along lines fore and aft and athwart, so that the roof can be bent."""
    import bmesh; bm = bmesh.new(); vs = [bm.verts.new(p) for p in h.v]; L = bm.faces.layers.int.new('m')
    for f, m in zip(h.f, h.m): bm.faces.new([vs[i] for i in f])[L] = m
    for co, no in [((x, 0, 0), (1, 0, 0)) for x in xs]+[((0, y, 0), (0, 1, 0)) for y in ys]: bmesh.ops.bisect_plane(bm, geom=bm.verts[:]+bm.edges[:]+bm.faces[:], dist=.0005, plane_co=co, plane_no=no)
    bm.verts.index_update(); h.v = [p.co.copy() for p in bm.verts]; h.f = [tuple(p.index for p in f.verts) for f in bm.faces]; h.m = [f[L] for f in bm.faces]; bm.free()
def build():
    S = SPEC; hi, T0, base, h, c, g = start(S); R = .70; rr = 3.15; ring(base, rr); Z1 = 2.28
    A = Deep([(-5.58, .45, .40, 2.36), (-4.22, 2.97, 2.75, 2.37), (-1.0, 3.62, 3.38, 2.33), (.30, 3.80, 3.55, 2.30), (1.05, 3.66, 3.42, 2.29)], (3.50, 2.50, 2.61, Z1), GX, .33, .88, 1.66, lean=.85); A.deep = {0: 1.86}; A.solid(h, .024, .06); cross(h, (-2.2, -1.5, -.75, 0, .75, 1.5, 2.2), (-3.0, -1.8, -.6, .6)) if hi else None; h.lathe([(rr-.6, .07), (rr+.10, .07), (rr+.10, .125), (rr-.6, .125)], (0, 0, 0), Z, U.sg(88)); top = lambda x, y: A.top(x, y)
    for x in GX: A.pocket(h, x, T0.y-.92)
    for q in (-1, 1):
        at = lambda y, v, o=0: (lambda a: a[0]+a[1]*o)(A.at(q, y, v)); nn = lambda y: A.at(q, y, .5)[1]; ys = [lerp(-4.1, 3.0, i/20) for i in range(21)]
        heads(h, [top(q*(A.half(y)-.09), y) for y in [lerp(-4.1, 2.4, i/16) for i in range(17)]], lambda p: A.rn(p.y), .24, .018); heads(h, [at(y, .07) for y in ys], lambda p: nn(p.y), .24, .018); heads(h, [at(y, 1.93) for y in [lerp(-4.1, 2.4, i/16) for i in range(17)]], lambda p: nn(p.y), .24, .018); heads(h, [A.face(q*(A.toe[2]-.07), .2), A.face(q*(A.topp[2]-.06), Z1-.08)], A.nf, .24, .018)
        for y in (-1.0, -2.9): a, b = at(y, .04), at(y, 1.95); seam(h, a, b, nn(y-.02), .011); [heads(h, [at(y+e, .1), at(y+e, 1.88)], nn(y+e), .22, .017) for e in (-.08, .08)]
        # the sights' lids in the front shoulder, the rod along the side, rungs, the door, a raft on the quarter
        [plug(h, at(y, .72), nn(y), .05) for y in (1.55, .85)]
        P = [A.side(0, q, y, 1.78) for y in (.75, -.45)]; h.tube([P[0][0]]+[p+n*.08 for p, n in P]+[P[1][0]], .015, 6 if hi else 3, 'rail'); steps(h, at(-.85, .12), at(-.85, 1.92), nn(-.85), w=.34)
        D = A.frame(0, q, -1.95, 1.02); h.box((.70, 1.46, .05), D, c=.03 if hi else 0); h.box((.58, 1.32, .035), D @ Matrix.Translation(V((0, 0, .045))), c=.02 if hi else 0); hi and [hexb(h, D @ V((a*.32, b, .05)), D.to_3x3() @ Z, .013, .011, False) for a in (-1, 1) for b in (-.6, -.2, .2, .6)]; grab(h, D @ Matrix.Translation(V((.16, 0, .080))), .2, .06, .011)
        for y in (2.2, -3.1): lug(h, at(y, .28), nn(y), .045, .08)
        hatch(h, top(q*2.35, -1.75), .72, .72, A.rn(-1.75)); cowl(h, top(q*2.75, -.35), .13, .19); cowl(h, top(q*.95, -.55), .12, .17); [eye(h, top(q*x, y), A.rn(y), Y) for x, y in ((2.95, .4), (2.85, -2.7), (1.3, -4.6))]; louvres(h, V((q*1.45, -5.045, 1.45)), V((q*.50, -1, 0)).normalized(), .78, .52)
        rope(h, [top(q*(A.half(y)-.17), y) for y in (.3, -1.2, -2.5, -3.9)], .60, 1.05)
        # the plate between the slots: the director sight's pair of little shutters with their handles; the guard irons below that keep the guns off the deck
        if q < 0:
            G = F_(A.face(-.99, 1.80), A.nf, Z); w = .47; P = [(-w, -.40), (w, -.40)]+[(w-.14+.14*math.cos(a), .24+.14*math.sin(a)) for a in [pi/2*i/4 for i in range(5)]]+[(-w+.14-.14*math.sin(a), .24+.14*math.cos(a)) for a in [pi/2*i/4 for i in range(5)]]; hi and h.tube([G @ V((u, v, .004)) for u, v in P[1:]+P[:1]], .012, 5)
            h.tube([G @ V((u, .22, .05)) for u in (-.44, .44)], .018, 8 if hi else 4, 'dark'); [h.box((.05, .07, .07), G @ Matrix.Translation(V((u, .22, 0)))) for u in (-.36, 0, .36)]
            for e in (-1, 1): h.box((.27, .20, .03), G @ Matrix.Translation(V((e*.33, -.07, 0))), c=.008 if hi else 0); h.box((.19, .11, .006), G @ Matrix.Translation(V((e*.33, -.07, .029))), 'glass'); h.box((.28, .035, .09), G @ Matrix.Translation(V((e*.33, -.20, 0))), c=.006 if hi else 0); h.tube([G @ V((e*.44, .22, .05)), G @ V((e*.46, 0, .045)), G @ V((e*.46, -.19, .05))], .012, 5 if hi else 3, 'dark')
    for x in GX:
        for e in (-.20, .20): h.plate([A.face(x+e, z)+A.nf*o for z, o in ((.15, -.004), (.80, -.004), (.64, .26), (.24, .26), (.15, .18))], X, .026); h.box((.10, .62, .02), F_(A.face(x+e, .47), A.nf, A.uf), c=.004 if hi else 0); hi and [hexb(h, A.face(x+e+s*.035, z)+A.nf*.02, A.nf, .010, .009, False) for s in (-1, 1) for z in (.22, .38, .56, .72)]
        h.bar([A.face(x+e, .62)+A.nf*.245 for e in (-.21, .21)], A.nf, .09, .022)
    for y in (.25, -1.3, -3.1): x = A.half(y)-.05; n = A.rn(y-.01); [seam(h, top(u, y)+n*.002, top(v, y)+n*.002, n, .012) for u, v in zip((-x, -2.2, -1.5, -.75, 0, .75, 1.5, 2.2), (-2.2, -1.5, -.75, 0, .75, 1.5, 2.2, x))]; [heads(h, [top(-x+.1, y+e), top(x-.1, y+e)], n, .22, .018) for e in (-.08, .08)]
    backdoor(h, -5.585, 0, 1.10); booth(h, top(0, -3.45), .76, .76, .32); post(h, top(.95, -2.3), .52); dome(h, top(-.95, -1.9), .17, .25)
    for x in GX:
        o = T0+X*x; d = BK if x == 0 else 0; o_ = o-Y*d; shutter(g, T0, x, R,   .300, -11, 100, 'paint'); g.lathe([(0, R-.10), (.285, R-.10), (.285, R+.03), (.265, R+.05), (.22, R+.055), (0, R+.055)], o, Y, U.sg(36)); hi and bolts(g, o+Y*(R+.045), Y, .252, 12, .011, .009); rb = .222 if d else .242; g.lathe([(.18, R+.05), (rb+.012, R+.055), (rb+.008, R+.30), (rb-.012, R+.33), (.18, R+.33)], o, Y, U.sg(36), 'bloomer')
    bars = []
    for i, x in enumerate(GX):
        d = BK if x == 0 else 0; l = L-d; pr = [(.214, .5), (.220, .60), (.220, 2.05-d*.3), (.213, 2.10-d*.3), (.198, 2.14-d*.3), (.182, 3.62-d), (.176, 3.67-d), (.158, 3.71-d), (.130, l-.40), (.126, l-.30), (.139, l-.20), (.142, l-.03), (.137, l)]; bars.append(gun('Barrel_Recoil_'+'LCR'[i], T0+X*x, pr, .0762, hoops=((2.12-d*.3, .206, .03, .006), (3.69-d, .167, .03, .006))))
    def rise(p):
        """The roof climbs to the middle forward: all that is fast to the house goes up with it."""
        y = max(0, min(1, (p.y+4.2)/5.5)); z = max(0, min(1, (p.z-1.9)/.38)); return V((p.x, p.y, p.z+.17*max(0, 1-abs(p.x)/3.0)*y*z))
    h.v = [rise(p) for p in h.v]; h.riv = [(rise(p), n, r_) for p, n, r_ in h.riv]
    return dict(apart=1, fold=1, parts=[base, h, c, g]+bars, spec=S, trunnion=T0, muzzles=[T0+V((x, L-(BK if x == 0 else 0), 0)) for x in GX], soot=(L*.92, L-.05))
