"""16-inch/45 triple turret, Mark I, of the Nelson and the Rodney, traced off photographs: the Rodney's B turret from her bridge, the Nelson's the same way in 1940, hers from right ahead in 1930, the Rodney's trained to port and firing. Four cameras and one house fitted together (trace/nej.py).
Without the anti-aircraft guns that stood on some of their roofs. The outside only."""
from mk1 import *
GX = (-2.49, 0, 2.49); L = 12.59
SPEC = dict(name='16-inch/45 Mark I, triple (Nelson class)', category='Main battery', caliber_mm=406, bore_length_m=18.29, barrel_count=3, spacing=2.49, trunnion=(0, 4.01, 1.15), muzzle=L, recoil=1.13, elev=(-3, 40), traverse=(-150, 150),
            view=3.6, centre=(-.3, 4.6, 1.8), ortho=36, side=(0, 2.9, 1.4), hero=(-6.2, 6.4, 3.0), hero2=(5.8, 6.2, 3.2), rear=(-5.0, -7.2, 3.6), show=12, clear_r=0, gap=.02, mz=3.1)
N = 9
def fillet(c, k, t, n=N):
    """The corner c between the face and the plate that runs aft to k, rolled: its points from the face round."""
    a = (c[0]-t, c[1]); d = math.hypot(k[0]-c[0], k[1]-c[1]); b = (c[0]+(k[0]-c[0])*t/d, c[1]+(k[1]-c[1])*t/d); m = tuple((a[i]+2*c[i]+b[i])/4 for i in (0, 1)); return [a]+bez(a, m, b, n)+[b]
K, Kf, C, Cf = (5.08, .90), (5.85, .96), (4.75, -7.12), (5.38, -6.80)
W = Crowned(fillet((3.92, 4.70), K, .78)+[K, C], fillet((4.30, 5.96), Kf, 1.05)+[Kf, Cf], (2.70, 2.68), -7.12, [(4.7, .03), (-7.12, .03)], m=6)
def build():
    hi, T0, base, h, c, g = start(SPEC); ring(base, 5.10); h.lathe([(4.2, .06), (5.06, .06), (5.06, .135), (4.2, .135)], (0, 0, 0), Z, U.sg(96)); PW = .605; s = W.slant; P0, P1 = PW+.03, s-PW-.16; B = .045
    W.solid(h, [(x, stad(PW, P0, P1, 40 if hi else 16)) for x in GX], depth=.26); n0 = lambda y, x=0: W.roofn(y, x)
    for y in (1.85, -1.12, -3.82):                                                      # the roof plates' joints, a double row of great bolts to each, a strap on edge abaft two of them
        x = W.xe(y)-.22; seam(h, W.top(-x-.1, y), W.top(x+.1, y), n0(y), .012)
        for e in (-.15, .15): heads(h, [W.top(-x, y+e), W.top(x, y+e)], n0(y), .29, B)
    for y in (-1.48, -4.16): x = W.xe(y)-.10; h.bar([W.top(-x, y), W.top(x, y)], n0(y), .13, .07)
    h.bar([W.top(0, 4.30), W.top(0, -1.42)], n0(2), .10, .06); h.bar([W.top(0, -1.54), W.top(0, -4.10)], n0(-2), .10, .06); heads(h, [W.top(-2.9, 4.42), W.top(2.9, 4.42)], n0(4.3), .33, B)
    port = (PW, P0, P1)
    for q in (-1, 1):
        E = W.edge(q, .20); heads(h, E[N:], lambda p: n0(p.y), .42, B); rope(h, [W.top(q*(W.xe(y)-.16), y) for y in (3.4, .9, -1.6, -3.9)], .62, 1.25)
        F = W.frame(N+1, q, -.62, 1.16); nn = F.to_3x3() @ Z; p = F.translation; h.lathe([(.27, -.03), (.27, .03), (.23, .05), (.21, .10), (0, .10)], p, nn, U.sg(28)); hi and bolts(h, p+nn*.03, nn, .245, 10, .012, .010)      # the side's sighting port: a squat casting that looks forward
        loft(h, [[p+nn*(.09+z)+(Y*y_) for y_, z in ((a+d, -.02), (a+d, b), (a-d, b), (a-d, -.02))] for a, b, d in ((0, .16, .16),)]+[[q_+Z*.0 for q_ in []]] if False else [rs for rs in ([p+nn*z+Y*y_+Z*e for y_, z in ((-.20, .08), (.22, .08), (.22, .27), (-.06, .27), (-.20, .16))] for e in (-.17, .17))]); h.box((.24, .13, .012), F_(p+nn*.18+Y*.222, Y, Z), 'bore')
        y0, y1, xo, zt, ht = -4.34, -6.33, 6.39, 2.70, .70; xi = 4.55; ym = (y0+y1)/2; b_ = (y0-y1)/2                       # the rangefinder's arm: a plain box, its roof in line with the house's, a window ahead at its end
        for a, b in (((xi, zt-ht-.05), (xo, zt-ht)),): h.add([V((q*x, y, z)) for x, zl in ((xi, zt-ht-.10), (xo-.02, zt-ht)) for y, z in ((y0, zl), (y0, zt), (y1, zt), (y1, zl))], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)])
        h.box((2*b_-.10, ht-.10, .03), F_((q*(xo-.02), ym, zt-ht/2), X*q, Z), c=.01 if hi else 0); G = F_((q*(xo-.40), y0, zt-ht*.50), Y, Z); h.box((.60, .52, .06), G, c=.012 if hi else 0); h.box((.46, .38, .012), G @ Matrix.Translation(V((0, 0, .055))), 'bore'); h.box((.30, .22, .010), G @ Matrix.Translation(V((0, 0, .066))), 'glass')
        hi and [h.rivets([V((q*x, ym-b_+.1, zt)), V((q*x, ym+b_-.1, zt))], Z, .22, .018) for x in (xo-.12, 5.2)]; h.bar([V((q*5.02, y0+.01, zt-.03)), V((q*5.25, y0+.01, zt-ht-.06))], Y, .12, .03)
        eye(h, W.top(q*3.9, 2.9), n0(2.9), Y, .09); eye(h, W.top(q*4.1, -6.5), n0(-6.5), Y, .09); [lug(h, *W.side(N+1, q, y, .5)) for y in (-.2, -6.0)]; hatch(h, W.top(q*2.9, -6.55), .80, .62, n0(-6.5))
    for x, y in ((4.50, .52), (4.45, 1.10)): periscope(h, W.top(x, y), .13, .46)
    ladder(h, W.face(1.245, .30), W.face(1.245, s-.03), W.nf, w=.36, top=V((0, -1, 0)), mat='paint')
    for x in (-1.245, 1.245): [seam(h, W.face(x+e, .06), W.face(x+e, s-.04), W.nf, .012) for e in ((0,) if x < 0 else (-.34, .34))]
    nb = W.back[0]; backdoor(h, (W.back[1]-nb.z*1.30)/nb.y-.004, 0, 1.30, nb)
    for q in (-1, 1): louvres(h, V((q*2.9, (W.back[1]-nb.z*1.7)/nb.y-.006, 1.7)), nb, .9, .6); steps(h, V((q*4.3, (W.back[1]-nb.z*.3)/nb.y-.004, .3)), V((q*4.3, (W.back[1]-nb.z*2.5)/nb.y-.004, 2.5)), nb, w=.40)
    for x in GX: throat(c, W, x, port, 1.0); sleeve(g, T0+X*x, -.30, .40, .585)
    r = [(.530, .3), (.540, .36), (.540, 3.62), (.530, 3.66), (.505, 3.70), (.480, 5.75), (.440, 7.6), (.362, 10.6), (.335, L-.95), (.332, L-.62), (.350, L-.56), (.352, L-.05), (.344, L)]
    return finish(SPEC, base, h, c, g, GX, r, .2032, ((3.64, .530, .03, .010),), None)
