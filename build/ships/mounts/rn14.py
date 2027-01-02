"""14-inch/45 quadruple turret, Mark III, of the King George V class (this file's build), and the twin Mark II that stood above it (rn14t.py), traced off photographs: the King George V's from ahead twice (1940 and March 1941), the Duke of York's from a crane over her forecastle, the Prince of Wales's
from her bridge. Four cameras and one house fitted together (trace/kgj.py). The outside only."""
from gerturret import *
from rnturret import heads, port_, rfend, throat, sleeve
class House(Shell):
    """Flat plates leaning in all the way from foot to roof, an upright face; the same slots. secs: (y, half width at the foot, at the roof, roof's height), rear to front; face: (y, half at the foot, half at the roof, height)."""
    def __init__(s, secs, face, GX, w, low, high, H0=.10, lean=.05):
        zk = 1.30; mid = lambda a, b, z: lerp(a, b, (zk-H0)/(z-H0)); y, a, b, z = face; super().__init__([(y_, H0, a_, zk, b_, z_) for y_, a_, b_, z_ in secs], (y, H0, a), (mid(a, b, z), zk), (y-lean, z, b), GX, w, low, high); s.H0, s.zk = H0, zk; s.K = [V((mid(a_, b_, z_), y_, zk)) for y_, a_, b_, z_ in secs]+[s.K[-1]]; s.corners = [q[0] for q in secs]
    def v(s, y, z): r = pl(s.R, y)[0].z; return (z-s.H0)/(s.zk-s.H0) if z <= s.zk else 1+(z-s.zk)/(r-s.zk)
    def which(s, y): return 0
    def side(s, w, q, y, z): return s.at(q, y, s.v(y, z))
    def frame(s, w, q, y, z): p, n = s.side(w, q, y, z); return F_(p, n, (Z-n*n.z).normalized())
def kgv(S, A, GX, O, lod=None):
    """O: ring, drum (radius, a0, a1), peep [x of the slits in the face], rf (y fore, y aft, half span, top z, height), step (the fore roof plates' after and fore edge), lines [y of the joints], rungs, hatches, dome, prof.."""
    hi, T0, base, h, c, g = start(S); rr = O['ring']; W_ = A.w; sg = U.sg; yr = A.YR
    base.lathe([(rr-.6, 0), (rr+.10, 0), (rr+.10, .035), (rr+.03, .045), (rr+.03, .075), (rr-.6, .075)], (0, 0, 0), Z, sg(96)); A.solid(h, .035); h.lathe([(rr-.9, .078), (rr+.02, .078), (rr+.02, .13), (rr-.9, .13)], (0, 0, 0), Z, sg(96))
    R, a0, a1 = O['drum']; rc = O['prof'][1][0]; yp, yf = O['step']; yn = min(p.y for p in A.slot(0))-.10; TH = .055; B = .052
    for x in GX:
        o = T0+X*x; shutter(g, T0, x, R, W_-.03, a0, a1, 'paint'); cheeks(h, A, x, T0, R, (S['elev'][1], S['recoil']), rc+.085); g.lathe([(0, R-.12), (rc+.055, R-.12), (rc+.055, R+.035), (rc+.04, R+.06), (rc+.012, R+.065), (0, R+.065)], o, Y, sg(44))
        L = A.slot(x, W_+.17); k = len(L)//2+1; P = [p for p in L[k:] if p.y < yf-.08]; heads(h, [p+A.nr*TH for p in P], A.nr, .26, B)
    lid = lambda P, n: h.plate([A.top(x, y)+n*TH for x, y in P], n, TH+.006)
    E = lambda y, i=.10: A.half(y)-i; ys = [yn]+[q[0] for q in reversed(A.secs) if yp < q[0] < yn]+[yp]                      # the thicker roof plates forward, notched round the ports
    for a, b in zip(ys, ys[1:]): lid(((-E(a), a), (E(a), a), (E(b), b), (-E(b), b)), A.rn((a+b)/2))
    xs = sorted(GX); edges = [-E(yf)]+[v for x in xs for v in (x-W_-.02, x+W_+.02)]+[E(yf)]
    for i in range(0, len(edges), 2):
        u, v = edges[i], edges[i+1]; u2, v2 = (-E(yn) if i == 0 else u), (E(yn) if i == len(edges)-2 else v); lid(((u, yf), (v, yf), (v2, yn), (u2, yn)), A.nr); heads(h, [A.top(u+.10, yf-.10)+A.nr*TH, A.top(v-.10, yf-.10)+A.nr*TH], A.nr, .24, B) if v-u > .5 else None
    n = A.rn(yp); w = E(yp); h.bar([A.top(-w, yp-.012), A.top(w, yp-.012)], n, .030, TH+.012, 'dark')
    for y, e in [(yp+.12, TH), (yp+.34, TH), (yp-.18, 0)]+[(y+d, TH if yp < y < yf else 0) for y in O['lines'] for d in (-.14, .14)]: n = A.rn(y); w = A.half(y)-.30; heads(h, [A.top(-w, y)+n*e, A.top(w, y)+n*e], n, .30, B)
    for y in O['lines']: seam(h, A.top(-E(y, .14), y)+A.rn(y)*(TH if yp < y < yf else 0), A.top(E(y, .14), y)+A.rn(y)*(TH if yp < y < yf else 0), A.rn(y), .012)
    y0, y1, xo, zt, ht = O['rf']; ym = (y0+y1)/2; b_ = (y0-y1)/2; r = .22                                      # the rangefinder's trunk, right across under the roof's line: round-cornered ends in plan
    PL = [(xo-r+r*math.cos(t), s*(b_-r)+r*math.sin(t)) for s, t0 in ((-1, -pi/2), (1, 0)) for t in [t0+pi/2*i/(5 if hi else 2) for i in range((5 if hi else 2)+1)]]; PL = PL+[(-x, -y) for x, y in PL]
    lay = lambda z, k=0: [V((x-math.copysign(k, x), ym+y*(1-k), z)) for x, y in PL]; m = len(PL); R_ = [lay(zt-ht, .03), lay(zt-ht+.03), lay(zt-.03), lay(zt, .03)]; h.add([p for q in R_ for p in q], [(j*m+i, j*m+(i+1) % m, j*m+m+(i+1) % m, j*m+m+i) for j in range(3) for i in range(m)]+[tuple(range(m))[::-1], tuple(3*m+i for i in range(m))])
    for q in (-1, 1):
        at = lambda y, v, o=0: (lambda a: a[0]+a[1]*o)(A.at(q, y, v)); nn = lambda y: A.at(q, y, .5)[1]
        G = F_((q*(xo-.46), y0+.004, zt-ht*.46), Y, Z); h.box((.52, .40, .05), G, c=.015 if hi else 0); h.box((.40, .28, .012), G @ Matrix.Translation(V((0, 0, .045))), 'glass'); h.lathe([(.13, -.01), (.13, .02), (.10, .03), (.10, .012), (0, .012)], (q*(xo-.32), ym-.25, zt), Z, sg(20), 'dark'); hi and h.rivets([V((q*xo, ym-b_*.6, zt-.10)), V((q*xo, ym+b_*.6, zt-.10))], X*q, .22, .018)
        h.plate([V((q*(A.half(ym)+.15), ym+e, z)) for e, z in ((b_*.9, zt-ht), (-b_*.9, zt-ht), (-b_*.5, zt-ht-.42), (b_*.5, zt-ht-.42))], X*q, .04)
        Q = [yf-.25]+[y for y in A.corners[::-1] if yp+.3 < y < yf-.4]+[yp+.3]; [heads(h, [A.top(q*(A.half(a)-.24), a)+A.rn((a+b)/2)*TH, A.top(q*(A.half(b)-.24), b)+A.rn((a+b)/2)*TH], A.rn((a+b)/2), .42, B) for a, b in zip(Q, Q[1:])]; Q = [y1-.25, A.corners[1]+.15]; heads(h, [A.top(q*(A.half(y)-.18), y) for y in Q], A.rn(Q[0]), .34, B)
        for y in O['rungs']: steps(h, at(y, .15), at(y, 1.93), nn(y), w=.42)
        for y in A.corners[1:]: seam(h, at(y, .06), at(y, 1.92), nn(y+.01), .010)
        for x, y, r in O['hatches']: q == (1 if x > 0 else -1) and h.lathe([(r*1.12, -.02), (r*1.12, .035), (r, .05), (r*.9, .05), (r*.86, .075), (0, .085)], A.top(x, y), A.rn(y), sg(26))
        for p in [A.top(q*(A.half(y)-.12), y)+A.rn(y)*TH for y in (yf-.45, yp+.8)]: eye(h, p, A.rn(0), Y, .08)
    for y in [A.corners[0]+.35]: n = A.rn(y); heads(h, [A.top(-A.half(y)*.8, y), A.top(A.half(y)*.8, y)], n, .30, B)
    p = A.top(O.get('domex', 0), yf-.32)+A.nr*TH; h.lathe([(.27, -.02), (.27, .05), (.20, .07), (.19, .16), (.25, .18), (.24, .26), (.13, .33), (0, .35)], p, Z, sg(28))
    for x in O['peep']:                                                                                # the layers' slits, each in a round-headed frame
        F = F_(A.face(x, A.topp[1]-.62), A.nf, Z); w, t = .15, .22; k = 8 if hi else 4; P = [(-w, -t), (w, -t)]+[(w*math.cos(a), t*.45+w*math.sin(a)) for a in [pi*i/k for i in range(k+1)]]; h.plate([F @ V((u, v, .031)) for u, v in P], A.nf, .035); h.box((.13, .26, .006), F @ Matrix.Translation(V((0, 0, .034))), 'bore'); hi and [hexb(h, F @ V((i*.115, v, .031)), A.nf, .010, .009, False) for i in (-1, 1) for v in (-.17, 0, .12)]
    w = A.toe[2]; h.box((2*w-.9, .20, .07), F_(A.face(0, .17), A.nf, Z), c=.012 if hi else 0); hi and heads(h, [A.face(-w+.7, .17, .035), A.face(w-.7, .17, .035)], A.nf, .40, .022); backdoor(h, yr-.004, 0, 1.20)
    return finish(S, base, h, c, g, GX, O['prof'], O['bore'], O['hoops'], O.get('band'))
def back_(A, q): a, b = A.F[0], A.F[1]; return V((q*abs(a.y-b.y), -abs(b.x-a.x), 0)).normalized()
def pl2(A, x): a, b = A.F[0], A.F[1]; t = (abs(x)-a.x)/(b.x-a.x); p = a.lerp(b, t); return V((x, p.y+.012-.02, 1.65))
L = 12.90; GX = (-3.66, -1.22, 1.22, 3.66)
def prof(): return [(.52, .9), (.548, 1.06), (.545, 2.2), (.522, 5.02), (.500, 5.06), (.486, 5.10), (.425, 7.90), (.345, 10.8), (.312, L-.62), (.308, L-.52), (.334, L-.46), (.338, L-.44), (.338, L-.06), (.328, L)]
HOOPS = ((5.04, .512, .03, .012),)
def spec(n, name, **k): return dict(dict(name=name, category='Main battery', caliber_mm=356, bore_length_m=16.0, barrel_count=n, spacing=2.44, trunnion=(0, 2.75, 1.42), muzzle=L, recoil=1.14, elev=(-3, 40), traverse=(-150, 150), view=3.7, centre=(-.3, 4.0, 1.9), ortho=36, side=(0, 2.0, 1.4),
    hero=(-6.2, 6.4, 3.1), hero2=(5.8, 6.2, 3.2), rear=(-5.0, -7.2, 3.6), show=12, clear_r=0, gap=.02, mz=3.1), **k)
SPEC = spec(4, '14-inch/45 Mark III, quadruple (King George V class)')
A = House([(-8.58, 1.33, 1.10, 2.56), (-7.28, 5.20, 4.31, 2.60), (.25, 6.06, 5.09, 2.74)], (4.42, 5.61, 4.79, 2.60), GX, .645, .44, 1.30)
def build():
    return kgv(SPEC, A, GX, dict(ring=5.55, drum=(1.06, -78, 80), rf=(-3.57, -5.55, 6.80, 2.72, .90), step=(-2.78, 3.60), lines=(.92, -6.25), rungs=(-6.35,), hatches=((-3.7, -6.0, .24), (1.9, -6.9, .32)), peep=(-2.44, 0), prof=prof(), bore=.1778, hoops=HOOPS))
