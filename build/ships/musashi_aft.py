# Musashi (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
"""Her lines from her third turret aft, and all that is on her aircraft deck, over the owner's pictures of her stern (2 Jan 2027). Ahead of
frame 188 she is musashi_lines.py's hull. Abaft frame 207.5 her side stops at a ledge 2.6 m up; over it her side stands in, and her
aircraft deck hangs out past it on knees as far as her catapults. Metres: x to port, z ahead of her middle, y over her waterline."""
import math, bisect
import musashi_lines as ml
from musashi_lines import *
from musashi_bridge import P, T, RY, RX, Vector, pi, crank
import ijn as jn
from ijn import *
import musashi_bridge as mb
from decks import *

BRK = 207.5; ZC = F0-BRK
KEEL = [(4.3, 1.1), (5.2, .6), (6.6, .18), (8.4, 0)]+[q for q in ml.KEEL if 10 < q[0] < 200]+[(208, 0), (214, .18), (220, .75), (226, 1.6), (231.5, 2.5), (239, 3.85), (246.5, 5.1), (252.7, 6.1), (256.3, 6.9), (259.5, 7.45), (261, 7.6)]
DECK = [(0, 20.05), (4, 19.5), (10, 19.25), (18, 18.85), (32, 18.25), (45, 17.9), (57, 17.95), (69, 17.88), (81, 17.95), (94, 18.2), (108, 18.62), (122, 18.97), (134, 19.07)]+[(196, 19.05), (207, 18.85), (215, 18.78), (225, 18.7), (235, 18.65), (241.5, 18.3), (246.5, 17.6), (251, 17.3), (263.5, 17.25)]
MAIN = [(0, 16.0), (30, 15.6), (60, 15.3), (198, 15.5), (207.5, 13.05), (264, 13.05)]
# her forebody is finer than the old lines, and amidships her side stands as far out at her deck as her bulge does (the picture from overhead)
_fine = table([(0, .95), (11, .92), (20, .875), (30, .88), (45, .893), (60, .902), (75, .915), (90, .935), (105, .958), (120, .988), (132, 1), (264, 1)])
_full = table([(0, 0), (50, 0), (62, .12), (78, .6), (95, 1), (264, 1)])
def _wl(f): return ml.WL(f)*_fine(f)
def _out(a, gap): return lambda f: (a(f)+_full(f)*max(0, ml.WL(f)+.84*ml.BULGE(f)-gap-a(f)))*_fine(f)
def BULGE(f): return ml.BULGE(f)*_fine(f)
def splice(a, k, b): X = [q[0] for q in k]; return table([(f, a(f)) for f in X if f < b[0][0]-4]+b)
_f = [(f, 0) for f in (7.2, 9, 12, 16, 22, 30, 38, 46, 54, 62, 70, 78, 86, 94, 104, 116, 130, 148, 164, 176, 188, 200)]; _g = [(f, 0) for f in (0, 1, 3, 7, 14, 24, 34, 44, 54, 64, 74, 84, 94, 106, 124, 145, 166, 178, 190)]
WL = splice(lambda f: _wl(f) if f > 9.5 else _wl(f+.5), [(6.7, 0)]+_f[1:], [(207, 15.7), (212.5, 14.9), (222, 13.5), (231, 12.5), (236, 11.7), (243, 10.2), (249, 8.7), (254, 7.0), (258, 5.2), (261, 3.2)])
BULB = table([(0, 0), (4.3, 1.35), (5.4, 1.65), (6.8, 1.95), (8.6, 2.1), (12, 2.0), (16, 1.75), (22, 1.2), (30, .65), (38, .12), (44, 0), (264, 0)])
SIDE = splice(_out(ml.SIDE, .06), _g, [(198, 18.0), (207.5, 17.2), (212.4, 16.7), (216.5, 16.0), (221, 15.3), (225.2, 14.65), (229, 14.1), (236, 13.0), (243, 11.5), (249, 9.9), (254, 8.3), (258, 6.9), (262, 5.4)])
_t = table([(0, .2), (.3, 1.25), (1, 2.3), (3, 3.7), (7, 5.15), (14, 6.5), (24, 7.9), (34, 9.3), (44, 11.1), (54, 13.45)]); TOP = splice(lambda f: _t(f)*_fine(f) if f < 50 else _out(ml.TOP, .0)(f), _g, [(194, 19.1), (200, 19.05), (207.5, 18.97), (215, 18.6), (225, 18.4), (236, 18), (262, 18)])
SOFT = table([(f, ml.SOFT(f)) for f in (0, 16, 30, 44, 58, 70, 84, 98, 130, 168, 182, 194)]+[(206, .8), (218, .68), (231, .5), (244, .5), (256, .55), (264, .58)])
VEE = table([(f, ml.VEE(f)) for f in (0, 26, 50, 90, 160, 196)]+[(222, .5), (244, .42), (264, .42)])
FR = [f for f in ml.FR if f < 200]+[200, 207.5, 212, 217, 222, 227, 232, 238, 244, 249, 253, 256.5, 260]


def section(f):
    k, d, md = table(KEEL)(f), table(DECK)(f), table(MAIN)(f); w, m, e, g = WL(f), SOFT(f), VEE(f), BULGE(f); out = []
    for u in (0, .02, .05, .1, .17, .25, .34, .44, .55, .66, .77, .88, 1.0):
        h = k+(T0-k)*u; b = w*((1-m)*u**e+m*(1-(1-u)**(11 if f > 205 else 15))**(.36 if f > 205 else .33)) if f > 6.7 else 0.0; b += g*(max(0, 1-((u-.62)/(.6 if u < .62 else .4))**2)**1.15)
        q = BULB(f)*max(0, 1-((h-3.3)/3.35)**2)**.5; out.append((h, max(.13, (b**2.4+q**2.4)**(1/2.4))))
    s, t = SIDE(f), TOP(f)
    for v in (.12, .27, .45, .65, .84, 1.0): r = min(1, max(0, (70-f)/60)); out.append((T0+(md-T0)*v, w+(s-w)*(v**(1+.9*r) if r else 1-(1-v)**1.4)))
    for v in (.25, .5, .75, 1.0): out.append((md+(d-md)*v, s+(t-s)*(v*(1-.12*(1-v)))))
    return [(h/FT, b/FT) for h, b in out]


L = Broken({f: section(f) for f in FR}, keel=M(KEEL), deck=M(DECK), main=M(MAIN), brk=BRK, camber=.011,
           stem=S_([(1.1, 4.3), (1.6, 3.85), (2.7, 3.55), (4.5, 4.6), (6.2, 5.6), (7.6, 6.3), (9.8, 6.7), (11.8, 6.7), (14, 6.35), (15.4, 5.5), (16.2, 4.55), (16.96, 3.5), (17.8, 1.9), (19.2, .6), (20.05, 0)]),
           stern=S_([(7.6, 260.9), (8.2, 261.25), (10.05, 261.9), (12.5, 262.8), (14.9, 263.4), (17.25, 263.5)]),
           plan=[(0, 0), (.05, .1), (.2, .21), (.6, .37), (1.1, .52), (1.8, .67), (2.7, .77), (3.7, .85), (5, .94), (6.5, 1.0), (8, 1.05)],
           space=1.0, f0=F0, base=-T0, k0=(1.1/FT, 7.6/FT), bar=.2)
STATIONS = [q for q in ml.STATIONS if q < 200]+[201, 204.5, 207.5, 211, 214.5, 218, 221.5, 225, 228.5, 232, 235.5, 239, 242.5, 246, 249, 252, 254.5]
STERN = [6.6, 5.7, 4.9, 4.15, 3.5, 2.9, 2.35, 1.85, 1.4, 1.0, .72, .48, .3, .16, .06, .01, 0]

# ---- the deck that hangs over her quarters -------------------------------------------------------------------------------------------------------------------------
EDGE = table([(-132.1, .0), (-131.95, 1.2), (-131.6, 2.6), (-130.9, 4.0), (-129.9, 5.15), (-128.4, 6.25), (-126.5, 7.15), (-124.7, 7.85), (-121.4, 8.85), (-117.5, 10.15), (-113, 11.5), (-109, 12.55), (-105.6, 13.35)])
OVER = [(-76.0, 18.95), (-77.0, 18.95), (-78.2, 18.75), (-79.6, 18.42), (-82, 18.35), (-87, 18.4), (-91.6, 18.45), (-95.5, 18.75), (-97.4, 18.85), (-98.5, 18.62), (-99.5, 18.0), (-100.2, 17.1), (-100.9, 16.3), (-101.7, 15.75), (-102.8, 15.45), (-103.6, 15.1), (-104.3, 14.45), (-105.0, 13.7), (-105.6, 13.35)]
_ov = table([(a, b) for a, b in OVER[::-1]])
def ME(z): return L.upper_y and (L.half(z, L.upper_y(z)) if z >= ZC else _ov(z) if z > -105.6 else max(0, EDGE(max(z, -132.1))))
def MD(x, z):
    y = L.upper_y(z); w = ME(z) or .01; return y+.011*w*max(0, 1-(x/w)**2)
WALL = table([(-132.1, 0), (-118, 9.98), (-113, 11.48), (-105.6, 13.3), (-100, 13.95), (-94, 14.3), (-84, 14.45), (-78.5, 14.7), (-76, 14.8)])
def wall_(z): return WALL(z) if z > -118 else EDGE(z)-.02
W0, W1 = -103.8, -118.0                                                                     # her boat bay, sunk in the deck
def hole(z):
    """Half the breadth of the bay at a place along her."""
    if not W1 <= z <= W0: return 0
    c = lambda e, r: r-math.sqrt(max(0, r*r-(r-e)**2)) if e < r else 0
    return 4.3-c(W0-z, 1.3) if z > -109.4 else 6.55 if z > -115.0 else lerp(6.55, 3.3, (z+115.0)/(W1+115.0))
FLOOR = 2.75


class Deck_(Deck):
    def __init__(s): s.L, s.cam, s.Z, s.y, s.ME = L, None, L.z, L.y, ME
    def MD(s, x, z): return MD(x, z)


def quarters(out):
    """Her side over the ledge, the deck hung out over it with its rolled edge and knees, the bay her boats and aeroplanes go down by."""
    A = P('Quarters'); A.crease = 36; out.append(A); N = 9
    Z = sorted({round(z, 3) for z in [-76, -77, -78.2, -79.6]+[z for z, _ in OVER]+[-76-2.0*k for k in range(23)]+[-120-1.0*k for k in range(8)]+[-127.5, -128.4, -129.2, -129.9, -130.5, -131.0, -131.4, -131.7, -131.95, -132.06]+[W0, W0-.1, W0-.35, W0-.75, W0-1.3, -109.4, -109.41, -115, W1, W1-.01, W0+.01]}, reverse=True)
    for s in (1, -1):
        V = [(s*lerp(hole(z), ME(z), k/N), 0, z) for z in Z for k in range(N+1)]; V = [(x, MD(x, z), z) for x, _, z in V]; F = [(i*(N+1)+k, i*(N+1)+k+1, (i+1)*(N+1)+k+1, (i+1)*(N+1)+k) for i in range(len(Z)-1) for k in range(N)]; A.add(V, [f if s > 0 else f[::-1] for f in F], 'grey')
        # the rolled edge, and the underside it runs into
        E_ = [z for z in Z if z >= -105.6]; r = .27; pf = lambda z: [(ME(z), MD(99, z)), (ME(z)+.1, MD(99, z)-.05), (ME(z)+.17, MD(99, z)-.18), (ME(z)+.15, MD(99, z)-.36), (ME(z)+.02, MD(99, z)-.5), (ME(z)-.25, MD(99, z)-.55), (wall_(z)-.05, MD(99, z)-.55)]
        V = [(s*x, y, z) for z in E_ for x, y in pf(z)]; n = 7; F = [(i*n+k, i*n+k+1, (i+1)*n+k+1, (i+1)*n+k) for i in range(len(E_)-1) for k in range(n-1)]; A.add(V, [f if s > 0 else f[::-1] for f in F], 'grey')
        # her side above the ledge: from the plating it curls out of, right aft
        q = [(ME(-76.0)+.0, -76.0), (18.9, -76.5), (18.6, -77.1), (17.9, -77.6), (16.9, -77.9), (15.8, -78.05), (14.75, -78.5)]+[(wall_(z), z) for z in Z if z < -79]+[(0, Z[-1])]; H_ = 7
        top = lambda z: MD(99, z)-(.52 if z > -105.6 else 0)
        V = []; ZE = -131.38; y0 = 0
        for i, (x, z) in enumerate(q):
            zf = z if z > -118 else lerp(-118, ZE, (-118-z)/(132.06-118)); m = L.half(zf, L.main_y(zf)) if i < len(q)-1 else 0; a = max(0, 1-i/5) if i < 6 else 0; fy = L.main_y(z)-.02
            for k in range(H_+1):
                t = k/H_; y = lerp(fy, top(z), t); c = L.half(-76, y)-L.half(-76, 99)
                V.append((s*(x+(c*a if i < 6 else 0)) if z > -96 else s*lerp(min(m, x+1.5), x, t), y, lerp(zf, z, t)))
        F = [(i*(H_+1)+k, (i+1)*(H_+1)+k, (i+1)*(H_+1)+k+1, i*(H_+1)+k+1) for i in range(len(q)-1) for k in range(H_)]; A.add(V, [f if s > 0 else f[::-1] for f in F], 'hull')
        # the ledge, its bent guard and rails, the knees the deck hangs on
        R = [z for z in Z if -97.5 < z <= -76]; V = [(s*x, L.main_y(z)+.015, z) for z in R for x in (min(wall_(z), L.half(z, L.main_y(z)))-.05, L.half(z, L.main_y(z)))]; A.add(V, [(2*i, 2*i+1, 2*i+3, 2*i+2)[::s] for i in range(len(R)-1)], 'grey'); hl = lambda z: L.half(z, 2.6)
        A.tube([(s*(hl(z)-.02), 2.66, z) for z in [lerp(-77.0, -81.2, k/8) for k in range(9)]]+[(s*(hl(-81.9)-.1), 3.3, -81.5), (s*(hl(-82.4)-.15), 4.35, -82.1), (s*(hl(-83)-.2), 4.6, -82.8)]+[(s*(max(hl(z)-.2, wall_(z)+.05)), 4.6, z) for z in [lerp(-84, -111.5, k/24) for k in range(25)]]+[(s*(L.half(z, 2.65)+lerp(0, EDGE(z)-L.half(z, 2.65), .62)+.02), y, z) for z, y in ((-113.4, 5.05), (-114.6, 5.2), (-118, 5.3), (-122, 5.4), (-126, 5.5), (-129, 5.6), (-130.6, 5.62), (-131.6, 5.65))], .1, 8, 'grey')
        mb.lines_on(A, [(s*(hl(z)-.12), z) for z in [lerp(-83.4, -94.2, k/6) for k in range(7)]], 2.62, h=.95, wires=2, every=1.9)
        for z in [-80.9-1.42*k for k in range(3)]+[-85.4]+[-87.2-1.42*k for k in range(7)]:
            x0, x1, y = wall_(z)+.02, ME(z)-.3, MD(99, z)-.54; d = 2.2 if z < -86.5 else 1.05; A.beam((s*x0, y-d, z), (s*x1, y-.05, z-.0), .14, .16, 'grey'); A.beam((s*x0, y-.12, z), (s*x1, y-.12, z), .1, .22, 'grey')
        mb.flight(A, (s*16.1, 2.65, -87.6), (s*15.6, MD(99, -89.6)-.6, -89.6), .55)
        mb.lines_on(A, [(s*(ME(z)-.14), z) for z in [-71.5, -74, -76.5, -78.6, -81.5, -84.5, -87.5, -90.5, -93.5, -96, -98, -99.4, -100.4, -101.6, -103, -104.2]], lambda x, z: MD(x, z)-.01, h=.95, wires=2, every=1.7); mb.lines_on(A, [(s*(ME(z)-.42), z) for z in (-117.5, -120, -122.5, -125, -127.2, -128.9)], lambda x, z: MD(x, z)+.0, h=.9, wires=2, every=1.5)
    # the low rolled coaming round her stern
    C = [z for z in Z if z < -116.0]; rim = [(ME(z), z) for z in C]; rim = [(x, z) for x, z in rim]+[(-x, z) for x, z in rim[::-1]]; pf = ((0, -.05), (.05, .1), (.02, .24), (-.12, .28), (-.26, .2), (-.3, -.02)); cz = -122.0
    sc = lambda x, z, d: (lambda l: (x+d*x/l, z+d*min(0, (z-cz))/l))(math.hypot(x, min(0, z-cz)) or 1); A.loft([[(sc(x, z, d)[0], MD(99, z)+h, sc(x, z, d)[1]) for d, h in pf] for x, z in rim], 'grey', caps=True)
    # the bay: its walls down to the hangar's floor, the two shelves her boats lie on
    Y = lambda x, z: MD(x, z); hz = [z for z in Z if W1 <= z <= W0]
    for s in (1, -1):
        c = [(hole(z), z) for z in hz if z >= -109.4]; A.add([(s*x, y, z) for x, z in c for y in (Y(x, z), FLOOR)], [(2*i, 2*i+1, 2*i+3, 2*i+2)[::-s] for i in range(len(c)-1)], 'grey')
        b = [(6.55, -109.41), (6.55, -115.0), (3.3, W1)]; yb = 6.35; A.add([(s*x, y, z) for x, z in b for y in (Y(x, z), yb)], [(2*i, 2*i+1, 2*i+3, 2*i+2)[::-s] for i in range(2)], 'grey'); A.add([(s*4.3, Y(4, -109.4), -109.4), (s*6.55, Y(6, -109.4), -109.4), (s*6.55, yb, -109.4), (s*4.3, yb, -109.4)], [(0, 1, 2, 3)[::s]], 'grey')
        A.add([(s*2.7, yb, -109.4), (s*6.55, yb, -109.4), (s*6.55, yb, -115.0), (s*3.3, yb, W1), (s*2.7, yb, W1)], [(0, 1, 2, 3, 4)[::s]], 'grey'); w = [(2.7, -109.4), (2.7, W1)]; A.add([(s*x, y, z) for x, z in w for y in (yb, FLOOR)], [(0, 1, 3, 2)[::-s]], 'grey'); A.add([(s*2.7, yb, -109.4), (s*4.3, yb, -109.4), (s*4.3, FLOOR, -109.4), (s*2.7, FLOOR, -109.4)], [(0, 1, 2, 3)[::s]], 'grey')
        us.launch(A, s*5.0, yb+.3, -112.3, 5.0, 1.9, 1.05, cover=True); [A.box(1.5, .28, .2, s*5.0, yb+.14, z, .03, 'dark') for z in (-111.0, -113.6)]
        A.tube([(s*hole(z), Y(hole(z), z)+.03, z) for z in hz], .05, 6, 'grey'); mb.lines_on(A, [(s*4.45, -105.6), (s*4.45, -109.2), (s*6.7, -109.3)], lambda x, z: MD(x, z), h=.95, wires=2, every=1.6)
        A.box(.16, MD(0, -112)-yb+.05, 12.6, s*2.75, (MD(0, -112)+yb)/2, -111.7, .03, 'grey'); A.tube([(s*2.7, yb, W1+.1), (s*2.7, MD(2.7, W1)+.02, W1+.1)], .16, 10, 'grey')
    A.add([(-3.0, Y(0, W0), W0), (3.0, Y(0, W0), W0), (3.0, FLOOR, W0), (-3.0, FLOOR, W0)], [(3, 2, 1, 0)], 'grey'); A.box(5.0, 4.2, .08, 0, FLOOR+2.2, W0-.05, .02, 'dark'); A.add([(-3.3, Y(0, W1), W1), (3.3, Y(0, W1), W1), (3.3, FLOOR, W1), (-3.3, FLOOR, W1)], [(0, 1, 2, 3)], 'grey'); A.add([(-4.3, FLOOR, W0), (4.3, FLOOR, W0), (4.3, FLOOR, W1), (-4.3, FLOOR, W1)], [(0, 1, 2, 3)], 'grey')
    # the round trunk by the bay's fore corner
    A.lathe([(.85, 2.8), (.85, MD(0, -104.6)+1.5), (.78, MD(0, -104.6)+1.62), (0, MD(0, -104.6)+1.66)], -2.5, 0, -104.75, 'y', 32, 'grey')


def track(A, a, b, g=.62, t0=0.0, t1=1.0, n=None):
    """A pair of rails across her deck on their row of studs."""
    d = math.hypot(b[0]-a[0], b[1]-a[1]); ux, uz = (b[0]-a[0])/d, (b[1]-a[1])/d; n = max(2, int(d*(t1-t0)/3)); k_ = int(d*(t1-t0)/.95)
    for e in (-g, g):
        p = lambda t: (a[0]+ux*d*t-uz*e, a[1]+uz*d*t+ux*e); q = [p(lerp(t0, t1, i/n)) for i in range(n+1)]; A.tube([(x, MD(x, z)+.1, z) for x, z in q], .045, 4, 'dark')
        for i in range(k_+1): x, z = p(lerp(t0, t1, i/max(1, k_))); A.push(T(x, MD(x, z), z) @ RY(math.atan2(ux, uz))); A.cube(.3, .1, .16, 0, .03, 0, 'dark'); A.pop()
def aircraft_deck(out):
    """Her aircraft deck: red strips, the rails her aeroplanes are wheeled along, the domed turntables where they cross."""
    A = P('Aircraft_Deck'); A.crease = 34; out.append(A); TT = [(0, -88.9), (3.9, -99.4), (-3.9, -99.4), (11.6, -99.5), (-11.6, -99.5)]
    for x, z in TT: y = MD(x, z); A.lathe([(1.42, y-.02), (1.42, y+.14), (1.34, y+.24), (1.0, y+.42), (.5, y+.53), (0, y+.56)], x, 0, z, 'y', 44, 'grey'); [A.lathe([(.16, 0), (.15, .05), (0, .07)], x+.85*math.sin(a), y+.45, z+.85*math.cos(a), 'y', 12, 'grey') for a in (.5, 1.77, 3.0, 4.2, 5.5)]
    e = lambda a, b: 1.42/math.hypot(b[0]-a[0], b[1]-a[1])
    for s in (1, -1):
        track(A, (s*14.45, -72.8), TT[3 if s > 0 else 4], t1=1-e((14.4, -72.8), (11.6, -99.5))); track(A, TT[3 if s > 0 else 4], (s*10.95, -108.4), t0=1.42/9); track(A, TT[0], TT[1 if s > 0 else 2], t0=e(TT[0], TT[1]), t1=1-e(TT[0], TT[1])); track(A, TT[1 if s > 0 else 2], (s*8.55, -110.6) , t0=1.42/12.1); track(A, (s*1.9, -83.7), TT[0], t1=1-1.5/5.5); track(A, TT[1 if s > 0 else 2], TT[3 if s > 0 else 4], t0=1.42/7.7, t1=1-1.42/7.7)
        q = [(lerp(10.5, 9.3, k/14), lerp(-66.6, -108.2, k/14)) for k in range(15)]; f = [(s*(x+.85), z+(.9 if z > -67 else -.3 if z < -108 else 0)) for x, z in q]+[(s*(x-.85), z+(-.9 if z > -67 else .5 if z < -108 else 0)) for x, z in q[::-1]]; V = [(x, MD(x, z)+.022, z) for x, z in f]; n = len(q); A.add(V, [(i, i+1, 2*n-2-i, 2*n-1-i)[::s] for i in range(n-1)], 'lino')
        # the two shut recesses by the edge, a hatch between them
        for o in ([(16.75, -81.4), (16.35, -81.15), (15.95, -81.5), (15.05, -88.5), (17.0, -88.6)], [(17.2, -90.2), (15.3, -90.2), (14.9, -94.9)]+[(16.05+1.17*math.cos(a), -94.9-1.5*math.sin(a)) for a in [pi*(1-k/8) for k in range(1, 8)]]+[(17.25, -94.9)]): w = [(s*x, z) for x, z in o]; A.tube([(x, MD(x, z)+.06, z) for x, z in w], .1, 7, 'grey', closed=True); A.add([(x, MD(x, z)+.05, z) for x, z in w], [tuple(range(len(w))) if s > 0 else tuple(range(len(w)))[::-1]] if False else [tuple(range(len(w)))[::-s]], 'smooth')
        o = [(15.35, -89.05), (16.15, -88.95), (16.3, -89.75), (15.5, -89.85)]; A.tube([(s*x, MD(x, z)+.05, z) for x, z in o], .05, 5, 'grey', closed=True); A.add([(s*x, MD(x, z)+.03, z) for x, z in o], [(0, 1, 2, 3)[::-s]], 'black')
        # the cones her catapults turn on, set into either side of her
        x, z = CX, CZ; y = MD(x, z); R = []; NN = 40
        for r, v, t in ((.1, 4.95, .9), (.5, 5.5, .72), (.95, 6.3, .5), (1.4, 7.3, .25), (1.68, 8.2, .05), (1.75, y+.75, 0), (1.68, y+.85, 0)): R.append([(s*(x-.9*t+r*math.sin(a)), v, z+r*1.02*math.cos(a)) for a in [2*pi*k/NN for k in range(NN)]])
        A.loft(R if s > 0 else [q[::-1] for q in R], 'grey', caps=True); A.ring(1.45, .04, s*x, y+.87, z, 'y', 40, 5, 'grey')
        for z, w in ((-123.6, .0), (-125.2, .0)): x = ME(z)-1.0; y = MD(x, z); A.lathe([(.5, 0), (.44, .12), (.42, .78), (.58, .86), (.6, .98), (.42, 1.04), (0, 1.05)], s*x, y, z, 'y', 22, 'grey')
        x, z = s*4.6, -125.2; y = MD(x, z); A.lathe([(.7, 0), (.7, .08), (.36, .2), (.32, .6), (.62, .74), (.66, .86), (.5, .98), (0, 1.04)], x, y, z, 'y', 26, 'grey'); x = s*(ME(-121.4)-.35); A.push(T(x, MD(x, -121.4)+.16, -121.4) @ RY(-s*.3)); A.tube([(0, 0, -1.0), (0, .18, -.95), (0, .42, -.72), (-s*.12, .5, -.5)], .17, 8, 'grey'); A.tube([(0, 0, 1.0), (0, .18, .95), (0, .42, .72), (-s*.12, .5, .5)], .17, 8, 'grey'); A.tube([(0, .05, -1.0), (0, .05, 1.0)], .17, 8, 'grey'); A.pop()
        x = s*(ME(-118.6)-.2); A.ring(.36, .1, x, MD(x, -118.6)+.62, -118.6, 'x', 20, 7, 'red')
        for z, n_ in ((-120.2, 8), (-129.3, 6)): [(lambda x, v: A.tube([(s*(x-.05), v, z+.22), (s*(x+.13), v, z+.22), (s*(x+.13), v, z-.22), (s*(x-.05), v, z-.22)], .02, 4, 'grey'))(lerp(L.half(z, 2.65), EDGE(z), max(0, (v-2.65)/(MD(99, z)-2.65))) if v > 2.65 else L.half(z, v), v) for v in [6.3-.42*k for k in range(n_)]]
        z = -113.0; A.tube([(s*(lerp(L.half(z, 2.65), EDGE(z), t)+.12), v, z) for t, v in ((1, 8.1), (.6, 5.6), (.1, 3.0))], .27, 12, 'grey')
    # her stern anchor, hung on her port side under the girder
    x, y, z = wall_(-110.0)+.25, 6.6, -110.0
    with A.at(T(x, y, z) @ RY(pi/2)): A.box(.24, 2.6, .24, 0, 0, 0, .03, 'dark'); A.box(1.9, .24, .24, 0, 1.15, .1, .05, 'dark'); A.tube([(-1.0, -.35, .1), (-.95, -1.0, .1), (-.5, -1.4, .1), (.5, -1.4, .1), (.95, -1.0, .1), (1.0, -.35, .1)], .15, 8, 'dark'); [A.beam((q, -.5, .1), (q, .1, .1), .5, .12, 'dark') for q in (-1, 1)]
    # the house under No.3's muzzles, two wire reels before it; the white light staff
    A.box(3.0, 1.95, 4.2, -.1, MD(2, -82.3)+.95, -82.0, .12, 'grey'); [(A.cyl(.45, .95, x, MD(x, z)+.62, z, 'x', 24, .02, 'dark'), [A.lathe([(.55, 0), (.55, .05), (0, .05)], x+e, MD(x, z)+.62, z, 'x', 24, 'grey') for e in (-.5, .46)], [A.tube([(x+e, MD(x, z), z-.45), (x+e, MD(x, z)+.62, z), (x+e, MD(x, z), z+.45)], .035, 5, 'grey') for e in (-.56, .56)]) for x, z in ((3.6, -81.5), (2.0, -84.1))]
CZ, CX = -115.4, 10.55


def fantail(out):
    F = P('Fantail'); F.crease = 38; out.append(F); crane(F, 1.3, -124.8); y = MD(0, -131)
    # her ensign staff: raked well out over her stern, two long stays to it
    a, b = (0, y+.1, -131.7), (0, y+9.2, -133.4); F.tube([a, tuple(lerp(p, q, .42) for p, q in zip(a, b))], .13, 10, 'grey'); F.tube([tuple(lerp(p, q, .42) for p, q in zip(a, b)), b], .09, 9, 'grey'); F.lathe([(.16, -.06), (.2, .05), (0, .16)], *b, 'y', 12, 'grey'); [F.rod((e*1.0, MD(1, -128.6), -128.6), tuple(lerp(p, q, .42) for p, q in zip(a, b)), .045, 6, 'grey') for e in (-1, 1)]; [F.box(.3, .2, .24, 0, lerp(a[1], b[1], t), lerp(a[2], b[2], t)-.2, .04, 'grey') for t in (.14, .38)]
    for x in (1.1, -1.1): F.lathe([(.5, 0), (.5, .2), (.3, .34), (0, .36)], x*2.2, MD(x, -131)+.25, -130.75, 'y', 16, 'grey')
    F.box(1.0, .5, .7, -1.9, MD(2, -127)+.25, -127.0, .05, 'grey'); F.box(1.9, .25, .7, -1.6, MD(2, -120)+.13, -120.4, .1, 'grey')


def crane(F, x, z):
    """Her aeroplane crane: a round base, a tall spread A of tubes, a long square lattice jib laid flat forward over the bay, its counterweight hung out abaft."""
    y = MD(x, z); F.lathe([(1.2, -.02), (1.2, .1), (.95, .2), (.9, 2.1), (1.0, 2.2), (0, 2.2)], x, y, z, 'y', 36, 'grey'); [F.box(.08, .3, .22, x+1.02*math.sin(a), y+.24, z+1.02*math.cos(a), .01, 'grey', RY(a)) for a in [2*pi*k/18 for k in range(18)]]
    H = 21.35; t_ = Vector((x-1.3, H, z)); b = y+2.3; legs = [Vector((x+q*.95, b, z+e)) for q, e in ((1, 2.35), (-1, 2.35), (-1, -2.05), (1, -2.05))]; top = [t_+Vector((q*.14, -.5, e*.14)) for q, e in ((1, 1), (-1, 1), (-1, -1), (1, -1))]; pt = lambda k, t: tuple(legs[k % 4].lerp(top[k % 4], t))
    for k in range(4): F.tube([pt(k, 0), pt(k, 1)], .125, 9, 'grey')
    lv = (.12, .24, .36, .48, .62, .76, .88)
    for i, t in enumerate(lv):
        for k in range(4): F.rod(pt(k, t), pt(k+1, t), .06, 6, 'grey')
        if i < 5: [F.rod(pt(k, t), pt(k+1, lv[i+1]), .055, 6, 'grey') for k in (0, 2)]; [F.rod(pt(k+1, t), pt(k, lv[i+1]), .055, 6, 'grey') for k in (1, 3)]
    F.lathe([(.2, -.6), (.34, -.45), (.34, -.05), (.2, .12), (.08, .3), (0, .32)], *t_, 'y', 18, 'grey'); [F.tube([(x-1.3*t+q*(.95-.8*t)+.0, v, z-2.05*(1-t)-.1), (x-1.3*t+q*(.95-.8*t), v, z-2.05*(1-t)-.42), (x-1.3*t+q*(.95-.8*t)+.3, v, z-2.05*(1-t)-.42)], .025, 4, 'grey') for q in (1,) for t, v in [((k+.5)/30, lerp(b, H-.5, (k+.5)/30)) for k in range(29)]]
    [F.box(.5, .5, 4.9, x+q*.95, b-.05, z+.15, .08, 'grey') for q in (1, -1)]; F.box(2.3, .45, 1.2, x, b-.1, z, .08, 'grey')
    a, e = Vector((x+.1, b-.1, z+3.0)), Vector((-1.9, MD(0, -104)+1.75, -104.3)); D = e-a; l = D.length; u = D.normalized(); r = Vector((u.z, 0, -u.x)); J = lambda t, p, q: tuple(a+D*t+r*(p*lerp(.75, .42, t))+Vector((0, q*lerp(.62, .34, t), 0))); Q = ((1, 1), (1, -1), (-1, -1), (-1, 1)); m = 16
    for p, q in Q: F.tube([J(0, p, q), J(1, p, q)], .07, 7, 'grey')
    for i in range(m):
        for k in range(4): p, q = Q[k], Q[(k+1) % 4]; F.rod(J(i/m, *p), J(i/m, *q), .035, 5, 'grey'); F.rod(J(i/m, *(p if i % 2 else q)), J((i+1)/m, *(q if i % 2 else p)), .035, 5, 'grey')
    F.push(T(*e) @ RY(math.atan2(u.x, u.z))); [F.cyl(.3, .16, d, .25, .1, 'x', 20, .02, 'dark') for d in (-.3, 0, .3)]; F.cyl(.12, 1.1, 0, .25, .1, 'x', 14, .01, 'grey'); F.pop(); [F.tube([tuple(a+r*(q*.6)), (x+q*.95, b, z+.2)], .17, 9, 'grey') for q in (-1, 1)]
    # abaft the post: the winch drums on their frame
    for d in (-.55, .55): F.tube([(x+d, b+.1, z+.4), (x+d+.2, b-.1, z-4.4)], .1, 8, 'grey')
    for k in range(6): F.cyl(.34, 1.5, x+.03*k, b+.05, z-1.7-.5*k, 'x', 18, .03, 'dark' if k % 2 else 'grey')
    F.cyl(.42, 1.9, x+.2, b-.1, z-4.5, 'x', 20, .05, 'grey')


def underwater(K, K_, fr, hf, rudder):
    q = lambda x0, z0, y0, x1, z1, y1, arms, d: (x0/FT, fr(z0), hf(y0), x1/FT, fr(z1), hf(y1), [(fr(z), a/FT, b/FT) for z, a, b in arms], d)
    K_.screws(K, [q(9.4, -74.0, -7.0, 10.0, -100.6, -7.3, ((-98.4, 8.2, 11.2), (-88.0, 8.6, 10.6)), 9.0), q(3.7, -88.0, -7.9, 3.9, -108.9, -7.75, ((-106.6, 1.2, 4.8),), 10.0)])
    # the long skeg down her middle, her one rudder abaft the screws: its forefoot run ahead under the hull
    rudder(K, [(-10.36, -84.0), (-9.6, -80.0), (-7.0, -80.0)], [(-10.3, -106.4), (-9.3, -107.0), (-6.0, -105.6)], .5); rudder(K, [(-10.1, -115.5), (-9.6, -115.2), (-8.0, -115.3), (-7.8, -116.4), (-7.45, -119.1), (-4.4, -119.3)], [(-10.1, -123.6), (-9.6, -123.75), (-8.0, -123.85), (-7.8, -123.9), (-7.45, -123.95), (-4.4, -124.3)], .95); rudder(K, [(-7.35, -115.6), (-6.6, -111.6), (-5.0, -108.0)], [(-7.35, -119.0), (-6.6, -119.0), (-4.4, -119.0)], .7); K.lathe([(.5, -7.6), (.5, -4.2)], 0, 0, -119.6, 'y', 20, 'hull')


def teak(out):
    """The point her planking is cut to abaft her third turret: a broad tongue down either side."""
    A = P('After_Planking'); out.append(A)
    for s in (1, -1):
        Z = [lerp(-65.9, -72.5, k/8) for k in range(9)]; i = table([(-72.5, 15.6), (-72.3, 15.45), (-66.0, 12.1), (-65.8, 12.0)]); V = [(s*x, MD(x, z)+.02, z) for z in Z for x in [lerp(i(z), ME(z)-.06, k/3) for k in range(4)]]; A.add(V, [(4*a+b, 4*a+b+1, 4*a+b+5, 4*a+b+4)[::s] for a in range(8) for b in range(3)], 'wood')


def bow(out):
    """Her steel forecastle and the planking abaft it, as clean as the picture's: two cables, a capstan, bitts, chocks, the crest and staff at her stem; the reels and paravanes laid under No.1's muzzles; on her side the long rail, the swung booms and the scuppers."""
    F = P('Forecastle'); F.crease = 38; out.append(F); U = MD
    for s in (1, -1):
        a, b = (s*3.1, 93.9), (s*3.7, 123.7); pt = lambda t: (lerp(a[0], b[0], t), lerp(a[1], b[1], t)); F.cable([(pt(k/36)[0], U(*pt(k/36))+.14, pt(k/36)[1]) for k in range(37)], .17); x, z = a; F.cable([(x, U(x, z)+.3, z), (x-s*.5, U(x, z)+.14, z+1.6), (x-s*1.3, U(x, z)+.14, z+3.4), (x-s*1.3, U(x, z)+.1, z+4.0)], .15)
        F.push(T(a[0], U(*a), a[1]-.4)); F.lathe([(1.15, -.03), (1.15, .1), (.95, .3), (.6, .42), (0, .45)], ax='y', seg=32, mat='grey'); F.pop(); F.push(T(b[0]+s*.1, U(*b), b[1]+.9) @ RY(s*.25) @ Matrix.Diagonal((.75, .8, 1.5, 1))); F.lathe([(1.0, -.1), (.95, .2), (.7, .5), (.35, .66), (0, .7)], ax='y', seg=28, mat='grey'); F.pop()
        for x, z in ((6.4, 105.7), (6.35, 104.3), (13.3, 65.4), (13.5, 63.9), (16.2, 38.5), (16.3, 37.1), (17.2, -27.0), (17.2, -28.4), (17.0, -57.4), (17.0, -58.8)): y = U(x, z); F.lathe([(.48, 0), (.42, .1), (.4, .72), (.56, .8), (.58, .92), (.4, .98), (0, 1.0)], s*x, y, z, 'y', 22, 'grey')
        for z in (118.1, 109.9, 98.0, 56.0, 30.0, -12.0, -44.0):
            x = ME(z)-.35; F.push(T(s*x, U(x, z)+.12, z) @ RY(-s*math.atan2(ME(z-.5)-ME(z+.5), 1))); [F.tube([(0, 0, k*.9), (0, .2, k*.85), (0, .44, k*.62), (-s*.1, .5, k*.4)], .15, 8, 'grey') for k in (-1, 1)]; F.tube([(0, .03, -.9), (0, .03, .9)], .15, 8, 'grey'); F.pop()
        F.box(1.5, .1, 1.1, s*3.7, U(3.7, 127.2)+.05, 127.2, .02, 'canvas'); [mushroom(F, s*x, U(x, z), z, .2, .5) for x, z in ((1.1, 125.5),)]
        # her anchor, hove up under the flare of her deck
        z = 125.4; y = U(99, z)-1.35; x = L.half(z, y)+.1; F.push(T(s*x, y, z) @ RY(s*(pi/2-.35)) @ RX(.75) @ RZ(s*1.35)); F.box(.3, 2.6, .28, 0, 0, .1, .05, 'dark'); F.box(2.1, .55, .5, 0, -1.25, .15, .1, 'dark'); [F.beam((q*.9, -1.2, .2), (q*1.05, .25, .4), .34, .26, 'dark') for q in (-1, 1)]; F.pop()
        edge = [lerp(-71.0, 130.6, k/90) for k in range(91)]; F.tube([(s*(ME(z)+.02), U(99, z)+.02, z) for z in edge], .09, 7, 'grey')
        mb.lines_on(F, [(s*(ME(z)-.14), z) for z in [lerp(128.5, 20, k/24) for k in range(25)]], lambda x, z: U(x, z)-.01, h=.95, wires=2, every=2.1)
        # the long rail on her side, dropped from her deck's edge abreast the planking and run right aft to the ledge
        rl = table([(-76.9, 2.66), (-75.7, 2.7), (-67.5, 5.43), (17, 5.26), (28.4, 4.8), (48.7, 4.46), (62.2, 4.91), (73.5, 5.36), (83.3, 5.81), (86.6, 7.3)]); F.tube([(s*(L.half(z, rl(z))+.02), rl(z), z) for z in [86.6, 85, 83.3]+[lerp(81, -67.5, k/54) for k in range(55)]+[-70, -73, -75.7, -76.9]], .1, 8, 'grey')
        for z in (105.5, 101.4, 97.4, 93.4, 89.3, 81.9, 76.7, 73.9, 70.4, 63.3, 58.9, 50, 42, 34, 26, 12, -2, -16, -30): y = U(99, z)-1.15; x = L.half(z, y); F.push(T(s*x, y, z) @ RY(s*(pi/2-math.atan2(L.half(z-.2, y)-L.half(z+.2, y), .4)))); F.port(0, 0, 0, 'z+', .15); F.pop()
        for z, y0, y1 in ((59.6, 1.5, .4), (41.6, 3.9, .5), (23.5, 3.9, .5), (22.5, 3.9, .5), (12.2, 3.9, .5), (2.8, 3.9, .5), (-10.9, 3.9, .5), (-19.4, 3.9, .5), (-22, 3.9, .5), (-33.4, 3.9, .5), (-39.4, 3.9, .5), (-55.4, 4.1, .6), (-77.5, 2.0, .7), (-91.5, 1.9, .7)): F.tube([(s*(L.half(z, y)+.1), y, z) for y in (y0, lerp(y0, y1, .5), y1)], .24, 12, 'grey')
        for z in (82.6, 75.5, 68.0, 44.0, 20.6, 1.0, -21.0, -44.5, -61.0):
            y = U(99, z)-.35; q = lambda z_, d: (s*(L.half(z_, y-d)+.22), y-d, z_); F.tube(crank_pts([q(z+5.0, .3), q(z+3.4, .4), q(z+1.6, .75), q(z+.2, .45)]), .075, 7, 'grey'); F.tube([q(z, .1), q(z, 1.0)], .09, 8, 'grey')
        [(lambda x, v, z: F.tube([(s*(x-.02), v, z-.2), (s*(x+.13), v, z-.2), (s*(x+.13), v, z+.2), (s*(x-.02), v, z+.2)], .02, 4, 'grey'))(L.half(120.5-.0*k, 7.9-.36*k), 7.9-.36*k, 120.5) for k in range(18)]
    # the capstan, the lockers at the planking's edge, hatches
    x, z = 0, 102.8; y = U(x, z); F.box(2.6, .08, 2.6, x, y+.04, z, .03, 'grey', RY(.5)); F.lathe([(.95, .05), (.9, .2), (.72, .3), (.72, .95), (.9, 1.05), (.9, 1.2), (.6, 1.28), (0, 1.3)], x, y, z, 'y', 32, 'grey'); [F.beam((.74*math.cos(a), y+.3, z+.74*math.sin(a)), (.8*math.cos(a), y+.95, z+.8*math.sin(a)), .1, .1, 'grey') for a in [2*pi*k/12 for k in range(12)]]
    F.box(3.1, 1.5, 1.9, -1.6, U(1, 90.2)+.75, 90.2, .08, 'grey'); F.box(1.0, 1.7, 1.9, .55, U(1, 90)+.85, 89.6, .05, 'grey'); [F.box(1.02, .06, .06, .55, U(1, 90)+.25*k+.15, 90.57, .01, 'dark') for k in range(7)]
    for x, z in ((3.6, 88.6), (2.0, 78.5), (-7.2, 76.0), (12.0, 47.0), (-11.8, 45.0)): F.box(1.3, .22, 1.0, x, U(x, z)+.1, z, .1, 'grey')
    for x, z in ((-5.4, 69.4), (-1.8, 69.9), (1.9, 69.5), (5.6, 68.8)): y = U(x, z)+.62; F.cyl(.48, 1.3, x, y, z, 'x', 24, .02, 'dark'); [(F.lathe([(.58, 0), (.58, .05), (0, .05)], x+e, y, z, 'x', 24, 'grey'), F.tube([(x+e, y-.62, z-.5), (x+e, y, z), (x+e, y-.62, z+.5)], .04, 5, 'grey')) for e in (-.68, .63)]
    for s in (1, -1): y = U(7, 65); F.lathe([(1.15, 0), (1.15, .5), (1.05, .62), (0, .64)], s*2.7, U(2, 64.3), 64.3, 'y', 30, 'grey'); [F.cyl(.17, 5.0, s*7.2, y+.2+.34*(k//3), 64.2+.36*(k % 3), 'x', 10, .02, 'grey') for k in range(6)]; [F.box(.14, .8, 1.3, s*x, y+.4, 64.5, .02, 'grey') for x in (5.2, 9.2)]
    # the crest at her stem in its frame, the jack staff on its two legs
    y = U(0, 130.8); zz = [126.0, 127.2, 128.4, 129.4, 130.2, 130.8, 131.2, 131.45]; rim = [(ME(z), z) for z in zz]+[(0, 131.56)]; rim = rim+[(-x, z) for x, z in rim[-2::-1]]; hh = lambda z: .06+.85*max(0, (z-126)/5.5)**1.5
    F.loft([[(x*q-(0), U(99, min(z, 131.4))+v*hh(z), z-d) for q, v, d in ((1.0, -.15, 0), (1.03, .5, 0), (1.03, .9, -.03), (1.0, 1.0, 0), (.93, .92, .12), (.9, -.05, .16))] for x, z in rim], 'grey', caps=True)
    F.loft([[(r*math.sin(a)*1.1, y-.05+r*math.cos(a), 131.45+d) for a in [2*pi*k/28 for k in range(28)]] for r, d in ((.55, -.4), (.95, -.05), (1.0, .08), (.9, .14))], 'grey', caps=True); F.push(T(0, y-.05, 131.58)); F.lathe([(.85, 0), (.85, .05), (.62, .09), (.25, .13), (0, .14)], 0, 0, 0, 'z', 32, 'brass'); [(F.push(RZ(2*pi*k/16)), F.box(.18, .5, .05, 0, .52, .07, .02, 'brass'), F.pop()) for k in range(16)]; F.pop()
    F.tube([(0, U(0, 129.6), 129.6), (0, U(0, 129.6)+9.8, 129.9)], .09, 9, 'grey'); [F.rod((q*.8, U(0, 127.8), 127.8), (0, U(0, 129.6)+2.9, 129.68), .045, 6, 'grey') for q in (-1, 1)]
    for z, v in TT[:2]: y = U(0, z)-.3; F.lathe([(6.72, y), (6.72, v-.28), (6.95, v-.24), (6.95, v-.1), (6.7, v-.02), (0, v-.02)], 0, 0, z, 'y', 72, 'grey')
TT = [(52.4, 7.85), (29.65, 10.75), (-65.2, 9.4)]
def crank_pts(p): return fn.bend(p, .5, 4)
import fine as fn


def turret46(b, g):
    """The great triple's house over the picture: smooth plate leaning in to a rolled roof, rounded corners, three swollen canvas roots, the rangefinder's ears right aft."""
    S = dict(jn.H46); S['guns'] = (-2.85, 0, 2.85); S['gun'] = [(r, z if z < 7 else lerp(7, 17.7, (z-7)/11.8)) for r, z in S['gun']]; scrap = P('scrap'); jn.gunhouse(scrap, g, S, False); ty, tz = S['ty'], S['tz']
    foot = [(0, 8.0), (3.9, 7.7), (5.6, 5.2), (6.55, 2.2), (6.8, -1.6), (6.5, -6.4), (5.4, -10.2), (4.2, -11.0), (0, -11.0)]; head = [(0, 3.1), (3.0, 3.0), (4.2, 2.2), (4.8, .8), (5.0, -1.8), (4.8, -6.2), (4.2, -9.4), (3.4, -10.1), (0, -10.1)]
    from implacable import rnd
    A_, B_ = rnd(foot, .7, 4), rnd(head, .7, 4); n = min(len(A_), len(B_)); R = []
    for h, t, o in ((.02, 0, 0), (.5, .1, 0), (1.3, .29, 0), (2.2, .5, 0), (3.0, .7, 0), (3.5, .84, .02), (3.8, .94, .12), (3.98, 1.0, .35), (4.06, 1.0, .8), (4.1, 1.0, 1.6)): R.append([(x, h-.05*max(0, z)*(h > 2), z) for x, z in mb.mirror([(max(0, lerp(p[0], q[0], t)-(o if p[0] > .1 else 0)), lerp(p[1], q[1], t)+(o if p[1] < -5 else -o if p[1] > 4 else 0)) for p, q in zip(A_, B_)])])
    R = [[(x, y*.93, z) for x, y, z in q] for q in R]; b.loft(R, 'grey', caps=True); b.lathe([(6.9, -.1), (6.9, .12), (6.75, .2), (0, .2)], 0, 0, 0, 'y', 72, 'grey')
    for x in S['guns']: g.lathe([(0, 1.6), (.95, 1.7), (1.18, 2.6), (1.15, 3.4), (.98, 4.1), (.82, 4.6), (.8, 4.95), (.74, 5.05), (0, 5.05)], x, ty, tz, 'z', 32, 'canvas'); [g.ring(.72-.035*k, .03, x, ty, tz+5.5+.55*k, 'z', 28, 5, 'grey') for k in range(4)]
    for s in (-1, 1):
        y, z = 2.35, -8.6; X = lambda x, k: [(s*x, y+k*.78*math.copysign(abs(math.sin(a))**.6, math.sin(a)), z+k*1.3*math.copysign(abs(math.cos(a))**.6, math.cos(a))) for a in [2*pi*i/28 for i in range(28)]]; W = [X(4.0, 1.05), X(6.3, 1.0), X(7.7, .9), X(7.9, .84), X(7.95, .7)]; b.loft(W if s < 0 else [q[::-1] for q in W], 'grey', caps=True); b.cube(.8, .9, .05, s*7.2, y, z+1.22, 'dark')
        b.push(T(s*5.95, 1.55, 3.55) @ RY(s*1.15) @ RX(-.4)); b.lathe([(.36, -.1), (.36, .14), (.28, .2), (0, .22)], ax='z', seg=24, mat='grey'); b.pop(); [b.tube([(s*(6.45-.5*v/3.2), v, -5.0), (s*(6.6-.5*v/3.2), v, -5.0), (s*(6.6-.5*v/3.2), v, -5.45), (s*(6.45-.5*v/3.2), v, -5.45)], .022, 4, 'grey') for v in [.5+.35*k for k in range(8)]]
    for x, z, w in ((0, -2.2, 1.3), (-2.4, -6.6, .8)): b.box(w, .5, w*.8, x, 3.9, z, .16, 'grey')
    b.lathe([(.38, 3.6), (.36, 4.2), (.25, 4.35), (0, 4.37)], 2.6, 0, -4.6, 'y', 20, 'grey')
    return S['ty'], S['tz']
