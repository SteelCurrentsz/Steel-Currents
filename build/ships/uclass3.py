"""Steel Currents: Naval Battles. HMS U-class III, one of the Royal Navy's small submarines of the third group, as Upholder and
Unbroken were at Malta: 58.2 m of her, a round hull with a bluff bow for the four tubes in it, a narrow casing, her tower with
the shafts of her two periscopes standing in it, and her 3-inch on a flared bandstand before it.

*From photographs* of the class and pictures of an older model of her: where each thing stands and the shape of it. *Worked out*:
her sections (a circle of 2.45 m about her middle, drawn out to either end) and what is let into her casing. Small parts are the
U-boats' (type7.py). Her periscopes, when they are up, are the game's own (scopemasts.js), and so is her signal lamp.
Metres: x to port, z ahead of her middle, y up from her waterline."""
from common import *
from parts import rudder
from kriegsmarine import *
import type7 as t7
from type7 import run_, smax, tidy, plane, round_hatch, slots, on, rails, _t

def _s(rows):
    """A curve through `rows` with no flat between them and no overshoot (Fritsch and Carlson's)."""
    r = sorted(rows); X, Y = [a for a, _ in r], [b for _, b in r]; n = len(X); h = [X[i+1]-X[i] for i in range(n-1)]; d = [(Y[i+1]-Y[i])/h[i] for i in range(n-1)]; m = [d[0]]+[0 if d[i-1]*d[i] <= 0 else 3*(h[i-1]+h[i])/((2*h[i]+h[i-1])/d[i-1]+(h[i]+2*h[i-1])/d[i]) for i in range(1, n-1)]+[d[-1]]
    def f(x):
        x = min(max(x, X[0]), X[-1]); i = max(0, min(n-2, next((k for k in range(n-1) if x <= X[k+1]), n-2))); t = (x-X[i])/h[i]; return Y[i]*(1+2*t)*(1-t)**2+m[i]*h[i]*t*(1-t)**2+Y[i+1]*t*t*(3-2*t)+m[i+1]*h[i]*t*t*(t-1)
    return f


KB = -4.6
NOSE = _s([(29.06, .72), (28.95, .0), (28.6, -.75), (28.0, -1.5), (27, -2.18), (25.4, -2.7), (22, -3.12), (19.8, -3.37)])
NS = [(z, NOSE(z)) for z in (29.06, 29.02, 28.95, 28.85, 28.72, 28.55, 28.3, 28.0, 27.6, 27.2, 26.7, 26.1, 25.4, 24.4, 23.2, 22, 20.8, 19.8)]
K_ = _t(NS+[(19.75, -3.375), (17.4, -3.95), (15.8, KB), (-12.5, KB), (-14.5, -3.32), (-19.2, -2.28), (-23.3, -1.32), (-27.3, -.72), (-29.06, -.5)])
YB = _t(NS+[(19.75, -3.375), (16, -3.75), (11, -4.05), (-6, -4.05), (-11, -3.75), (-14.5, -3.3), (-19.2, -2.28), (-23.3, -1.32), (-27.3, -.72), (-29.06, -.5)])
D_ = _s([(29.06, .8), (28.95, 1.3), (28.6, 1.72), (28.0, 2.08), (27, 2.36), (25, 2.52), (23.4, 2.5), (20, 2.24), (15, 1.8), (11, 1.58), (4, 1.5), (-11, 1.48), (-12.3, 1.4), (-13.3, 1.12), (-14.0, .72), (-14.6, .4), (-20, .16), (-24, -.04), (-29.06, -.24)])
BW = _s([(29.06, .03), (28.95, .26), (28.6, .5), (28.0, .72), (27, .92), (25, 1.2), (22, 1.56), (18, 1.98), (13, 2.32), (8, 2.44), (-8, 2.44), (-13, 2.14), (-17, 1.76), (-20, 1.42), (-23, 1.05), (-26, .66), (-28, .38), (-29, .2), (-29.06, .1)])
HM = _s([(29.06, .76), (28.6, .3), (27, -.1), (25, -.45), (20, -1.0), (13, -1.6), (-12, -1.65), (-17, -1.2), (-20, -.95), (-24, -.65), (-29.06, -.37)])
DW = _s([(29.06, .02), (28.95, .14), (28.6, .32), (28, .5), (27, .68), (25, .88), (22, 1.05), (18, 1.08), (8, 1.04), (-8, 1.0), (-11, .82), (-12.6, .52), (-13.6, .24), (-14.4, .1), (-29.06, .06)])
YT = _s([(29.06, .8), (28.95, 1.3), (28.6, 1.72), (28.0, 2.08), (27.2, 2.31), (26.2, 2.3), (25, 1.95), (22, 1.35), (18, .95), (13, .74), (-10, .74), (-13, .56), (-14.6, .4), (-20, .16), (-24, -.04), (-29.06, -.24)])
CZ = -14.3


def body(z, y):
    h = HM(z); s = (h-y)/max(.01, h-YB(z)) if y < h else (y-h)/max(.01, YT(z)-h); p = 2 if y < h else 2+1.4*max(0, min(1, (z-23)/3.5)); return BW(z)*(1-s**p)**.5 if s < 1 else 0.0


def half(z, y):
    """Her half breadth at a station and a height: the round of her hull, the casing on it, the keel under it."""
    k, d = K_(z), D_(z)
    if y < k-1e-6 or y > d+1e-6: return 0.0
    b = body(z, y)
    if y < YB(z)+.12 and k < YB(z)-.02: b = smax(b, .4 if z > -12.6 else lerp(.16, .4, max(0, min(1, (z+14.5)/1.9))), .12)
    if CZ < z < 28.6 and y > HM(z)+.2: b = smax(b, (DW(z)+.1*(d-y))*min(1, (28.6-z)/2.2)**.8, .1)
    return b


t7.K_, t7.YB, t7.D_, t7.DW, t7.half = K_, YB, D_, DW, half
SK = 1.5; TB, BF, TH = 1.47, 3.3, 4.8                              # her tower's foot, her bridge's floor, the head of its screen
GZ = 3.05; P1, P2 = -1.47, -3.67


def gun3(b, g):
    """The 3-inch 12-hundredweight of her class: a cone of a pedestal, the recoil cylinders in one case over the gun, a layer's
    and a trainer's shoulder piece and sight either side, no shield."""
    ty = 1.28; b.lathe([(0, 0), (.6, 0), (.6, .06), (.52, .09), (.52, .2), (.44, .24), (.3, .74), (.34, .78), (.34, .86), (0, .86)], ax='y', seg=40, mat='grey'); b.bolts(14, .56, 0, .06, 0, r=.022)
    for k in range(6): b.push(RY(pi/3*k+pi/6)); b.side([(.38, .22), (.5, .22), (.33, .62), (.28, .62)], .024, 0, mat='grey'); b.pop()
    for q in (1, -1):
        b.side([(-.2, .84), (.22, .84), (.12, ty+.1), (-.12, ty+.1)], .055, q*.22, mat='grey', c=.01); b.lathe([(.1, 0), (.1, .05), (.07, .08), (0, .08)], q*.25, ty, 0, 'x' if q > 0 else '-x', 20, 'grey'); b.box(.15, .2, .24, q*.36, .92, .04, .03, 'grey'); b.handwheel(.16, q*.52, .98, .12, ax='x', mat='dark'); b.rod((q*.4, .98, .12), (q*.52, .98, .12), .02, 6, 'dark'); b.rod((q*.52, 1.1, .12), (q*.6, 1.1, .12), .015, 5, 'dark')
        b.tube([(q*.26, ty+.02, -.1), (q*.44, ty+.06, -.3), (q*.5, ty+.04, -.62), (q*.42, ty-.02, -.78)], .026, 7, 'grey'); b.tube([(q*.54, ty+.1, -.78), (q*.44, ty+.0, -.84), (q*.4, ty-.16, -.8)], .045, 8, 'canvas')
        b.tube([(q*.28, .9, .18), (q*.34, ty+.16, .1), (q*.36, ty+.28, .02)], .022, 6, 'grey'); b.lathe([(.035, 0), (.035, .3), (.05, .32), (.05, .4), (0, .4)], q*.36, ty+.32, -.24, 'z', 12, 'dark'); b.box(.08, .12, .14, q*.36, ty+.27, .0, .02, 'dark')
        b.plate(rrect(-.16, -.24, .16, .24, .05, 3), .03, m=T(q*.52, .09, -.3) @ RX(-pi/2), c=.006, mat='grey'); b.beam((q*.3, .1, -.12), (q*.46, .1, -.24), .05, .04, 'grey')
    g.box(.3, .24, 1.0, 0, ty, .02, .05, 'grey'); [g.box(.34, .3, .07, 0, ty+.02, z, .02, 'grey') for z in (-.36, .1, .5)]
    g.lathe([(0, -.62), (.1, -.6), (.12, -.56), (.12, .4), (.1, .46), (.1, .62), (.12, .64), (.12, .74), (.07, .78), (0, .78)], 0, ty+.26, 0, 'z', 24, 'grey'); [g.box(.16, .12, .08, 0, ty+.16, z, .02, 'grey') for z in (-.4, .4)]           # the recoil cylinders over it
    g.lathe([(0, -.9), (.13, -.9), (.15, -.86), (.15, -.52), (.13, -.46), (.13, .6), (.115, .66), (.095, 1.3), (.078, 1.36), (.062, 3.1), (.074, 3.14), (.074, 3.22), (.038, 3.24), (.038, 2.98), (0, 2.98)], 0, ty, 0, 'z', 26, 'gun'); g.box(.24, .28, .2, 0, ty, -.8, .025, 'dark'); g.tube([(.12, ty, -.82), (.24, ty+.05, -.82), (.28, ty+.17, -.8)], .018, 6, 'dark')
    return ty, 0.0


KINDS = {'q3u': (gun3, 1)}
SEATS = [('q3u', 'Turret_1', 0, SK+.02, GZ, 0)]
SHEET = {'main': ['q3u'], 'sec': [], 'names': ['Deck gun'], 'on': {}, 'aa': []}
FIT = dict(seed=7, dense=.0, bridges=())
VIEWS = {'bow': ((-22, 8, 44), (0, 0, 8), 32), 'quarter': ((20, 9, -42), (0, 0, -7), 34), 'port': ((76, 4, 0), (0, 0, 0), 44), 'top': ((0, 78, 0), (0, 0, 0), 44), 'tower': ((-7.5, 7.5, 8.5), (0, 3.0, -.8), 46), 'towera': ((6.0, 8.0, -10.4), (0, 3.2, -2), 46), 'side': ((11, 3.8, -.2), (0, 2.8, -.6), 50),
         'nose': ((-9, 3.5, 37), (0, .2, 24.5), 46), 'planes': ((10, 6, 25), (0, 1.2, 18), 44), 'stern': ((8, 2.0, -36), (0, -1, -24.6), 38), 'under': ((-8, -4.5, -33), (0, -1.6, -23.5), 38), 'deck': ((5, 6.5, 19), (0, 1.6, 10), 52), 'mid': ((13, 1, 9), (0, -.6, 2), 48), 'bridge': ((1.6, 8.6, -5.6), (0, 3.6, -1.6), 58), 'aft': ((5, 5, -18), (0, .8, -10), 50)}


def build():
    out = []; H = P('Hull'); H.crease = 34; out.append(H); shell_u(H); side_(out); tail(out); casing(out); bandstand(out); tower(out); wires(out); return out, stand(out, SEATS, KINDS)


def shell_u(H):
    """Her skin in one piece, keel to casing, in rows that follow the round of her, the casing's foot and its shoulder."""
    Z = [29.06, 29.03, 28.98, 28.9, 28.78, 28.6, 28.4, 28.15, 27.85, 27.5, 27.1, 26.7, 26.2, 25.6]+run_(25.0, 19.0, .75)+run_(18.4, 15.8, .4)+run_(15.0, -12.0, .9)+[-12.5, -12.8, -13.1, -13.4, -13.7, -14.0, -14.3, -14.55, -14.8]+run_(-15.4, -28.0, .8)+[-28.5, -28.85, -29.0, -29.06]; R = []
    for z in Z:
        k, d, yb, hm = K_(z), D_(z), YB(z), HM(z); yb_ = max(yb, k); keel = k < yb-.02; r = min(.11, .3*(d-hm)); top = d-r
        j = top-.02                                                   # where the casing's side meets the round of her
        if CZ < z < 26.6:
            for i in range(41):
                y = lerp(hm+.2, top-.03, i/40)
                if body(z, y) <= DW(z)+.1*(d-y): j = y; break
        q = [lerp(k, yb_, t) for t in (0, .35, .7)]+[lerp(yb_, hm, 1-(1-i/13)**.62) if False else lerp(yb_, hm, (i/13)**1.7) for i in range(14)]+[lerp(hm, j, i/10) for i in range(1, 11)]+[lerp(j, top, (i/6)**1.0) for i in range(1, 7)]
        c = [(half(z, y) if i else (.4 if z > -12.6 else .16) if keel else 0.0, y) for i, y in enumerate(q)]; c = [(x, y) for x, y in c]; b = c[-1][0]; w = max(.0, b-r)
        c += [(b-(b-w)*(1-math.cos(t)), top+r*math.sin(t)) for t in (pi/8, pi/4, 3*pi/8, pi/2)]; c += [(w*.6, d+.004), (0, d+.008)]; R.append([(x, y, z) for x, y in c])
    m = len(R[0]); n = len(R); V = [(sg*x, y, z) for sg in (1, -1) for c in R for x, y, z in c]; G = {'hull': [], 'slate': []}
    for s, sg in enumerate((1, -1)):
        o = s*n*m
        for i in range(n-1):
            for jj in range(m-1): a = (o+i*m+jj, o+(i+1)*m+jj, o+(i+1)*m+jj+1, o+i*m+jj+1); G['hull' if jj < m-5 else 'slate'].append(a if sg > 0 else a[::-1])
    for jj in range(m-1): G['hull'].append((jj, jj+1, n*m+jj+1, n*m+jj)); e = (n-1)*m; G['hull'].append((n*m+e+jj, n*m+e+jj+1, e+jj+1, e+jj))
    for i in range(n-1): G['hull'].append((i*m, n*m+i*m, n*m+(i+1)*m, (i+1)*m))
    for k, g in G.items(): tidy(H, V, g, k)


def patch(F, sg, z0, z1, y0, y1, off, mat, rim=None, e=5):
    """A round-ended panel laid on her side, following it."""
    r = (y1-y0)/2; yc = (y0+y1)/2; n = 14; C = []
    for i in range(n+1):
        z = lerp(z0, z1, i/n); t = min(z-z0, z1-z); h = r*(1 if t >= r else math.sqrt(max(.0, 1-(1-t/r)**2))); h = max(h, r*.25); C.append([tuple(on(z, yc+h*v, sg, off).translation) for v in [lerp(-1, 1, k/e) for k in range(e+1)]])
    V = [v for c in C for v in c]; m = e+1; F.add(V, [(i*m+k, i*m+k+1, (i+1)*m+k+1, (i+1)*m+k)[::-sg] for i in range(n) for k in range(e)], mat)
    if rim: F.tube([c[0] for c in C]+[c[-1] for c in C[::-1]], .016, 5, rim, closed=True)


def side_(out):
    F = P('Hull_Fittings'); F.crease = 40; out.append(F)
    for sg in (1, -1):
        # the shutters over her four bow tubes, sunk in their recesses, a bar between the two
        for z0, z1, y0, y1 in ((26.15, 28.1, -.5, .06), (25.85, 27.45, -1.46, -.9)): patch(F, sg, z0, z1, y0, y1, .006, 'black', 'hull'); patch(F, sg, z0+.07, z1-.07, y0+.06, y1-.06, .012, 'hull'); [F.box(.12, .05, .05, *on(lerp(z0, z1, t), y1-.03, sg, .02).translation, .01, 'dark') for t in (.25, .7)]
        F.tube([tuple(on(z, -.7, sg, .01).translation) for z in run_(26.0, 27.5, .25)], .035, 7, 'hull')
        # the holes that drain her casing: a long row at its foot, short ones under its edge, her flood ports low down
        slots(F, sg, 23.4, 8.4, lambda z: lerp(YT(z), D_(z), .28)+.02, 28, .3, .1); slots(F, sg, -5.6, -11.6, lambda z: YT(z)+.16, 13, .3, .1); slots(F, sg, 7.6, -5.0, lambda z: 1.0 if z > 4.9 or z < .3 else .52, 22, .26, .09) if False else slots(F, sg, 7.6, 5.4, lambda z: YT(z)+.16, 5, .3, .1); slots(F, sg, -.2, -5.0, lambda z: YT(z)+.16, 10, .3, .1)
        slots(F, sg, 23.0, 19.6, lambda z: D_(z)-.34, 7, .2, .07); slots(F, sg, 16.6, 10.0, lambda z: D_(z)-.2, 14, .2, .07)
        for z0, n in ((9.0, 4), (1.6, 4), (-6.0, 4)):
            for k in range(n):
                with F.at(on(z0-k*.66, -3.3, sg)): F.box(.56, .22, .03, 0, 0, .008, .012, 'hull'); F.cube(.48, .03, .04, 0, -.1, .016, 'black')
        for z in (12.0, 10.2, 5.8, -2.2, -6.4, -9.2): patch(F, sg, z-.2, z+.2, .28 if z < 11 else .3, .44, .008, 'black', 'hull', 2)
        # her plating's seams and butts, the bar along her bilge, the oval pads abreast her after casing
        for v in (-.75, -2.45): F.tube([tuple(on(z, v, sg, .004).translation) for z in run_(22.5 if v < -1 else 24.0, -12.5 if v < -1 else -19.0, .95)], .011, 4, 'hull')
        for z in (24.0, 20.8, 15.2, 9.6, 3.8, -2.0, -7.8, -12.9, -17.6, -21.6): F.tube([tuple(on(z, v, sg, .004).translation) for v in run_(max(YB(z), K_(z))+.35, D_(z)-.2, .2)], .01, 4, 'hull')
        F.tube([tuple(on(z, -3.35, sg, .02).translation) for z in run_(9.6, -9.0, 1.0)], 1, mat='hull', sq=(.05, .16)) if False else None
        F.tube([tuple(on(-10.5, v, sg, .07).translation) for v in run_(-.3, .42, .12)], .11, 10, 'hull')
        for z in run_(13.6, -11.6, 2.1): F.box(.02, .2, 1.6, sg*.4, KB+.22, z, .006, 'hull')
        # draught marks' plates at bow and stern; the eyes and hand line for men in the water
        for z in (22.4, -16.2): [F.box(.03, .1, .16, *on(z, v, sg, .004).translation, .004, 'dark') for v in (-1.9, -1.5, -1.1, -.7, -.3) if v > YB(z)+.3]
        # her anchor, hove up into its recess
        if sg < 0:
            with F.at(on(24.8, .92, sg)): o = [(-.42, -.52), (.42, -.52), (.42, .44), (-.42, .44)]; F.front(o, .016, .006, mat='black'); F.tube([(a, b, .02) for a, b in o], .035, 6, 'hull', closed=True); F.box(.1, .66, .1, 0, .02, .07, .03, 'dark'); [F.beam((q*.06, -.34, .09), (q*.3, -.04, .11), .1, .07, 'dark') for q in (-1, 1)]; F.lathe([(.09, 0), (.09, .1), (.05, .12), (0, .12)], 0, .32, .04, 'z', 14, 'hull')
    F.tube([(0, K_(z)-.004, z+.01) for z in (28.6, 28.0, 27.0, 25.4)], .03, 7, 'hull')


def tail(out):
    """Her after end: her two screws in their brackets, a plane abaft each, the rudder on its fin, the wire that keeps a cable off them; her bow planes."""
    K = P('Keel'); K.crease = 38; out.append(K)
    for sg in (1, -1):
        x = 1.09; y = lambda z: lerp(-1.62, -2.0, (-18.4-z)/5.0); K.tube([(sg*x, y(-18.2), -18.2), (sg*x, y(-23.2), -23.2)], .085, 14, 'hull'); K.lathe([(.0, -1.2), (.09, -1.0), (.15, -.4), (.16, .5), (.13, .56)], sg*x, y(-20), -20.0, 'z', 18, 'hull') if False else None; K.tube([(sg*x, y(-22.6), -22.6), (sg*x, y(-23.2), -23.2)], .15, 16, 'hull'); K.tube([(sg*x, y(-18.4), -18.4), (sg*x, y(-19.6), -19.6)], .14, 14, 'hull')
        K.beam((sg*x, y(-22.9), -22.9), (sg*half(-22.6, -.9)*.8, -.85, -22.7), .09, .4, 'hull'); K.beam((sg*x, y(-22.9), -22.9), (sg*.1, -1.5, -22.5), .09, .4, 'hull')
        with K.at(T(0, -2.0, -25.15)): plane(K, sg, .06, 2.1, [(.5, -.62), (.5, -.62), (.42, -.66), (.12, -.5)], .15)
        K.tube([(sg*x, y(-23.2)-.02, -24.05), (sg*.9, -2.0, -24.7)], .05, 8, 'hull') if False else None
        # the fixed fin on her quarter that holds a wire off the screw below it
        with K.at(T(0, -.12, -22.4)): plane(K, sg, .95, 2.02, [(.75, -2.4), (.45, -1.5), (.2, -.75), (.05, -.5)], .11)
        # her bow planes, their boss on the casing's side
        z = 19.1; b = half(z, .8); K.lathe([(0, -.68), (.1, -.62), (.17, -.35), (.18, .35), (.1, .62), (0, .68)], sg*(b+.0), .8, z, 'z', 18, 'hull')
        with K.at(T(0, .8, z)): plane(K, sg, b-.05, 3.05, [(.75, -.5), (1.1, -1.15), (1.1, -1.15), (.55, -.62)], .17)
        K.tube([(sg*(b-.05), 1.15, z+.9), (sg*1.9, .95, z+1.0), (sg*2.5, .86, z+.95)], .035, 7, 'hull') if False else None
    # the fin before her rudder, the rudder's half round, the bar from her keel's heel to its foot
    y_ = lambda z: max(K_(z)+.12, -4); f = [(-23.9, y_(-23.9)), (-25.62, y_(-25.6)), (-25.62, -3.42), (-25.1, -3.42), (-24.7, -2.4)]; K.loft([[(sx, y, z) for z, y in f] for sx in (-.08, .08)], 'hull')
    yy = [-3.38, -3.2, -2.9, -2.55, -2.2, -1.85, -1.5, -1.2, -1.02]; rudder(K, [(y, -25.72) for y in yy], [(y, -26.0-1.42*math.sqrt(max(.12, 1-((y+2.2)/1.26)**2))) for y in yy], .16); K.lathe([(.07, -1.2), (.07, -.6)], 0, 0, -26.0, 'y', 12, 'hull'); K.tube([(0, KB+.16, -12.4), (0, -3.5, -25.2), (0, -3.5, -25.7)], .05, 8, 'hull')


def casing(out):
    """What is let into her casing and stands on it."""
    F = P('Casing_Fittings'); out.append(F); d = lambda x, z: D_(z)+.004
    for z in (12.7, 16.8, -7.0): round_hatch(F, 0, d(0, z), z)
    # plates let into it with their lifting rings, its seams, strips to hold a man's boot
    for x, z, w, l in ((0, 22.0, .8, 1.5), (0, 14.7, .9, 1.4), (.5, 9.6, .5, .8), (-.5, 7.0, .5, .8), (-.45, 11.2, .5, .7), (.42, -8.4, .5, .8), (0, -11.0, .6, .9), (0, 6.2, .7, .9)):
        F.box(w, .02, l, x, d(x, z)+.012, z, .008, 'slate', RX(-(D_(z+.4)-D_(z-.4))/.8)); F.tube([(x+a*w/2, d(x, z+b*l/2)+.02, z+b*l/2) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .01, 4, 'dark', closed=True); [F.tube([(x+e*w*.3, d(x, z)+.02, z-.07), (x+e*w*.3, d(x, z)+.05, z-.05), (x+e*w*.3, d(x, z)+.05, z+.05), (x+e*w*.3, d(x, z)+.02, z+.07)], .01, 4, 'dark') for e in (-1, 1)]
    for z in run_(26.2, 5.4, 1.3)+run_(-6.2, -12.4, 1.24): w = max(.05, half(z, D_(z)-.12)-.1); F.beam((-w, d(0, z)+.006, z), (w, d(0, z)+.006, z), .035, .014, 'dark')
    for sg in (1, -1):
        for a, b in ((25.6, 5.4), (-5.9, -12.0)): F.tube([(sg*(half(z, D_(z)-.12)-.13), D_(z)+.012, z) for z in run_(a, b, .7)], .012, 4, 'dark')
        for z in (23.2, 10.9, -9.2, -15.9):
            x = min(.62, DW(z)*.66) if z > CZ else .24; [F.lathe([(.1, 0), (.1, .03), (.07, .05), (.07, .24), (.105, .27), (.105, .32), (0, .335)], sg*x, (D_(z) if z > CZ else D_(z)-.04), z+e, 'y', 16, 'grey') for e in (-.22, .22)]; F.box(.26, .02, .74, sg*x, (D_(z) if z > CZ else D_(z)-.05)+.01, z, .008, 'grey')
        for z in (25.0, 20.9, 13.8, 8.2, -8.0, -10.4): x = DW(z)*.84; F.tube([(sg*x, d(x, z), z-.16), (sg*x, d(x, z)+.11, z-.12), (sg*x, d(x, z)+.11, z+.12), (sg*x, d(x, z), z+.16)], .024, 6, 'grey')
        # stanchions for a line along her casing
        zz = [24.4, 21.6, 18.2, 15.4, 12.0, 8.9, 6.4]; f = lambda z: (sg*(DW(z)-.08), D_(z), z); [F.tube([f(z), (f(z)[0], D_(z)+.8, z)], .016, 6, 'grey') for z in zz]; F.tube([(f(z)[0], D_(z)+.8, z) for z in zz], .008, 4, 'rail'); F.tube([(f(z)[0], D_(z)+.42, z) for z in zz], .008, 4, 'rail')
    z = 20.0; F.lathe([(.28, 0), (.28, .04), (.18, .08), (.14, .2), (.14, .34), (.2, .42), (.2, .5), (0, .52)], 0, d(0, z), z, 'y', 24, 'grey'); [F.beam((.14*math.sin(t), d(0, z)+.18, z+.14*math.cos(t)), (.15*math.sin(t), d(0, z)+.36, z+.15*math.cos(t)), .03, .02, 'grey') for t in [2*pi*k/8 for k in range(8)]]
    F.beam((0, 2.42, 24.6), (0, 2.74, 24.3), .07, .32, 'grey'); F.ring(.07, .02, 0, 2.74, 24.5, 'x', 14, 6, 'grey')
    # the hydrophone's cage on its post abaft her tower; the lead for a tow; the fin for her stern light
    z = -9.85; b = D_(z); F.lathe([(.1, 0), (.1, .04), (.06, .08), (.06, .34), (0, .34)], 0, b, z, 'y', 14, 'grey'); c = [(.42, -.42), (.42, .42), (-.42, .42), (-.42, -.42)]; F.tube([(x, b+.36, z+e) for x, e in c], .025, 6, 'grey', closed=True); [F.beam((x, b+.36, z+e), (0, b+1.38, z), .04, .04, 'grey') for x, e in c]; F.lathe([(.05, -.04), (.05, .06), (0, .08)], 0, b+1.38, z, 'y', 10, 'grey'); F.lathe([(.09, 0), (.12, .1), (.12, .4), (.09, .5), (0, .52)], 0, b+.36, z, 'y', 14, 'dark')
    F.side([(-28.55, D_(-28.55)-.03), (-27.75, D_(-27.75)-.03), (-27.75, D_(-27.8)+.5), (-28.05, D_(-28)+.5)], .07, 0, mat='grey'); F.lathe([(.06, 0), (.06, .05), (.045, .06), (.045, .15), (0, .17)], 0, D_(-28)+.5, -27.9, 'y', 12, 'glass')


OUT = [(1.12, .42), (1.42, .72), (1.78, 1.3), (1.98, 2.1), (2.02, 3.0), (1.95, 3.9), (1.72, 4.6), (1.4, 4.92)]
def bandstand(out):
    """The flared stand her gun's crew worked on: a skirt rolled out of her casing's sides to a deck wide enough to load from."""
    B = P('Bandstand'); B.crease = 30; out.append(B); lo = [(half(z, y)-.05, y, z) for z, y in ((.3, 1.42), (.75, 1.2), (1.35, .92), (2.1, .6), (3.0, .4), (3.8, .38), (4.35, .5), (4.95, 1.1))]; b = SK+.02
    for s in (1, -1):
        rows = []
        for t, u in ((0, 0), (.16, .3), (.4, .58), (.7, .82), (1, .955)): rows.append([(s*lerp(l[0], o[0], t), lerp(l[1], b, u), lerp(l[2], o[1], t)) for l, o in zip(lo, OUT)])
        rows.append([(s*o[0], b, o[1]) for o in OUT]); m = len(OUT); B.add([v for r in rows for v in r], [((i*m+j, (i+1)*m+j, (i+1)*m+j+1, i*m+j+1) if s < 0 else (i*m+j, i*m+j+1, (i+1)*m+j+1, (i+1)*m+j)) for i in range(5) for j in range(m-1)], 'grey')
        B.add([(s*lo[-1][0], lo[-1][1], lo[-1][2]), (s*OUT[-1][0], b, OUT[-1][1]), (s*.9, b, 4.95), (s*.9, 1.1, 4.95)], [(0, 1, 2, 3) if s > 0 else (3, 2, 1, 0)], 'grey'); B.tube([(s*x, b, z) for x, z in OUT], .03, 7, 'grey')
        for k in (2, 3, 4, 5): l, o = lo[k], OUT[k]; B.tube([(s*lerp(l[0], o[0], t)+s*.01, lerp(l[1], b, u), lerp(l[2], o[1], t)) for t, u in ((0, 0), (.16, .3), (.4, .58), (.7, .82), (1, .955))], .012, 4, 'grey')
        h = [(s*x*.97, z) for x, z in OUT]; rails(B, h, b, .92, 2, .1, (0, 3.0), every=.8); B.tube([(h[-1][0]*1.08, b+.92, h[-1][1]+.1), (h[-1][0]*1.03, b+.5, h[-1][1]+.22), (h[-1][0], b, h[-1][1]+.12)], .02, 7, 'grey')
        ready_box(B, s*1.45, b, 1.75, .42, .4, .3, s*.9); [B.beam((s*lerp(.62, 1.7, k/7), b+.012, 2.0), (s*lerp(.62, 1.7, k/7), b+.012, 4.3), .03, .016, 'dark') for k in range(8)]
    o = [(s*x, z) for s, l in ((1, OUT), (-1, OUT[::-1])) for x, z in l]; deck_plate(B, o, b, .03, 'slate', edge=False); B.lathe([(.68, 0), (.68, .03), (0, .03)], 0, b-.005, GZ, 'y', 32, 'grey')


# ---- her tower -------------------------------------------------------------------------------------------------------------------------------
TA = [(.07, -5.3), (.24, -5.1), (.46, -4.6), (.68, -3.85), (.84, -3.0), (.96, -2.0), (1.02, -1.1), (1.03, -.5)]
def ring_t(d=0.0, n=14):
    """The port half of her tower's outline from its after edge to its front, `d` metres outside it."""
    q = []
    for i, (x, z) in enumerate(TA): a = TA[max(0, i-1)]; b = TA[min(len(TA)-1, i+1)]; tx, tz = b[0]-a[0], b[1]-a[1]; l = math.hypot(tx, tz); q.append((max(.0, x+d*tz/l), z-d*tx/l))
    q = [(lerp(a[0], b[0], t), lerp(a[1], b[1], t)) for a, b in zip(q, q[1:]) for t in (0, .34, .67)]+[q[-1]]
    return q+[((1.03+d)*math.cos(t), -.5+(.94+d)*math.sin(t)) for t in [pi/2*i/n for i in range(1, n+1)]]
def full(h): return h+[(-x, z) for x, z in h[::-1] if x > 1e-6]
def head(z):
    if z < -4.0: return 3.5+.95*math.sqrt(max(0, 1-((-4.0-z)/1.36)**2))
    t = max(0, min(1, (z+1.95)/.7)); return lerp(4.45, TH, t*t*(3-2*t))


def tower(out):
    B = P('Bridge'); B.crease = 32; out.append(B); lp = lambda z: max(0, min(1, (z+1.6)/1.6))                      # how far forward: her front flares to throw the wind over the watch
    f = lambda v, z: .17*lp(z)*max(0, min(1, (v-3.7)/(TH-3.7)))**1.8; h0 = ring_t(); n = len(full(h0)); rows = []
    for k in range(9):
        t = k/8; r = []
        for i, (x, z) in enumerate(h0):
            v = lerp(D_(z)-.03, head(z), t); e = f(v, z); X, Z = ring_t(e)[i] if e > 0 else (x, z); r.append((X, v, Z))
        rows.append([(x, v, z) for x, v, z in r]+[(-x, v, z) for x, v, z in r[::-1] if x > 1e-6])
    B.add([v for r in rows for v in r], [(i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j)[::-1] for i in range(8) for j in range(n)], 'grey')
    # the inside of its screen, from the floor of her bridge up, its rolled head
    hi = ring_t(-.075); I = [[(x, BF-.02, z) for x, z in full(hi)], [(x, max(BF+.05, head(z)-.7), z) for x, z in full(hi)]]; q = []
    for i, (x, z) in enumerate(hi): e = f(head(z), h0[i][1]); X, Z = ring_t(e-.075)[i]; q.append((X, head(h0[i][1]), Z))
    I.append(q+[(-x, v, z) for x, v, z in q[::-1] if x > 1e-6]); m = len(I[0]); B.add([v for r in I for v in r], [(i*m+j, i*m+(j+1) % m, (i+1)*m+(j+1) % m, (i+1)*m+j) for i in range(2) for j in range(m)], 'grey')
    k = min(n, m); T_ = rows[-1]; B.add(T_+I[-1], [(j, (j+1) % n, n+(j+1) % m, n+j)[::-1] for j in range(k)], 'grey') if n == m else None; B.tube([tuple(v) for v in T_], .028, 7, 'grey', closed=True)
    deck_plate(B, full(hi), BF, .05, 'dark', edge=False); from_ = lambda x: min((z for a, z in hi if a >= abs(x)), default=-1.2)
    for i in range(-6, 7):
        x = i*.142; z0 = from_(abs(x)+.06)+.08; z1 = -.5+.86*math.sqrt(max(0, 1-(x/.98)**2))
        for a, b in ((z0, z1),) if abs(x-.42) > .5 else ((z0, -3.0), (-2.1, z1)): B.box(.1, .03, b-a, x, BF+.018, (a+b)/2, .006, 'wood') if b-a > .15 else None
    round_hatch(B, .42, BF, -2.55)
    # the shafts her periscopes slide in, a brace from one to the other, the forward one rising through the plot's housing
    for z, r in ((P1, .19), (P2, .19)): B.tube([(0, BF-.02, z), (0, 5.62, z)], r, 24, 'grey'); B.lathe([(r+.12, 0), (r+.12, .05), (r+.02, .14), (r, .14)], 0, BF, z, 'y', 26, 'grey'); B.lathe([(r+.05, 5.5), (r+.06, 5.52), (r+.06, 5.7), (r+.02, 5.76), (.1, 5.76), (0, 5.76)], 0, 0, z, 'y', 26, 'grey'); [B.lathe([(r+.03, -.04), (r+.03, .04)], 0, v, z, 'y', 24, 'grey') for v in (4.2, 4.9)]; B.rungs(0, BF+.4, 5.4, z-r, 'z-', .28, .3, .06) if z == P2 else None
    B.box(.34, .07, P1-P2, 0, 5.66, (P1+P2)/2, .02, 'grey'); B.box(.06, .16, P1-P2-.3, 0, 5.56, (P1+P2)/2, .01, 'grey')
    # what stood round her watch: the compass and its hood, the sight for her torpedoes, voice pipes, a chart shelf, a Lewis's pedestal
    B.lathe([(.15, 0), (.15, .05), (.09, .1), (.075, .85), (.14, .92), (.14, 1.02), (0, 1.06)], 0, BF, -.3, 'y', 20, 'grey'); B.box(.42, .1, .12, 0, BF+1.1, -.3, .03, 'dark'); [B.lathe([(.045, 0), (.045, .22), (.032, .24), (.032, .3), (0, .3)], q*.09, BF+1.18, -.42, 'z', 12, 'dark') for q in (-1, 1)]; B.ring(.17, .013, 0, BF+.95, -.3, 'y', 20, 5, 'brass')
    B.lathe([(.12, 0), (.12, .6), (.16, .68), (.16, .8), (.1, .86), (0, .87)], -.48, BF, -.45, 'y', 18, 'grey'); B.lathe([(.1, 0), (0, .02)], -.48, BF+.87, -.45, 'y', 14, 'glass'); [B.tube([(x, BF, z), (x, BF+.8, z), (x*.95, BF+.92, z-.09), (x*.95, BF+.95, z-.16)], .03, 7, 'brass') for x, z in ((.5, -.25), (.62, -.45))]
    B.lathe([(.12, 0), (.12, .04), (.05, .08), (.045, .95), (.08, .98), (.08, 1.05), (0, 1.05)], 0, BF, -4.35, 'y', 16, 'grey')
    for q in (1, -1):
        B.box(.12, .26, .5, q*.86, BF+.5, -1.7, .03, 'grey'); B.box(.1, .2, .24, q*.84, BF+.52, -2.4, .025, 'dark'); B.tube([(q*.93, BF+.95, -.7), (q*.86, BF+.95, -.75), (q*.8, BF+.95, -2.6), (q*.82, BF+.95, -2.7)], .016, 6, 'dark'); B.box(.34, .04, .5, q*.66, BF+.55, -3.0, .012, 'grey')
        # outside: rungs up her front, two hand rails, her steaming lights in their boxes, buoys, doors to the casing under the bridge
        a, z = 1.03, -.22; B.push(T(q*(a*math.cos(.3)), 0, -.5+.94*math.sin(.3)) @ RY(q*(pi/2-.32))); B.rungs(0, SK+.35, 4.5, 0, 'z+', .34, .33, .09); B.pop()
        H = [(x, z) for x, z in ring_t(.05) if -4.75 < z < -.5]
        for v in (2.33, 3.17): B.tube([(q*x, v, z) for x, z in H], .022, 7, 'grey'); [B.rod((q*x, v, z), (q*(x-.06), v, z), .014, 5, 'grey') for x, z in H[::4]]
        x, z = 1.03, -1.35; B.box(.2, .04, .4, q*(x+.1), 3.62, z, .012, 'grey'); B.box(.17, .22, .05, q*(x+.08), 3.74, z-.17, .012, 'grey'); B.lathe([(.07, 0), (.07, .13), (.05, .17), (0, .18)], q*(x+.09), 3.64, z, 'y', 14, 'glass'); [B.lathe([(.08, 0), (.08, .02)], q*(x+.09), 3.64+e, z, 'y', 14, 'grey') for e in (0, .12)]
        B.push(T(q*.98, 3.9, -2.35) @ RY(q*(pi/2+.1))); B.tube([(.16*math.sin(t), .22*math.cos(t)-.02, .05) for t in [lerp(-2.6, 2.6, k/16) for k in range(17)]], .055, 8, 'canvas'); B.beam((-.2, .05, .02), (.2, .05, .02), .03, .03, 'dark'); B.pop()
        B.push(T(q*.9, 0, -2.55) @ RY(q*(pi/2+.115))); B.door(0, TB+.12, .01, 'z+', .52, 1.25); B.pop()
        for zz in (-4.4, -3.7, -1.5, -.9): i = min(range(len(h0)), key=lambda j: abs(h0[j][1]-zz)); x, z = h0[i]; B.push(T(q*(x+.004), TB+.2, z) @ RY(q*(pi/2+(.28 if zz < -3 else .06)))); B.box(.34, .13, .02, 0, 0, .0, .004, 'black'); B.pop()
        B.tube([(q*x*1.012, TB+.02, z) for x, z in h0], .03, 6, 'grey')
        for zz in (-3.0, -1.2): i = min(range(len(h0)), key=lambda j: abs(h0[j][1]-zz)); x, z = h0[i]; B.tube([(q*(x+.006), v, z) for v in run_(TB+.05, head(z)-.05, .4)], .009, 4, 'grey')
        for v in (2.75, 3.3): B.tube([(q*(x+.004), v, z) for x, z in h0], .009, 4, 'grey')
    # her siren on the front of it; the loop and rod of her wireless and her radar's small frame on the after end
    B.push(T(.36, 4.12, .42)); B.lathe([(.07, -.05), (.05, .1), (.12, .22), (.11, .22), (.03, .1), (0, .1)], 0, 0, 0, 'z', 16, 'brass'); B.pop(); B.push(T(-.36, 4.1, .4)); B.lathe([(.1, -.05), (.1, .1), (.08, .13), (0, .08)], 0, 0, 0, 'z', 18, 'grey'); B.lathe([(.07, 0), (0, .01)], 0, 0, .1, 'z', 14, 'glass'); B.pop()
    z = -4.75; B.lathe([(.07, BF), (.07, 4.35), (.04, 4.4), (.035, 5.9), (0, 5.92)], 0, 0, z, 'y', 14, 'grey'); [B.rod((-.42*k, v, z), (.42*k, v, z), .016, 5, 'grey') for v, k in ((5.25, 1.0), (5.7, .75))]; [B.rod((e, v-.13, z), (e, v+.13, z), .012, 4, 'grey') for v in (5.25, 5.7) for e in (-.3, 0, .3)]; B.tube([(.26, BF, -4.0), (.26, 6.1, -3.98)], .025, 8, 'grey')


def wires(out):
    """Her jumping wires, her aerials too: stem to stern over her tower on two struts."""
    w = P('Rigging'); out.append(w)
    def span(a, b, sag, eggs):
        A_, B_ = Vector(a), Vector(b); f = lambda t: A_+(B_-A_)*t-Vector((0, 4*sag*t*(1-t), 0)); w.tube([f(i/10) for i in range(11)], .011, 4, 'rail'); [w.lathe([(0, -.07), (.045, -.05), (.05, 0), (.045, .05), (0, .07)], *f(t), 'z', 9, 'dark') for t in eggs]
    a, b = 8.5, -13.9; w.tube([(0, D_(8.7), 8.7), (0, 4.55, a)], .025, 7, 'grey'); w.tube([(0, D_(-13.4)-.03, -13.4), (0, 3.25, b)], .025, 7, 'grey'); [w.lathe([(.05, -.04), (.05, .05), (0, .07)], 0, v, z, 'y', 10, 'grey') for v, z in ((4.55, a), (3.25, b))]
    for q in (1, -1): w.rod((q*.75, D_(8.7), 8.7), (0, 4.45, a), .008, 4, 'rail'); span((q*.17, 5.66, P1+.1), (0, 4.58, a), .06, (.08, .11)); span((q*.17, 5.66, P2-.1), (0, 3.28, b), .06, (.08, .11))
    span((0, 4.58, a), (0, 2.76, 24.35), .1, (.93, .95)); span((0, 3.28, b), (0, D_(-28)+.46, -27.8), .1, (.93, .95))
