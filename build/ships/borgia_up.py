"""Steel Currents: Naval Battles. The Cesare Borgia's upperworks, laid out over the owner's five pictures of her (2 Jan 2027). Each picture's camera was worked out
from her masts, guns and ends; what stands where, and how high, was then read through two or more of them at once. Her tower is a round-fronted tube with a skirt of
raked windows round its foot, an open gallery under an overhanging drum of square windows, a round plate either side for a hooded sight, and a cone that carries her
director; two funnels under raked black hoods, lamps on drums before the one and abaft the other, a director on a column either side between; aft a pole mast, a round
tower for her second director, two more hooded sights on wings that end in legs. Plain plate, as the owner asked. x port, y up, z ahead; outlines run
anticlockwise from above."""
import math
from math import pi
from common import *
from regia import *
from decks import *
from usn_cruiser import pole as pole_
U = Q = ME = FM = FC = L = None
def hers(**k): globals().update(k)

R1, R2, GA = 9.35, 7.5, 11.14                                                       # her long house's roof, her after house's, the light guns' gallery between her funnels
SK, SI, HD, RM, UD, FLR, TOP = 13.35, 14.5, 15.3, 18.6, 19.43, 21.95, 22.75             # her tower going up: the skirt's floor, the windows' sill and head, the gallery's rim, the upper drum's foot, its roof, its rim
TC = 21.5                                                                          # the middle of her cone and her director
F1, F2 = 8.97, -7.9                                                                # her funnels
AT = -31.6                                                                         # her after tower
LAMPS = [('sl_eu120', s*3.5, 15.2, 11.4, s) for s in (1, -1)]+[('sl_eu120', s*3.5, 15.2, -9.45, s) for s in (1, -1)]
S75 = [(5.6, 24.2, 0), (6.85, 18.4, 0), (8.65, 12.4, 0), (8.65, 6.4, pi), (6.85, .6, pi), (5.6, -5.5, pi)]
P75 = [(7.2, None, 32.7, 1.45), (4.0, 9.24, -13.0, 1.7), (7.9, None, -29.4, 1.7), (6.7, None, -37.2, 1.7)]
A37 = [(6.35, None, 59.8, .8), (3.95, R1+.02, 28.9, 1.5), (4.1, R1+.02, 15.0, 1.5), (5.0, GA+.02, 9.9, 1.5), (3.9, GA+.02, -.25, 1.5), (3.95, R2+.04, -33.2, 1.6), (6.6, None, -65.3, 2.35)]
TUBES = (9.45, -12.45)


# ---- the few shapes she is put together from -------------------------------------------------------------------------------------------------------------------------
def area(o): return sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(o, o[1:]+o[:1]))
def ccw(o): return list(o) if area(o) > 0 else list(o)[::-1]
def sym(o): return ccw(list(o)+[(-x, z) for x, z in reversed(o) if abs(x) > 1e-6])                                        # an outline from its port half
def cir(x, z, r, a0=0.0, a1=2*pi, n=40): full = abs(a1-a0-2*pi) < 1e-6; return [(x+r*math.cos(a), z+r*math.sin(a)) for a in [lerp(a0, a1, i/n) for i in range(n if full else n+1)]]      # from her port beam round by ahead
def dee(w, zc, rf, zb, ra, n=40, m=10):
    "a round front on straight sides, its back rounded too"
    f = [(w*math.cos(a), zc+rf*math.sin(a)) for a in [pi*i/n for i in range(n+1)]]; b = [(w*math.cos(a), zb+ra*math.sin(a)) for a in [pi+pi*i/m for i in range(m+1)]]; return f+(b if zb < zc-1e-6 else b[1:-1])
def skin(A, rows, mat='grey', closed=True):
    "plate over outlines of one count, one above another"
    n = len(rows[0]); V = [p for r in rows for p in r]; m = n if closed else n-1; A.add(V, [(i*n+j, (i+1)*n+j, (i+1)*n+(j+1) % n, i*n+(j+1) % n) for i in range(len(rows)-1) for j in range(m)], mat)
at = lambda o, y: [(x, y, z) for x, z in o]
def block(A, o, y0, y1, top='deck', mat='grey'):
    o = ccw(o); skin(A, [at(o, y0), at(o, y1)], mat)
    if top: A.prism(o, y1-.02, y1+.001, top, bottom=False)
def plate(A, o, y, t=.14, mat='deck', r=.03):
    "a deck standing out: its edge, its dark top, pale below"
    o = ccw(o); A.prism(o, y-t, y, 'grey', top=False); A.prism(o, y-.01, y+.001, mat, bottom=False); A.tube(at(o, y-.02), r, 5, 'grey', closed=True)
def rail(A, pts, y, h=.95, wires=2, every=1.3, closed=False, r=.02):
    "a rail along a run of points: bars that follow every bend, a post at even steps whatever the run is made of"
    p = [Vector((x, y(x, z) if callable(y) else y, z)) for x, z in pts]; p = p+p[:1] if closed else p; l = [0]
    for a, b in zip(p, p[1:]): l.append(l[-1]+(b-a).length)
    for k in range(wires+1): A.tube([(a.x, a.y+h*(1-k/(wires+.6)), a.z) for a in p], .021 if k == 0 else .014, 4, 'rail')
    n = max(1, round(l[-1]/every))
    for k in range(n+(not closed)):
        d = l[-1]*k/n; i = next(i for i in range(len(l)-1) if d <= l[i+1]+1e-6); a = p[i]+(p[i+1]-p[i])*((d-l[i])/max(1e-6, l[i+1]-l[i])); A.rod((a.x, a.y-.02, a.z), (a.x, a.y+h, a.z), r, 4, 'rail')
def both(o): return [(s, o if s > 0 else [(-x, z) for x, z in reversed(o)]) for s in (1, -1)]
def breast(A, pts, y0, y1, lip='dark', t=.07):
    "a bridge's breast-high plate with its dark coping"
    A.wall(pts, y0, y1, t); A.tube(at(pts, y1), .055, 6, lip)
def net(A, x, z, yaw, y, w=.55, h=1.35):
    "a boiler room's air grating: a dark opening crossed by laths"
    with A.at(T(x, y, z) @ RY(yaw)):
        A.cube(w, h, .03, 0, 0, .004, 'black'); A.tube([(-w/2, -h/2, .03), (w/2, -h/2, .03), (w/2, h/2, .03), (-w/2, h/2, .03)], .022, 4, 'grey', closed=True); k = 4; d = w/2
        for s in (1, -1):
            for i in range(int(h/d)+2):
                y0 = -h/2-w+d*i; a, b = (-w/2, y0), (w/2, y0+w); u0, u1 = max(0, (-h/2-y0)/w), min(1, (h/2-y0)/w)
                if u1-u0 > .05: A.rod((s*lerp(a[0], b[0], u0), lerp(a[1], b[1], u0), .03), (s*lerp(a[0], b[0], u1), lerp(a[1], b[1], u1), .03), .016, 3, 'grey')
def eye(A, x, y, z, yaw, r=.16): A.push(T(x, y, z) @ RY(yaw)); A.port(0, 0, 0, 'z+', r); A.pop()
def drumwarp(A, x, z, yaw=0.0, r=.5, w=1.15, y=None):
    "a hawser on its reel: pale disc ends with lightening holes, yellow rope between"
    with A.at(T(x, U(x, z) if y is None else y, z) @ RY(yaw)):
        A.cyl(r*.86, w, 0, r+.14, 0, 'x', 24, .0, 'canvas'); [A.ring(r*.87, .025, -w/2+w*(k+.5)/9, r+.14, 0, 'x', 20, 4, 'canvas') for k in range(9)]
        for q in (-1, 1):
            A.cyl(r, .05, q*w/2, r+.14, 0, 'x', 28, .01, 'grey'); [A.cyl(r*.17, .02, q*(w/2+.03), r+.14+r*.58*math.sin(a), r*.58*math.cos(a), 'x', 10, 0, 'dark') for a in [2*pi*k/5+.3 for k in range(5)]]; A.cyl(.07, .1, q*(w/2+.06), r+.14, 0, 'x', 10, .01, 'grey')
            for e in (-1, 1): A.beam((q*(w/2+.06), 0, e*r*.8), (q*(w/2+.06), r+.14, 0), .06, .05, 'grey')
def bag(A, x, y, z, r=.43, h=1.5):
    "a ready-use powder bag's tall drum under yellow canvas, its loop on top"
    A.lathe([(r*.8, 0), (r, .1), (r*1.02, h*.3), (r*.97, h*.33), (r*1.02, h*.36), (r*1.02, h*.66), (r*.97, h*.69), (r, h*.72), (r*.92, h*.9), (r*.5, h), (0, h+.03)], x, y, z, 'y', 20, 'wood'); A.ring(.13, .028, x, y+h+.12, z, 'z', 12, 5, 'wood')
def floatring(A, m, w=1.5, l=2.5, r=.2):
    "a life float: an oblong ring laced with line, its grating inside"
    with A.at(m):
        o = [(x, z) for x, z in rr(w/2-r, l/2-r, .55)]; A.tube([(x, 0, z) for x, z in o], r, 9, 'white', closed=True); A.prism(ccw([(x*.86, z*.9) for x, z in o]), -.05, .0, 'wood'); [A.ring(r+.012, .018, *(lambda p: (p[0], 0, p[1]))(o[i]), 'x' if abs(o[i][0]) < w/2-r-.3 else 'z', 10, 3, 'canvas') for i in range(0, len(o), 3)]
def rr(a, b, r, n=6): return [(cx+r*math.cos(t), cz+r*math.sin(t)) for cx, cz, t0 in ((a-r, b-r, 0), (r-a, b-r, pi/2), (r-a, r-b, pi), (a-r, r-b, 1.5*pi)) for t in [t0+pi/2*i/n for i in range(n+1)]]
def rafts(A, x, y, z, yaw=0.0, n=3):
    for k in range(n): floatring(A, T(x, y+.22+.4*k, z) @ RY(yaw), 2.0, 2.9, .2)
    with A.at(T(x, y, z) @ RY(yaw)): [A.tube([(q*1.05, 0, e), (q*1.05, .42*n, e), (0, .42*n+.06, e)], .025, 4, 'grey') for q in (-1, 1) for e in (-.7, .7)]
def chest(A, x, y, z, yaw, n=3):
    "a row of ready-use lockers"
    with A.at(T(x, y, z) @ RY(yaw)): [A.box(.62, .5, .6, (k-(n-1)/2)*.66, .27, 0, .04, 'grey') for k in range(n)]
def rungs_(A, x, y0, y1, z, yaw): A.push(T(x, 0, z) @ RY(yaw)); A.rungs(0, y0, y1, 0, 'z+', .4, .33, .12); A.pop()
def sight(A, x, y, z, yaw, h=1.0): A.push(T(x, y, z) @ RY(yaw)); A.lathe([(.14, 0), (.14, .04), (.06, .1), (.06, h-.2), (0, h-.2)], ax='y', seg=10, mat='dark'); A.box(.36, .22, .3, 0, h-.05, 0, .03, 'dark'); [A.cyl(.05, .16, q*.1, h, .2, 'z', 8, .01, 'dark') for q in (-1, 1)]; A.lathe([(.04, 0), (0, .05)], .16, h, .16, 'z', 8, 'brass'); A.pop()


def pole(A, a, b, r): pole_(A, a, b, (lambda y: r))

# ---- what her guns stand on -----------------------------------------------------------------------------------------------------------------------------------------------
TT = [(49.1, 7.38), (35.8, 10.27), (-42.55, 7.99), (-54.2, 5.75)]
def barbettes(out):
    A = P('Barbettes'); out.append(A); r = 3.06
    for i, (z, v) in enumerate(TT):
        y0 = (FC if i < 2 else FM)(z)-.3; A.lathe([(r, y0), (r, v-.03), (r-.13, v), (r-.14, v-.1)], 0, 0, z, 'y', 72, 'grey'); A.lathe([(r-.14, v-.1), (0, v-.1)], 0, 0, z, 'y', 72, 'deck'); A.ring(r+.01, .035, 0, v-.06, z, 'y', 72, 5, 'grey')
        if i in (1, 2):
            f = 1 if i == 1 else -1
            for s in (1, -1): A.push(T(0, 0, z) @ RY(s*(1.25 if f > 0 else pi-1.25))); A.rungs(0, y0+.5, v-.05, r, 'z+', .38, .33, .12); A.pop()


def sponsons(out):
    "where her upper deck stands out over her side for the 75 mm, and where it goes on inboard over the lower one abaft her break"
    A = P('Sponsons'); out.append(A); y0, y1 = 4.6, 7.06
    for s in (1, -1):
        o = [(9.2, 14.9), (10.2, 14.65), (10.7, 14.15), (11.05, 13.4), (11.2, 12.4), (11.2, 6.4), (11.05, 5.4), (10.7, 4.65), (10.2, 4.2), (9.0, 4.2)]; q = ccw([(s*x, z) for x, z in o]); block(A, q, y0, y1); A.prism(q, y0-.01, y0, 'grey', top=False)
        # the bastions: No.5's, and No.6's set further in
        b5 = [(3.0, 4.6), (9.38, 4.6)]+[(6.85+2.53*math.cos(a), .6+2.53*math.sin(a)) for a in [-.35*pi*i/14 for i in range(15)]]+[(3.0, -1.9)]; b6 = [(3.0, -1.2), (8.07, -1.2)]+[(5.6+2.47*math.cos(a), -5.5+2.47*math.sin(a)) for a in [-.5*pi*i/16 for i in range(17)]]+[(3.0, -7.97)]
        for o, v in ((b5, 7.05), (b6, 7.035)): block(A, [(s*x, z) for x, z in o], 4.5, v); A.tube([(s*x, 7.05, z) for x, z in o[1:-1]], .04, 5, 'grey')
        rail(A, [(s*x, z) for x, z in ((10.15, 14.75), (10.9, 13.45), (11.08, 12.4), (11.08, 6.4), (10.9, 5.4), (10.6, 4.7), (9.45, 4.3))], 7.07); rail(A, [(s*x, z) for x, z in b5[2:-1]], 7.07); rail(A, [(s*x, z) for x, z in b6[2:-1]], 7.07)
        for i, (x, z, a) in enumerate(S75):
            b = (U(x, z) if z > L.zb else 7.05)-.03; A.lathe([(2.08, b), (2.08, b+.5), (2.22, b+.53), (2.22, b+.92), (2.16, b+.95), (1.7, b+1.0), (0, b+1.0)], s*x, 0, z, 'y', 52, 'grey'); A.lathe([(2.14, b+.953), (1.72, b+1.003)], s*x, 0, z, 'y', 52, 'deck')
            for d in (.9, 1.7, 2.6, -1.0, -2.0): A.lathe([(.16, 0), (.16, .07), (0, .08)], s*x+1.94*math.sin(a+d), b+.97, z+1.94*math.cos(a+d), 'y', 12, 'white')
            A.push(T(s*x, 0, z) @ RY(s*(1.9 if i < 3 else 1.3))); A.rungs(0, b+.1, b+1.0, 2.22, 'z+', .5, .27, .18); [A.tube([(e, b, 2.42), (e, b+1.5, 2.4), (e, b+1.52, 2.1)], .024, 5, 'rail') for e in (-.32, .32)]; A.pop()
        A.push(T(s*10.02, 5.35, 1.35) @ RY(s*pi/2)); [A.cyl(.1, 2.2, 0, e, .14, 'x', 10, .01, 'dark') for e in (0, .24, .6, .84)]; [A.cube(.06, 1.1, .12, k, .42, .1, 'grey') for k in (-.95, 0, .95)]; A.pop()


# ---- her houses --------------------------------------------------------------------------------------------------------------------------------------------------------------
H1 = [(2.2, 35.6), (3.75, 35.5), (3.75, 31.1), (4.3, 30.7), (5.2, 30.15), (5.68, 29.2), (5.6, 28.2), (5.05, 27.4), (4.2, 26.9), (3.4, 26.2), (3.1, 25.3), (3.1, 23.0), (3.6, 21.8), (4.25, 21.2), (4.3, 17.0), (5.0, 16.5), (5.75, 15.7), (5.8, 14.5), (5.25, 13.5), (4.5, 13.1), (4.5, 4.0), (4.5, -1.7), (3.7, -2.3), (3.1, -3.6), (3.0, -5.5), (3.2, -7.4), (3.75, -8.3), (3.75, -15.6)]
H2 = [(3.74, -15.5), (3.74, -36.0), (3.74, -42.4)]
def smooth_(o, k=3):
    "the corners of a run eased"
    for _ in range(k-1):
        r = [o[0]]
        for a, b in zip(o, o[1:]):
            if math.dist(a, b) < 2.2: r += [(lerp(a[0], b[0], .25), lerp(a[1], b[1], .25)), (lerp(a[0], b[0], .75), lerp(a[1], b[1], .75))]
            else: r += [(lerp(a[0], b[0], .5/math.dist(a, b)), lerp(a[1], b[1], .5/math.dist(a, b))), (lerp(b[0], a[0], .5/math.dist(a, b)), lerp(b[1], a[1], .5/math.dist(a, b)))]
        o = r+[o[-1]]
    return o
def houses(out):
    A = P('Deckhouse'); out.append(A); W = smooth_(H1, 3)
    block(A, sym(W), 4.6, R1); block(A, sym(H2), 4.6, R2); [A.tube([(s*x, R1, z) for x, z in W], .045, 5, 'grey') for s in (1, -1)]; A.tube([(3.75, R2, -15.6), (3.75, R2, -42.4)], .04, 5, 'grey'); A.tube([(-3.75, R2, -15.6), (-3.75, R2, -42.4)], .04, 5, 'grey')
    rail(A, [(x, z) for x, z in W if z > 15.9], R1+.01); rail(A, [(-x, z) for x, z in W if z > 15.9], R1+.01); [rail(A, [(s*x, z) for x, z in W if -6.2 < z < 15.9], R1+.01) for s in (1, -1)]
    [rail(A, [(s*3.68, a), (s*3.68, b)], R2+.01) for s in (1, -1) for a, b in ((-16.0, -25.2), (-27.4, -31.8), (-37.3, -40.2))]; rail(A, [(-3.7, -15.5), (-2.2, -15.5)], R1); rail(A, [(2.2, -15.5), (3.7, -15.5)], R1)
    for s in (1, -1):
        for z in (20.6, 19.8, 19.0, 11.3, 10.45, 9.6, -.9, -1.75, -2.6, 3.0, 2.2): net(A, s*4.62, z, s*pi/2, 8.2)
        for z in (-9.4, -10.25, -11.1, -21.0, -21.85, -22.7, -28.6, -29.4, -30.2): net(A, s*3.77, z, s*pi/2, 6.25 if z < -15 else 7.0)
        for z, y in ((13.0, 8.4), (7.4, 8.4), (1.0, 8.4)): eye(A, s*4.62 if z < 12.6 else s*5.3, y, z, s*(pi/2 if z < 12.6 else 1.9), .17)
        for z in (-8.2, -13.9, -17.6, -19.0, -25.8, -33.2, -39.4): eye(A, s*3.76, 6.5, z, s*pi/2, .17)
        for z in (-36.9, -24.2): A.push(T(s*3.75, 4.9, z) @ RY(s*pi/2)); A.door(0, 0, 0, 'z+', .68, 1.6); A.pop()
        for z in (8.5, 5.9): A.push(T(s*4.6, 7.1, z) @ RY(s*pi/2)); A.door(0, 0, 0, 'z+', .68, 1.6); A.pop()
        for z, y in ((12.0, 8.7), (-3.2, 8.7), (-26.6, 6.6)): A.box(.1, .42, .5, s*(4.64 if z > -6 else 3.8), y, z, .02, 'white'); A.cube(.02, .2, .06, s*(4.7 if z > -6 else 3.86), y, z, 'red'); A.cube(.02, .06, .2, s*(4.7 if z > -6 else 3.86), y, z, 'red')
        rungs_(A, s*4.62, 7.3, R1+.1, 21.5, s*pi/2); rungs_(A, s*3.76, 5.1, R2, -19.9, s*pi/2)
        A.stairs((s*5.15, 7.08, 9.0), (s*5.15, R1, 12.1), .62)
        A.stairs((s*4.3, FM(-38)+.02, -37.1), (s*4.3, R2, -35.7), .62); A.stairs((s*6.3, FM(-10)+.02, -9.6), (s*6.1, 7.04, -8.15), .6)
        for z in (-38.6, -39.9): [A.cyl(.1, 1.15, s*3.86, 5.4+.26*k, z, 'z', 10, .01, 'dark') for k in range(3)]; [A.cube(.1, .8, .07, s*3.84, 5.66, z+e, 'grey') for e in (-.45, .45)]
        # the round stages her light guns have on the house's edge, aft
        x, z = 3.95, -33.2; plate(A, cir(s*x, z, 1.72), R2+.02, .3); rail(A, [(s*(x+1.65*math.sin(a)), z+1.65*math.cos(a)) for a in [lerp(-.05, pi+.05, i/16) for i in range(17)]], R2+.03); [A.beam((s*3.7, 6.3, z+e), (s*5.0, R2-.25, z+e), .1, .12, 'grey') for e in (-.7, .7)]
        x, z = 3.9, -13.0; plate(A, cir(s*x, z, 2.68), 9.2, .42); q = [(s*(x+2.6*math.sin(a)), z+2.6*math.cos(a)) for a in [lerp(-.15, pi+.15, i/22) for i in range(23)]]; rail(A, q, 9.21); A.lathe([(.18, 4.8), (.18, 9.0)], s*5.6, 0, z-.2, 'y', 14, 'grey')
        for i in (5, 6, 7, 8, 9, 10, 12, 13, 14, 15, 17, 18): a, b = q[i]; A.push(T(a, 9.72, b) @ RY(math.atan2(a-s*x, b-z))); [A.box(.13, .62, .16, e, 0, -.02, .02, 'canvas') for e in (-.15, .02, .18)]; A.pop()
        bag(A, s*5.25, 4.9, -14.3); bag(A, s*5.25, 4.9, -15.35); bag(A, s*4.15, FM(-41), -40.35); bag(A, s*4.15, FM(-41), -41.25); bag(A, s*6.5, 7.06, 14.6)
        bag(A, s*6.45, 7.06, 2.9); chest(A, s*3.3, R1, 24.9-7.0, s*pi/2); A.box(.5, .5, .75, s*3.4, R1+.27, 26.95, .04, 'grey', RY(s*.9))
        rafts(A, 0, R1, 26.25, pi/2) if s > 0 else None; [A.box(.36, .5, .42, s*.19, R1+.27, 28.65+.46*k, .03, 'grey') for k in (-1, 0, 1)]
    # the higher block behind her tower, her masts' foot on it
    block(A, [(2.55, 20.2), (-2.55, 20.2), (-2.55, 12.5), (2.55, 12.5)], R1-.1, 11.56); rail(A, [(2.5, 17.6), (2.5, 12.6)], 11.57); rail(A, [(-2.5, 17.6), (-2.5, 12.6)], 11.57)
    for s in (1, -1): eye(A, s*2.56, 10.7, 17.4, s*pi/2, .17); rungs_(A, s*2.56, R1+.2, 11.6, 13.9, s*pi/2); A.push(T(s*2.56, R1+.1, 16.1) @ RY(s*pi/2)); A.door(0, 0, 0, 'z+', .66, 1.55); A.pop()


# ---- her tower ---------------------------------------------------------------------------------------------------------------------------------------------------------------
def pane(A, p0, p1, q1, q0, d=.05):
    "a window let into plate, by its foot's two corners and its head's"
    a, b, c, e = map(Vector, (p0, p1, q1, q0)); n = (b-a).cross(e-a).normalized(); n = n if n.dot(Vector((a.x, 0, a.z-TC))) > 0 else -n
    A.add([tuple(v+n*.012) for v in (a, b, c, e)], [(0, 1, 2, 3) if (b-a).cross(e-a).dot(n) > 0 else (3, 2, 1, 0)], 'dark'); A.tube([tuple(v+n*.03) for v in (a, b, c, e)], .035, 5, 'grey', closed=True)
ang = lambda o, z0: [(x, z) for x, z in o if z > z0]
def tower_low(out):
    A = P('Tower_Foot'); out.append(A); A.crease = 30;
    block(A, dee(2.98, 21.15, 2.95, 19.5, 1.3), 7.0, SK-.05, None); [A.tube(at(dee(2.99, 21.15, 2.96, 19.5, 1.3), y), .02, 4, 'grey', closed=True) for y in (10.6, 12.0)]
    for s in (1, -1):
        for k in range(3): a = s*(.55+.13*k); eye(A, 2.98*math.sin(a), 10.3, 21.15+2.95*math.cos(a), a, .1)
        a = s*.3; A.push(T(2.98*math.sin(a), 10.3, 21.15+2.95*math.cos(a)) @ RY(a)); A.box(.5, .36, .2, 0, 0, .1, .04, 'canvas'); A.pop()
    B = P('Bridge'); out.append(B); B.crease = 30; n = 40; zc, zf = 22.0, 23.05; a0 = math.asin((zf-zc)/4.12)
    arc = lambda r, k=n, a1=a0: [(r*math.cos(a), zc+r*math.sin(a)) for a in [lerp(a1, pi-a1, i/k) for i in range(k+1)]]
    core = dee(3.3, 21.85, 3.25, 19.4, 1.5); lo, mid, hd = arc(4.12), arc(4.12), arc(3.78, n, math.asin((zf-zc)/3.78))
    walk = [(4.1, zf-.02)]+[(4.2, 21.9), (4.1, 20.7), (3.75, 19.5), (3.1, 18.5), (2.2, 17.75), (1.1, 17.35), (0, 17.25)]; w = smooth_(walk, 3)
    # the skirt: an upright apron, raked windows over it, its floor carried on aft as an open walk
    under = lo+[(-x, z) for x, z in w][1:-1]+w[::-1][:-1]; B.prism(ccw(under), SK-.1, SK, 'grey', top=False); B.prism(ccw(under), SK-.01, SK+.001, 'deck', bottom=False); B.tube(at(ccw(under), SK-.03), .06, 6, 'grey', closed=True)
    skin(B, [at(lo, SK-.1), at(mid, SI)], 'grey', False); skin(B, [[(x*.985, y, zc+(z-zc)*.985) for x, y, z in at(mid, SI)], [(x*.985, y, zc+(z-zc)*.985) for x, y, z in at(lo, SK)]], 'grey', False)
    N = 17; G = [lerp(a0, pi-a0, i/N) for i in range(N+1)]; pt = lambda a, t: (lerp(4.12, 3.78, t)*math.cos(a), lerp(SI, HD, t), zc+lerp(4.12, 3.78, t)*math.sin(a))
    for i in range(N):
        g = .018; p = [pt(G[i]+g, .04), pt(G[i+1]-g, .04), pt(G[i+1]-g, .93), pt(G[i]+g, .93)]; u = [Vector(v) for v in p]; B.add([tuple(v) for v in u], [(3, 2, 1, 0)] if (u[1]-u[0]).cross(u[3]-u[0]).dot(Vector((u[0].x, 0, u[0].z-zc))) < 0 else [(0, 1, 2, 3)], 'glass')
    for i in range(N+1): B.beam(pt(G[i], -.03), pt(G[i], 1.03), .1, .07, 'grey')
    B.tube([pt(a, 0) for a in G], .05, 6, 'grey'); B.tube([pt(a, .98) for a in G], .05, 6, 'grey')
    for s in (1, -1):
        c = [(s*4.0, SK, zf), (s*4.0, SI, zf), (s*3.66, HD, zf), (s*2.9, HD, zf), (s*2.9, SK, zf)]; B.add(c+[(x, y, z+.04) for x, y, z in c], [(0, 1, 2, 3, 4) if s < 0 else (4, 3, 2, 1, 0), (5, 6, 7, 8, 9) if s > 0 else (9, 8, 7, 6, 5)], 'grey')
        rail(B, [(s*(x-.06 if x > .2 else x), z+.05) for x, z in w], SK+.01, .95); B.push(T(s*3.5, SK+.05, zf-.03)); B.box(.34, .36, .12, .1*s, 1.2, -.05, .02, 'white'); B.cube(.18, .05, .02, .1*s, 1.2, -.12, 'red'); B.cube(.05, .18, .02, .1*s, 1.2, -.12, 'red'); B.pop()
        for z, h in ((19.9, 1.0),): B.push(T(s*3.3, SK+.04, z+1.5) @ RY(s*pi/2)); B.door(0, 0, 0, 'z+', .66, 1.55); B.pop()
    roof = [(3.8*math.cos(a), zc+3.8*math.sin(a)) for a in [lerp(a0, pi-a0, i/n) for i in range(n+1)]]; B.prism(ccw(roof), HD-.02, HD+.05, 'grey')
    cb = ccw([(x, z) for x, z in core if z < 22.5]+[(3.3, 22.5), (-3.3, 22.5)]); block(B, cb, SK, HD+.1, None)                          # the wheelhouse is open from her windows back to this bulkhead
    B.door(1.2, SK+.05, 22.51, 'z+', .7, 1.6)
    # the drum over it, open along its front as a gallery behind a dark-lipped breast; abaft that it goes up plain to the one above
    D = dee(3.72, 21.8, 3.78, 19.3, 1.65); za = 21.75; skin(B, [at(D, HD), at(D, 17.5)]); fr = [(x, z) for x, z in D if z >= za]; k = [(x, z) for x, z in D if z < za+.06]; breast(B, fr, 17.5, RM); B.prism(ccw(D), 17.42, 17.5, 'deck')
    bk = ccw([(3.7, za), (-3.7, za)]+k); skin(B, [at(bk, 17.5), at(bk, UD+.02)]); c2 = [(2.75*math.cos(a), za-.1+1.75*math.sin(a)) for a in [pi*i/24 for i in range(25)]]; skin(B, [at(c2, 17.5), at(c2, UD+.02)], 'grey', False)
    for s in (1, -1):
        for a, kind in ((.18, 0), (.5, 1), (.85, 0), (1.15, 1)): x, z = 3.25*math.sin(s*a), 21.8+3.3*math.cos(a); sight(B, x, 17.5, z, s*a, 1.15 if kind else .95)
        for a in (.33, .68, 1.0): x, z = 3.5*math.sin(s*a), 21.8+3.55*math.cos(a); B.tube([(x*.97, 17.5, z), (x*.97, 18.45, z), (x*.9, 18.6, z-.1)], .045, 6, 'white')
        for a in (.35, .95): x, z = 3.74*math.sin(s*a), 21.8+3.8*math.cos(a); B.push(T(x, 16.9, z) @ RY(s*a)); B.box(.42, .16, .05, 0, 0, .0, .02, 'grey'); B.cube(.3, .07, .03, 0, 0, .03, 'black'); B.pop()
        a = .55; x, z = 3.74*math.sin(s*a), 21.8+3.8*math.cos(a); B.push(T(x, 17.25, z) @ RY(s*a)); B.box(.34, .22, .2, 0, 0, .06, .05, 'canvas'); B.pop()
        # the red locker, the little stage with her signal lamp
        B.push(T(s*3.73, 15.72, 22.15) @ RY(s*pi/2)); B.box(.85, .46, .12, 0, 0, .05, .03, 'red'); B.cube(.3, .5, .14, .62*-s, 0, .06, 'grey'); B.pop(); [B.box(.1, .04, .5, s*3.8, 15.55+.22*q, 20.7, .01, 'grey') for q in range(2)]
        o = [(s*x, z) for x, z in ((3.5, 22.6), (4.35, 22.1), (4.6, 21.2), (4.5, 20.3), (3.5, 19.9))]; plate(B, o, 17.35, .1); rail(B, o, 17.36, .95, every=.85); B.lathe([(.3, 0), (.3, .05), (.17, .14), (.14, .95), (.24, 1.05), (.24, 1.12), (0, 1.12)], s*4.05, 17.36, 20.95, 'y', 16, 'grey')
        with B.at(T(s*4.05, 18.78, 20.95) @ RY(s*.9)): B.cyl(.27, .42, 0, 0, 0, 'z', 20, .04, 'grey'); B.cyl(.22, .03, 0, 0, .22, 'z', 18, 0, 'dark'); B.box(.5, .1, .2, 0, .3, 0, .03, 'grey'); [B.beam((q*.3, -.35, 0), (q*.3, .05, 0), .05, .1, 'grey') for q in (-1, 1)]


WA = [.085, .21, .335, .46, .585, .71, .87, 1.0, 1.21, 1.34]
def tower_high(out):
    B = P('Tower'); out.append(B); B.crease = 30; D = dee(4.27, 21.3, 4.3, 19.2, 2.0, 60, 14); w0, w1 = 21.05, 21.78; za = 21.0
    B.prism(ccw(D), UD-.02, UD+.02, 'grey', top=False); skin(B, [at(D, UD), at(D, w0)]); inn = [(x*.975, 21.3+(z-21.3)*.975) for x, z in D]; skin(B, [at(inn, FLR), at(inn, UD+.03)]); B.prism(ccw(inn), UD+.02, UD+.03, 'deck', bottom=False)
    fr = [(x, z) for x, z in D if z >= za]; bk = [(x, z) for x, z in D if z < za+.02]
    # the band her windows are in: glass all round the front, plate between them and abaft
    th = lambda a: (4.27*math.sin(a), 21.3+4.3*math.cos(a)); W = sorted([a for a in WA]+[-a for a in WA if a]); hw = .047
    edges = [-pi/2-.1]+[e for a in W for e in (a-hw, a+hw)]+[pi/2+.1]
    def band(a, b, m, k=3):
        o = [th(lerp(b, a, i/k)) for i in range(k+1)]; skin(B, [at(o, w0), at(o, w1)], m, False) if m != 'glass' else skin(B, [[(x*.985, y, 21.3+(z-21.3)*.985) for x, y, z in at(o, w0)], [(x*.985, y, 21.3+(z-21.3)*.985) for x, y, z in at(o, w1)]], m, False)
    for i in range(len(edges)-1):
        a, b = edges[i], edges[i+1]; band(a, b, 'grey' if i % 2 == 0 else 'glass', 4 if b-a > .15 else 2)
        if i % 2: p = [(*th(a)[:1], w0, th(a)[1]), (th(b)[0], w0, th(b)[1]), (th(b)[0], w1, th(b)[1]), (th(a)[0], w1, th(a)[1])]; B.tube([tuple(Vector(v)*1) for v in p], .028, 5, 'grey', closed=True)
    e0 = [(x, z) for x, z in D if z < 21.3+4.3*math.cos(pi/2+.1)+.02]; skin(B, [at(e0, w0), at(e0, w1)], 'grey', False); skin(B, [at(D, w1), at(D, FLR)])
    plate(B, D, FLR, .04); breast(B, fr, FLR, TOP); rail(B, bk[1:-1], FLR+.01); B.prism(ccw([(4.12*math.cos(a), 21.3+4.15*math.sin(a)) for a in [lerp(.13, pi-.13, i/24) for i in range(25)]]), FLR, FLR+.05, 'wood')
    y = FLR
    for s in (1, -1):
        for a, h in ((.3, 1.15), (.62, 1.3), (.95, 1.1), (1.25, 1.2)): x, z = 3.75*math.sin(s*a), 21.3+3.8*math.cos(a); sight(B, x, y, z, s*a, h)
        for a in (.46, .8): x, z = 3.9*math.sin(s*a), 21.3+3.95*math.cos(a); B.push(T(x, y+.72, z) @ RY(s*a) @ RX(.5)); B.box(.62, .07, .4, 0, 0, 0, .02, 'dark'); B.pop(); B.rod((x, y, z), (x, y+.7, z), .05, 6, 'dark')
        B.push(T(s*2.6, y, 23.4) @ RY(s*.7)); B.box(.95, 1.15, .06, 0, .6, 0, .02, 'grey'); B.pop()
        # a round stage either side on a drum let into hers, the hooded sight on it
        c = (s*3.95, 19.55); block(B, cir(*c, 1.5), 18.95, FLR, None); B.prism(ccw(cir(*c, 1.5)), 18.94, 18.95, 'grey', top=False); plate(B, cir(*c, 2.2), FLR+.02, .2); rail(B, [(c[0]+s*2.13*math.cos(a), c[1]+2.13*math.sin(a)) for a in [lerp(-1.9, 1.25, i/18) for i in range(19)]], FLR+.03)
        B.tube(at(cir(*c, 1.51), 20.2), .018, 4, 'grey', closed=True); hood(B, c[0], FLR+.03, c[1], s*pi/2)
    # the finder's loop on a boxed bracket out before her
    B.box(1.0, .98, 1.5, 0, 22.22, 26.0, .05, 'grey'); [B.beam((q*.35, 21.75, 26.5), (q*.35, 20.6, 25.5), .09, .09, 'grey') for q in (-1, 1)]; B.cyl(.17, .3, 0, 21.95, 26.85, 'z', 14, .04, 'canvas'); B.lathe([(.2, 0), (.2, .08), (.12, .14), (.09, .55), (.16, .6), (.16, .72), (0, .72)], 0, 22.7, 26.5, 'y', 14, 'white')
    for k in (0, 1): B.tube([((.62*math.cos(t) if k == 0 else 0), 24.05+.68*math.sin(t), 26.5+(0 if k == 0 else .62*math.cos(t))) for t in [2*pi*i/32 for i in range(32)]], .05, 7, 'white', closed=True)
    # the cone, the gallery her director's men have, the way aft to her mast
    B.lathe([(2.1, y-.02), (1.92, 22.9), (1.52, 24.6)], 0, 0, TC, 'y', 48, 'grey')
    plate(B, cir(0, TC, 2.5, n=52), 24.7, .2); ga = .41; C_ = cir(0, TC, 2.44, -pi/2+ga, 1.5*pi-ga, 44); way = [(.95, 19.2), (.95, 16.95)]; plate(B, ccw([(.97, 19.35), (.97, 16.8), (-.97, 16.8), (-.97, 19.35)]), 24.69, .16); plate(B, cir(0, 15.75, 1.5, n=30), 24.7, .18)
    rail(B, C_, 24.71, 1.0); [rail(B, [(s*.93, 19.25), (s*.93, 16.95)], 24.71, 1.0) for s in (1, -1)]; rail(B, cir(0, 15.75, 1.44, pi/2+.7, 2.5*pi-.7, 22), 24.71, 1.0)
    director(B, TC, 24.7, 1)


def hood(A, x, y, z, yaw):
    "the hooded sights of her light battery: a round house cut off aslant in front, two dark slits down the slope, a fat round end of the rangefinder either side"
    with A.at(T(x, y, z) @ RY(yaw)):
        A.lathe([(.82, 0), (.82, .05), (.7, .22), (0, .22)], ax='y', seg=32, mat='white'); [A.beam((.8*math.sin(a), .04, .8*math.cos(a)), (.71*math.sin(a), .22, .71*math.cos(a)), .05, .03, 'grey') for a in [2*pi*k/20 for k in range(20)]]
        R, n = 1.12, 44; A_ = [2*pi*i/n for i in range(n)]; top = lambda c: 2.12-.0*c if c < -.12 else max(1.22, 2.12-.86*(c+.12)); p = [(R*math.sin(a), R*math.cos(a)) for a in A_][::-1]
        skin(A, [[(a, .22, b) for a, b in p], [(a, top(b), b) for a, b in p]]); q = [(a, b) for a, b in p]; f = [(a, b) for a, b in q if b > -.12]; f.sort(key=lambda v: v[0]); w = f[0][0], f[-1][0]
        A.add([(a, top(b)+.0, b) for a, b in f], [tuple(range(len(f)))], 'grey'); r_ = [(a, b) for a, b in q if b <= -.12]; r_.sort(key=lambda v: -v[0]); A.add([(a, 2.12, b) for a, b in r_]+[(f[0][0], 2.12, -.12), (f[-1][0], 2.12, -.12)], [tuple(range(len(r_)+2))], 'grey')
        A.tube([(a, top(b), b) for a, b in q], .035, 5, 'grey', closed=True); A.rod((f[0][0], 2.12, -.12), (f[-1][0], 2.12, -.12), .03, 5, 'grey')
        l = math.atan2(.86, 1)
        for e in (-.3, .3):
            with A.at(T(e, top(.42)+.02, .42) @ RX(l)): A.box(.34, .07, .82, 0, 0, 0, .02, 'grey'); A.cube(.2, .03, .66, 0, .04, 0, 'black')
        for s in (1, -1): A.lathe([(.16, 1.0), (.16, 1.18), (.3, 1.22), (.34, 1.3), (.34, 1.42), (.25, 1.56), (0, 1.6)], 0, 1.28, -.1, 'x' if s > 0 else '-x', 22, 'grey'); A.ring(.345, .02, s*1.36, 1.28, -.1, 'x', 20, 4, 'grey'); eye(A, s*.86, 1.55, -.72, s*2.27, .12); A.box(.5, .7, .1, s*.72, .75, -.88, .04, 'grey', RY(s*-.68)) if s > 0 else A.door(0, .28, -1.1, 'z-', .5, 1.2)
        A.lathe([(.07, 0), (.07, .2), (.11, .24), (.11, .32), (0, .36)], .1, 2.12, -.45, 'y', 10, 'white')


def director(B, zc, y, f):
    "her main director: a waist, a tall house round before and cut square behind, a box out of either side for the rangefinder's ends, its set's great mattress before it. f: 1 looks ahead, -1 astern"
    with B.at(T(0, y, zc) @ RY(0 if f > 0 else pi)):
        B.lathe([(1.5, 0), (1.5, 1.35), (1.45, 1.42)], ax='y', seg=44, mat='grey'); B.ring(1.51, .02, 0, .7, 0, 'y', 44, 4, 'grey'); RD = 1.98; y0, y1 = 1.4, 3.5
        o = [(RD*math.cos(a), .12+RD*math.sin(a)) for a in [pi*i/32 for i in range(33)]]+[(-RD, -1.3), (-1.72, -1.4), (-1.72, -1.95), (1.72, -1.95), (1.72, -1.4), (RD, -1.3)]; skin(B, [at(o, y0), at(o, y1)]); B.prism(ccw(o), y0-.02, y0, 'grey', top=False)
        hi = lambda x, z: y1+.16-.05*(x/RD)**2-.02*max(0, z); k = .93; t = [(x*k, z*k) for x, z in o]; skin(B, [at(o, y1), [(x, hi(x, z), z) for x, z in t]]); B.prism(ccw(t), lambda x, z: hi(x, z)-.02, hi, 'grey', bottom=False); B.tube(at(o, y1), .03, 5, 'grey', closed=True)
        for s in (1, -1):
            b = [(s*1.9, .15), (s*3.5, .0), (s*3.5, -1.2), (s*1.9, -1.15)]; q = ccw(b); skin(B, [at(q, 1.95), at(q, 3.22)]); B.prism(q, 1.94, 1.95, 'grey', top=False); B.prism(q, lambda x, z: 3.22+.06*(3.5-abs(x)), lambda x, z: 3.24+.06*(3.5-abs(x)), 'grey', bottom=False)
            for e in (2.95, 3.3): B.cube(.16, .66, .03, s*e, 2.6, .08-.09*(e-2.1), 'dark')
            B.box(.9, .08, .9, s*2.4, 1.62, -.5, .02, 'canvas'); B.tube([(s*1.9, 2.2, .45), (s*2.7, 2.2, .4), (s*2.9, 2.2, .1)], .025, 4, 'rail'); B.tube([(s*1.9, 2.75, .45), (s*2.7, 2.75, .4), (s*2.9, 2.75, .1)], .025, 4, 'rail')
            for a, v in ((.5, 3.0), (1.15, 2.9)): eye(B, s*RD*math.sin(a), v, .12+RD*math.cos(a), s*a, .13)
            a = s*.85; B.push(T(RD*math.sin(a), 0, .12+RD*math.cos(a)) @ RY(a)); B.rungs(0, 1.5, 3.4, 0, 'z+', .42, .33, .12); B.pop()
        mattress(B, 3.25, .02, 2.9)
        for s in (1, -1):
            for v in (1.0, 1.9): B.rod((s*1.3, v+.75, 1.9), (s*1.9, v+.35, 3.1), .035, 5, 'grey')


def mattress(B, z, y0, h, w=2.85):
    "a lattice of uprights and bars with its short dipoles before it"
    X = [lerp(-w, w, i/16) for i in range(17)]; Y = [lerp(y0+1.3-.0, y0+1.3+h, j/6) for j in range(7)]
    for j, y in enumerate(Y): B.beam((-w, y, z), (w, y, z), .05, .05, 'rail')
    for i, x in enumerate(X): B.rod((x, Y[0], z), (x, Y[-1], z), .028 if i % 4 else .045, 4, 'rail')
    for j in range(6): [B.rod((X[i], Y[j], z), (X[i+4], Y[j+1], z), .016, 3, 'rail') for i in range(j % 2*4, 16, 8)]
    for j in range(6): [B.rod((X[i], (Y[j]+Y[j+1])/2, z), (X[i], (Y[j]+Y[j+1])/2, z+.28), .016, 3, 'rail') or B.rod((X[i]-.15, (Y[j]+Y[j+1])/2, z+.28), (X[i]+.15, (Y[j]+Y[j+1])/2, z+.28), .016, 3, 'rail') for i in range(1, 17, 2)]


# ---- her masts --------------------------------------------------------------------------------------------------------------------------------------------------------------
def foremast(out):
    A = P('Foremast'); out.append(A); z = 15.95; zt = lambda y: lerp(15.95, 15.35, (y-11.5)/27)
    A.lathe([(.5, 11.5), (.47, 17.5)], 0, 0, z, 'y', 26, 'grey'); A.tube([(0, 17.45, z), (0, 24.6, 15.75)], .41, 22, 'dark'); A.ring(.46, .05, 0, 17.5, z, 'y', 24, 5, 'dark')
    pole(A, (0, 24.6, 15.55), (0, 36.6, zt(36.6)), .21); pole(A, (0, 36.5, zt(36.5)), (0, 38.5, zt(38.5)), .17); A.lathe([(.12, 0), (.16, .08), (.1, .3), (0, .36)], 0, 38.4, zt(38.4), 'y', 12, 'grey')
    for y, w, r in ((32.65, 5.35, .11), (37.0, 2.95, .08)):
        A.tube([(-w, y+.02, zt(y)+.3), (-w*.5, y, zt(y)+.3), (0, y, zt(y)+.32), (w*.5, y, zt(y)+.3), (w, y+.02, zt(y)+.3)], r*.85, 8, 'grey'); A.cyl(r*1.25, w*.9, 0, y, zt(y)+.31, 'x', 12, .02, 'grey')
        for s in (1, -1): A.tube([(s*lerp(.5, w*.96, t), y-.75*math.sin(pi*t)**.7, zt(y)+.3) for t in [i/12 for i in range(13)]], .014, 3, 'rail'); [A.rod((s*lerp(.5, w*.96, t), y, zt(y)+.3), (s*lerp(.5, w*.96, t), y-.75*math.sin(pi*t)**.7, zt(y)+.3), .012, 3, 'rail') for t in (.25, .5, .75)]
    [A.rungs(0, a, b, zt((a+b)/2)-r, 'z-', .36, .36, .1) for a, b, r in ((11.9, 17.3, .48), (17.8, 24.3, .41), (25.2, 30.8, .21), (30.9, 36.4, .2))]
    A.box(.34, .1, .5, 0, 30.1, zt(30)+.45, .02, 'grey'); A.lathe([(.16, 0), (.18, .1), (.18, .4), (.1, .5), (0, .54)], 0, 30.15, zt(30)+.55, 'y', 14, 'grey')
    # the dark arms out either side under the landing, a light at the end of each
    for s in (1, -1):
        a, b = (s*.5, 24.6, 15.9), (s*5.15, 24.95, 16.4); A.beam(a, b, .34, .1, 'dark'); A.beam((s*.5, 23.9, 15.85), (s*3.9, 24.8, 16.25), .1, .1, 'dark'); [A.beam((s*lerp(.5, 3.9, t), lerp(23.9, 24.8, t), 16.05), (s*lerp(.5, 3.9, t+.12), lerp(24.62, 24.88, t+.12), 16.05), .06, .06, 'dark') for t in (.1, .35, .6)]; A.lathe([(.1, 0), (.1, .22), (0, .26)], s*5.0, 25.0, 16.38, 'y', 10, 'red' if s > 0 else 'green')
        A.beam((s*.4, 24.6, 15.3), (s*1.0, 24.85, 12.3), .12, .08, 'dark')
    # the landings between her tower and the mast, the flag lockers on the upper one, the ladders from one to the next
    for y, zf, w in ((17.45, 18.6, 1.9), (15.95, 18.6, 1.5)): plate(A, [(w, zf), (w, 17.2), (.85, 15.2), (-.85, 15.2), (-w, 17.2), (-w, zf)], y, .1); [rail(A, [(s*w, 18.2), (s*w, 17.2), (s*.85, 15.25)], y+.01) for s in (1, -1)]
    for s in (1, -1): A.push(T(s*1.15, 17.46, 16.2) @ RY(s*.75+pi)); A.box(1.15, 1.35, .5, 0, .72, 0, .03, 'grey'); [A.cube(.16, .22, .03, (k-2)*.21, .3+.3*j, .255, ('red', 'white', 'blue', 'yellow')[(k+j) % 4]) for k in range(5) for j in range(4)]; A.pop()
    A.stairs((-1.0, 13.45, 17.6), (-1.0, 15.95, 16.2), .6); A.stairs((1.0, 15.97, 16.2), (1.0, 17.45, 17.5), .6); A.stairs((1.6, 11.6, 15.0), (1.6, 13.35, 16.8), .6)
    A.lathe([(.1, .3), (.2, .28), (.22, .2), (.26, .05), (.32, 0), (0, 0)], .5, 12.5, 16.9, 'y', 16, 'canvas')


def mainmast(out):
    A = P('Mainmast'); out.append(A); zm = lambda y: lerp(-25.95, -26.35, (y-7.5)/13); A.tube([(0, 7.4, zm(7.5)), (0, 20.5, zm(20.5))], .56, 26, 'grey')
    plate(A, [(2.2*math.cos(a), -26.9+2.35*math.sin(a)) for a in [2*pi*i/40 for i in range(40)]], 20.6, .16); rail(A, [(2.12*math.cos(a), -26.9+2.27*math.sin(a)) for a in [2*pi*i/34 for i in range(34)]], 20.61, 1.0, closed=True)
    for a in (0, pi/2, pi, 1.5*pi): A.push(T(0, 0, -26.5) @ RY(a)); A.side([(.5, 19.3), (1.9, 20.45), (.5, 20.45)], .07, 0, mat='grey'); A.pop()
    A.beam((.5, 20.35, -25.9), (4.0, 20.95, -25.7), .16, .14, 'grey'); A.beam((-.5, 20.35, -25.9), (-4.0, 20.95, -25.7), .16, .14, 'grey')
    A.lathe([(.5, 0), (.5, .35), (.78, .5), (.78, .58), (.6, .72), (0, .8)], 0, 20.62, -25.75, 'y', 28, 'white'); [A.rod((.45*math.sin(a), 21.3, -25.75+.45*math.cos(a)), (0, 22.0, -25.75), .03, 5, 'grey') for a in (0, 2.1, 4.2)]; A.lathe([(.17, 0), (.17, .1), (.12, .14), (.12, .22), (.2, .26), (.2, .36), (.12, .4), (.12, .5), (.17, .54), (.17, .6), (0, .62)], 0, 21.95, -25.75, 'y', 14, 'grey')
    za = lambda y: lerp(-26.95, -27.3, (y-19)/14); pole(A, (0, 18.2, za(18.2)), (0, 30.4, za(30.4)), .23); pole(A, (0, 30.0, za(30)-.16), (0, 33.3, za(33.3)-.16), .07); A.box(.5, .34, .7, 0, 18.3, -26.75, .04, 'grey')
    for y in (23.6, 25.6, 27.4): A.cyl(.3, .32, 0, y, za(y), 'y', 14, .03, 'canvas'); A.cube(.6, .1, .3, 0, y-.2, za(y), 'grey')
    y = 27.75; A.tube([(-4.1, y, za(y)+.3), (0, y, za(y)+.33), (4.1, y, za(y)+.3)], .1, 8, 'grey'); [A.tube([(s*lerp(.5, 3.9, t), y-.5*math.sin(pi*t)**.7, za(y)+.3) for t in [i/10 for i in range(11)]], .013, 3, 'rail') for s in (1, -1)]
    pole(A, (0, 22.5, za(22.5)-.2), (0, 25.35, -30.9), .07)
    # the long boom for her boats, hinged at the mast's foot, its lift from the mast
    a, b = Vector((0, 9.75, -25.3)), Vector((0, 12.5, -13.0)); A.tube([tuple(a+(b-a)*t) for t in (0, .25, .5, .75, 1)], .19, 12, 'grey'); A.box(.5, .8, .6, 0, 9.7, -25.5, .05, 'grey'); A.lathe([(.25, 0), (.25, .18), (0, .2)], *b, 'z', 14, 'grey')
    A.box(.5, .4, .7, 0, 18.9, -25.5, .05, 'grey'); [A.rod((e, 18.8, -25.1), (b.x+e, b.y+.15, b.z+.3), .018, 4, 'rail') for e in (-.15, 0, .15)]; A.lathe([(.14, 0), (.1, -.5), (.16, -.6), (0, -.75)], b.x, b.y-.2, b.z+.2, 'y', 10, 'grey')


# ---- her funnels, and what stands between them --------------------------------------------------------------------------------------------------------------------------------------
ZM = .25                                                                            # her funnels are broadest this far before their middle, and run to a point behind
def ell(a, b, z, n=56): return [(a*math.copysign(abs(math.cos(t))**(1 if math.sin(t) >= 0 else 1.3), math.cos(t)), z+b*(ZM+(1-ZM if math.sin(t) >= 0 else 1+ZM)*math.sin(t))) for t in [2*pi*i/n for i in range(n)]]
def wid(a, b, d): u = d/b-ZM; return a*math.sqrt(max(.03, 1-(u/(1-ZM))**2)) if u > 0 else a*max(.03, 1-(u/(1+ZM))**2)**.65
def funnels(out):
    for k, zc in enumerate((F1, F2)):
        A = P(('Fore', 'After')[k]+'_Funnel'); out.append(A); A.crease = 34; f = 1 if k == 0 else -1; a, b = 2.2, 3.4
        # its foot sweeps out as it comes down: forward alone on the one, both ways on the other
        zz = lambda y, t: zc+b*t+(0 if y > 12.9 else ((12.9-y)/3.5)**1.0*((1.72 if t > 0 else -1.55) if k else (1.72 if t > 0 else -.05)))*abs(t)**.8
        def ring(y): return [(x, y, zz(y, (z-zc)/b)) for x, z in ell(a, b, zc)]
        skin(A, [ring(y) for y in (9.3, 10.2, 11.1, 12.0, 12.9, 13.4, 15.2, 16.6, 18.0)]); [A.tube(ring(y), .018, 4, 'grey', closed=True) for y in (10.9, 12.9, 16.6)]; e = lambda d, y, da=0: [(x, y, z) for x, z in ell(a+d, b+d+da, zc)]
        # two dark collars, the hood over them raked from high in front to low behind
        skin(A, [e(0, 17.95), e(.2, 18.0), e(.24, 18.15), e(.1, 18.25), e(.1, 18.34), e(.26, 18.42), e(.28, 18.68), e(.16, 18.82), e(.05, 18.84)], 'dark')
        lip = []; inn = []; low = []
        for x, z in ell(a+.05, b+.05, zc): t = (z-zc)/(b+.05); h = 18.92+1.68*max(0, (t+.97)/1.97)**1.12; s_ = (h-18.84)/1.7; X = x*(1-.07*s_); Z = z-.42*s_*max(0, t)-.1*s_; lip.append((X, h, Z)); inn.append((X*.97, h-.02, zc+(Z-zc)*.975)); low.append((x*.93, 18.3, zc+(z-zc)*.94))
        skin(A, [e(.05, 18.84), lip], 'dark'); skin(A, [lip, inn, low], 'dark'); A.prism([(x, z) for x, _, z in low], 18.28, 18.3, 'black', bottom=False); A.tube(lip, .045, 6, 'dark', closed=True)
        hy = lambda z: 18.92+1.68*max(0, ((z-zc)/(b+.05)+.97)/1.97)**1.12; cz = zc-.5; c = (0, hy(cz)+.12, cz); n = len(lip); [A.rod(c, lip[i], .035, 4, 'dark') for i in range(0, n, 4)]; A.lathe([(.16, -.06), (.16, .06), (0, .08)], *c, 'y', 12, 'dark'); [A.beam((-wid(a, b, d)*.9, hy(zc+d)-.12, zc+d), (wid(a, b, d)*.9, hy(zc+d)-.12, zc+d), .24, .1, 'dark') for d in (2.1, .75, -.65, -1.9)]
        for d in (.36,): [A.tube([(x*(1+d/abs(a+.4)), y+.06, zc+(z-zc)*(1+d/(b+.4))) for (x, y, z) in lip if u(x, z)], .028, 5, 'grey') for u in (lambda x, z: z > zc+1.6,)]
        for y in (17.5, 18.3): A.tube([(x, y, z) for x, z in ell(a+.42, b+.42, zc)], .022, 4, 'rail', closed=True); [A.rod((x*(a+.1)/(a+.42), y, zc+(z-zc)*(b+.1)/(b+.42)), (x, y, z), .018, 4, 'rail') for x, z in ell(a+.42, b+.42, zc, 16)]
        A.tube([(x, 16.9, z) for x, z in ell(a+.12, b+.12, zc)], .018, 4, 'rail', closed=True)
        # the lamps' stage round one end of it, closed in below, and a drum out either side under each lamp, on lattice legs
        L0 = 3.5; zl = 11.4 if k == 0 else -9.45; R = 1.26; g = [(3.15*math.cos(t), zc+f*(.55+3.95*math.sin(t))) for t in [pi*i/36 for i in range(37)]]; cu = zl-f*.3; g = [(x, z) for x, z in g if (z-cu)*f > .1]; w_ = 3.1; o = ccw([(w_, cu)]+g+[(-w_, cu)])
        (skin(A, [at(o, 13.0), at(o, 15.05)]), A.prism(o, 12.98, 13.0, 'grey', top=False)) if k == 0 else None; plate(A, o, 15.16, .12); low_ = ccw([(x*.84, zc+(z-zc)*.86) for x, z in o]); skin(A, [at(low_, 11.5), at(o, 13.0)]) if k == 0 else None
        rail(A, [(x*.975, z) for x, z in g if abs(x) < 2.75], 15.17, 1.0)
        for s in (1, -1):
            c_ = cir(s*L0, zl, R, n=32); block(A, c_, 12.9, 15.05, None); A.prism(ccw(c_), 12.88, 12.9, 'grey', top=False); plate(A, cir(s*L0, zl, R+.14, n=32), 15.19, .16)
            rail(A, [(s*(L0+(R+.06)*math.cos(q)), zl+(R+.06)*math.sin(q)) for q in [lerp(-1.75, 1.75, i/14) for i in range(15)]], 15.17, 1.0)
            P_ = [(s*(L0-.78), zl-.72), (s*(L0+.72), zl-.72), (s*(L0+.72), zl+.72), (s*(L0-.78), zl+.72)]; [A.tube([(x, R1, z), (x, 12.95, z)], .065, 6, 'grey') for x, z in P_]
            for i in range(4):
                (x0, z0), (x1, z1) = P_[i], P_[(i+1) % 4]
                ym = lerp(R1, 12.95, .42); A.rod((x0, ym, z0), (x1, ym, z1), .05, 5, 'grey'); c = ((x0+x1)/2, 12.9, (z0+z1)/2); A.rod((x0, ym, z0), c, .045, 5, 'grey'); A.rod((x1, ym, z1), c, .045, 5, 'grey')
        # the steam pipes up its side, each in a stout sleeve below, turned out at its head; rungs; little ventilators on her lamps' stage
        for s in (1, -1):
            for z in ((6.9, 7.5) if k == 0 else (-6.45,)):
                x = s*(wid(a, b, z-zc)+.24); A.lathe([(.3, R1), (.3, 12.6), (.17, 12.75)], x, 0, z, 'y', 16, 'grey') if k else A.lathe([(.27, GA), (.27, 12.9), (.17, 13.0)], x, 0, z, 'y', 16, 'grey'); A.tube([(x, 12.6, z), (x, 17.2, z), (x+s*.06, 17.45, z), (x+s*.22, 17.68, z)], .17, 12, 'grey'); [A.ring(.18, .04, x, y, z, 'y', 14, 5, 'grey') for y in (14.2, 15.8, 17.0)]; A.lathe([(.14, 0), (0, .01)], x+s*.23, 17.69, z, 'x' if s > 0 else '-x', 12, 'black')
            z = zc+f*1.2; x = wid(a, b, z-zc); w = math.atan2(1, 0)*s; A.push(T(s*x, 0, z) @ RY(s*pi/2)); A.rungs(0, 15.4, 18.0, 0, 'z+', .44, .33, .12); A.pop()
            for q in (.45, .95): x, z = 2.85*math.sin(s*q), zc+f*(.55+3.55*math.cos(q)); A.lathe([(.16, 0), (.16, .5), (.26, .54), (.26, .74), (0, .8)], x, 15.16, z, 'y', 14, 'grey')
        if k:
            for s in (1, -1): A.tube([(s*1.5, 11.6, -10.9), (s*1.55, 12.9, -11.3), (s*1.6, 13.5, -11.5), (s*1.65, 14.15, -12.1)], .2, 12, 'grey')


def gallery(out):
    "the light guns' stage between her funnels, on posts; the director on a column either side"
    A = P('Gallery'); out.append(A); q = lambda c, r, a0, a1, n: [(c[0]+r*math.cos(t), c[1]+r*math.sin(t)) for t in [lerp(a0, a1, i/n) for i in range(n+1)]]
    o = [(2.0, 2.3), (2.0, -.3)]+q((3.85, -.25), 1.74, -3.0, .9, 24)+[(4.93, 1.3), (4.9, 8.1)]+q((5.0, 9.9), 1.67, -1.62, 1.9, 20)+[(3.9, 11.5), (2.5, 11.5)]; fl = ccw(o+[(-x, z) for x, z in reversed(o)])
    A.prism(fl, GA-.26, GA, 'grey', top=False); A.prism(fl, GA-.01, GA+.001, 'deck', bottom=False); A.tube(at(fl, GA-.04), .05, 6, 'grey', closed=True); [rail(A, [(s*(x-.06), z) for x, z in o[2:-1]], GA+.01, 1.0) for s in (1, -1)]
    for s in (1, -1):
        for x, z, v in ((5.5, 9.9, 7.0), (3.4, 5.4, R1), (4.2, -.25, R1)): A.lathe([(.2, v), (.2, GA-.2)], s*x, 0, z, 'y', 16, 'grey')
        floatring(A, T(s*2.5, R1+.3, -.65), 1.85, 2.9, .2)
        # dark-blue lockers and sights by the guns
        for x, z, w in ((3.0, 3.2, .9), (2.9, 5.0, .7)): A.box(w, 1.1, .7, s*x, GA+.56, z, .03, 'dark')
        sight(A, s*4.4, GA, 2.0, s*pi/2, 1.35); sight(A, s*4.4, GA, 7.5, s*pi/2, 1.35); A.box(.8, .7, .6, s*3.1, GA+.36, 1.2, .04, 'grey'); chest(A, s*2.9, GA, 10.6-.4, 0, 2)
        x, z = s*4.8, 5.0; A.lathe([(1.02, 7.0), (1.02, 13.2)], x, 0, z, 'y', 36, 'grey'); [A.ring(1.025, .018, x, y, z, 'y', 36, 4, 'grey') for y in (9.2, 11.4)]; plate(A, cir(x, z, 2.42, n=44), 13.3, .26); rail(A, cir(x, z, 2.35, 0, 2*pi, 34), 13.31, 1.0, closed=True); A.tube([(x+s*.0, 7.1, z-1.06), (x, 13.1, z-1.06)], .05, 6, 'grey')
        roundhouse(A, x, 13.3, z, s*pi/2)


def roundhouse(A, x, y, z, yaw):
    "the 75 mm guns' director: a tall drum flat across its back, a low lid with periscopes, a square box out of either side with its dark glass looking ahead"
    with A.at(T(x, y, z) @ RY(yaw)):
        A.lathe([(1.0, 0), (1.0, .5)], ax='y', seg=32, mat='grey'); R = 1.82; o = [(R*math.cos(a), -.05+R*math.sin(a)) for a in [pi*i/30 for i in range(31)]]+[(-1.72, -.9), (-1.35, -1.6), (1.35, -1.6), (1.72, -.9)]; y0, y1 = .5, 2.72; skin(A, [at(o, y0), at(o, y1)]); A.prism(ccw(o), y0-.02, y0, 'grey', top=False)
        t = [(a*.72, b*.72) for a, b in o]; skin(A, [at(o, y1), at(t, y1+.3)]); A.prism(ccw(t), y1+.28, y1+.3, 'grey', bottom=False); A.tube(at(o, y1), .035, 5, 'grey', closed=True)
        A.lathe([(.55, 0), (.55, .07), (.4, .16), (0, .2)], 0, y1+.29, -.2, 'y', 26, 'grey'); [A.lathe([(.2, -.1), (.2, .1), (.12, .2), (0, .22)], a, y1+.22, b, 'y', 16, 'grey') for a, b in ((-.95, .3), (.9, .35), (.0, 1.05))]; A.lathe([(.16, 0), (.16, .12), (.1, .14), (.1, .5), (0, .52)], .35, y1+.28, .7, 'y', 12, 'grey')
        for s in (1, -1):
            b = ccw([(s*1.45, .45), (s*2.8, .05), (s*2.8, -.95), (s*1.45, -1.1)]); skin(A, [at(b, 1.3), at(b, 2.35)]); A.prism(b, 1.28, 1.3, 'grey', top=False); A.prism(b, 2.33, 2.35, 'grey', bottom=False); A.cube(.5, .52, .03, s*2.35, 1.84, .11, 'black'); A.cube(.24, .26, .03, s*2.35, 1.86, .125, 'glass')
            eye(A, s*R*math.sin(.6), 2.05, -.05+R*math.cos(.6), s*.6, .15)
        A.cyl(.17, .05, -.4, 2.05, 1.72, 'z', 16, .01, 'grey'); A.door(0, .6, -1.6, 'z-', .58, 1.3)


# ---- abaft them -------------------------------------------------------------------------------------------------------------------------------------------------------------------
def after_tower(out):
    A = P('After_Tower'); out.append(A); A.crease = 30; c = AT; w1, w0 = 14.25, 11.3
    A.lathe([(1.98, R2-.05), (1.94, 12), (1.9, 16.3)], 0, 0, c, 'y', 48, 'grey'); [A.ring(r, .018, 0, y, c, 'y', 48, 4, 'grey') for y, r in ((10.2, 1.965), (13.2, 1.935))]
    block(A, [(1.85, -27.0), (1.85, c), (-1.85, c), (-1.85, -27.0), (-1.3, -26.35), (1.3, -26.35)], R2-.05, w0+.1, None)
    for s in (1, -1):
        for a, y in ((.9, 13.0), (1.5, 9.0), (2.2, 9.3), (1.6, 11.3), (2.5, 12.2), (2.9, 9.0)): eye(A, 1.94*math.sin(s*a), y, c-1.94*math.cos(a) if 0 else c+1.94*math.cos(a), s*a, .16)
        for a in (2.0, 2.7): A.push(T(1.92*math.sin(s*a), 15.3, c+1.92*math.cos(a)) @ RY(s*a)); A.cube(.4, .09, .03, 0, 0, 0, 'black'); A.pop()
        eye(A, s*1.86, 9.0, -29.0, s*pi/2, .17); A.push(T(s*1.86, R2+.02, -27.9) @ RY(s*pi/2)); A.door(0, 0, 0, 'z+', .64, 1.5); A.pop()
        # her wing: a wall run out in a sweep from beside the mast to a round drum, a hooded sight on it, a leg that tapers down past the house to the deck
        k = (3.72, -29.15); r = 1.32; o = [(0, -26.5), (1.2, -26.5), (2.1, -26.75), (2.9, -27.25), (3.6, -27.75)]+[(k[0]+r*math.cos(a), k[1]+r*math.sin(a)) for a in [lerp(1.35, -1.75, i/18) for i in range(19)]]+[(2.2, -30.35), (0, -30.35)]; q = ccw([(s*x, z) for x, z in o])
        skin(A, [at(q, w0), at(q, w1)]); A.prism(q, w0-.02, w0, 'grey', top=False); A.prism(q, w1, w1+.001, 'deck', bottom=False); u = [(s*x, z) for x, z in o[1:12]]; u = u if s > 0 else u[::-1]; A.wall(u, w1-.02, lambda x, z: w1+.78*max(0, min(1, (3.9-abs(x))/1.6))**.8+.06, .07)
        A.lathe([(r, w0+.02), (r*.96, w0-.1), (.52, 9.2), (.46, 8.9), (.46, FM(-29)-.1)], s*k[0], 0, k[1], 'y', 32, 'grey'); hood(A, s*k[0], w1, k[1], s*pi/2); sight(A, s*1.7, w1, -27.4, s*.6, 1.2); eye(A, s*3.25, 13.2, -27.45, s*.6, .16)
        chest(A, s*2.0, R2, c-2.4, s*.5, 2); chest(A, s*2.9, R2, -27.2+.9, s*pi/2, 3)
    plate(A, cir(0, c, 2.42, n=48), 16.4, .22); rail(A, cir(0, c, 2.35, 0, 2*pi, 40), 16.41, 1.0, closed=True); director(A, c, 16.25, -1)


def boat(A, x, y, z, l=12.6, b=3.35, h=1.75, yaw=0.0, kind=0):
    "her boats as the pictures have them. 0: a broad open launch, pale with a dark bottom, a brown rim, thwarts and a little white shelter with a ring on it; 1: a lean dark-blue launch with a varnished cabin and bright rails"
    n, m = 24, 8; wd = lambda t: b/2*(1-max(0, t)**2.6*.97)*(1-.2*max(0, -t)**2.2); sh = lambda t: h*(1+.24*max(0, t)**2+.06*max(0, -t)**2)
    def pt(t, u): k = max(0, t); a = wd(t); return max(.03, a*math.sin(pi/2*min(1, .06+1.02*u))**lerp(.6, 1.1, k)) if u else .03, lerp(.25*k**5, sh(t), u**1.2), t*l/2-.05*l*(1-u)*k
    T_ = [-1+2*i/n for i in range(n+1)]; w = m+1; R = [[pt(t, j/m) for j in range(w)] for t in T_]; top, botm = (('white', 'dark') if kind == 0 else ('blue', 'dark'))
    with A.at(T(x, y, z) @ RY(yaw)):
        for lo, hi, mt in ((0, 4, botm), (4, m, top)):
            for s in (1, -1): A.add([(s*a, p, c) for r in R for a, p, c in r], [((i*w+j, i*w+j+1, (i+1)*w+j+1, (i+1)*w+j) if s < 0 else (i*w+j, (i+1)*w+j, (i+1)*w+j+1, i*w+j+1)) for i in range(n) for j in range(lo, hi)], mt)
        for lo, hi, mt in ((0, 4, botm), (4, m, top)): s0 = R[0]; A.add(list(s0)+[(-a, p, c) for a, p, c in s0], [(j, j+1, w+j+1, w+j) for j in range(lo, hi)], mt)
        d = .62 if kind == 0 else .04; f = [(r[-1][0]-.1, r[-1][1]-d, r[-1][2]) for r in R]
        for s in (1, -1): A.tube([(s*(r[-1][0]), r[-1][1], r[-1][2]) for r in R], .075, 6, 'wood'); A.add([(s*r[-1][0]-s*.06, r[-1][1], r[-1][2]) for r in R]+[(s*max(.02, a), p, c) for a, p, c in f], [((i, n+1+i, n+2+i, i+1) if s > 0 else (i, i+1, n+2+i, n+1+i)) for i in range(n)], 'wood') if kind == 0 else None
        A.tube([(-R[0][-1][0], R[0][-1][1], R[0][-1][2]), (R[0][-1][0], R[0][-1][1], R[0][-1][2])], .075, 6, 'wood'); A.add([(s*max(.02, a), p, c) for a, p, c in f for s in (1, -1)], [(2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(n)], 'wood' if kind == 0 else 'blue')
        z_ = lambda t: t*l/2; A.beam((0, .1, z_(-.98)), (0, h*.5, z_(-1.03)), .08, .5, 'dark')
        if kind == 0:
            for t in (-.05, .12, .28, .44, .58): a = wd(t)-.12; A.beam((-a, sh(t)-.22, z_(t)), (a, sh(t)-.22, z_(t)), .3, .06, 'wood')
            A.prism(ccw([(x_, c) for x_, c in [(wd(t)*.86, z_(t)) for t in (.68, .8, .9)]+[(-wd(t)*.86, z_(t)) for t in (.9, .8, .68)]]), h*1.02, h*1.1, 'white', bottom=False); [A.tube([(q*.35, sh(0)-.1, z_(-.2)), (q*.3, sh(0)-.1, z_(.55))], .045, 5, 'canvas') for q in (-1, 0, 1)]
            hz = z_(-.3); hv = [(-.75, h-.55, .95), (-.75, h-.55, -.75), (-.68, h+.75, -.7), (-.68, h+.75, .35)]; HV = [(x_, y_, z_0+hz) for x_, y_, z_0 in hv]+[(-x_, y_, z_0+hz) for x_, y_, z_0 in hv]; A.add(HV, [(0, 1, 2, 3)[::-1], (4, 5, 6, 7), (0, 3, 7, 4)[::-1], (3, 2, 6, 7)[::-1], (2, 1, 5, 6)[::-1]], 'white'); A.ring(.34, .075, 0, h+.86, z_(-.3)+.2, 'y', 20, 7, 'red'); [A.cyl(.19, .04, q*.76, h+.35, z_(-.3)+e, 'x', 16, .01, 'black') for q in (-1, 1) for e in (-.3, .35)]; [A.cyl(.19, .04, e, h+.35, z_(-.3)+.56, 'z', 16, .01, 'black') for e in (-.36, .36)]; A.cube(1.7, .03, 2.1, 0, h*.72, z_(-.62), 'black'); A.lathe([(.07, 0), (.07, .5), (.14, .55), (0, .7)], .55, h+.75, z_(-.3)-.5, 'y', 8, 'brass')
        else:
            z0, z1 = z_(-.42), z_(.18); a0, a1 = wd(-.4)*.74, wd(.15)*.74; c_ = ccw([(a0, z0), (a1, z1), (-a1, z1), (-a0, z0)]); skin(A, [at(c_, h-.05), at([(x_*.93, v) for x_, v in c_], h+.78)], 'strip'); A.prism(ccw([(x_*.97, v*1.0) for x_, v in c_]), h+.78, h+.84, 'blue'); [A.ring(.2, .035, s*lerp(a0, a1, t)*.97, h+.4, lerp(z0, z1, t), 'x', 16, 5, 'brass') or A.cyl(.17, .03, s*(lerp(a0, a1, t)*.97), h+.4, lerp(z0, z1, t), 'x', 14, 0, 'glass') for s in (1, -1) for t in (.2, .45, .7)]
            A.box(a1*1.7, .78, .9, 0, h+.34, z1+.6, .04, 'strip'); [A.tube([(q*a1*.4-.28, h+.14, z1+1.06), (q*a1*.4+.28, h+.14, z1+1.06), (q*a1*.4+.28, h+.56, z1+1.06), (q*a1*.4-.28, h+.56, z1+1.06)], .03, 4, 'brass', closed=True) for q in (-1, 1)]
            A.prism(ccw([(wd(t)*.72, z_(t)) for t in (-.46, -.9)]+[(-wd(t)*.72, z_(t)) for t in (-.9, -.46)]), h-.02, h, 'strip', bottom=False)
            for s in (1, -1): A.tube([(s*a0*.8, h+.9, z0+.2), (s*a1*.8, h+.9, z1)], .025, 4, 'brass'); [A.tube([(s*wd(t)*.8, h, z_(t)), (s*wd(t)*.8, h+.9, z_(t)), (0, h+1.05, z_(t))], .026, 4, 'brass') for t in (-.5, -.72)]; A.lathe([(.06, 0), (.06, .18), (.12, .24), (0, .3)], s*.35, sh(.55), z_(.55), 'y', 8, 'brass')


def boats(out):
    A = P('Boats'); out.append(A)
    for s in (1, -1):
        boat(A, s*5.25, 7.98, -21.65, 12.3, 3.2, 1.72); boat(A, s*1.67, 7.9, -20.35, 9.6, 2.3, 1.15, kind=1)
        for z in (-18.6, -24.4):                                                                                            # what they stand on
            A.beam((s*2.4, R2+.1, z), (s*6.3, R2+.1, z), .2, .22, 'grey'); A.beam((s*6.2, R2+.1, z), (s*3.8, 5.6, z), .1, .12, 'grey')
            for q in (-1, 1): A.side([(-.05, 0), (.9, 0), (.95, .75), (.15, .3)] if q*s > 0 else [(.05, 0), (-.9, 0), (-.95, .75), (-.15, .3)], .12, 0, mat='grey') if 0 else A.beam((s*5.25+q*.35, R2+.2, z), (s*5.25+q*1.15, R2+1.0, z), .14, .2, 'grey')
        for z in (-18.6, -23.4): [A.beam((s*1.72+q*.25, R2+.02, z), (s*1.72+q*.8, R2+.8, z), .12, .14, 'grey') for q in (-1, 1)]
        # the open frame over her waist for two boats more: posts at her side and by the house, beams and crossed stays, three notched chocks; two floats hung on its side
        X0, X1, Y0, Y1 = 5.5, 10.85, FM(-20), 7.25; Z = (-17.1, -21.3, -25.5)
        for z in Z: A.beam((s*X1, Y0, z), (s*X1, Y1, z), .24, .2, 'grey'); A.beam((s*X0, Y0, z), (s*X0, Y1+.55, z), .24, .2, 'grey') if z != Z[1] else None; A.beam((s*X0, Y1+.5, z), (s*X1, Y1, z), .16, .22, 'grey'); A.beam((s*X1, Y0+.05, z-.5), (s*X1, Y0+.05, z+.5), .3, .1, 'grey')
        for x, y in ((X0, Y1+.5), (X1, Y1)): A.beam((s*x, y, Z[0]), (s*x, y, Z[2]), .16, .2, 'grey')
        A.beam((s*X1, Y1, Z[2]), (s*(X1-.2), Y1-.1, Z[2]-2.3), .14, .22, 'grey')
        for a, b in ((0, 1), (1, 2)): A.rod((s*X0, Y1+.45, Z[a]), (s*X1, Y1, Z[b]), .05, 5, 'grey'); A.rod((s*X1, Y1, Z[a]), (s*X0, Y1+.45, Z[b]), .05, 5, 'grey')
        for z in (-18.8, -21.3, -23.8):
            g = lambda x: lerp(Y1+.5, Y1, (x-X0)/(X1-X0)); pr = [(6.3, 0), (9.0, 0), (9.0, .5), (8.7, 1.25), (7.9, .55), (7.2, .65), (6.4, 1.45), (6.2, .6)]; A.prism([(0, 0), (.1, 0), (.1, .1)], 0, .01, 'grey') if 0 else None
            V = [(s*x, g(x)+y, z-.07) for x, y in pr]+[(s*x, g(x)+y, z+.07) for x, y in pr]; k = len(pr); u = (s > 0); A.add(V, [tuple(range(k))[::-1] if u else tuple(range(k)), tuple(range(k, 2*k)) if u else tuple(range(k, 2*k))[::-1]]+[((i, (i+1) % k, k+(i+1) % k, k+i) if u else (k+i, k+(i+1) % k, (i+1) % k, i)) for i in range(k)], 'grey'); A.tube([(s*x, g(x)+y+.02, z) for x, y in pr[3:7]], .08, 6, 'wood')
        for z in (-19.45, -23.65): floatring(A, T(s*(X1+.12), 6.05, z) @ RZ(s*pi/2), 1.75, 3.1, .22); [A.tube([(s*(X1-.1), Y1, z+e), (s*(X1+.42), Y1-.1, z+e), (s*(X1+.42), 5.0, z+e), (s*(X1-.1), 5.0, z+e)], .035, 5, 'grey') for e in (-.55, .55)]
    for s, x, z in ((1, 8.05, -57.8), (-1, 8.05, -57.8)): gig(A, s*x, FM(z), z, s*-.03, 7.9, 2.2)


def gig(A, x, y, z, yaw, l=8.6, b=2.0, h=.85):
    "a pulling boat on two low chocks, white inside and out, its rim, ribs and thwarts brown, dark below"
    n, m = 22, 6; wd = lambda t: b/2*(1-abs(t)**2.7*.97); sh = lambda t: h*(1+.35*t*t); pt = lambda t, u: (max(.03, wd(t)*math.sin(pi/2*min(1, .08+u))**.8) if u else .03, lerp(.3*abs(t)**5, sh(t), u**1.2), t*l/2*(1-.05*(1-u)*abs(t)))
    T_ = [-1+2*i/n for i in range(n+1)]; w = m+1; R = [[pt(t, j/m) for j in range(w)] for t in T_]
    with A.at(T(x, y+.3, z) @ RY(yaw)):
        for lo, hi, mt in ((0, 3, 'dark'), (3, m, 'white')):
            for s in (1, -1): A.add([(s*a, p, c) for r in R for a, p, c in r], [((i*w+j, i*w+j+1, (i+1)*w+j+1, (i+1)*w+j) if s < 0 else (i*w+j, (i+1)*w+j, (i+1)*w+j+1, i*w+j+1)) for i in range(n) for j in range(lo, hi)], mt)
        for s in (1, -1): A.add([(s*max(.01, a-.05), p+.03, c) for r in R for a, p, c in r], [((i*w+j, (i+1)*w+j, (i+1)*w+j+1, i*w+j+1) if s < 0 else (i*w+j, i*w+j+1, (i+1)*w+j+1, (i+1)*w+j)) for i in range(n) for j in range(m)], 'white'); A.tube([(s*r[-1][0], r[-1][1], r[-1][2]) for r in R], .055, 6, 'strip'); [A.tube([(s*max(.02, a-.06), p+.03, c) for a, p, c in R[i][2:]], .03, 4, 'strip') for i in range(3, n-2, 2)]
        for t in (-.62, -.38, -.13, .13, .38, .62): A.beam((-wd(t)+.08, h*.72, t*l/2), (wd(t)-.08, h*.72, t*l/2), .24, .05, 'strip')
        [A.tube([(q*.16, h*.8, -l*.36), (q*.2, h*.8, l*.34)], .035, 5, 'wood') for q in (-1.5, -.5, .5, 1.5)]
        for e in (-l*.24, l*.24): A.side([(0, 0)]*3, .01, 0) if 0 else A.beam((-.6, -.28, e), (.6, -.28, e), .14, .1, 'grey'); [A.beam((q*.6, -.28, e), (q*.7, .25, e), .1, .1, 'grey') for q in (-1, 1)]


# ---- her rigging: thin, as the pictures have it -------------------------------------------------------------------------------------------------------------------------------------------
def rigging(out):
    A = P('Rigging'); out.append(A); W = lambda p, q, r=.013: A.rod(p, q, r, 3, 'rail')
    for i in range(6): x = lerp(-2.2, 2.2, i/5); a, b = Vector((x*1.15, 36.95, 15.5)), Vector((x*1.5, 27.75, -26.75)); W(a, b); c = a+(b-a)*(.3+.008*i); W(c, (1.2+.1*i, 17.6, 4.9))
    for s in (1, -1):
        W((0, 38.2, 15.4), (s*2.9, 37.05, 15.6)); W((0, 36.6, 15.4), (s*5.3, 32.7, 15.7)); W((0, 32.4, 15.5), (s*5.0, 25.1, 16.4)); W((0, 36.4, 15.4), (s*1.0, 24.9, 12.35))
        for x in (5.2, 4.5, 3.6, 2.7): W((s*x, 32.6, 15.75), (s*(x*.45+2.4), 21.95 if x > 3 else 24.8, 17.9 if x > 3 else 16.1))
        for x in (4.0, 3.5, 2.9, 2.2): W((s*x, 27.7, -26.8), (s*min(x, 3.9), 20.95 if x > 2.1 else 21, -25.7))
        W((0, 30.2, -27.2), (s*4.0, 27.8, -26.85)); W((0, 29.9, -27.2), (s*1.9, 20.7, -28.4)); W((0, 29.9, -27.2), (s*3.9, 20.95, -25.7))
    W((0, 25.3, -30.85), (0, 30.1, -27.35)); W((0, 25.3, -30.85), (0, 20.7, -29.1))
