"""Algérie (Remodeled)
Steel Currents: Naval Battles. The Algérie's upperworks, traced off the owner's five pictures of her (2 Jan 2027): one lens and a camera each were
solved for them together off her stem, masts, screws and turrets, and every place and height below was read through them. The two-storeyed bridge with its
two rows of windows round a broken front; the open bridge on its roof and, on two posts over that, the platform that carries two directors;
the oval tower with the lamp's stage, the clock and the winged gallery of her fire control; the funnel under its raked and barred hood; the lamp tower
amidships with a crane at either foot; the stepped gun house abaft it. Outlines run up her port side from aft to forward. Metres: x to port, z from
her middle, y from her waterline."""
from marine import *
from decks import *
from usn_battleship import side
import kitship
_ports = [(c, k, vars(c)[k]) for c in vars(kitship).values() if isinstance(c, type) for k in ('port', 'port_mat') if k in vars(c)]          # others' files read here paint every scuttle's rim their own way
import panzer                                                                            # first: it and hipper_up read each other
from hipper_up import sheet_
from rodney_up import outside
for _c, _k, _v in _ports: setattr(_c, _k, _v)
import usn_cruiser as us
import random

MD = ME = K_ = L = TT = LAMPS = fr = None                                                      # lent by algerie.py


def lend(m): globals().update({k: m[k] for k in ('MD', 'ME', 'K_', 'L', 'TT', 'LAMPS', 'fr')})


def sp(x, z): return lerp(6.85, 7.4, max(0, min(1, z/44)))                                   # her spar deck, which rises forward
B1, B2, B3, OB = 9.85, 12.05, 14.35, 17.45                                                # lower bridge, upper bridge, the open bridge on its roof, the directors' platform
LS, CK, FD = 21.55, 23.75, 25.95                                                          # the lamp's stage, the clock gallery, the walk round the director
L1, L2, L3 = 14.15, 16.6, 11.75                                                           # the lamp tower: its great platform, the top one, the round balconies under it
U1, U2 = 11.9, 10.2                                                                       # the gun house aft: its upper and lower floors
TR = (2.75, 3.05, 25.35)                                                                 # the tower's oval: half breadth, half length, its middle
HX, HZ = 7.85, (24.0, -8.35, -15.1)                                                       # her 100 mm
TX, TZ = 8.35, -2.2                                                                       # her tubes
CX, CZ = 8.75, 4.0                                                                        # the drum her catapult turns on
CL = [(7.5, 31.3), (8.55, -22.2)]                                                         # the closed 37 mm on her main deck
OG = [(4.25, 64.35, None), (2.05, -24.9, U1), (2.1, -28.5, U2)]                           # the open ones: forecastle, upper and lower floors aft


# ---- small things ---------------------------------------------------------------------------------------
def full(o): return o+[(-x, z) for x, z in reversed(o) if abs(x) > 1e-6]
def grow(o, k, zc, kz=None): return [(x*k, zc+(z-zc)*(kz or k)) for x, z in o]
def arc(x, z, r, a0, a1, n=12): return [(x+r*math.sin(a), z+r*math.cos(a)) for a in [lerp(a0, a1, i/n) for i in range(n+1)]]
def round_(pts, r=.5, n=5):
    "an open run with its corners eased"
    q = [pts[0]]
    for a, b, c in zip(pts, pts[1:], pts[2:]):
        u, v = math.dist(a, b), math.dist(b, c); k, m = min(.48, r/max(u, 1e-6)), min(.48, r/max(v, 1e-6)); p, s = [lerp(i, j, k) for i, j in zip(b, a)], [lerp(i, j, m) for i, j in zip(b, c)]
        q += [tuple((1-t)**2*i+2*t*(1-t)*j+t*t*w for i, j, w in zip(p, b, s)) for t in [i/n for i in range(n+1)]]
    return q+[pts[-1]]


def panes(p, a, b, y0, y1, n, sg=(1, -1), fr=.07):
    "a run of her bridge's windows: dark glass from post to post, the posts and the sill standing proud"
    x0, z0, w = wallspot(a, b, 0); l = math.dist(a, b); h = y1-y0
    for s in sg:
        for i in range(n): x, z, _ = wallspot(a, b, (i+.5)/n); p.push(T(s*x, (y0+y1)/2, z) @ RY(s*w)); p.cube(l/n-fr, h-.05, .03, 0, 0, .02, 'glass'); p.pop()
        for i in range(n+1): x, z, _ = wallspot(a, b, i/n); p.push(T(s*x, (y0+y1)/2, z) @ RY(s*w)); p.cube(fr, h+.06, .06, 0, 0, .03, 'grey'); p.pop()
        x, z, _ = wallspot(a, b, .5); p.push(T(s*x, 0, z) @ RY(s*w)); [p.cube(l+.03, .05, .09, 0, v, .035, 'grey') for v in (y0-.02, y1+.02)]; p.pop()


def hole(p, a, b, t, y, r=.16, sg=(1, -1)): ports(p, a, b, y, (t,), r, sg)
def grille(p, x, y, z, a, w, h, n=6):
    "a louvred opening in its frame"
    p.push(T(x, y, z) @ RY(a)); p.box(w+.1, h+.1, .06, 0, h/2, .0, .01, 'grey'); p.cube(w, h, .02, 0, h/2, .032, 'black'); [p.cube(w, .035, .07, 0, h*(k+.5)/n, .05, 'grey', RX(.5)) for k in range(n)]; p.pop()
def mesh_(p, x, y, z, a, w, h):
    "a port closed by a wire lattice"
    p.push(T(x, y, z) @ RY(a)); p.box(w+.1, h+.1, .05, 0, 0, 0, .01, 'grey'); p.cube(w, h, .02, 0, 0, .025, 'black'); n = max(2, round(w/.14)); m = max(2, round(h/.14)); [p.cube(.014, h, .012, w*((k+.5)/n-.5), 0, .04, 'grey') for k in range(n)]; [p.cube(w, .014, .012, 0, h*((k+.5)/m-.5), .04, 'grey') for k in range(m)]; p.pop()
def reel(p, x, y, z, a, r=.5):
    "a hose or wire reel, its two spoked cheeks and the turns between them"
    with p.at(T(x, y, z) @ RY(a)):
        p.cyl(r*.72, .3, 0, r+.1, 0, 'x', 20, .02, 'canvas'); [p.ring(r, .03, e, r+.1, 0, 'x', 22, 5, 'grey') for e in (-.2, .2)]
        for e in (-.2, .2): [p.rod((e, r+.1, 0), (e, r+.1+r*math.cos(t), r*math.sin(t)), .018, 4, 'grey') for t in [pi*k/3 for k in range(6)]]; p.beam((e*1.3, 0, -.3), (e*1.3, r+.1, 0), .05, .05, 'grey'); p.beam((e*1.3, 0, .3), (e*1.3, r+.1, 0), .05, .05, 'grey')
def floatpan(p, x, y, z, a, w=2.7, h=1.05, n=2):
    "a life raft hung on the rails: its pale frame, the slats and the net across it"
    with p.at(T(x, y, z) @ RY(a)):
        [p.box(w, .17, .2, 0, v, .06, .04, 'white') for v in (.085, h-.085)]; [p.box(.17, h-.1, .2, w*(k/n-.5)*.94, h/2, .06, .04, 'white') for k in range(n+1)]
        for k in range(n): c = w*((k+.5)/n-.5)*.94; p.cube(w/n-.14, h-.32, .05, c, h/2, .0, 'canvas'); [p.cube(.02, h-.3, .012, c+(j-2)*(w/n-.2)/5, h/2, .1, 'rail') for j in range(5)]; [p.cube(w/n-.16, .02, .012, c, h*(.3+.2*j), .1, 'rail') for j in range(3)]; p.box(w/n*.5, .1, .05, c, h/2, .05, .02, 'wood')
def shells_(p, x, y, z, a, n=4):
    "ready rounds stood in their rack, points up"
    with p.at(T(x, y, z) @ RY(a)):
        p.box(.2*n+.06, .5, .24, 0, .25, 0, .02, 'grey')
        for k in range(n): X = .2*(k-(n-1)/2); p.lathe([(.06, .4), (.06, 1.02), (.05, 1.06), (.048, 1.14), (.02, 1.32), (0, 1.34)], X, 0, 0, 'y', 8, 'brass')
def locker_(p, x, y, z, w, h, l, a=0.0, lid='grey'):
    with p.at(T(x, y, z) @ RY(a)): p.box(w, h, l, 0, h/2, 0, .03, 'grey'); p.box(w+.08, .07, l+.08, 0, h+.02, 0, .02, lid); [p.cube(.07, .12, .03, e*w*.3, h-.1, l/2+.02, 'dark') for e in (-1, 1)]; [p.cube(.05, h-.1, .02, e*w*.25, h/2, l/2+.01, 'grey') for e in (-1, 1)]
def jar_(p, x, y, z):
    "a smoke float: a yellow drum with its valve"
    p.lathe([(.3, 0), (.34, .06), (.34, .96), (.27, 1.05), (.1, 1.08), (.1, 1.2), (0, 1.21)], x, y, z, 'y', 18, 'canvas'); [p.ring(.345, .016, x, y+v, z, 'y', 18, 4, 'grey') for v in (.3, .7)]
def vent_(p, x, y, z, r=.18, h=.62): p.lathe([(r*.7, 0), (r*.7, h*.62), (r*1.25, h*.66), (r*1.25, h*.84), (r, h*.98), (0, h)], x, y, z, 'y', 14, 'grey')
def bollard(p, x, y, z, a=0.0, k=1.0):
    "her big bollards: two leaning posts with their caps on one plate"
    with p.at(T(x, y, z) @ RY(a) @ Matrix.Scale(k, 4)):
        p.box(.62, .09, 1.9, 0, .045, 0, .03, 'grey')
        for q in (-1, 1): p.push(T(0, .08, q*.55) @ RX(q*.14)); p.lathe([(.25, 0), (.2, .08), (.19, .55), (.27, .6), (.27, .72), (.2, .76), (0, .77)], ax='y', seg=20, mat='grey'); p.pop()
def fairlead(p, x, y, z, a=0.0):
    with p.at(T(x, y, z) @ RY(a)): p.box(.36, .08, 1.5, 0, .04, 0, .03, 'grey'); [(p.push(T(0, .06, q*.45)), p.side([(-.2*q, 0), (.26*q, 0), (.3*q, .3), (.06*q, .5), (-.05*q, .34)][::q], .24, 0, mat='grey'), p.pop()) for q in (-1, 1)]; p.lathe([(.12, .05), (.12, .36), (0, .38)], 0, 0, 0, 'y', 14, 'grey')
def buoy(p, x, y, z, a, r=.37): p.push(T(x, y, z) @ RY(a)); p.ring(r, .075, 0, 0, .09, 'z', 24, 8, 'white'); [p.cube(.17, .16, .1, r*math.cos(t), r*math.sin(t), .09, 'red', RZ(t)) for t in (pi/4, 3*pi/4, 5*pi/4, 7*pi/4)]; p.pop()
def signal(p, x, y, z, a=0.0):
    "a signalling lamp on its pillar"
    with p.at(T(x, y, z) @ RY(a)): p.lathe([(.2, 0), (.2, .05), (.08, .1), (.07, .92), (0, .93)], ax='y', seg=14, mat='grey'); p.tube([(-.26, 1.25, 0), (-.24, 1.0, 0), (0, .92, 0), (.24, 1.0, 0), (.26, 1.25, 0)], .025, 6, 'grey'); p.lathe([(0, -.28), (.14, -.25), (.22, -.1), (.23, .18), (.25, .2), (.25, .25), (.2, .24)], 0, 1.25, 0, 'z', 18, 'grey'); p.lathe([(.2, .2), (0, .21)], 0, 1.25, 0, 'z', 18, 'glass')
def glass_(p, x, y, z, a=0.0):
    "big glasses on their post, a pair of grips under them"
    with p.at(T(x, y, z) @ RY(a)): p.lathe([(.24, 0), (.24, .05), (.12, .12), (.1, .95), (.17, 1.0), (.17, 1.12), (0, 1.14)], ax='y', seg=16, mat='grey'); p.box(.3, .16, .24, 0, 1.24, 0, .03, 'grey'); [p.cyl(.075, .55, q*.1, 1.38, .08, 'z', 14, .012, 'dark') for q in (-1, 1)]; p.handwheel(.13, .2, 1.05, 0, ax='x', mat='dark', knob=False)
def bowl_(p, x, y, z):
    "a white lamp like an upturned bowl on its stalk"
    p.lathe([(.03, -.12), (.03, .02), (.12, .05), (.2, .13), (.21, .19), (.16, .2), (0, .17)], x, y, z, 'y', 18, 'white')
def rail_(p, pts, y, **k): lines_on(p, pts, y, **{'every': 1.3, 'h': 1.0, **k})
def bench(p, x, y, z, a, l=2.2):
    with p.at(T(x, y, z) @ RY(a)):
        for e in (-l/2+.15, l/2-.15): p.tube([(e, 0, .28), (e, .42, .2), (e, .42, -.2), (e, .9, -.34)], .025, 5, 'dark'); p.tube([(e, 0, -.34), (e, .42, -.2)], .025, 5, 'dark')
        [p.box(l, .035, .1, 0, .45, .18-.12*k, .01, 'wood') for k in range(4)]; [p.box(l, .1, .03, 0, .58+.13*k, -.24-.045*k, .01, 'wood', RX(-.3)) for k in range(3)]
def skylight(p, x, y, z, a, w, l, h=.34, mat='white'):
    "a long light in a deck: its pale coaming, the barred glass laid in it, the ribs across"
    with p.at(T(x, y, z) @ RY(a)):
        p.box(w, h, l, 0, h/2, 0, .03, mat); p.cube(w-.42, .02, l-.42, 0, h+.004, 0, 'glass'); [p.cube(.025, .035, l-.42, (w-.42)*((k+.5)/5-.5), h+.012, 0, 'grey') for k in range(5)]; n = max(2, round(l/.5)); [p.cube(w-.42, .03, .025, 0, h+.014, (l-.42)*((k+.5)/n-.5), 'grey') for k in range(n)]; [p.cube(w+.05, .05, .09, 0, h+.0, e*(l/2-.13), mat) for e in (-1, 1)]


# ---- her spar deck ------------------------------------------------------------------------------------------------------------------------
CORE = [(2.4, -43.2), (4.2, -42.2), (5.5, -39.4), (6.5, -33.5), (6.9, -28.0), (6.9, 29.9), (6.0, 33.6), (4.9, 42.2), (3.5, 44.3), (1.6, 45.3)]           # the house along her main deck
SPAR = [(2.5, -43.35), (4.3, -42.35), (5.6, -39.5), (6.6, -33.5), (7.0, -28.0), (7.0, -21.6), (8.3, -20.9), (9.6, -19.8), (10.25, -18.3), (10.25, -6.0), (9.5, -4.6), (7.05, -4.1), (7.05, 17.3), (10.2, 17.3), (10.2, 30.0), (7.05, 31.3), (6.1, 33.7), (5.0, 42.3), (3.55, 44.45), (1.7, 45.45)]


def clip(o, z0, z1):
    "the part of an outline between two stations"
    for zc, k in ((z0, 1), (z1, -1)):
        q = []
        for a, b in zip(o, o[1:]+o[:1]):
            i, j = (a[1]-zc)*k >= 0, (b[1]-zc)*k >= 0
            if i: q.append(a)
            if i != j: t = (zc-a[1])/(b[1]-a[1]); q.append((lerp(a[0], b[0], t), zc))
        o = q
    return o


def spar_plate(A, o):
    "her spar deck: level abaft amidships and rising forward, so laid in lengths, each one flat"
    for z0, z1 in ((-60, 0), (0, 44), (44, 60)): q = clip(o, z0, z1); f = lambda x, z: sp(x, z)-.1; A.prism(q, f, sp, 'grey', top=False); A.prism(q, sp, lambda x, z: sp(x, z)+.001, 'deck', bottom=False)
    A.tube([(x, sp(x, z)-.01, z) for x, z in o], .035, 5, 'grey', closed=True)


def spar(out):
    A = P('Spar_Deck'); A.crease = 30; out.append(A); md = lambda x, z: MD(x, z)-.06
    o = mirror(CORE); A.prism(o, md, lambda x, z: sp(x, z)-.06, 'grey', top=False, bottom=False); A.tube([(x*1.002, MD(x, z)+.05, z) for x, z in o], .05, 5, 'grey', closed=True); spar_plate(A, mirror(SPAR))
    for i, z in ((1, TT[1][0]), (2, TT[2][0])): A.lathe([(3.55, 0), (3.55, .3), (3.68, .34), (3.68, .46), (3.5, .5), (0, .5)], 0, TT[i][1]-.5, z, 'y', 64, 'grey'); A.lathe([(3.5, -1.0), (3.5, .02)], 0, TT[i][1]-.5, z, 'y', 64, 'grey'); A.bolts(40, 3.6, 0, TT[i][1]-.05, z, r=.024)
    for i in (0, 3): z, v = TT[i]; A.lathe([(3.5, -.9), (3.5, -.08), (3.66, -.04), (3.66, .0), (0, .0)], 0, v, z, 'y', 64, 'grey'); A.bolts(40, 3.58, 0, v-.005, z, r=.024)
    a, b = CORE[4], CORE[5]; f = lambda z: (z-a[1])/(b[1]-a[1]); w = lambda q, v, t: ports(A, *q, v, t, .17)
    low = lambda z: MD(7, z)+.14
    for z in (-26.0, -19.0, -11.5, 8.6, 16.4, 21.0, 27.4): doors(A, a, b, low(z), (f(z),), .72, 1.62)
    for z in (-24.4, -21.6, -17.0, -14.5, -9.4, -6.8, -4.6, 1.2, 6.2, 11.0, 13.4, 18.6, 23.6, 25.2): (mesh_(A, 6.92, low(z)+1.05, z, pi/2, .5, .62), mesh_(A, -6.92, low(z)+1.05, z, -pi/2, .5, .62)) if round(z) % 2 else ports(A, a, b, low(z)+1.25, (f(z),), .17)
    for (q, e), ts, k in (((CORE[2], CORE[3]), (.3, .78), (.55,)), ((CORE[3], CORE[4]), (.25, .8), (.55,))):
        for t in ts: x, z, h = wallspot(q, e, t); [mesh_(A, s*x, low(z)+1.05, z, s*h, .5, .62) for s in (1, -1)]
        ports(A, q, e, low(-36)+1.25, k, .17)
    doors(A, CORE[1], CORE[2], low(-41), (.62,), .72, 1.62); ports(A, CORE[1], CORE[2], low(-41)+1.3, (.2,), .17); doors(A, CORE[6], CORE[7], low(38), (.16, .74), .72, 1.62); ports(A, CORE[6], CORE[7], low(38)+1.3, (.34, .5, .62), .17); ports(A, CORE[7], CORE[8], low(43)+1.3, (.4,), .17); doors(A, CORE[5], CORE[6], low(32), (.5,), .72, 1.62)
    for s in (1, -1):
        # where the torpedo air flasks, hoses and ladders hang, the reels before her after house's ladder
        x, z, h = wallspot(CORE[1], CORE[2], .1); A.cyl(.3, 2.2, s*(x+.35), low(z)+1.55, z, 'x', 20, .1, 'grey', RY(0)) if False else A.lathe([(0, -1.1), (.2, -1.06), (.3, -.9), (.3, .9), (.2, 1.06), (0, 1.1)], s*3.0, low(-43)+1.6, -43.15, 'x', 20, 'grey')
        for e in (.9, 1.1): A.tube([(s*1.6, low(-43)+e, -43.25), (s*3.6, low(-43)+e, -43.0), (s*4.5, low(-42)+e, -42.2)], .035, 6, 'grey')
        c = (s*2.55, MD(3, 45)+1.5, 45.05); A.push(T(*c) @ RY(s*.62)); A.lathe([(0, -.95), (.17, -.91), (.26, -.78), (.26, .78), (.17, .91), (0, .95)], 0, 0, .3, 'x', 20, 'grey'); [A.box(.08, .6, .32, e, 0, .2, .02, 'grey') for e in (-.55, .55)]; A.pop(); [A.tube([(s*3.9, low(43)+v, 43.9), (s*4.75, low(42)+v, 42.5), (s*5.3, low(38)+v, 38.9)], .035, 6, 'grey') for v in (.95, 1.25)]
        A.stairs((s*7.15, MD(6.8, -38.6), -38.8), (s*6.75, sp(0, -35), -35.6), .72); reel(A, s*7.35, MD(7, -34.2), -34.0, 0, .5); reel(A, s*7.3, MD(7, -14), -13.2, 0, .5); reel(A, s*7.3, MD(7, -20), -18.6, 0, .5); reel(A, s*7.35, MD(7, 26), 25.9, 0, .45)
        A.rod((s*6.55, MD(6.5, -38)+.1, -36.4), (s*6.9, sp(0, -35)+.3, -36.4), .06, 7, 'grey')
        A.stairs((s*7.6, MD(7.6, 20.4), 20.3), (s*7.6, sp(0, 20), 23.4), .7) if s < 0 else None; A.stairs((s*7.5, MD(7.5, 12.6), 12.9), (s*7.5, sp(0, 16), 16.9), .7)
        for z, x in ((40.2, 6.1), (-29.6, 7.7), (-41.2, 5.6), (35.2, 7.0), (9.8, 7.5)): jar_(A, s*x, MD(x, z), z)
        # her posts along the open lengths and their knees, the beams they carry
        for z in (-18.2, -14.9, -11.6, -8.3, -5.6, 18.0, 21.3, 24.6, 27.8, 29.9):
            x = 10.05 if z > -17 else 9.9; A.beam((s*x, md(x, z), z), (s*x, sp(x, z)-.1, z), .13, .13, 'grey'); A.beam((s*6.9, sp(x, z)-.19, z), (s*x, sp(x, z)-.17, z), .09, .17, 'grey'); A.side([(z+.06, sp(x, z)-.1), (z+.5, sp(x, z)-.1), (z+.06, sp(x, z)-.55)], .03, s*x, mat='grey'); A.side([(z-.5, sp(x, z)-.1), (z-.06, sp(x, z)-.1), (z-.06, sp(x, z)-.55)], .03, s*x, mat='grey')
        A.beam((s*10.15, sp(10, -12)-.18, -18.2), (s*10.15, sp(10, -12)-.18, -6.0), .08, .2, 'grey'); A.beam((s*10.1, sp(10, 17)-.18, 17.4), (s*10.1, sp(10, 30)-.18, 30.0), .08, .2, 'grey')
        # her rails, the rafts hung on them
        R = lambda q, **k: rail_(A, side(q, s) if s > 0 else [(-x, z) for x, z in q], sp, **{'wires': 3, 'every': 1.45, **k})
        R([(2.6, -43.2), (4.2, -42.2), (5.5, -39.4), (6.5, -33.5), (6.9, -28.0), (6.9, -21.7), (8.25, -21.0), (9.5, -19.9), (10.13, -18.3), (10.13, -6.3), (9.45, -5.3), (7.1, -4.95)]); R([(10.08, 19.2), (10.08, 29.95), (7.0, 31.2), (6.0, 33.6), (4.9, 42.2), (3.5, 44.3)]); R([(7.0, 11.0), (7.0, 16.6)] if s > 0 else [(7.0, -4.1), (7.0, 16.6)]); [floatpan(A, -7.05, sp(0, z)+.1, z, -pi/2, 2.5) for z in ((6.2, 2.2, -2.3) if s < 0 else ())]
        for z in (-19.0, -11.9, -5.1) if False else (-11.9, -18.0): floatpan(A, s*10.2, sp(0, z)+.1, z, s*pi/2)
        floatpan(A, s*6.62, sp(0, 32.6)+.1, 32.6, s*(pi/2-.36), 2.8)
        for z in (-17.6, -14.3, -10.9, -7.2): x = ME(z)-.14; floatpan(A, s*x, MD(x, z)+.1, z, s*pi/2, 2.6)
        # under the gallery: the reload gear's trolley rails and lockers
        for z in (19.6, 27.0): A.locker(s*7.25, MD(7, z)+.02, z, 1.5, 1.3, .5, s*pi/2, 'grey')
        for z in (-16.2, 24.0): vent_(A, s*9.3, MD(9.3, z), z, .24, .8)
    # the drums her catapult turns on: a round house with a ring of lights under its roof
    for s in (1, -1):
        b, r, t = MD(CX, CZ)-.05, 1.62, 6.62; A.lathe([(r+.06, 0), (r+.06, .1), (r, .12), (r, t-b-.5), (r+.34, t-b-.1), (r+.34, t-b), (0, t-b+.12)], s*CX, b, CZ, 'y', 48, 'grey')
        for k in range(30): a = 2*pi*k/30; A.push(T(s*CX, t-.34, CZ) @ RY(a)); A.cube(.17, .17, .02, 0, 0, r+.15, 'black', RX(.7)); A.pop()
        for a in (.5, 1.35, 2.3): mesh_(A, s*(CX+(r+.0)*math.sin(a)), b+1.25, CZ+r*math.cos(a), s*a if s > 0 else -a, .55, .95)
        A.push(T(s*CX, b+.14, CZ) @ RY(-s*.4)); A.door(0, 0, r, 'z+', .7, 1.6); A.pop()
        q = [(6.9, 6.2), (10.1, 6.2), (10.1, 8.6), (6.9, 8.6)]; A.prism(q if s > 0 else [(-x, z) for x, z in q[::-1]], lambda x, z: sp(x, z)-.66, lambda x, z: sp(x, z)-.56, 'grey'); [A.beam((s*9.95, MD(9.9, z), z), (s*9.95, sp(0, z)-.66, z), .1, .1, 'grey') for z in (6.4, 8.4)]


CAT = (8.05, 8.84, CZ); CAT_A, CAT_B = -4.25, 18.55
def catapult(out):
    """Her catapult as the picture has it: a box girder of lattice under a plate pierced with round holes, plated in at both ends, the sheave at its
    fore end, footboards along its outer side; it stands on the roof of the drum and trains in the game (seaplaneFits.js takes it off her by `own`)."""
    G = P('Catapult'); G.crease = 32; out.append(G); G.push(T(CAT[0], 0, 0)); w, y1, y0, a, b = .66, CAT[1]-.1, 7.5, CAT_A, CAT_B; n = 21; zs = [lerp(a+.25, b-1.55, i/n) for i in range(n+1)]
    for s in (1, -1):
        G.beam((s*w, y1-.06, a), (s*w, y1-.06, b), .07, .14, 'grey'); G.beam((s*w, y0+.06, a), (s*w, y0+.06, b-.4), .09, .12, 'grey'); G.beam((s*.5, CAT[1]-.05, a), (s*.5, CAT[1]-.05, b), .08, .09, 'grey')
        for z0, z1 in zip(zs, zs[1:]): G.beam((s*w, y0+.1, z0), (s*w, y1-.1, z0), .055, .07, 'grey'); G.beam((s*w, y0+.1, z0), (s*w, y1-.1, z1), .045, .05, 'grey')
        # the plated fore end with its oval hole, the plated after end
        o = [(a+.02, y0), (a+.28, y0), (a+.28, y1), (a+.02, y1)]; G.side(o, .04, s*w, mat='grey'); O = []; m = 24; zc, yc, rz, ry = b-.72, (y0+y1)/2+.06, .46, .3
        I = [(zc+rz*math.cos(t), yc+ry*math.sin(t)) for t in [2*pi*k/m for k in range(m)]]
        for k in range(m): t = 2*pi*k/m; c, q = math.cos(t), math.sin(t); e = min((.72 if c > 0 else .85)/max(abs(c), 1e-6), ((y1-yc) if q > 0 else (yc-y0-.06))/max(abs(q), 1e-6)); O.append((zc+c*e, yc+q*e))
        for x, f in ((s*(w+.02), s > 0), (s*(w-.02), s < 0)): G.add([(x, v, z) for z, v in O]+[(x, v, z) for z, v in I], [((k, m+k, m+(k+1) % m, (k+1) % m) if f else ((k+1) % m, m+(k+1) % m, m+k, k)) for k in range(m)], 'grey')
        G.tube([(s*w, v, z) for z, v in I], .03, 5, 'grey', closed=True)
    G.box(2*w, y1-y0, .05, 0, (y0+y1)/2, a, .01, 'grey'); G.loft([[(e*(w+.02), v, z) for e, v in ((-1, c-.03), (1, c-.03), (1, c+.03), (-1, c+.03))] for c, z in ((y0+.06, b-1.5), (y0+.1, b-.5), (y0+.35, b-.06), (y1-.2, b), (y1, b-.02))], 'grey')
    # the plate along its top: round holes abaft, plain forward
    hz = [10.7-1.06*k for k in range(14)]; hw = w+.03; edge = [hz[0]+.53]+[z-.53 for z in hz]; m = 20; r = .33
    for z, hi, lo in zip(hz, edge, edge[1:]):
        hl = (hi-lo)/2; zm = (hi+lo)/2; I = [(r*1.15*math.cos(2*pi*k/m), zm+r*math.sin(2*pi*k/m)) for k in range(m)]; O = []
        for k in range(m): c, q = math.cos(2*pi*k/m), math.sin(2*pi*k/m); e = min(hw/max(abs(c), 1e-6), hl/max(abs(q), 1e-6)); O.append((c*e, zm+q*e))
        for v, f in ((y1+.03, 1), (y1, -1)): G.add([(x, v, q) for x, q in O]+[(x, v, q) for x, q in I], [((k, m+k, m+(k+1) % m, (k+1) % m) if f < 0 else ((k+1) % m, m+(k+1) % m, m+k, k)) for k in range(m)], 'grey')
        G.tube([(x, y1+.02, q) for x, q in I], .025, 4, 'grey', closed=True)
    G.box(2*hw, .03, b-edge[0], 0, y1+.015, (b+edge[0])/2, .005, 'grey'); G.box(2*hw, .03, edge[-1]-a, 0, y1+.015, (a+edge[-1])/2, .005, 'grey') if edge[-1]-a > .05 else None
    for z0, z1 in zip(zs, zs[1:]): G.beam((-w, y0+.06, z0), (w, y0+.06, z0), .06, .08, 'grey'); G.beam((-w, y0+.06, z0), (w, y0+.06, z1), .04, .05, 'grey')
    G.cyl(.09, 2.3, -.28, y1+.13, 14.4, 'z', 12, .02, 'grey'); G.cyl(.16, 5.2, 0, y0+.45, 6.2, 'z', 16, .03, 'grey'); G.cyl(.1, 4.6, .3, y0+.38, 5.4, 'z', 12, .03, 'dark')
    for e in (-.28, .28): G.side([(17.0, y1+.02), (18.2, y1+.02), (17.95, y1+.26), (17.25, y1+.26)], .05, e, mat='grey')
    G.ring(.3, .05, 0, y1+.0, 17.6, 'x', 24, 6, 'grey'); [G.rod((0, y1-.28*math.cos(t), 17.6-.28*math.sin(t)), (0, y1+.28*math.cos(t), 17.6+.28*math.sin(t)), .02, 5, 'grey') for t in (0, pi/3, 2*pi/3)]
    for z0, z1, v in ((17.2, 12.9, y0+.16), (12.9, 5.3, y0-.02), (3.1, -1.9, y0-.02), (-1.9, -4.0, y0+.3)):
        G.box(.42, .035, z0-z1, w+.27, v, (z0+z1)/2, .005, 'grey'); [G.beam((w, v-.03, z), (w+.46, v-.03, z), .05, .05, 'grey') for z in (z0-.2, (z0+z1)/2, z1+.2)]
    G.lathe([(0, 6.73), (.95, 6.73), (.95, 6.86), (.62, 6.9), (.56, 7.3), (.8, 7.42), (.8, 7.5), (0, 7.5)], 0, 0, CZ, 'y', 36, 'grey'); G.pop()


def deck_gear(out):
    """What stands on it: the rails her aircraft's trolleys run on and the cradles, the long screen before the lamp tower, lockers, her motor boats, the 100 mm seats."""
    A = P('Spar_Fittings'); out.append(A); y = sp(0, 0)
    A.lathe([(3.4, .012), (3.4, .03), (3.3, .03), (3.3, .012)], 0, y, .6, 'y', 60, 'dark'); [A.beam((x-1.6, y+.03, -3.4), (x-1.6, y+.03, 5.6), .09, .07, 'dark') for x in (-1.2, 1.2)]; [A.lathe([(.1, 0), (.1, .12), (0, .13)], x, y, z, 'y', 12, 'canvas') for x, z in ((1.0, 2.6), (2.0, 1.2), (.3, -.6), (-1.4, 3.3))]
    for x, z, a in ((-4.9, 1.6, .2),):                                                    # a trolley's trestle, folded up at the edge of the deck
        with A.at(T(x, y, z) @ RY(a)):
            for e in (-1.3, 1.3): A.rod((e, 0, -.8), (e*.7, 1.7, .1), .04, 6, 'grey'); A.rod((e, 0, .9), (e*.7, 1.7, .1), .04, 6, 'grey'); A.rod((e, .1, -.8), (e, .1, .9), .035, 6, 'grey')
            A.rod((-1.3, 0, -.8), (.9, 1.7, .1), .035, 6, 'grey'); A.rod((1.3, 0, .9), (-.9, 1.7, .1), .035, 6, 'grey'); A.rod((-.9, 1.7, .1), (.9, 1.7, .1), .045, 6, 'grey'); A.rod((-1.3, .1, .9), (1.3, .1, .9), .035, 6, 'grey')
    with A.at(T(1.9, y, -4.9) @ RY(-.12)): A.box(7.0, 1.3, .9, 0, .65, 0, .04, 'grey'); A.box(7.1, .08, 1.0, 0, 1.32, 0, .02, 'grey'); [A.cube(.06, 1.2, .03, -3.2+.8*k, .65, .46, 'grey') for k in range(9)]; [A.cube(.06, 1.2, .03, -3.2+.8*k, .65, -.46, 'grey') for k in range(9)]
    for s in (1, -1):
        for z in (-11.5, -13.7): A.box(1.9, 1.75, 2.0, s*3.75, y+.87, z, .03, 'grey'); [A.cube(.03, 1.6, .05, s*4.71, y+.87, z+e, 'grey') for e in (-.95, 0, .95)]; A.box(2.0, .55, 2.06, s*3.75, y+1.98, z, .05, 'white'); [A.cube(2.04, .04, .05, s*3.75, y+1.98+e, z+f_, 'canvas') for e in (-.16, .0, .16) for f_ in (-1.02, 1.02)]; [A.cube(.05, .04, 2.0, s*4.76, y+1.98+e, z, 'canvas') for e in (-.16, 0, .16)]
        for z, n in ((-16.9, 5), (-10.4, 5), (-6.1, 4) if False else (-16.9, 5)): shells_(A, s*5.5, y, z, s*.2, n)
        for z in HZ:
            A.lathe([(1.62, -.05), (1.62, .03), (1.3, .04), (0, .04)], s*HX, sp(HX, z), z, 'y', 48, 'grey'); shells_(A, s*(HX-1.0), sp(0, z), z-2.25, .1, 4); shells_(A, s*(HX+.9), sp(0, z), z-2.3, -.1, 4)
        locker_(A, s*5.9, y, -18.9, 1.2, .8, .7, 0); locker_(A, s*5.6, y, -4.9, 1.0, .5, 1.0, .4); vent_(A, s*6.0, y, -7.4, .3, 1.0); locker_(A, s*6.2, y, 1.9, .9, .25, 2.6); locker_(A, s*4.9, sp(0, -33.4), -33.6, 1.3, .5, 1.0, .3, 'white'); vent_(A, s*5.2, sp(0, -37), -36.6, .22, .7); vent_(A, s*3.6, sp(0, -42), -41.6, .22, .7)
        # her motor boats, white over grey, stood in chocks beside the gun house
        motorboat(A, s*4.75, y+.34, -23.2, 11.3, 2.7, 1.5); [A.side([(z-.12, y), (z+.12, y), (z+.1, y+.95), (z-.1, y+.95)], .09, s*(4.75+q*.95), mat='grey') for z in (-27.0, -23.6, -20.4) for q in (-1, 1)]; [A.beam((s*3.8, y+.2, z), (s*5.7, y+.2, z), .1, .3, 'grey') for z in (-27.0, -23.6, -20.4)]


def motorboat(p, x, y, z, L_=11.9, B_=2.75, H=1.5):
    """One of her motor boats, bow forward: a dark bottom, a pale side under a rope fender, teak decks, the white cowl over her engine and the glazed cabin aft."""
    n, m = 26, 9
    def at(t, u): k = max(0, t); a = B_/2*(1-.99*k**2.5)*(1-.16*max(0, -t)**2); sh = H*(1+.28*k*k+.04*max(0, -t)); return max(.012, a*math.sin(pi/2*min(1, 1.1*u))**lerp(.55, 1.3, k) if u else .03), lerp(.42*k**4, sh, u**1.25), t*L_/2-.07*L_*(1-u)*k**4
    S = [-1+2*i/n for i in range(n+1)]; w = m+1
    with p.at(T(x, y, z)):
        for s in (1, -1):
            V = [(s*a, b, c) for t in S for a, b, c in [at(t, j/m) for j in range(w)]]; F = [(i*w+j, i*w+j+1, (i+1)*w+j+1, (i+1)*w+j) for i in range(n) for j in range(m)]; F = [f[::-1] for f in F] if s > 0 else F; k = lambda f: f[0] % w < 4 if s < 0 else f[3] % w < 4
            lo = [f for f in F if min(q % w for q in f) < 4]; hi = [f for f in F if min(q % w for q in f) >= 4]; p.add(V, lo, 'dark'); p.add(V, hi, 'grey'); p.tube([(s*(a+.03), b-.14, c) for a, b, c in [at(t, 1) for t in S[:-1]]], .055, 6, 'wood'); p.tube([(s*a, b, c) for a, b, c in [at(t, 1) for t in S]], .03, 5, 'wood')
        r = [at(t, 1) for t in S]; V = [(s*a, b-.02, c) for a, b, c in r for s in (1, -1)]; p.add(V, [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(n)], 'wood'); V = [(s*a, b, c) for a, b, c in [at(-1, j/m) for j in range(w)] for s in (1, -1)]; p.add(V, [(2*j, 2*j+1, 2*j+3, 2*j+2) for j in range(m)], 'grey')
        d = H-.03; o = [(.02, 3.7), (.5, 3.2), (.95, 2.2), (1.0, .6), (.95, -.1)][::-1]; q = mirror(o); p.loft([[(a, d, c) for a, c in q], [(a*.97, d+.42, c*.98) for a, c in q], [(a*.7, d+.66, c*.9+.05) for a, c in q]], 'white')
        for s in (1, -1): [(p.push(T(s*.985, d+.25, c) @ RY(s*pi/2)), p.lathe([(.11, 0), (.11, .02), (0, .025)], 0, 0, .0, 'z', 14, 'glass'), p.pop()) for c in (.3, 1.2, 2.1)]
        q = mirror([(.92, -3.3), (.95, -3.2), (.95, -.55), (.9, -.45)]); p.prism(q, d, d+.82, 'white', bottom=False); p.prism(mirror([(1.0, -3.4), (1.0, -.35)]), d+.82, d+.9, 'white')
        for s in (1, -1): [p.cube(.02, .42, .5, s*.96, d+.42, c, 'glass') for c in (-2.7, -2.0, -1.3)]; p.tube([(s*.93, d+1.02, -3.3), (s*.93, d+1.02, -.45)], .016, 4, 'brass'); [p.rod((s*.93, d+.88, c), (s*.93, d+1.02, c), .012, 4, 'brass') for c in (-3.3, -1.9, -.45)]
        [p.cube(.5, .42, .02, e, d+.42, -.44, 'glass') for e in (-.35, .35)]; p.tube([(-.5, d+.6, .1), (-.5, d+1.05, -.1), (.5, d+1.05, -.1), (.5, d+.6, .1)], .022, 5, 'white'); p.lathe([(.12, 0), (.1, .5), (.17, .7), (0, .72)], .35, d+.55, 1.7, 'y', 12, 'brass'); buoy(p, 0, d+.72, 1.1, 0, .25) if False else p.ring(.27, .06, -.3, d+.7, 1.1, 'y', 18, 6, 'red')
        p.tube([(-1.0, H+.02, -5.5), (-1.0, H+.75, -5.55), (1.0, H+.75, -5.55), (1.0, H+.02, -5.5)], .022, 5, 'brass'); p.rod((0, H, -5.7), (0, H+1.7, -6.1), .022, 5, 'white'); p.cube(1.5, .05, 1.0, 0, H+.02, -4.6, 'wood'); p.lathe([(.16, 0), (.05, .4), (0, .42)], 0, H+.18, 3.9, 'y', 12, 'white'); p.tube([(-.25, H+.1, 5.2), (0, H+.5, 5.2), (.25, H+.1, 5.2)], .02, 5, 'brass')
        for e in (-.35, .35): p.lathe([(0, -.2), (.06, -.18), (.06, .1), (0, .12)], e, .28, -5.75, 'z', 8, 'dark')


# ---- her bridge ----------------------------------------------------------------------------------------------------------------------------
H0 = [(3.2, 22.6), (3.35, 22.8), (3.35, 33.9), (1.55, 35.3)]                              # the house under it
F1 = [(3.35, 21.8), (4.45, 21.8), (5.15, 31.4), (4.95, 32.35), (3.15, 34.25), (2.45, 34.95), (1.55, 35.42)]           # the lower bridge's edge
F2 = [(3.1, 24.4), (4.55, 24.4), (5.15, 31.4), (4.95, 32.35), (3.15, 34.25), (2.45, 34.95), (1.55, 35.42)]           # the upper's
BAY = [(2.55, 20.8), (2.95, 21.15), (3.1, 24.4)]                                          # the signalmen's stand that runs out abaft the tower
LV = [(2.0, 19.2), (2.4, 19.5), (2.6, 22.6)]


def bridge(out):
    B = P('Bridge'); B.crease = 30; out.append(B); q = H0; B.prism(mirror(q), lambda x, z: sp(x, z)-.05, B1-.1, 'grey', top=False, bottom=False); B.tube([(x*1.004, sp(x, z)+.05, z) for x, z in mirror(q)], .045, 5, 'grey', closed=True)
    v = sp(0, 30)+.14; doors(B, q[1], q[2], v, (.13, .42, .79), .74, 1.62); ports(B, q[1], q[2], v+1.25, (.05, .28, .6, .93), .18); doors(B, q[2], q[3], v, (.62,), .74, 1.62); ports(B, q[2], q[3], v+1.45, (.22,), .18); [mesh_(B, s*3.36, v+1.1, z, s*pi/2, .6, 1.1) for s in (1, -1) for z in (29.2, 24.9)]
    buoy(B, 3.4, v+.95, 33.4, pi/2); buoy(B, -3.4, v+.95, 33.4, -pi/2)
    # the lower bridge: its deck, the bulwark that is one plate with the wall under the windows, open at the sides abaft them
    deck_plate(B, mirror(F1), B1, .1); o = F1; band = o[1:]; W = lambda o, y0, y1, c='grey': (sheet_(B, [[(x, y, z) for x, z in o] for y in (y0, y1)], c), sheet_(B, [[(x, y, z) for x, z in outset(o, -.05)][::-1] for y in (y0, y1)], c)) if False else None
    for s in (1, -1): shield(B, side(band, s) if s > 0 else [(-x, z) for x, z in band[::-1]], B1-.1, 11.25, every=1.05)
    shield(B, [(1.55, 35.42), (-1.55, 35.42)], B1-.1, 11.25, every=1.05); nose = o[3:]; w0 = (4.1, 33.27)
    run = [w0]+o[4:]
    for s in (1, -1): B.wall(side(run, s), 11.25, B2-.09, .05, 'grey')
    B.wall([(1.55, 35.42), (-1.55, 35.42)], 11.25, B2-.09, .05, 'grey')
    e = (3.8, 33.58); [panes(B, a, b, 11.33, 11.9, 1) for a, b in ((w0, e), (e, o[4]), (o[4], o[5]), (o[5], o[6]))]; [(B.wall(side([(3.2, 32.3), w0], s), B1, B2-.09, .05, 'grey'), B.wall(side([(3.2, 30.4), (3.2, 32.3)], s), B1, B2-.09, .05, 'grey')) for s in (1, -1)]
    panes(B, (1.55, 35.42), (-1.55, 35.42), 11.33, 11.9, 3, (1,))
    # its inner wall, with the ways in
    i = [(2.9, 22.4), (3.2, 22.7), (3.2, 30.4)]; B.prism(mirror(i), B1, B2-.08, 'grey', top=False, bottom=False); doors(B, i[1], i[2], B1+.12, (.16, .62), .72, 1.6); ports(B, i[1], i[2], B1+1.4, (.06, .34, .46, .8, .93), .17); doors(B, (0, 30.4), (3.2, 30.4), B1+.12, (), sides=(1,)); [(B.push(T(s*1.9, B1+.12, 30.4)), B.door(0, 0, 0, 'z+', .7, 1.6), B.pop()) for s in (1, -1)]
    # the signal stand's louvred house behind, and the deck it stands on
    for s in (1, -1):
        for z in (23.4, 26.3, 29.1, 31.9): x = lerp(4.45, 5.0, (z-22)/9.5)-.12; B.beam((s*x, sp(x, z), z), (s*x, B1-.1, z), .12, .12, 'grey'); B.beam((s*3.3, B1-.19, z), (s*x, B1-.17, z), .07, .16, 'grey'); B.side([(z+.06, B1-.11), (z+.5, B1-.11), (z+.06, B1-.6)], .03, s*x, mat='grey'); B.side([(z-.5, B1-.11), (z-.06, B1-.11), (z-.06, B1-.6)], .03, s*x, mat='grey')
        x0 = 4.5; B.beam((s*4.95, B1, 31.55), (s*4.95, B2-.1, 31.55), .1, .1, 'grey')
        for z in (23.0, 26.0, 28.8): B.beam((s*lerp(4.45, 5.05, (z-22)/9.5), 11.2, z), (s*lerp(4.5, 5.05, (z-22)/9.5), B2-.1, z), .08, .08, 'grey')
        # her steaming lights in their red and green boxes
        c = 'red' if s > 0 else 'dark'; B.box(.5, .1, 1.15, s*5.33, 12.16, 31.6, .02, 'grey'); B.cube(.04, .62, 1.15, s*5.2, 12.5, 31.6, c); B.cube(.44, .62, .03, s*5.4, 12.5, 31.08, c); B.cube(.46, .64, .03, s*5.4, 12.5, 31.04, 'grey'); x = s*5.46; B.lathe([(.17, 0), (.17, .1), (.14, .11)], x, 12.21, 31.38, 'y', 16, 'grey'); B.lathe([(.14, .1), (.14, .32)], x, 12.21, 31.38, 'y', 16, c); B.lathe([(.14, .32), (.18, .33), (.15, .42), (.06, .48), (.06, .54), (0, .55)], x, 12.21, 31.38, 'y', 16, 'grey')
        B.tube([(s*5.2, B1-.3, 32.0), (s*5.45, B1-.42, 30.9), (s*5.3, B1-.35, 27.5), (s*4.8, B1-.3, 22.4)], .035, 6, 'grey')
        # the gear behind the bulwark: lockers, lamps, glasses, hoses, buoys
        glass_(B, s*4.3, B1, 29.9, s*pi/2); signal(B, s*4.2, B1, 27.6, s*pi/2); locker_(B, s*4.0, B1, 25.3, 1.4, .8, .5, s*pi/2); buoy(B, s*3.24, B1+1.2, 25.3, s*pi/2); voicepipes(B, s*4.6, B1, 28.9, s*pi/2, 3, 1.1); reel(B, s*3.9, B1, 23.3, pi/2, .36)
        # on the spar deck round its foot: the big lockers, the paravane gear
        locker_(B, s*2.5, sp(0, 36.4), 36.6, 1.7, 1.5, 1.1, s*.55); locker_(B, s*4.3, sp(0, 33.6), 33.3, 1.3, .75, 1.2, s*.7); locker_(B, s*4.35, sp(0, 30.4), 30.3, 1.1, 1.35, 2.6, 0); locker_(B, s*4.3, sp(0, 26.6), 27.2, 1.0, 1.3, 1.7, 0); B.lathe([(.12, 0), (.1, .7), (.16, .74), (0, .82)], s*4.6, sp(0, 32), 32.1, 'y', 10, 'red'); K_raft(B, s)
        B.stairs((s*4.05, sp(0, 22.5), 21.0), (s*4.05, B1, 23.9), .7); locker_(B, s*6.1, sp(0, 35), 34.0, 1.0, .45, .8, .5)
        for z, n in ((21.6, 4),): shells_(B, s*3.6, sp(0, z), z-1.0, 0, n)
    lower = [(x, z) for x, z in LV]; B.prism(mirror(lower), B1, B2-.1, 'grey', top=False, bottom=False); [grille(B, s*2.5, B1+.35, z, s*pi/2+(-s*.06), 1.25, 1.35, 9) for s in (1, -1) for z in (20.35, 21.75)]; grille(B, 0, B1+.35, 19.2, pi, 3.2, 1.35, 9); deck_plate(B, mirror([(2.2, 19.0), (2.6, 19.3), (3.35, 21.8)]), B1, .1); deck_plate(B, mirror([(2.15, 19.1), (2.5, 19.4), (2.75, 22.0)]), B2-.1, .08); [B.beam((s*2.2, sp(0, 20), 19.4), (s*2.2, B1-.1, 19.4), .12, .12, 'grey') for s in (1, -1)]
    upper(B)


def K_raft(B, s):
    "a pair of stretchers and a stack of floats against the house's side"
    for k in range(3): B.ring(.34, .03, s*3.6, sp(0, 31.8)+.5+.0*k, 31.6-.42*k, 'x', 18, 5, 'grey')


def upper(B):
    """The upper bridge: windows round its front, open wings with the white screens of the signalmen's stand abaft; the open bridge on its roof."""
    deck_plate(B, mirror(F2), B2, .1); o = F2; w0 = (3.15, 34.25); lo, hi, top = 13.6, 14.18, B3-.1
    for s in (1, -1): shield(B, side([(3.1, 24.4)]+o[1:], s) if s > 0 else [(-x, z) for x, z in ([(3.1, 24.4)]+o[1:])[::-1]], B2-.1, lo-.05, every=1.05)
    shield(B, [(1.55, 35.42), (-1.55, 35.42)], B2-.1, lo-.05, every=1.05); nose = o[4:]
    for s in (1, -1): B.wall(side(nose, s), lo-.05, top, .05, 'grey')
    B.wall([(1.55, 35.42), (-1.55, 35.42)], lo-.05, top, .05, 'grey'); panes(B, (1.55, 35.42), (-1.55, 35.42), lo, hi, 3, (1,)); [panes(B, a, b, lo, hi, 1) for a, b in zip(nose, nose[1:])]
    # the roof, which is the open bridge's deck: the screen that closes the wing, the sunk wall behind it
    R = [(2.45, 22.9), (2.55, 29.6), (2.64, 33.1), (3.2, 34.3), (2.5, 35.0), (1.58, 35.5)]; deck_plate(B, mirror(R), B3, .1)
    i = [(2.3, 22.9), (2.45, 23.2), (2.55, 32.9)]; B.prism(mirror(i[:2]+[(2.5, 30.6)]), B2, B3-.1, 'grey', top=False, bottom=False); [B.wall(side([(2.5, 30.6), (2.56, 32.95)], s), B2, B3-.1, .05, 'grey') for s in (1, -1)]; doors(B, i[1], (2.5, 30.6), B2+.12, (.3,), .7, 1.6); ports(B, i[1], (2.5, 30.6), B2+1.45, (.12, .5), .17); [(B.push(T(s*1.5, B2+.12, 30.6)), B.door(0, 0, 0, 'z+', .7, 1.6), B.pop()) for s in (1, -1)]
    for s in (1, -1):
        B.wall(side([(2.56, 32.95), w0], s), B2, top, .05, 'grey'); B.push(T(s*2.87, B2+.14, 33.62) @ RY(s*2.0)); B.door(0, 0, .03, 'z+', .7, 1.6); B.pop(); [B.cube(.03, .2, w, s*(2.515+.03*(z > 30.6)), B3-.33, z, 'black') for z, w in ((32.5, .62), (31.5, .85), (29.9, .6))]; B.tube([(s*2.56, B3-.14, 26.8), (s*2.62, B3-.14, 32.95)], .035, 5, 'grey')
        B.push(T(0, 0, 0)); B.rungs(s*2.52, B2+.3, B3+.5, 28.3, 'x+' if s > 0 else 'x-', .42, .33, .11); B.pop(); bowl_(B, s*4.72, 13.55, 32.3); signal(B, s*4.35, B2, 29.6, s*1.2); glass_(B, s*3.95, B2, 26.1, s*pi/2); voicepipes(B, s*4.6, B2, 28.0, s*pi/2, 3, 1.15); locker_(B, s*3.9, B2, 25.0, 1.0, .7, .5, 0); duckboard(B, s*3.9, B2, 28.3, 1.4, 5.2)
        for z in (25.2, 27.6, 30.0): bracket(B, (s*2.7, z), (s*4.5, z), B2-.1, .6, .05)
        # the white screens round the signalmen's stand, its flag lockers
        q = BAY; shield(B, side(q, s) if s > 0 else [(-x, z) for x, z in q[::-1]], B2-.1, 13.25, every=.9); sheet_(B, [[(s*(x+.035), y, z) for x, z in (q if s > 0 else q[::-1])] for y in (B2+.02, 13.2)], 'white'); flagbag(B, s*1.45, B2, 21.35, 1.5); B.beam((s*2.5, B1, 21.0), (s*2.5, B2-.1, 21.0), .1, .1, 'grey')
        B.stairs((s*1.55, B2, 20.9+.3), (s*1.55, B3, 22.9), .6) if s < 0 else None
    shield(B, [(-2.55, 20.8), (2.55, 20.8)], B2-.1, 13.25, every=.9); sheet_(B, [[(x, y, 20.765) for x in (2.55, -2.55)] for y in (B2+.02, 13.2)], 'white'); deck_plate(B, mirror(BAY+[(3.1, 24.45)]), B2, .1); B.lathe([(.3, 0), (.24, .12), (.2, .34), (.1, .46), (0, .5)], 0, 14.2, 20.9, 'y', 16, 'brass'); B.beam((0, B2, 20.95), (0, 14.9, 20.95), .1, .1, 'grey'); B.beam((0, 14.85, 20.95), (0, 14.6, 20.85), .05, .05, 'grey')
    # the open bridge: the rails, the compass under its hood with a coloured lamp on each cheek, the sunken stand with its slits round the big instrument
    rail_(B, [(-2.17, 31.3), (-1.7, 33.0), (-.55, 34.45), (.55, 34.45), (1.7, 33.0), (2.17, 31.3)], B3, wires=2, every=1.7)
    B.lathe([(.34, 0), (.34, .06), (.22, .1), (.2, 1.1), (.25, 1.14), (.25, 1.5)], .2, B3, 33.1, 'y', 20, 'grey'); B.lathe([(.27, 1.1), (.28, 1.45), (.2, 1.68), (0, 1.72)], .2, B3, 33.1, 'y', 18, 'brass'); [B.lathe([(0, -.1), (.1, -.07), (.1, .07), (0, .1)], .2+e*.34, B3+1.1, 33.1, 'x', 12, 'red' if e > 0 else 'dark') for e in (1, -1)]
    q = arc(0, 30.45, 2.02, 2.15, -2.15, 22); shield(B, q, B3, B3+.66, every=.9); [(B.push(T(2.045*math.sin(a), B3+.42, 30.45+2.045*math.cos(a)) @ RY(a)), B.cube(.34, .2, .02, 0, 0, .01, 'black'), B.pop()) for a in [-1.9+.345*k for k in range(12)]]
    B.lathe([(.5, .02), (.5, .1), (.3, .16), (.22, .4), (.2, 1.35), (.34, 1.42), (.34, 1.56), (0, 1.58)], 0, B3, 30.7, 'y', 24, 'grey'); B.box(.5, .42, .6, 0, B3+1.8, 30.7, .05, 'grey'); [B.cyl(.11, 1.1, s*.34, B3+2.0, 30.8, 'z', 16, .02, 'grey') for s in (1, -1)]; [B.handwheel(.16, s*.5, B3+1.4, 30.5, ax='x', mat='dark', knob=False) for s in (1, -1)]; B.ring(.62, .025, 0, B3+1.05, 30.7, 'y', 24, 5, 'rail')
    for x, z in ((1.9, 32.55), (-1.85, 32.65), (2.25, 30.3), (-2.25, 30.3), (1.6, 27.6)): B.lathe([(.2, 0), (.2, .04), (.17, .06), (.14, .5), (.15, .56), (0, .6)], x, B3, z, 'y', 18, 'grey'); B.cube(.14, .14, .03, x, B3+.38, z+.145, 'black')
    bowl_(B, -2.5, B3+.55, 32.9); B.cyl(.03, .55, -2.5, B3+.27, 32.9, 'y', 8, .0, 'grey')
    # the two posts under the directors' platform, out of the open bridge's deck
    for s in (1, -1): B.tube([(s*2.62, B3, 31.2), (s*2.62, OB-.1, 31.2)], .18, 16, 'grey'); B.lathe([(.3, 0), (.3, .05), (.2, .12)], s*2.62, B3, 31.2, 'y', 18, 'grey')


# ---- the small directors on their own posts, abreast her bridge --------------------------------------------------------------------------------------
def posts(out):
    A = P('Side_Directors'); out.append(A)
    for s in (1, -1):
        x, z = s*5.5, 20.55; A.beam((x-.42, MD(5.5, z), z-.2), (x-.42, B1-.15, z), .22, .3, 'grey') if False else None; A.beam((x+s*.3, sp(0, z), z+.25), (x+s*.3, B1-.2, z+.25), .28, .34, 'grey'); A.beam((x-s*.35, sp(0, z), z-.3), (x-s*.35, B1-.2, z-.3), .24, .3, 'grey')
        A.lathe([(0, -.28), (.55, -.26), (.9, -.1), (.98, .04), (.98, 1.42), (1.02, 1.46), (.96, 1.48), (.93, 1.44), (.93, .1), (0, .1)], x, B1, z, 'y', 36, 'grey'); A.ring(.985, .02, x, B1+.6, z, 'y', 36, 4, 'grey')
        A.lathe([(.62, .1), (.62, 1.85), (.56, 2.02), (.4, 2.1), (0, 2.12)], x, B1, z, 'y', 30, 'grey'); A.lathe([(0, -1.2), (.11, -1.2), (.13, -1.15), (.13, 1.15), (.11, 1.2), (0, 1.2)], x, B1+1.72, z, 'z', 14, 'white'); A.box(.3, .46, .5, x+s*.6, B1+1.5, z, .04, 'grey'); A.cube(.02, .2, .26, x+s*.76, B1+1.55, z, 'glass'); A.rungs(x-s*.98, B1-2.0, B1+1.3, z-.1, 'x-' if s > 0 else 'x+', .38, .33, .1) if False else None
        a, b = (x-s*.9, z+.5), (s*4.4, z+1.5); A.beam((a[0], B1-.05, a[1]), (b[0], B1-.05, b[1]), .1, .6, 'grey')


# ---- the tower ----------------------------------------------------------------------------------------------------------------------------------
def ov(k=1.0, n=48): return oval(TR[0]*k, TR[1]*k, n, .34)
def spot(a, k=1.0):
    "a place on the tower's side by its bearing: x, z and the way it faces"
    q = min(ov(k, 360), key=lambda q: abs((math.atan2(q[0]/TR[0], q[1]/TR[1])-a+pi) % (2*pi)-pi)); return q[0], TR[2]+q[1], math.atan2(q[0]/TR[0]**2, q[1]/TR[1]**2)
DIRP = [(0, 21.75), (2.05, 21.85), (2.6, 22.5), (3.45, 24.7), (4.2, 28.0), (4.4, 30.6), (4.1, 32.0), (3.3, 32.85), (2.2, 33.1), (0, 33.15)]


def tower(out):
    B = P('Tower'); B.crease = 30; out.append(B); ring = lambda v, k=1.0: [(x*k, v, TR[2]+z*k) for x, z in ov()]; B.loft([ring(B2), ring(CK+.1)], 'grey', caps=False)
    for v in (B3+.06, 16.0, 19.0, 21.4, 23.0): B.tube(ring(v, 1.003), .024, 5, 'grey', closed=True)
    for i in range(16): x, z, a = spot(2*pi*(i+.5)/16); B.push(T(x, 0, z) @ RY(a)); B.cube(.13, 9.2, .022, 0, 18.9, .004, 'grey'); B.pop()
    for s in (1, -1):
        for v, t in ((B3+.14, .0) if s > 0 else (B3+.14, 2.2), (B3+.14, s*1.9), (OB+.1, s*2.5)): x, z, a = spot(t); B.push(T(x, v, z) @ RY(a)); B.door(0, 0, .01, 'z+', .68, 1.6); B.pop()
        for v, t, r in ((16.55, 1.25, .2), (16.55, 1.72, .2), (16.55, 2.05, .2), (16.7, .35, .2), (19.9, 2.3, .17), (22.9, .75, .19), (22.9, 1.35, .19), (20.6, 1.5, .0), (15.4, 2.3, .15)):
            if r: x, z, a = spot(s*t); B.push(T(x, v, z) @ RY(a)); B.port(0, 0, 0, 'z+', r); B.pop()
        for v, t, w, h in ((16.6, .82, .95, .8), (16.7, 2.42, .9, .9)): x, z, a = spot(s*t); mesh_(B, x, v, z, a, w, h)
        for t in (.14, .58, 1.01): x, z, a = spot(s*t); B.push(T(x, 19.47, z) @ RY(a)); B.box(.8, .78, .05, 0, 0, .0, .01, 'grey'); B.cube(.72, .7, .02, 0, 0, .026, 'glass'); B.pop()
        # pipes and cable trunks up her sides; rungs; junction boxes
        for t, r in ((1.55, .05), (1.62, .03), (2.62, .09), (.56, .04)): x, z, a = spot(s*t, 1.0); nx, nz = math.sin(a)*(r+.05), math.cos(a)*(r+.05); B.tube([(x+nx, B3+.1, z+nz), (x+nx, 23.4, z+nz)], r, 8, 'grey'); [(B.push(T(x, v, z) @ RY(a)), B.cube(r*4, .06, r*2.6, 0, 0, r+.02, 'grey'), B.pop()) for v in (15.2, 18.9, 20.7, 22.5)]
        x, z, a = spot(s*2.0); B.push(T(x, 0, z) @ RY(a)); B.rungs(0, OB+.4, CK-.4, 0, 'z+', .42, .33, .12); B.pop(); x, z, a = spot(s*1.1); jbox(B, x, 21.4, z, a, .3, .42, .9); x, z, a = spot(s*1.85); jbox(B, x, 15.3, z, a, .3, .4, .9); B.push(T(*[(q) for q in (x, 20.9, z)]) @ RY(a)); B.box(.5, .5, .12, 0, 0, .05, .03, 'grey'); B.pop()
    # the directors' platform round it: a deep screen, higher abaft; knees in to the tower
    deck_plate(B, mirror(DIRP[1:-1]), OB, .1); q = DIRP[1:-1]; fore, aft = [p_ for p_ in q if p_[1] >= 28.0], [p_ for p_ in q if p_[1] <= 28.0]
    for s in (1, -1): shield(B, side(round_(fore, .6, 4), s) if s > 0 else [(-x, z) for x, z in round_(fore, .6, 4)[::-1]], OB-.1, 18.48, every=1.0); shield(B, side(aft, s) if s > 0 else [(-x, z) for x, z in aft[::-1]], OB-.1, 18.98, every=1.0)
    shield(B, [(2.2, 33.1), (-2.2, 33.1)], OB-.1, 18.48, every=1.0); shield(B, [(-2.05, 21.85), (2.05, 21.85)], OB-.1, 18.98, every=1.0)
    for s in (1, -1):
        for a, b in (((2.6, 24.4), (3.35, 24.6)), ((2.7, 27.0), (3.95, 27.4)), ((2.0, 28.2), (4.1, 30.4)), ((1.0, 28.6), (2.6, 32.6))): bracket(B, (s*a[0], a[1]), (s*b[0], b[1]), OB-.1, .8, .06)
        twin_dir(B, s); (B.lathe([(.16, 0), (.12, .3), (.11, 1.0), (0, 1.0)], 0, OB, 32.3, 'y', 14, 'grey'), glass_(B, 0, OB+.6, 32.3, 0)) if s > 0 else voicepipes(B, -.5, OB, 32.6, 0, 3, .9); signal(B, s*2.75, OB, 23.4, s*2.3); glass_(B, s*3.35, OB, 27.0, s*pi/2); locker_(B, s*3.0, OB, 25.6, .5, .7, 1.1)
        x, z, a = spot(s*.0) if s > 0 else spot(.05)
    # the horn under the lamp's stage; the stage, its struts and rail (the lamp is the game's)
    x, z, a = spot(0); B.push(T(-.35, 20.75, z) @ RX(.18) @ Matrix.Scale(.8, 4)); B.lathe([(.07, .0), (.1, .7), (.2, .98), (.46, 1.2), (.5, 1.24), (.46, 1.22), (.18, 1.0), (0, .8)], 0, 0, 0, 'z', 22, 'grey'); B.beam((0, 0, 0), (0, 0, .75), .09, .09, 'grey'); B.pop()
    st = [(2.3, 28.0), (2.2, 28.7), (1.5, 30.2), (.8, 30.95), (0, 31.1)]; deck_plate(B, mirror([(1.9, 27.6)]+st[:-1]), LS, .08); rail_(B, full(st), LS, wires=2, every=.95); [B.rod((s*.7, LS-1.35, z-.05), (s*.8, LS-.1, 30.6), .05, 7, 'grey') for s in (1, -1)]; [B.beam((s*.9, LS-.17, 28.0), (s*.8, LS-.15, 30.8), .07, .14, 'grey') for s in (1, -1)]; [B.rod((s*2.1, LS-1.1, 27.4), (s*2.1, LS-.1, 29.3), .045, 6, 'grey') for s in (1, -1)]
    B.lathe([(.5, 0), (.5, .1), (.42, .16), (.42, .5), (0, .52)], 0, LS, 30.05, 'y', 28, 'grey'); LAMPS.append(('sl_eu75', 0, LS+.52, 30.05, 0)); B.box(.3, .1, .3, .0, LS-.02, 31.3, .02, 'grey'); B.lathe([(.14, 0), (.16, .3), (.1, .5), (0, .55)], 0, LS+.04, 31.3, 'y', 14, 'white')
    # the lattice ladder that leans up her after side, the back stays' chain plates
    for e in (-.24, .24): B.rod((e+.9, B2+.1, 20.4+1.0), (e+.9, CK-.2, 22.35-.1), .03, 5, 'grey')
    for k in range(32): t = (k+.5)/32; v, zz = lerp(B2+.1, CK-.2, t), lerp(21.4, 22.25, t); B.rod((.66, v, zz), (1.14, v, zz), .016, 4, 'rail')
    gallery(B)


def twin_dir(B, s):
    """One of the two directors for her 100 mm, laid out on its own bow: a tub chamfered forward, its back higher and louvred, the three-metre
    rangefinder across it there, and before that the block of sights and dials with the layers' places."""
    with B.at(T(s*1.95, OB, 31.0) @ RY(s*.62)):
        o = round_([(.72, -1.3), (1.12, -.95), (1.12, .55), (.72, 1.2), (.0, 1.24)], .25, 3)[:-1]; q = o+[(-x, z) for x, z in o[::-1]]; h = lambda z: 1.42 if z > -.35 else 1.92; n = len(q)
        cut = lambda f: [p_ for p_ in q if f(p_[1])]; fr_ = [(1.12, -.35)]+[p_ for p_ in o if p_[1] > -.35]; sh = lambda pts, y1: shield(B, pts, 0, y1, every=.7)
        sh(fr_+[(-x, z) for x, z in fr_[::-1]], 1.42); bk = [p_ for p_ in o if p_[1] < -.35]+[(1.12, -.35)]; bk = [(-x, z) for x, z in bk[::-1]]+bk; sh(bk, 1.92)
        [B.cube(.88, .055, .1, e*.48, 1.4+.13*k, -1.3, 'black') for k in range(3) for e in (-1, 1)]; [B.beam((e*1.12, 1.42, -.3), (e*1.12, 1.9, -.42), .05, .05, 'grey') for e in (-1, 1)]; [B.side([(-.36, 1.42), (.2, 1.42), (-.36, 1.9)], .035, e*1.11, mat='grey') for e in (-1, 1)]
        B.lathe([(0, -1.07), (.11, -1.07), (.13, -1.03), (.13, -.86), (.1, -.82), (.1, .82), (.13, .86), (.13, 1.03), (.11, 1.07), (0, 1.07)], 0, 1.78, -.62, 'x', 18, 'white'); [(B.box(.1, .62, .22, e*.36, 1.5, -.62, .03, 'grey'), B.ring(.13, .025, e*.36, 1.78, -.62, 'x', 16, 5, 'grey')) for e in (-1, 1)]
        # the long board of dials the layers face, the instruments behind it
        B.box(1.66, .5, .07, 0, 1.2, .62, .02, 'grey', RX(-.25)); [(B.push(T(e*.56, 1.27, .655) @ RX(-.25)), [B.cyl(.05, .03, f_, 0, .03, 'z', 12, .005, 'black') for f_ in (-.07, .07)], B.pop()) for e in (-1, 0, 1)]; [B.beam((e*.75, 0, .6), (e*.75, 1.0, .6), .07, .07, 'grey') for e in (-1, 1)]
        B.box(1.5, .9, .5, 0, .5, -.3, .05, 'grey'); B.box(.5, .46, .5, -.55, 1.25, .0, .05, 'grey'); B.box(.34, .6, .34, .12, 1.2, .1, .04, 'grey'); B.box(.3, .36, .4, .68, 1.15, .05, .04, 'grey'); [B.cyl(.05, .34, e, 1.42, .2, 'z', 10, .01, 'dark') for e in (-.55, .12)]; B.handwheel(.15, .45, 1.42, .35, ax='y', mat='brass', knob=False); B.handwheel(.13, -.2, 1.0, .4, ax='z', mat='dark', knob=True)


WING = [(1.9, 21.35), (4.45, 21.4), (5.3, 22.35), (5.4, 23.4), (5.15, 24.6), (4.5, 25.5), (3.3, 26.3), (2.95, 27.2), (2.55, 28.3), (1.35, 29.35)]


def gallery(B):
    """The clock gallery: screened all round, winged out abaft on webs that come down to a point on the tower's side; the small directors on its wings."""
    q = WING[:3]+round_(WING[2:], .55, 4)[1:]; deck_plate(B, mirror(q), CK, .1); rim = q[1:]
    for s in (1, -1): e = side(rim, s) if s > 0 else [(-x, z) for x, z in rim[::-1]]; shield(B, e, CK-.1, 25.3, every=.95); up_ = lambda z: 25.3+.28*max(0, min(1, (23.6-z)/2.3))**1.6; o_ = outset(e, .07); sheet_(B, [[(x, 25.3, z) for x, z in e], [(x, up_(z)+.1, z) for x, z in o_]], 'grey'); sheet_(B, [[(x, up_(z)+.112, z) for x, z in o_], [(x, 25.312, z) for x, z in e]], 'grey'); B.tube([(x, up_(z)+.105, z) for x, z in o_], .028, 5, 'grey')
    shield(B, [(1.35, 29.35), (-1.35, 29.35)], CK-.1, 25.35, every=.95); shield(B, [(-1.9, 21.35), (1.9, 21.35)], CK-.1, 25.35, every=.95)
    # the clock on her front
    B.lathe([(.82, 0), (.82, .05), (.76, .07), (0, .07)], 0, 24.6, 29.38, 'z', 36, 'black'); [B.cube(.06, .17, .02, .64*math.sin(a), 24.6+.64*math.cos(a), 29.46, 'brass', RZ(-a)) for a in [pi*k/6 for k in range(12)]]; B.cube(.05, .58, .02, .0, 24.87, 29.465, 'brass'); B.cube(.06, .36, .02, .03, 24.45, 29.465, 'brass')
    for s in (1, -1):
        # the web under each wing: a shell drawn in from the wing's outline to a point low on the tower
        o = [(2.2, 21.4), (4.35, 21.4), (5.2, 22.2), (5.5, 23.3), (5.25, 24.5), (4.55, 25.45), (2.6, 26.4)]; o = round_(o, .5, 4); P0 = (2.45, 20.95, 23.9); rows = []
        for t in [i/8 for i in range(9)]: k = 1-t**.9; rows.append([(s*lerp(P0[0], x, k**.85) if x > 2.5 else s*lerp(P0[0], x, k), lerp(CK-.1, P0[1], t), lerp(P0[2], z, k)) for x, z in o])
        sheet_(B, [r if s < 0 else r[::-1] for r in rows], 'grey'); [B.tube([r[i] for r in rows], .03, 5, 'grey') for i in (0, len(o)//3, 2*len(o)//3, len(o)-1)]
        for z in (22.0, 24.9): B.rod((s*3.1, CK-.15, z), (s*3.0, 22.2, 23.9 if z > 23 else 23.0), .05, 6, 'grey')
        # a small director on it: its round house, the raked hood with three slots, its rangefinder's short arms
        small_dir(B, s)
        # her signal yards, splayed aft, a frame of struts over each with the square aerial in it
        a, b = Vector((s*4.5, 23.95, 21.55)), Vector((s*10.1, 24.0, 17.6)); us.pole(B, tuple(a-(b-a)*.12), tuple(b), (lambda v: .1), 12) if False else B.tube([tuple(a-(b-a)*.15), tuple(a.lerp(b, .5)), tuple(b)], .1, 10, 'grey'); B.lathe([(.11, 0), (.11, .3), (.07, .36), (0, .4)], *tuple(b), 'y', 10, 'white')
        u = (b-a).normalized(); c0, c1 = a+Vector((0, 1.15, 0)), a+u*3.6+Vector((0, 1.15, 0)); B.tube([tuple(c0-u*.3), tuple(c1)], .045, 6, 'grey'); [B.rod(tuple(a+u*t), tuple(a+u*t+Vector((0, 1.15, 0))), .04, 6, 'grey') for t in (2.4, 3.6)]; B.rod(tuple(a+u*.4), tuple(a+u*2.4+Vector((0, 1.12, 0))), .035, 5, 'grey')
        m = a+u*3.75+Vector((0, .72, 0)); w = .45; sq = [m+u*e+Vector((0, f_, 0)) for e, f_ in ((-w, -w), (w, -w), (w, w), (-w, w))]; B.tube([tuple(k) for k in sq], .03, 5, 'grey', closed=True); B.ring(.34, .018, *tuple(m), 'x', 16, 4, 'grey') if False else [B.rod(tuple(sq[i]), tuple(sq[(i+2) % 4]), .012, 4, 'grey') for i in (0, 1)]
        for t in (1.2, 2.2, 3.1, 4.0, 4.8, 5.6, 6.3): k = a+u*t; B.lathe([(.03, 0), (.06, -.05), (.06, -.13), (.03, -.18), (0, -.18)], k.x, k.y-.08, k.z, 'y', 8, 'dark')
        B.tube([tuple(a+u*.2+Vector((0, -.1, 0))), tuple(a+u*3.2+Vector((0, -.55, 0))), tuple(b+Vector((0, -.06, 0)))], .012, 4, 'rail')
        # the aerials' frames that stand out on booms before the clock
        r0, r1 = Vector((s*1.5, 25.95, 28.5)), Vector((s*3.7, 24.9, 28.6)); B.rod(tuple(r0), tuple(r1), .045, 6, 'grey'); f = [r1+Vector(k) for k in ((0, .35, -.45), (0, .35, .45), (0, -.75, .45), (0, -.75, -.45))]; B.tube([tuple(k) for k in f], .03, 5, 'grey', closed=True); [B.rod(tuple(f[i]), tuple(f[i+2]), .012, 4, 'grey') for i in (0, 1)]; B.rod(tuple(r1), (s*2.9, 24.4, 27.6), .035, 5, 'grey')
        for v in (.35, -.75): B.rod((s*3.5, 24.9+v, 29.05), (s*4.4, 24.9+v, 29.05), .018, 4, 'grey')
        rail_(B, [(s*1.7, 22.1), (s*1.7, 24.0)] if s < 0 else [(1.7, 24.0), (1.7, 22.1)], CK)
    director(B)


def small_dir(B, s):
    x, z = s*3.75, 23.55
    with B.at(T(x, CK, z) @ RY(s*.0)):
        R = 1.62; top = 26.84-CK; B.lathe([(R+.1, 0), (R+.1, .1), (R, .14), (R, top-.06), (R-.05, top), (0, top)], ax='y', seg=44, mat='grey'); [B.ring(R+.004, .02, 0, v, 0, 'y', 44, 4, 'grey') for v in (.9, 2.0)]; B.rungs(s*R, .3, top-.1, -.5, 'x+' if s > 0 else 'x-', .42, .33, .1)
        # the hood, its back standing out over the house's side: shut plates right round, three barred slots up over its bowed front
        pr = [(.3, top-.04), (.48, top+.16), (.34, top+.54), (.05, top+.78), (-.3, top+.84), (-.8, top+.68), (-1.22, top+.46), (-1.42, top+.1), (-1.4, top-.3)]; w = 1.08; B.loft([[(e*w, y_, z_) for z_, y_ in pr] for e in (-1, 1)], 'grey')
        for e in (-.68, 0, .68): B.tube([(e, y_+.012, z_*1.012) for z_, y_ in pr[1:5]], .17, 4, 'black', sq=(.17, .012)) if False else B.add([(e+q*.2, y_+.018*(1 if i else .6), z_+.018) for i, (z_, y_) in enumerate(pr[1:5]) for q in (-1, 1)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(3)], 'glass'); [B.tube([(e+q*.22, y_+.015, z_+.015) for z_, y_ in pr[1:5]], .03, 5, 'grey') for q in (-1, 1)]
        for q in (-1, 1): B.cube(.02, .32, .34, q*(w+.01), top+.18, -.95, 'black')
        for q in (-1, 1): B.lathe([(0, R-.1), (.15, R-.1), (.15, 2.05), (.17, 2.07), (.17, 2.28), (.12, 2.32), (0, 2.32)], 0, top-.55, .35, 'x' if q > 0 else '-x', 16, 'white')


def director(B):
    """Her main director on the head of the tower: a railed walk with tall lights under it, the turning drum, the overhung house with its long rangefinder's arms, the lookout's cap."""
    z = 26.78; B.lathe([(2.0, CK), (2.0, FD-.1)], 0, 0, z, 'y', 48, 'grey')
    for a in (.45, 1.15, 1.85, 2.55, -.45, -1.15, -1.85, -2.55): B.push(T(2.0*math.sin(a), 25.32, z+2.0*math.cos(a)) @ RY(a)); B.plate(rrect(-.2, -.42, .2, .42, .2, 6), .04, c=.01, mat='grey'); B.plate(rrect(-.15, -.37, .15, .37, .15, 6), .02, m=T(0, 0, .03), c=.0, mat='glass'); B.pop()
    o = ring_of(0, z, 2.25, n=36); o = [(x*(1 if q < z else .98), q+(.35 if q > z+1.2 else 0)) for x, q in o]; B.prism(o, FD-.1, FD, 'grey', top=False); B.prism(o, FD-.001, FD+.001, 'deck', bottom=False); B.tube([(x, FD-.05, q) for x, q in o], .045, 5, 'grey', closed=True)
    for k in range(14):                                                                     # the rail bows out over the edge
        a = 2*pi*k/14; n = (math.sin(a), math.cos(a)); ez = .35 if z+2.2*n[1] > z+1.2 else 0; c = lambda r, v: (r*n[0], FD+v, z+ez+r*n[1]); B.tube([c(2.18, 0), c(2.2, .45), c(2.4, .8), c(2.46, 1.1)], .025, 5, 'rail')
    for r, v in ((2.2, .45), (2.46, 1.1)): B.tube([(r*math.sin(a), FD+v, z+(.35 if r*math.cos(a) > 1.2 else 0)+r*math.cos(a)) for a in [2*pi*k/40 for k in range(40)]], .02, 5, 'rail', closed=True)
    for k in range(8): a = 2*pi*(k+.5)/8; bracket(B, (1.9*math.sin(a), z+1.9*math.cos(a)), (2.2*math.sin(a), z+2.2*math.cos(a)), FD-.1, .5, .04)
    B.box(.3, .28, .3, 0, FD+.14, 29.1, .04, 'grey'); B.lathe([(.13, 0), (.15, .28), (.08, .46), (0, .5)], 0, FD+.25, 29.1, 'y', 14, 'white'); B.lathe([(0, -.3), (.1, -.28), (.1, .28), (0, .3)], .55, FD+.35, 28.85, 'x', 12, 'white')
    B.lathe([(1.4, 0), (1.4, .42), (1.68, .5), (1.68, 1.2), (1.7, 1.22), (1.7, 1.28), (1.68, 1.3), (1.68, 2.9)], 0, FD, z, 'y', 52, 'grey')
    # the house: round behind, square before, the front lower than the rest and standing out over the drum
    n = 16; back = [(1.72*math.cos(a), z-.25-1.5*math.sin(a)) for a in [lerp(0, pi/2, k/n) for k in range(n+1)]][::-1]; H_ = back+[(1.72, 27.35)]; y0, yf, yt = 28.45, 29.42, 30.3
    B.prism(mirror(H_), y0, yt, 'grey', top=False); B.prism(mirror([(x*1.02, q) for x, q in H_]), yt, yt+.06, 'grey'); f = round_([(1.72, 27.35), (1.62, 28.05), (1.15, 28.45), (0, 28.55)], .4, 4)[:-1]; g = mirror(f); tp = lambda x, q: lerp(29.72, yf, (q-27.35)/1.2); B.prism(g, y0, tp, 'grey', top=False); B.prism(g, tp, lambda x, q: tp(x, q)+.03, 'grey', bottom=False); B.tube([(x, tp(x, q)+.01, q) for x, q in f+[(-x, q) for x, q in f[::-1]]], .03, 5, 'grey'); [B.port(e, 30.0, 27.36, 'z+', .15) for e in (-.95, 0, .95)]
    for x in (-.62, .62): B.box(.42, .8, .34, x, 28.0, 28.12, .04, 'grey'); B.box(.3, .5, .3, x, 27.75, 28.3, .03, 'grey'); B.cube(.26, .16, .02, x, 28.1, 28.3, 'glass'); B.lathe([(0, -.1), (.07, -.1), (.07, .1), (0, .1)], x-.28, 28.0, 28.25, 'x', 10, 'white')
    for s in (1, -1):
        B.box(.4, 1.4, .62, s*1.78, 27.9, 26.06, .04, 'grey'); B.lathe([(0, 1.9), (.24, 1.9), (.24, 3.75), (.27, 3.78), (.27, 4.0), (.2, 4.08), (0, 4.08)], 0, 27.8, 26.06, 'x' if s > 0 else '-x', 20, 'white'); B.cube(.2, .2, .02, s*3.9, 27.8, 26.33, 'glass'); B.lathe([(0, 1.3), (.26, 1.3), (.26, 1.62), (.1, 1.64), (.1, 2.35), (0, 2.37)], 0, 28.0, 27.25, 'x' if s > 0 else '-x', 14, 'white')
        B.cube(.03, 1.5, .08, s*1.735, 29.35, 25.9, 'grey')
    B.push(T(0, 0, 25.05) @ RY(pi)); B.rungs(.55, FD+.5, yt-.1, .28, 'z+', .42, .33, .12); B.pop()
    B.lathe([(.66, 0), (.66, .22), (.74, .26), (.72, .31), (.26, .44), (.17, .46), (.17, .66), (.13, .7), (0, .7)], 0, yt+.05, 26.1, 'y', 32, 'grey'); [(B.push(T(0, yt+.2, 26.1) @ RY(a)), B.cube(.27, .13, .02, 0, -.03, .665, 'glass'), B.pop()) for a in [2*pi*k/8 for k in range(8)]]
    # the pole abaft it all: stepped on the gallery, its ladder, the lamps on it
    a, b = (0, CK, 24.62), (0, 35.0, 24.42); us.pole(B, a, b, table([(CK, .11), (30.5, .085), (35.0, .05)]), 14); [B.box(.26, .12, .34, 0, v, 24.72, .02, 'grey') for v in (29.0, 30.1)]; lamp = lambda x, y, z, m='white': (B.box(.16, .04, .2, x, y, z, .01, 'grey'), B.lathe([(.085, .02), (.085, .26), (.1, .28), (.04, .36), (0, .37)], x, y, z, 'y', 10, m))
    for v, q in ((33.15, ((0, 1),)), (32.55, ((0, 1), (0, -1))), (31.45, ((0, 1),))):
        for _, e in q: B.beam((0, v, 24.5), (0, v, 24.5+.3*e), .04, .04, 'grey'); lamp(0, v, 24.5+.3*e, 'white' if e > 0 else 'red')
    B.beam((-.22, 34.35, 24.43), (.22, 34.35, 24.43), .07, .07, 'grey'); lamp(0, 35.0, 24.42)


# ---- her funnel ----------------------------------------------------------------------------------------------------------------------------------------
FW, FL = 2.3, 2.7


def funnel(out):
    A = P('Funnel'); A.crease = 32; out.append(A); N = 56; zc = lambda v: 14.02-.085*(v-9.6); O = lambda k, v, e=0.0, kw=None: [(x*(kw or k)+e*x/FW, v, zc(v)+q*k+e*q/FL) for x, q in oval(FW, FL, N, .22)]; yb = sp(0, 14)-.05; YC = 14.25
    A.loft([O(1, yb), O(1, YC)], 'grey', caps=False); [A.tube(O(1.003, v), .022, 5, 'grey', closed=True) for v in (9.9, 11.5, 12.9)]; A.tube(O(1.0, 9.55, .03), .05, 5, 'grey', closed=True)
    for i in range(0, N, 7): a, b = O(1, yb)[i], O(1, YC)[i]; A.beam(a, b, .1, .03, 'grey')
    # the brim: dished out of the funnel's head, sooty, with a lip and little chocks under it
    A.loft([O(1, YC-.02), O(1, YC+.12, .36), O(1, YC+.3, .38)], 'grey', caps=False); base = 15.1; w0, l0 = 2.0, 2.36; B_ = lambda v, k=1.0: [(x*k, v, 13.45+q*k) for x, q in oval(w0, l0, N, .0)]
    A.loft([O(1, YC+.3, .38), O(1, YC+.34, .3), B_(14.95, 1.12), B_(base, 1.0), B_(15.75)], 'dark', caps=False); A.tube(O(1, YC+.3, .38), .035, 5, 'grey', closed=True); [A.box(.2, .3, .2, *O(1, YC+.5, .02)[i], .03, 'dark') for i in range(3, N, 8)]
    # the hood: one shell over the whole mouth, cut by a slant plane from just before its crown down to its after lip
    y0, H, zb = 15.75, 2.46, 13.45; zh = zb-l0+.02; C0 = math.atan2(18.1-y0, 13.3-zh)
    def ring(t, k=1.0, n=N):
        "where a plane turned up by t about the after lip cuts the shell"
        a, b = math.cos(t), math.sin(t); A0, A1, A2 = a*a/(l0*k)**2+b*b/(H*k)**2, -a*(zb-zh)/(l0*k)**2, ((zb-zh)/(l0*k))**2-1; d = max(1e-9, A1*A1-A0*A2); c, r = -A1/A0, math.sqrt(d)/A0; h = w0*k*math.sqrt(max(0, 1-((zh+c*a-zb)/(l0*k))**2-(c*b/(H*k))**2))
        return [(h*math.sin(q), y0+(c+r*math.cos(q))*b, zh+(c+r*math.cos(q))*a) for q in [2*pi*i/n for i in range(n)]]
    R = [ring(C0*i/14) for i in range(15)]; A.loft(R, 'dark', caps=False); I = [ring(C0*i/14, .955) for i in range(15)]; sheet_(A, [r_+r_[:1] for r_ in I[::-1]+[[(x*.95, 14.7, zb+(z-zb)*.95) for x, _, z in I[0]]]], 'black'); n = N; A.add(R[-1]+I[-1], [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)], 'black'); A.add(R[-1]+I[-1], [(i, (i+1) % n, n+(i+1) % n, n+i)[::-1] for i in range(n)], 'black'); A.tube(R[-1], .04, 6, 'black', closed=True); A.prism([(x*.94, zb+q*.94) for x, q in oval(w0, l0, N, 0)], 14.7, 14.72, 'black')
    A.tube(ring(.0), .035, 5, 'grey', closed=True); A.tube(ring(C0*.2), .02, 4, 'grey', closed=True)
    # the walls between her uptakes, seen through the mouth
    cut = lambda z: y0+(z-zh)*math.tan(C0)-.12; sh = lambda z: y0+H*.94*math.sqrt(max(0, 1-((z-zb)/(l0*.94))**2)); q = [(z, min(cut(z), sh(z))) for z in [lerp(zh+.25, zb+2.0, i/14) for i in range(15)]]; A.side([(q[0][0], 14.72)]+[(a, max(14.8, b)) for a, b in q]+[(q[-1][0], 14.72)], .07, 0, mat='black')
    for z in (12.0, 13.1, 14.2):
        t_ = min(cut(z), sh(z)*.985); W_ = lambda v: w0*.95*math.sqrt(max(0, 1-((z-zb)/l0)**2-(max(0, v-y0)/H)**2)); vs = [14.72]+[lerp(y0, t_, i/6) for i in range(7)] if t_ > y0 else [14.72, t_]; A.front([(W_(v), v) for v in vs]+[(-W_(v), v) for v in vs[::-1]], .07, z, mat='black')
    # rungs up the hood's port bow, its steam pipes with their cans, the whistles on a bracket abaft
    for i in range(13): a = .42; f = lambda v: (w0*math.cos(v)*math.sin(a), y0+H*math.sin(v), zb+l0*math.cos(v)*math.cos(a)); v = lerp(-.2, 1.25, i/12); p_ = Vector(f(max(0, v)) if v > 0 else (f(0)[0], y0+v*3.2, f(0)[2])); t = Vector((math.cos(a), 0, -math.sin(a)))*.22; nn = Vector((math.sin(a)*math.cos(max(0, v)), math.sin(max(0, v)), math.cos(a)*math.cos(max(0, v)))); A.tube([tuple(p_-t), tuple(p_-t+nn*.15), tuple(p_+t+nn*.15), tuple(p_+t)], .018, 4, 'grey')
    for t, top, r in ((.42, 16.75, .1), (1.5, 16.2, .1), (pi-.42, 16.0, .09), (-.42, 16.75, .1), (-1.5, 16.2, .1), (pi+.42, 16.0, .09)):
        g = lambda v, e: (lambda p_: (p_[0]+math.sin(t)*e, v, p_[2]+math.cos(t)*e))(min(O(1, v), key=lambda p_: abs((math.atan2(p_[0]/FW, (p_[2]-zc(v))/FL)-t+pi) % (2*pi)-pi))); A.tube([g(sp(0, 14), r+.07), g(YC-.5, r+.07), g(YC+.1, r+.14), (g(YC+.3, r+.16)[0], top, g(YC+.3, r+.16)[2])], r, 12, 'grey'); e = g(YC+.3, r+.16); A.lathe([(r+.01, -.5), (r+.05, -.48), (r+.05, .0), (r, .03), (r, -.1), (0, -.1)], e[0], top, e[2], 'y', 16, 'dark'); [A.ring(r+.03, .02, *g(v, r+.07), 'y', 14, 4, 'grey') for v in (8.6, 10.6, 12.6)]
    A.push(T(1.0, 0, zc(11)-FL+.1) @ RY(pi-.35)); A.rungs(0, 8.0, 13.9, 0, 'z+', .42, .33, .14); A.pop(); A.push(T(1.75, 0, zc(11)+1.75) @ RY(.72)); A.rungs(0, 8.0, 14.0, 0, 'z+', .42, .33, .14); A.pop()
    casing(A)


def casing(A):
    """The low houses round its foot: their rows of lights, the louvred trunk abaft."""
    inner = [(2.6, 9.3), (4.1, 10.9), (4.1, 17.3), (3.6, 17.8)]; y1 = 9.25; A.prism(mirror(inner), lambda x, z: sp(x, z)-.05, y1, 'grey', top=False, bottom=False); A.prism(mirror(inner), y1, y1+.01, 'deck', bottom=False)
    for s in (1, -1):
        for z in (16.45, 14.85, 13.25, 11.65): skylight(A, s*3.45, y1, z, 0, 1.5, 1.52)
        skylight(A, s*2.55, y1, 10.05, s*.75, 1.3, 1.4)
        q = [(4.35, 9.9), (6.05, 9.9), (6.05, 18.25), (4.35, 18.25)]; q = q if s > 0 else [(-x, z) for x, z in q[::-1]]; A.prism(q, lambda x, z: sp(x, z)-.05, 8.72, 'grey', top=False, bottom=False); A.prism(q, 8.72, 8.73, 'deck', bottom=False)
        for k in range(8): skylight(A, s*5.25, 8.72, 10.45+1.04*k, 0, 1.45, .98, .26)
        ports(A, (4.1, 10.9), (4.1, 17.3), 9.0, (), .15); doors(A, (4.35, 18.25), (6.05, 18.25), sp(0, 18)+.12, (), sides=(s,)); [A.rungs(s*4.1, sp(0, 11)+.3, y1+.2, 11.2, 'x+' if s > 0 else 'x-', .4, .33, .1)]; A.push(T(s*5.2, sp(0, 18)+.1, 18.25)); A.door(0, 0, 0, 'z+', .7, 1.3); A.pop(); grille(A, s*5.2, sp(0, 10)+.5, 9.9, pi, 1.1, .8, 6)
        rail_(A, [(s*3.5, 17.9), (s*3.5, 18.9)], lambda x, z: sp(x, z)) if False else None; shells_(A, s*3.0, sp(0, 19), 18.9, .2, 4); locker_(A, s*1.6, sp(0, 18.6), 18.5, 1.3, .9, .6)
    x, z = -.55, 8.0; A.box(3.3, 2.45, 2.3, x, sp(0, 8)+1.2, z, .03, 'grey'); A.loft([[(x+a*1.66, 9.25, z+b*1.16) for a, b in ((1, -1), (1, 1), (-1, 1), (-1, -1))], [(x+a*2.0, 9.42, z+b*1.5) for a, b in ((1, -1), (1, 1), (-1, 1), (-1, -1))], [(x+a*1.5, 9.62, z+b*1.05) for a, b in ((1, -1), (1, 1), (-1, 1), (-1, -1))]], 'grey'); skylight(A, x, 9.6, z, pi/2, 1.9, 2.9, .22)
    for a, w in ((0, 1.4), (pi, 1.4)): [(A.push(T(x, 0, z) @ RY(a)), grille(A, e*.8, 8.15, 1.15, 0, w, .95, 7), A.pop()) for e in (-1, 1)]
    [(A.push(T(x, 0, z) @ RY(a)), grille(A, 0, 8.15, 1.65, 0, 1.8, .95, 7), A.pop()) for a in (pi/2, -pi/2)]


# ---- the lamp tower, her cranes, her mainmast ------------------------------------------------------------------------------------------------------------
QZ = -12.4


def lamp_tower(out):
    A = P('Searchlight_Tower'); A.crease = 30; out.append(A); o = [(1.5, -14.4), (1.95, -14.0), (1.95, -10.8), (1.5, -10.4)]; A.loft([[(x, v, z) for x, z in mirror(o)] for v in (sp(0, -12)-.05, 11.8)]+[[(x*k, v, z) for x, z in mirror(o)] for v, k in ((12.9, 1.25), (L1-.1, 2.05))], 'grey', caps=False); q = (o[1], o[2])
    [A.tube([(x*1.004, v, z) for x, z in mirror(o)], .03, 5, 'grey', closed=True) for v in (sp(0, -12)+.05, 9.6, 11.5)]; doors(A, *q, sp(0, -12)+.12, (.8,), .68, 1.6); [grille(A, s*1.97, sp(0, -12)+2.5, -12.9, s*pi/2, 1.6, .55, 5) for s in (1, -1)]; grille(A, 0, sp(0, -12)+2.3, -10.38, 0, 1.6, 1.3, 9) ; [mesh_(A, s*1.97, 10.7, -13.4, s*pi/2, .5, .5) for s in (1, -1)]; ports(A, *q, 10.7, (.75,), .17)
    for z, a in ((-10.38, 0), (-14.42, pi)): A.push(T(0, 0, z) @ RY(a)); A.rungs(-.95, sp(0, -12)+.3, 13.8, 0, 'z+', .42, .33, .12); [A.port(e, 13.1, .0, 'z+', .17) for e in (-.9, .9)]; A.pop()
    for s in (1, -1):
        # the half-round balcony at each side, its lamp's bracket; stiffeners up the flare
        c = arc(s*1.9, QZ-.1, 1.55, s*.02, s*(pi-.02), 16); c = c if s < 0 else c[::-1]; c_ = [(s*1.9, QZ-.1+1.55)]; cc = [(x*1.0, z) for x, z in c]; deck_plate(A, cc, L3, .08) if s > 0 else deck_plate(A, cc, L3, .08); shield(A, [(x, z) for x, z in (c if s > 0 else c)], L3-.08, 13.3, every=.9); [bracket(A, (s*1.9, z), (s*3.1, z), L3-.08, .55, .05) for z in (-13.3, -12.5, -11.7)]; signal(A, s*2.9, L3, QZ-.1, s*pi/2)
        A.lathe([(.1, 0), (.14, .1), (.22, .2), (.24, .34), (.2, .32), (0, .2)], s*2.35, 10.3, -10.9, 'z', 16, 'dark'); A.beam((s*1.95, 10.3, -10.9), (s*2.35, 10.3, -10.9), .05, .05, 'grey')
        for z in (-13.6, -12.4, -11.2): A.beam((s*2.0, 12.2, z), (s*3.95, L1-.12, z), .06, .12, 'grey')
        [mesh_(A, s*(2.55+.42*k), 13.5+.28*k-.1, -10.37, 0, .38, .3) for k in range(3)]
    p = [(3.5, -14.35), (4.4, -13.6), (4.6, -10.6), (3.95, -9.6)]; full_ = mirror(p); deck_plate(A, full_, L1, .12); [shield(A, side(p, s), L1-.12, 15.42, every=.95) for s in (1, -1)]; shield(A, [(3.95, -9.6), (-3.95, -9.6)], L1-.12, 15.42, every=.95); shield(A, [(-3.5, -14.35), (3.5, -14.35)], L1-.12, 15.42, every=.95)
    for z_, a in ((-9.56, 0), (-14.39, pi)): [(A.push(T(e, L1-.0, z_) @ RY(a)), A.cube(.34, .2, .02, 0, .02, .02, 'black'), A.pop()) for e in (-3.0, -2.2, -1.4, 1.4, 2.2, 3.0)]
    # its upper house and the top lamp's stand
    h = round_([(.9, -13.55), (1.6, -13.1), (1.65, -10.6), (1.2, -10.15)], .4, 4); A.prism(mirror(h), L1, L2-.1, 'grey', top=False, bottom=False); doors(A, (1.64, -12.8), (1.65, -11.0), L1+.12, (.4,), .66, 1.55); deck_plate(A, mirror(h), L2, .1); shield(A, mirror(h), L2-.1, 17.52, closed=True, every=.8); [A.box(.5, .9, .45, s*1.9, L1+1.35, -11.3, .04, 'grey') for s in (1, -1)]
    for s in (1, -1):
        A.lathe([(.55, 0), (.55, .08), (.42, .14), (.4, .42), (0, .44)], s*3.1, L1, -12.1, 'y', 30, 'grey'); LAMPS.append(('sl_eu120', s*3.1, L1+.44, -12.1, s)); glass_(A, s*2.6, L1, -13.6, s*2.4); locker_(A, s*2.4, L1, -10.2, .9, .6, .4); A.rungs(s*1.66, L1+.2, 17.4, -12.9, 'x+' if s > 0 else 'x-', .4, .33, .1)
    A.lathe([(.5, 0), (.5, .08), (.4, .12), (.4, .4), (0, .42)], 0, L2, -12.2, 'y', 28, 'grey'); LAMPS.append(('sl_eu120', 0, L2+.42, -12.2, 0))
    cranes(out); mast(out)


def sheave(p, x, y, z, r=.27): p.cyl(r, .1, x, y, z, 'x', 20, .02, 'grey'); p.cyl(r*.9, .12, x, y, z, 'x', 20, .01, 'dark'); [p.cube(.03, r*2.3, .12, x+e, y, z, 'grey') for e in (-.09, .09)]; p.cyl(.05, .24, x, y, z, 'x', 10, .01, 'dark')


def jib(D_, pts, walk, hk):
    """A crane's jib: a box girder tapered to its ends, holes through its cheeks, a handrail on hoops over its back."""
    P_ = [Vector((0, y, z)) for y, z, _ in pts]; U = []; N_ = []
    for i, c in enumerate(P_): u = sum([(P_[j+1]-P_[j]).normalized() for j in (i-1, i) if 0 <= j < len(P_)-1], Vector((0, 0, 0))).normalized(); U.append(u); n = Vector((0, abs(u.z), -u.y*(1 if u.z > 0 else -1))); N_.append(n)
    hw = .2; r = [[tuple(c+n*(h*b)+Vector((a*hw, 0, 0))) for a, b in ((-1, -.5), (1, -.5), (1, .5), (-1, .5))] for c, n, (_, _, h) in zip(P_, N_, pts)]; D_.loft(r, 'grey'); [D_.tube([q[k] for q in r], .03, 5, 'grey') for k in range(4)]
    for i, (a, b) in enumerate(zip(P_, P_[1:])):
        l = (b-a).length; m = int(l/1.15); u = (b-a).normalized(); ang = math.atan2(u.y, u.z)
        for k in range(m):
            t = (k+.5)/m; c = a.lerp(b, t); h = lerp(pts[i][2], pts[i+1][2], t)
            if h > .42:
                for q in (-1, 1): D_.push(T(q*(hw+.004), c.y, c.z) @ RX(-ang) @ RY(q*pi/2)); D_.plate(rrect(-.3, -h*.24, .3, h*.24, h*.22, 5), .012, mat='black'); D_.tube([(x, y, .012) for x, y in rrect(-.31, -h*.25, .31, h*.25, h*.23, 5)], .018, 4, 'grey', closed=True); D_.pop()
    if walk:
        for i0, i1, t0, t1 in walk:
            a, b = P_[i0], P_[i1]; na, nb = N_[i0] if i0 not in (0,) else N_[i0], N_[i1]; u = (b-a).normalized(); n = Vector((0, abs(u.z), -u.y*(1 if u.z > 0 else -1))); l = (b-a).length; pt = lambda t, e: a.lerp(b, t)+n*(lerp(pts[i0][2], pts[i1][2], t)/2+e); m = max(3, round(l*(t1-t0)/1.5))
            for s in (1, -1): D_.tube([tuple(pt(t0, .0)+Vector((s*.2, 0, 0)))]+[tuple(pt(lerp(t0, t1, k/m), .78)+Vector((s*.2, 0, 0))) for k in range(m+1)]+[tuple(pt(t1, .0)+Vector((s*.2, 0, 0)))], .022, 5, 'rail'); [D_.rod(tuple(pt(lerp(t0, t1, k/m), 0)+Vector((s*.2, 0, 0))), tuple(pt(lerp(t0, t1, k/m), .78)+Vector((s*.2, 0, 0))), .018, 4, 'rail') for k in range(m+1)]
    return P_, N_


def cranes(out):
    D_ = P('Cranes'); D_.crease = 30; out.append(D_)
    for f, zh in ((1, -9.55), (-1, -15.3)):                                                   # the heels: each on a bracket off the tower's foot, with its winch
        y = 9.1; D_.beam((-.62, sp(0, zh), zh-.2*f), (-.62, y+.2, zh), .16, .5, 'grey'); D_.beam((.62, sp(0, zh), zh-.2*f), (.62, y+.2, zh), .16, .5, 'grey'); D_.cyl(.16, 1.6, 0, y, zh, 'x', 18, .03, 'dark'); D_.box(1.7, .18, 1.2, 0, sp(0, zh)+.09, zh, .03, 'grey')
        D_.cyl(.34, 1.0, 0, sp(0, zh)+.75, zh-.0, 'x', 22, .03, 'canvas'); [D_.cyl(.48, .07, e, sp(0, zh)+.75, zh, 'x', 22, .02, 'grey') for e in (-.48, .48)]
    # the one before the tower goes up to a knee and down over her funnel's after side; the one abaft is straight
    a, na = jib(D_, [(9.1, -9.5, .62), (15.5, 4.8, .95), (13.32, 10.75, .4)], ((0, 1, .12, .97), (1, 2, .05, .8)), None); b, nb = jib(D_, [(9.1, -15.35, .55), (15.4, -19.6, .68), (21.1, -23.45, .6), (22.25, -24.2, .5)], ((0, 2, .02, .8),), None)
    K = a[1]+Vector((0, .55, 0)); D_.box(.62, .75, .55, *tuple(K), .05, 'grey'); [sheave(D_, e, K.y+.3, K.z-.3, .26) for e in (-.45, .45)]; [sheave(D_, e, 16.3, 10.75-6.6, .2) for e in ()]
    for e in (-.55, .55): D_.beam((e*.6, 15.9, 4.6), (e*.6, 17.0, 4.9), .05, .08, 'grey')
    for e, f in ((-.5, 1), (.5, 1), (-.2, 1), (.2, 1)): D_.rod((e, 14.2+.3*(abs(e) > .3), -9.5), (e*.9, K.y+.3, K.z-.35), .018, 4, 'rail')
    [sheave(D_, e, v, -9.3, .22) for e in (-.5, .5) for v in (14.5, 13.7)]; [sheave(D_, e, v, -15.6, .24) for e in (-.55, .55) for v in (14.9, 13.8)]
    T0_ = Vector((0, 20.75, -22.6)); D_.box(.6, .5, .5, *tuple(T0_), .05, 'grey'); [sheave(D_, e, T0_.y, T0_.z+.55, .28) for e in (-.42, .42)]; [D_.rod((e, 14.9-(.9 if abs(e) < .3 else 0), -15.7), (e*.8, T0_.y+.1, T0_.z+.6), .018, 4, 'rail') for e in (-.55, .55, -.25, .25)]
    # the falls: whips from each head to the block and its hook
    for y0, z0, y1 in ((13.2, 10.55, 10.9), (21.9, -24.0, 16.2)):
        [D_.rod((e, y0, z0), (e*.8, y1+.5, z0+(.0 if z0 > 0 else 1.6)), .014, 4, 'rail') for e in (-.14, 0, .14)]; z1 = z0+(0 if z0 > 0 else 1.6); D_.box(.3, .55, .26, 0, y1+.25, z1, .06, 'grey'); D_.cyl(.16, .33, 0, y1+.3, z1, 'x', 14, .02, 'dark'); D_.tube([(0, y1, z1), (.0, y1-.2, z1), (.1, y1-.36, z1), (0, y1-.5, z1), (-.12, y1-.4, z1)], .035, 6, 'dark')
    D_.beam((0, 21.6, -24.1), (0, 20.9, -23.9), .3, .1, 'grey')


def mast(out):
    """Her mainmast, up the fore side of the lamp tower: a pole with its ladder, a yard, a gaff, the spreader that holds her aerials' feet."""
    M_ = P('Mainmast'); out.append(M_); z = -9.95; a, b = (0, sp(0, z), z-.05), (0, 29.9, z-.15); M_.tube([(0, sp(0, z), -10.28), (0, 13.9, -10.28)], .2, 14, 'grey'); at = us.pole(M_, (0, 12.9, -9.75), (0, 29.9, -10.1), table([(12.9, .17), (20, .14), (29.9, .09)]), 18); us.pole(M_, (0, 27.9, -10.35), (0, 33.56, -10.45), table([(27.9, .09), (33.56, .03)]), 10); [M_.box(.22, .14, .5, 0, v, -10.2, .02, 'grey') for v in (28.0, 29.7)]
    zz = lambda v: -9.75-.0206*(v-12.9); v = 14.0
    while v < 27.6: M_.tube([(-.2, v, zz(v)-.12), (-.2, v, zz(v)-.34), (.2, v, zz(v)-.34), (.2, v, zz(v)-.12)], .014, 4, 'rail'); v += .36
    y = 28.43; M_.tube([(-2.45, y, -9.95), (2.45, y, -9.95)], .06, 10, 'grey'); [M_.rod((s*2.4, y+.05, -10.0), (0, 30.0, -10.1), .012, 4, 'rail') for s in (1, -1)]; [M_.lathe([(.03, 0), (.06, -.05), (.06, -.13), (0, -.18)], e, y-.05, -9.95, 'y', 8, 'dark') for e in (-2.3, -1.2, 1.2, 2.3)]
    M_.tube([(0, 22.95, zz(23)-.1), (0, 25.1, -13.55)], .05, 8, 'grey'); M_.rod((0, 27.5, zz(27.5)), (0, 25.1, -13.5), .012, 4, 'rail'); [M_.tube([(s*.0, 20.3, zz(20)), (s*.0, 20.3, -8.05)], .045, 7, 'grey') for s in (1,)]; [M_.rod((0, v_, zz(v_)), (0, 20.3, -8.1), .035, 6, 'grey') for v_ in (21.5, 19.1)]
    for v_ in (18.9, 21.4, 24.4, 29.0): M_.box(.24, .34, .22, 0, v_, zz(v_)+.2, .03, 'white')
    for s in (1, -1):
        for t in (.3, .72): p_, q_ = Vector((s*2.3, 28.3, -9.95)), Vector((s*3.0, 15.4, -10.0)); c = p_.lerp(q_, t); M_.lathe([(.1, 0), (.11, .05), (.11, .36), (.08, .4), (0, .41)], *tuple(c), 'y', 10, 'white')
        M_.rod((s*2.3, 28.3, -9.95), (s*3.0, 15.4, -10.0), .014, 4, 'rail'); M_.rod((s*2.4, 28.3, -9.95), (s*4.3, 15.4, -13.8), .012, 4, 'rail'); M_.rod((s*.1, 29.8, -10.0), (s*5.9, sp(0, -19.4), -19.6), .014, 4, 'rail')
    for a, b in ((Vector((0, 28.2, -9.35)), Vector((0, 20.45, -8.1))), (Vector((0, 20.15, -8.1)), Vector((0, 15.6, -9.25)))):                                # the cage of wires that leads down before it
        a1, b1 = a.lerp(b, .1), a.lerp(b, .9); M_.rod(tuple(a), tuple(b), .01, 3, 'rail')
        for k in range(4): o = Vector((.3*math.cos(k*pi/2), 0, .3*math.sin(k*pi/2))); M_.tube([tuple(a), tuple(a1+o), tuple(b1+o), tuple(b)], .01, 4, 'rail')
        for t_ in (.1, .5, .9): c = a.lerp(b, t_); M_.tube([(c.x+.3*math.cos(q), c.y, c.z+.3*math.sin(q)) for q in [2*pi*i/12 for i in range(12)]], .02, 4, 'rail', closed=True)


# ---- the gun house abaft ------------------------------------------------------------------------------------------------------------------------------------
GU = [(1.6, -20.15), (3.1, -20.6), (3.55, -21.6), (3.55, -22.9), (4.2, -23.35), (4.2, -25.55), (3.0, -27.45)]          # its upper floor, from forward to aft
GL = [(4.2, -25.55), (4.35, -25.6), (4.35, -29.0), (2.75, -31.1)]                          # the lower
GH = [(1.9, -31.0), (2.75, -30.4), (2.75, -21.2), (2.1, -20.3)]


def gun_house(out):
    A = P('Gun_House'); A.crease = 30; out.append(A); h = GH; A.prism(mirror(h), sp(0, -25)-.05, U2-.1, 'grey', top=False, bottom=False); A.tube([(x*1.004, sp(0, -25)+.05, z) for x, z in mirror(h)], .045, 5, 'grey', closed=True); v = sp(0, -25)+.14
    doors(A, h[1], h[2], v, (.24, .7), .72, 1.62); ports(A, h[1], h[2], v+1.3, (.06, .42, .9), .18); [mesh_(A, s*2.76, v+1.1, z, s*pi/2, .55, .95) for s in (1, -1) for z in (-26.2, -22.6)]; A.push(T(0, v, -31.0) @ RY(pi)); A.door(-.6, 0, 0, 'z+', .72, 1.62); A.port(.9, 1.35, 0, 'z+', .18); A.pop(); [(A.push(T(-1.5, v+e, -31.02) @ RY(pi)), A.plate([(-.16, 0), (.16, 0), (0, .28)], .02, mat='white'), A.pop()) for e in (1.1, .7)]; buoy(A, 1.55, v+1.0, -20.25, 0); buoy(A, -1.55, v+1.0, -20.25, 0)
    up, lo = GU[::-1], GL[::-1]; deck_plate(A, mirror(lo+[(3.0, -24.0)]), U2, .1); deck_plate(A, mirror(up), U1, .1)
    for s in (1, -1):
        S_ = lambda o: side(o, s) if s > 0 else [(-x, z) for x, z in o[::-1]]
        # the deep flank: one plate from the lower floor's underside to the upper's coping, ending where the lower floor opens aft
        shield(A, S_([(4.2, -25.55)]+up[2:]), U2-.1, 13.2, every=1.05); shield(A, S_([up[0], up[1]]), U1-.1, 13.2, every=1.05); shield(A, S_(lo[:-1]), U2-.1, 11.25, every=1.05); A.wall(S_([(3.0, -27.35), (4.15, -25.6)]), U2, U1-.1, .05, 'grey') if False else None
        ports(A, (4.2, -25.5), (4.2, -23.4), 11.2, (), .18); ports(A, (3.55, -22.9), (3.55, -21.6), 11.6, (.35,), .2, (s,)); [bracket(A, (s*2.7, z), (s*x, z), U2-.1, .9, .05) for z, x in ((-28.6, 4.2), (-26.4, 4.2), (-24.4, 4.1), (-22.4, 3.45))]; [A.beam((s*3.05, U2, z), (s*3.05, U1-.1, z), .1, .1, 'grey') for z in (-27.1,)]
        # the two tubs at its fore end: shelters for the men who watch and range, one higher than its fellows
        tubdir(A, s*1.78, U1, -21.75, s, 1.12); A.wall(S_([(2.95, -27.2), (2.95, -25.2), (4.1, -25.2)]), U2, U1-.1, .05, 'grey')
        locker_(A, s*3.0, U1, -26.3, .9, .8, .7, s*.5); locker_(A, s*3.2, U2, -29.9, .9, .8, .7, s*.5); locker_(A, s*3.5, U1, -23.9, .5, .7, .8); locker_(A, s*3.7, U2, -27.0, .5, .7, 1.0); shells_(A, s*3.75, U2, -25.9, s*pi/2, 3) if False else None; A.rungs(s*2.76, sp(0, -25)+.3, U2+.8, -28.4, 'x+' if s > 0 else 'x-', .42, .33, .12) if False else None
        A.lathe([(.05, 0), (.1, .4), (.28, .62), (.3, .66), (.26, .64), (0, .45)], s*.9, 11.3, -27.0, '-z', 18, 'grey')
        for z, x, f in ((OG[1][1], OG[1][0], U1), (OG[2][1], OG[2][0], U2)): A.lathe([(.82, -.02), (.82, .03), (.7, .035), (0, .035)], s*x, f, z, 'y', 30, 'grey')
    shield(A, [(-3.0, -27.45), (3.0, -27.45)], U1-.1, 13.2, every=1.05); A.wall([(-3.0, -27.2), (3.0, -27.2)], U2, U1-.1, .05, 'grey'); A.push(T(0, U2+.12, -27.24) @ RY(pi)); A.door(0, 0, 0, 'z+', .7, 1.5); A.pop(); shield(A, [(-2.75, -31.1), (2.75, -31.1)], U2-.1, 11.25, every=1.05); shield(A, [(1.6, -20.15), (-1.6, -20.15)], U2-.1, 13.2, every=1.05)
    A.stairs((-.9, U2, -29.4), (-.9, U1, -27.5), .6) if False else A.rungs(.9, U2+.2, 13.1, -27.45, 'z-', .42, .33, .12)


def tubdir(A, x, y, z, s, r):
    """A control position: a round shield, slotted high at the back, with its table and glasses inside."""
    h = 2.25 if s == 0 else 1.75; n = 26; a0, a1 = -2.2, 2.2; q = [(x+r*math.sin(a), z+r*math.cos(a)) for a in [lerp(a1, a0, i/n) for i in range(n+1)]]; shield(A, q[::-1] if False else [(x+r*math.sin(a), z+r*math.cos(a)) for a in [lerp(a1, a0, i/n) for i in range(n+1)]], y, y+h, every=.9); f = [(x+r*math.sin(a), z+r*math.cos(a)) for a in (a1, a0)]
    A.wall([(f[1][0], f[1][1]), (x-.5*r, z-1.15*r), (x+.5*r, z-1.15*r), (f[0][0], f[0][1])], y, y+h*.7, .035, 'grey'); [A.add([(x+(r+.02)*math.sin(a), y+v, z+(r+.02)*math.cos(a)) for a in [lerp(-.9, .9, i/10) for i in range(11)] for v in (h-.5+.17*k, h-.44+.17*k)], [(2*i, 2*i+1, 2*i+3, 2*i+2)[::-1] for i in range(10)], 'black') for k in range(3)]
    A.box(1.2*r, .1, .5, x, y+1.0, z-.75*r, .02, 'grey'); A.lathe([(.13, 0), (.1, 1.2), (.18, 1.25), (0, 1.3)], x, y, z, 'y', 14, 'grey'); A.lathe([(0, -.75*r), (.1, -.75*r), (.1, .75*r), (0, .75*r)], x, y+1.4, z, 'x', 14, 'white'); [A.cyl(.05, .04, x+e, y+1.07, z-.75*r, 'y', 10, .01, 'dark') for e in (-.3, 0, .3)]


# ---- her boats and the gear along her sides -----------------------------------------------------------------------------------------------------------------
def waist(out):
    A = P('Boats'); out.append(A); z = 13.4
    for s in (1, -1):
        x, v = ME(z)+.55, 5.05; A.whaleboat(s*x, v, z, L=8.3, B=2.15, H=.95, cover=False, gripes=(-2.4, 2.4), mat='white')
        for e in (-3.75, 3.75):                                                                # each fall off a plate bracket that stands out from the gallery
            A.side([(z+e-.07, 0), (z+e+.07, 0), (z+e+.07, .1), (z+e-.07, .1)], .05, 0, mat='grey') if False else None; y = sp(0, z)-.35; a, b = (s*7.0, y, z+e), (s*(x-.1), y, z+e); A.beam((s*(ME(z)-.35), MD(9.5, z)-.05, z+e*1.07), (s*(ME(z)-.35), y+.2, z+e*1.07), .22, .22, 'grey'); q = [(ME(z)-.5, y+.25), (x+.0, y+.02), (x+.15, y-.12), (x+.05, y-.25), (ME(z)-.5, y-.35)]; A.front([(s*a_, b_) for a_, b_ in (q if s > 0 else q[::-1])], .1, z+e*1.07, mat='grey'); [A.rod((s*(x+f_), y-.15, z+e), (s*(x+f_*.5), v+.95, z+e*.93), .015, 4, 'rail') for f_ in (-.07, .07)]; A.box(.16, .26, .14, s*x, y-.35, z+e, .03, 'dark')
        for k in range(4): A.lathe([(.05, 0), (.09, .1), (.06, .34), (0, .36)], s*(x-.2), v+.75, z-2.0+1.1*k, 'y', 10, 'canvas')
        # her accommodation ladder turned up along the rail, its grating at the foot
        z0, z1 = 19.9, 28.6; X = ME(24)+.16; yy = lambda q: MD(9.8, q)+.0
        for v0 in (.02, 1.12): A.beam((s*X, yy(z0)+v0, z0), (s*X, yy(z1)+v0, z1), .1, .1, 'wood')
        for k in range(21): q = lerp(z0+.15, z1-.15, k/20); A.cube(.24, 1.06, .03, s*(X-.02), yy(q)+.57, q, 'wood')
        A.box(.07, 1.2, 1.35, s*X, yy(z1)+.55, z1+.75, .02, 'wood'); [A.lathe([(.035, 0), (0, .004)], s*(X+.037), yy(z1)+.1+.2*i, z1+.2+.19*j, 'x' if s > 0 else '-x', 6, 'dark') for i in range(6) for j in range(7)]; A.tube([(s*(X+.06), yy(z1)+1.1, z1+.3), (s*(X+.08), yy(z1)+.1, z1+.75), (s*(X+.06), yy(z1)+1.1, z1+1.2)], .03, 5, 'grey'); A.beam((s*(ME(29)+.05), yy(29)-.15, z1+.75), (s*(ME(29)+.02), yy(29)-1.25, z1+.75), .1, .12, 'grey')
        # the boom along her side forward, the light ladders and gratings stowed on deck aft
        for zz in (-43.0, -48.1): xx = ME(zz)-1.0; yq = MD(xx, zz)+.1; [A.cube(1.1, .03, .04, s*xx, yq+.06, zz-.55+.1*k, 'wood') for k in range(12)]; [A.cube(.04, .05, 1.2, s*(xx+e), yq+.03, zz, 'wood') for e in (-.55, .55)]
        zz = -45.3; xx = ME(zz)-1.0; yq = MD(xx, zz)+.12; [A.beam((s*(xx+e), yq+.1, zz-1.4), (s*(xx+e), yq+.1, zz+1.4), .05, .2, 'wood') for e in (-.4, .4)]; [A.cube(.8, .03, .2, s*xx, yq+.1, zz-1.25+.28*k, 'dark', RX(.5)) for k in range(10)]
    # two boats lie nested to starboard of her funnel
    motorboat(A, -7.0+.4, sp(0, 12)+.35, 12.6, 9.6, 2.35, 1.3); [A.beam((-7.5, sp(0, 12)+.18, z_), (-5.7, sp(0, 12)+.18, z_), .12, .36, 'grey') for z_ in (9.8, 12.6, 15.4)] if False else None


def rigging(out):
    w = P('Rigging'); out.append(w)
    for s in (1, -1):                                                                          # her cage aerials from the yards to the mainmast, each on its hoops
        for a, b, r in ((Vector((s*9.9, 24.0, 17.3)), Vector((s*2.35, 28.4, -9.7)), .34), (Vector((s*7.3, 25.1, 19.4)), Vector((s*.25, 29.4, -9.8)), .3)):
            a1, b1 = a.lerp(b, .05), a.lerp(b, .95); u = (b-a).normalized(); e = u.cross(Vector((0, 1, 0))).normalized(); f = e.cross(u); sag = lambda t: Vector((0, -1.6*t*(1-t), 0)); w.rod(tuple(a), tuple(a1), .014, 4, 'rail'); w.rod(tuple(b1), tuple(b), .014, 4, 'rail')
            for k in range(4): t_ = pi/4+k*pi/2; o = (e*math.cos(t_)+f*math.sin(t_))*r; w.tube([tuple(a1)]+[tuple(a1.lerp(b1, t)+o+sag(t)) for t in [lerp(.02, .98, i/10) for i in range(11)]]+[tuple(b1)], .011, 4, 'rail')
            for t in (.02, .21, .4, .59, .78, .97): c = a1.lerp(b1, t)+sag(t); w.tube([tuple(c+(e*math.cos(q)+f*math.sin(q))*r) for q in [2*pi*i/12 for i in range(12)]], .02, 4, 'rail', closed=True)
        a, u = Vector((s*4.5, 23.9, 21.55)), (Vector((s*10.1, 24.0, 17.6))-Vector((s*4.5, 23.95, 21.55))).normalized()
        for t in (1.2, 2.2, 3.1, 4.0, 4.8, 5.6, 6.3): c = a+u*t; w.rod((c.x, c.y-.2, c.z), (s*(2.0+.14*t), 13.15, 20.9), .009, 3, 'rail')
        w.rod((s*.05, 34.2, 24.44), (s*4.6, 25.3, 22.0), .012, 4, 'rail'); w.rod((s*.1, 30.2, 24.56), (s*3.4, sp(0, 17)+.1, 18.6) if False else (s*5.2, 25.3, 23.9), .012, 4, 'rail')


# ---- the two ends of her ---------------------------------------------------------------------------------------------------------------------------------------
def anchor_(F, sg, z, v):
    from algerie import one_anchor; one_anchor(F, sg, z, v, 1.05, sg*.75)


def capstan(F, x, z, k=1.0):
    v = MD(x, z); F.lathe([(.9*k, -.04), (.9*k, .08), (.74*k, .13), (.6*k, .2), (.44*k, .34), (.38*k, .68), (.46*k, .92), (.64*k, 1.02), (.64*k, 1.15), (.5*k, 1.26), (0, 1.28)], x, v, z, 'y', 34, 'grey')
    for i in range(10): a = 2*pi*i/10; F.beam((x+.43*k*math.cos(a), v+.3, z+.43*k*math.sin(a)), (x+.5*k*math.cos(a), v+.92, z+.5*k*math.sin(a)), .07, .07, 'grey')


def red_line(x): return 58.6-abs(x)*6.3/7.4                                             # where the red of her forecastle stops: along her breakwater


def steel_deck(H):
    "her forecastle deck is steel, grey ahead of z 62 and red from there to her breakwater; the quads the line crosses are cut along it"
    add = H.add
    def add_(pts, faces, mat, *a, **k):
        if mat != 'zone': return add(pts, faces, mat, *a, **k)
        for f in faces:
            P_ = [tuple(pts[i]) for i in f]; d = [q[2]-red_line(q[0]) for q in P_]
            for s, m in ((1, 'red'), (-1, 'wood')):
                o = []
                for i in range(len(P_)):
                    a_, b_ = P_[i], P_[(i+1) % len(P_)]; u, v = d[i]*s, d[(i+1) % len(P_)]*s
                    if u >= 0: o.append(a_)
                    if u*v < 0: lo = (a_, u, b_, v) if a_ < b_ else (b_, v, a_, u); t = lo[1]/(lo[1]-lo[3]); o.append(tuple(lerp(x, y, t) for x, y in zip(lo[0], lo[2])))
                if len(o) > 2: add(o, [tuple(range(len(o)))], m)
    H.add = add_


def deck_paint(z): return 'grey' if z > 62 else 'zone' if z > 51 else 'wood'


def chock(F, sg, z, k=1.0):
    "a round Panama fairlead at her deck's edge: a fat lip about an oval eye, on its foot"
    e, a = K_.at_edge(z_f(z)); e -= .25
    with F.at(T(sg*e, MD(e, z), z) @ RY(-sg*a) @ Matrix.Scale(k, 4)): F.tube([(0, .36+.3*math.sin(t), .62*math.cos(t)) for t in [2*pi*i/22 for i in range(22)]], .13, 10, 'grey', closed=True); F.box(.5, .14, 1.5, 0, .06, 0, .04, 'grey')


def chest(F, x, z, w, h, l, a=0.0, ridge=False):
    v = MD(x, z)
    with F.at(T(x, v, z) @ RY(a)):
        F.box(w, h, l, 0, h/2, 0, .03, 'grey'); F.box(w+.08, .06, l+.08, 0, h+.02, 0, .02, 'grey')
        if ridge: F.loft([[(x_, h+.04, z_) for x_, z_ in ((-w/2, -l/2), (w/2, -l/2), (w/2, l/2), (-w/2, l/2))], [(x_*.45, h+.2, z_) for x_, z_ in ((-w/2, -l/2), (w/2, -l/2), (w/2, l/2), (-w/2, l/2))]], 'grey')
        for q in (-.3, .3): F.cube(.05, .1, .03, w/2+.03, h-.08, q*l, 'dark')


def forecastle(out):
    F = P('Forecastle'); out.append(F)
    for sg in (1, -1): anchor_(F, sg, 86.6, 4.25)
    for sg, xh, zh, xc, zc in ((1, 1.75, 85.2, 2.0, 69.4), (-1, -1.85, 86.4, -2.0, 69.9)):           # her cables: out of the long scoop of the pipe, over stoppers and slips, round the capstan
        n = 30; f = lambda t: (lerp(xh, xc*.78, t), lerp(zh, zc+1.0, t)); F.cable([(f(i/n)[0], MD(*f(i/n))+.13, f(i/n)[1]) for i in range(n+1)]+[(xc*.8, MD(0, zc)+.46, zc+.5)], .085)
        a = math.atan2(xh-xc*.78, zh-zc-1)
        with F.at(T(xh, MD(xh, zh), zh-.5) @ RY(a)): F.loft([[(w*math.cos(t), v, l*math.sin(t)+.2) for t in [2*pi*i/26 for i in range(26)]] for w, l, v in ((.62, 2.0, -.03), (.6, 1.95, .1), (.46, 1.72, .2), (.34, 1.5, .16), (.24, 1.2, .04))], 'dark')
        for t in (.3, .46, .62, .8): x, z = f(t); F.box(.4, .22, .7, x, MD(x, z)+.1, z, .04, 'dark', RY(a)); F.rod((x-.26, MD(x, z)+.34, z), (x+.26, MD(x, z)+.34, z), .05, 7, 'dark')
        v = MD(xc, zc); F.loft([[(xc+w*.5*x, v+h, zc+.2+l*.5*z) for x, z in ((-1, -.72), (-.5, -1), (.5, -1), (1, -.72), (1, .72), (.5, 1), (-.5, 1), (-1, .72))] for w, l, h in ((1.7, 2.9, -.02), (1.7, 2.9, .22), (1.4, 2.5, .34))], 'dark')
        F.lathe([(.5, .3), (.42, .45), (.38, .75), (.46, .92), (.68, 1.0), (.7, 1.14), (.55, 1.24), (.2, 1.28), (0, 1.28)], xc, v, zc, 'y', 30, 'dark'); [F.cube(.1, .5, .1, xc+.42*math.cos(t), v+.64, zc+.42*math.sin(t), 'dark') for t in [2*pi*i/8 for i in range(8)]]
        F.lathe([(.24, 0), (.24, .1), (.13, .16), (.11, .82), (.2, .86), (.2, .92), (0, .94)], xc+.85, v, zc-2.1, 'y', 14, 'dark')
    v = MD(.4, 72.8); F.lathe([(.55, -.02), (.55, .12), (.34, .2), (.3, .62), (.62, .74), (.66, .86), (.5, .92), (0, .94)], .4, v, 72.8, 'y', 28, 'dark'); F.box(.72, 1.5, .72, -.25, MD(0, 68.5)+.72, 68.5, .04, 'grey'); F.cyl(.2, 1.7, .25, MD(0, 67.9)+.85, 67.9, 'y', 16, .02, 'grey')
    for (a, b) in ((1.85, 66.1), (-.2, 61.1)): chest(F, a, b, 1.2, .38, 1.6)
    for a, b in ((-1.1, 74.6), (3.4, 78.2)): chest(F, a, b, .5, .3, .7)
    F.lathe([(.32, 0), (.32, .1), (.2, .16), (.2, .24), (0, .26)], .9, MD(.9, 88.8), 88.8, 'y', 16, 'dark'); F.box(.5, .16, 1.0, .9, MD(.9, 88.8)+.06, 88.8, .03, 'dark')
    # the breakwater and its knees; the red field's pale edges
    V = red_line; [F.cube(.05, .012, .01, 0, -9, 0, 'grey') for _ in ()]
    e = ME(62)-.3; n = 16; F.add([(x, MD(x, z)+.03, z) for x in [lerp(-e, e, i/n) for i in range(n+1)] for z in (61.92, 62.06)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(n)], 'canvas')
    for k in (-3, -1, 1, 3): x = k*1.45; F.add([(x+e_, MD(x, z)+.03, z) for z in (V(x)+.2, 61.95) for e_ in (-.05, .05)], [(0, 2, 3, 1)], 'canvas')
    q = [(7.4, V(7.4)), (5.5, V(5.5)), (3.7, V(3.7)), (1.8, V(1.8))]; q = q+[(0, V(0))]+[(-a, b) for a, b in q[::-1]]; h = lambda a: .55+.4*(1-abs(a)/7.4); F.wall(q, lambda a, b: MD(a, b)-.05, lambda a, b: MD(a, b)+h(a), .05); F.tube([(a, MD(a, b)+h(a), b) for a, b in q], .045, 6, 'grey')
    for (a, b), (c, d) in zip(q, q[1:]):
        for t in (.25, .75): x, z = lerp(a, c, t), lerp(b, d, t); F.push(T(x, MD(x, z), z-.04)); F.side([(0, 0), (0, h(x)-.05), (-.1, h(x)-.05), (-.7, .05), (-.7, 0)], .04, 0, mat='grey'); F.pop()
    for sg in (1, -1):
        bollard(F, sg*5.35, MD(5.35, 67.4), 67.4, sg*.14); bollard(F, sg*4.95, MD(4.95, 71.3), 71.3, sg*.16, .72); bollard(F, sg*7.35, MD(7.35, 49.2), 49.2, sg*.1, .8)
        chock(F, sg, 79.4); e, a = K_.at_edge(z_f(75.0)); fairlead(F, sg*(e-.3), MD(e-.3, 75), 75.0, -sg*a)
        e = ME(82.6)-.35; F.box(.06, 1.35, 1.3, sg*e, MD(e, 82.6)+.72, 82.6, .01, 'grey', RY(-sg*.25)); [F.cyl(.1, 1.35, sg*(e+.02), MD(e, 82)+.68, 82.6-.95-.3*q, 'y', 12, .02, 'grey') for q in (0, 1)]; F.tube([(sg*(e-.1), MD(e, 83)+.05, 83.3), (sg*(e-.1), MD(e, 83)+1.75, 83.25), (sg*(e-.1), MD(e, 82)+1.95, 82.6), (sg*(e-.1), MD(e, 82)+1.75, 81.95), (sg*(e-.1), MD(e, 82)+.05, 81.9)], .03, 6, 'grey')   # the lead's platform, turned up inside the rail
        F.lathe([(.8, -.02), (.8, .04), (.66, .05), (0, .05)], sg*OG[0][0], MD(OG[0][0], OG[0][1]), OG[0][1], 'y', 30, 'grey')
        locker_(F, sg*6.2, MD(6.2, 65.9), 65.8, .6, .5, .9, sg*.12); locker_(F, sg*2.9, MD(2.9, 56.9), 56.6, .6, .42, .8) if False else None
    K_.lines(F, z_f(92.2), z_f(33.6), 1.7)
    # the block at her stemhead, her jackstaff and its two legs
    v = MD(0, 92.4); F.lathe([(.3, -.25), (.42, 0), (.42, .5), (.3, .6), (0, .62)], 0, v+.05, 92.55, 'y', 6, 'grey'); F.tube([(0, v+.5, 92.55), (0, v+3.0, 92.72)], .07, 9, 'grey'); F.tube([(0, v+2.7, 92.7), (0, 13.2, 92.95)], .05, 8, 'dark'); F.lathe([(.11, 0), (.11, .07), (0, .12)], 0, 13.2, 92.95, 'y', 12, 'grey'); F.cube(.2, .2, .2, 0, v+2.8, 92.7, 'grey')
    for q_ in (-1, 1): F.rod((q_*.75, MD(.7, 90.2), 90.2), (0, v+2.75, 92.7), .05, 7, 'grey'); F.rod((q_*.5, MD(.5, 91.3)+.9, 91.1), (0, v+.5, 92.6), .025, 5, 'grey')


def z_f(z): return fr(z)


def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F); F.lathe([(1.05, 0), (1.05, .55), (.95, .62), (.95, .95), (.85, 1.0), (0, 1.02)], 0, MD(0, -53.8), -53.8, 'y', 32, 'grey')
    for x in (.25, -.55): bench(F, x, MD(1, -57.1), -56.9, pi/2*.94, 1.7)                                 # two benches back to back abaft the stump
    chest(F, 0, -58.9, .8, .4, .95, 0, True); [F.cyl(.1, .75, a, MD(0, b)+.37, b, 'y', 12, .02, 'grey') for a, b in ((.6, -58.3), (-.6, -58.3), (.6, -59.5), (-.6, -59.5))]
    chest(F, .02, -61.98, .8, .4, 1.0, 0, True); chest(F, 1.55, -64.2, .8, .62, 2.9); chest(F, -.53, -66.0, .95, .62, 2.3, 0, True)
    chest(F, -.55, -68.2, .6, .4, .8); chest(F, .45, -68.35, .6, .4, .8); [F.cyl(.19, .85, a, MD(0, b)+.42, b, 'y', 16, .03, 'grey') for a, b in ((.05, -68.9), (-.95, -68.7))]
    F.box(1.5, .5, 2.2, .1, MD(0, -71)+.24, -70.9, .04, 'grey'); F.box(1.6, .07, 2.3, .1, MD(0, -71)+.5, -70.9, .02, 'grey'); F.box(1.35, .78, 1.0, 0, MD(0, -72)+.38, -72.5, .05, 'grey'); [F.cyl(.09, .8, a, MD(0, b)+.4, b, 'y', 12, .02, 'grey') for a, b in ((1.1, -71.6), (-1.05, -71.9))]
    # the direction finder's two hoops on their tripod
    x, z = -1.3, -74.6; v = MD(x, z); F.lathe([(.22, 0), (.22, .06), (.12, .12), (.11, 1.5), (.07, 1.55), (.06, 2.1), (0, 2.1)], x, v, z, 'y', 14, 'grey'); F.ring(.5, .035, x, v+2.55, z, 'z', 30, 6, 'grey'); F.ring(.5, .035, x, v+2.55, z, 'x', 30, 6, 'grey'); F.rod((x, v+2.0, z), (x, v+4.3, z), .022, 5, 'grey'); [F.rod((x+.8*math.cos(t), v, z+.8*math.sin(t)), (x, v+1.5, z), .03, 5, 'grey') for t in (.4, 2.5, 4.6)]; F.box(.16, 1.1, .2, x+.9, v+.55, z-.5, .02, 'grey')
    x, z = -.31, -77.5; v = MD(x, z); F.loft([[(x+w*a, v+h, z+l*b) for a, b in ((-1, -.4), (-.4, -1), (.4, -1), (1, -.4), (1, .4), (.4, 1), (-.4, 1), (-1, .4))] for w, l, h in ((1.1, 1.1, -.02), (1.1, 1.1, .2), (.75, .75, .36))], 'dark'); F.lathe([(.5, .3), (.42, .45), (.36, .72), (.46, .88), (.68, .96), (.7, 1.1), (.55, 1.2), (.2, 1.26), (0, 1.26)], x, v, z, 'y', 30, 'dark'); [F.cube(.09, .45, .09, x+.4*math.cos(t), v+.6, z+.4*math.sin(t), 'dark') for t in [2*pi*i/8 for i in range(8)]]
    F.lathe([(.1, 0), (.07, .7), (0, .72)], .9, MD(.9, -76.5), -76.5, 'y', 10, 'dark'); F.handwheel(.24, .9, MD(.9, -76.5)+.76, -76.5, ax='y', mat='dark', knob=False)
    chest(F, -.2, -80.56, .7, .42, .8); chest(F, -2.6, -85.2, 1.0, .5, 1.1); chest(F, 1.75, -85.2, 1.0, .5, 1.1); chest(F, .5, -89.2, .7, .42, .8); chest(F, -.55, -88.9, .7, .42, .8)
    for x in (1.75, -2.1): bench(F, x, MD(x, -83.8), -83.75, 0, 2.5)
    F.box(.05, .03, 3.6, -1.35, MD(1.3, -89.3)+.015, -89.0, .01, 'dark'); F.lathe([(.3, 0), (.3, .5), (.2, .6), (.2, .95), (0, .97)], -3.2, MD(3.2, -88.9), -88.9, 'y', 16, 'grey')
    for sg in (1, -1):
        bollard(F, sg*5.5, MD(5.5, -65.1), -65.1, -sg*.12); bollard(F, sg*5.75, MD(5.75, -72.7), -72.7, -sg*.14, .7); bollard(F, sg*7.5, MD(7.5, -47.0), -50.0, -sg*.05, .8); chock(F, sg, -85.9)
        e, a = K_.at_edge(z_f(-80.3)); fairlead(F, sg*(e-.3), MD(e-.3, -80.3), -80.3, -sg*a)
        # the davit at each quarter with its float: red and white drums about a frame
        z = -89.3; e = ME(z); v = MD(e-.2, z); h_ = (sg*(e+.75), v+1.95, z-.5); F.tube([(sg*(e-.25), v, z), (sg*(e-.15), v+1.6, z), (sg*(e+.1), v+2.3, z-.1)], .05, 8, 'grey'); F.rod((sg*(e+.1), v+2.3, z-.1), h_, .045, 7, 'grey'); F.rod((sg*(e-.18), v+1.1, z), h_, .025, 5, 'grey'); c = (sg*(e+.75), v+.35, z-.5); F.rod(h_, (c[0], c[1]+.6, c[2]), .016, 4, 'rail')
        F.box(.42, 1.0, .42, *c, .04, 'red'); [(F.cyl(.17, .5, c[0]+a*.42, c[1]+.12, c[2]+b*.42, 'y', 14, .03, 'white'), F.cyl(.172, .16, c[0]+a*.42, c[1]-.2, c[2]+b*.42, 'y', 14, .03, 'red'), F.rod((c[0], c[1]+.1, c[2]), (c[0]+a*.42, c[1]+.1, c[2]+b*.42), .03, 5, 'red')) for a, b in ((1, 1), (1, -1), (-1, 1), (-1, -1))]
    K_.lines(F, z_f(33.5), z_f(-90.0), 1.7); o = [(ME(z)-.12, z) for z in (-90.2, -90.8, -91.2)]+[(1.2, -91.6)]; lines_on(F, (o+[(-x, z) for x, z in o[::-1]])[::-1], lambda x, z: MD(x, z)-.01, every=1.4)
    # her ensign staff, its two long legs and the stern lights on them; the stern anchor's hawse is bare
    z = -91.5; v = MD(0, -91.0); t_ = (0, v+2.6, -92.3); F.tube([(0, v, z), t_], .07, 9, 'grey'); F.tube([t_, (0, 12.43, -94.6)], .05, 8, 'dark'); F.lathe([(.1, 0), (.1, .09), (0, .13)], 0, 12.43, -94.6, 'y', 10, 'grey')
    for q in (-1, 1): F.rod((q*1.35, MD(1.3, -90.2), -90.1), t_, .055, 7, 'grey'); F.rod((q*.9, v+.9, -90.9), (0, v+1.2, -91.9), .035, 6, 'grey')
    [F.lathe([(.09, 0), (.12, .04), (.12, .26), (.07, .36), (0, .38)], 0, v+e, -92.0-.1*e, 'y', 12, 'white') for e in (1.1, 1.9)]


# ---- the closed guns ---------------------------------------------------------------------------------------------------------------------------------------------
def strip_(b, pr, x, w, d, m, e=.0):
    "a band bent over a roof's line: its breadth w, standing d proud of it"
    n = len(pr); nr = []
    for i in range(n): u = Vector((pr[min(n-1, i+1)][0]-pr[max(0, i-1)][0], pr[min(n-1, i+1)][1]-pr[max(0, i-1)][1])).normalized(); nr.append((-u.y if u.y < 0 else u.y, u.x if u.x > 0 else -u.x)) if False else nr.append((u.y, -u.x))
    b.loft([[(x+a*w/2, y+c*v, z+f*v) for a, v in ((-1, -.02), (1, -.02), (1, d), (-1, d))] for (z, y), (f, c) in zip(pr, nr)], m)


def closed37(b, g):
    """The closed 37 mm on her main deck: a tall house with its corners cut off and its crown bowed, one deep port for the pair of barrels, a window each side of it."""
    b.lathe([(0, 0), (1.12, 0), (1.12, .1), (1.0, .15), (1.0, .2), (0, .2)], ax='y', seg=40, mat='grey'); b.bolts(24, 1.06, 0, .1, 0, r=.02); w = 1.15; b.push(Matrix.Diagonal((1.13, 1.2, 1.12, 1)))
    pr = [(1.3, .2), (1.36, .9), (1.2, 1.6), (.72, 2.06), (-.4, 2.18), (-1.15, 1.95), (-1.42, 1.3), (-1.4, .2)]; ring = lambda k, e, d=0.0: [(e, max(.2, y-d*(y > 1.9)), z*k) for z, y in pr]
    R = [ring(.7, -w, .22), ring(.96, -w+.28, .05), ring(1.0, -.4), ring(1.0, .4), ring(.96, w-.28, .05), ring(.7, w, .22)]; b.loft(R, 'grey')
    for r in (R[1], R[4]): b.tube(r, .012, 5, 'grey')
    b.add([(q*(.2 if y > 1.5 else .24), y+.012, z+.012) for z, y in ((1.358, .86), (1.2, 1.6), (.72, 2.06)) for q in (-1, 1)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(2)], 'black')
    for q in (-1, 1): b.tube([(q*(.22 if y > 1.5 else .26), y+.02, z+.02) for z, y in ((1.358, .84), (1.2, 1.6), (.72, 2.06))], .035, 5, 'grey')
    for q in (-1, 1):
        b.push(T(q*.55, 1.22, 1.25) @ RY(q*.16) @ RX(-.22)); b.box(.34, .7, .06, 0, 0, .02, .02, 'grey'); b.cube(.2, .56, .02, 0, 0, .056, 'glass'); b.cube(.04, .6, .05, q*.13, 0, .06, 'white'); b.pop(); b.push(T(q*(w+.0), .3, -.15) @ RY(q*pi/2)); b.door(0, 0, 0, 'z+', .5, 1.15); b.pop()
        b.tube([(q*.8, 1.95, -.9), (q*.8, 2.28, -.8), (q*.8, 2.3, .2), (q*.8, 2.04, .5)], .018, 5, 'rail')
    b.tube([(0, 2.085, .7), (0, 2.2, -.4), (0, 1.97, -1.15)], .03, 5, 'grey'); b.lathe([(.16, 0), (.16, .1), (.1, .16), (0, .17)], 0, 2.17, -.45, 'y', 16, 'grey')
    b.pop(); ty, tz = 1.7, .22
    for x in (-.11, .11): g.lathe([(.085, .5), (.085, 1.05), (.06, 1.1), (.055, 1.6), (.04, 1.66), (.033, 2.7), (.055, 2.75), (.06, 2.98), (.022, 3.0), (.022, 2.9), (0, 2.9)], x, ty, tz, 'z', 16, 'grey')
    g.box(.36, .3, .6, 0, ty, tz+.75, .05, 'grey'); return ty, tz


def house100(b, g):
    """Her 100 mm twin as the pictures have it: shut in all round, a low upright foot with a blunt nose, the face laid well back over it and bowed into the roof,
    a strap over the slot of either gun, and outboard of them a tall window with its pale edge."""
    b.lathe([(0, 0), (1.5, 0), (1.5, .08), (1.38, .12), (1.38, .2), (0, .2)], ax='y', seg=48, mat='grey'); b.bolts(30, 1.44, 0, .08, 0, r=.022); w = 1.55
    pr = [(1.62, .2), (1.68, .95), (.98, 2.12), (.66, 2.5), (.2, 2.66), (-.75, 2.62), (-1.2, 2.36), (-1.4, 1.8), (-1.4, .2)]
    def ring(e, k, d): return [(e, max(.2, y-d*max(0, (y-1.9)/.75)), (z*k if z > 0 else z*(1-(1-k)*.45))) for z, y in pr]
    R = [ring(-w, .76, .42), ring(-w+.07, .83, .2), ring(-w+.24, .9, .05), ring(-.62, 1.0, 0), ring(.62, 1.0, 0), ring(w-.24, .9, .05), ring(w-.07, .83, .2), ring(w, .76, .42)]; b.loft(R, 'grey')
    face = pr[1:6]; b.tube([(r[1][0], r[1][1], r[1][2]+.008) for r in R], .02, 5, 'grey')
    for x in (-.3, .3):
        b.add([(x+q*.15, y+.012, z+.012) for z, y in ((1.5, 1.25), *pr[2:5]) for q in (-1, 1)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(3)], 'black'); [strip_(b, [(1.56, 1.15)]+pr[2:6], x+q*.19, .07, .05, 'grey') for q in (-1, 1)]
        V = [(z, y) for z, y in ((1.1, 1.92), *pr[2:5])]; strip_(b, [pr[3], (.36, 2.59), pr[4], (-.5, 2.645)], x, .3, .06, 'grey')
    strip_(b, [(1.6, 1.08)]+pr[2:6], 0, .14, .025, 'grey')
    for q in (-1, 1):
        a, c = Vector((q*.96, 1.12, 1.47)), Vector((q*.96, 1.98, .97)); m = (a+c)/2; t = math.atan2(a.z-c.z, c.y-a.y); b.push(T(*m) @ RY(q*.1) @ RX(-t)); b.box(.4, 1.06, .06, 0, 0, .0, .02, 'grey'); b.cube(.26, .9, .02, 0, 0, .035, 'glass'); b.cube(.05, .94, .05, q*.15, 0, .04, 'white'); b.cube(.02, .9, .03, -q*.02, 0, .04, 'grey'); b.pop()
        b.push(T(q*(w+.0), .28, -.5) @ RY(q*pi/2)); b.door(0, 0, 0, 'z+', .6, 1.4); b.pop(); b.tube([(q*w, 1.9, .35), (q*(w+.09), 1.9, .3), (q*(w+.09), 1.9, -.2), (q*w, 1.9, -.25)], .015, 5, 'rail'); rivets_(b, (q*(w+.005), .4, 1.1), (q*(w+.005), .4, -1.2), 14, 'x' if q > 0 else '-x', .018)
        b.box(.34, .05, .5, q*.95, 2.63, -.45, .015, 'grey')
    b.lathe([(.14, 0), (.14, .14), (.2, .17), (.2, .24), (0, .3)], 0, 2.64, -.55, 'y', 14, 'grey'); b.push(T(0, .3, -1.4) @ RY(pi)); b.door(0, 0, 0, 'z+', .7, 1.4); b.pop()
    ty, tz = 1.62, -.1
    for x in (-.3, .3): g.lathe([(0, .9), (.13, .9), (.13, 1.5), (.11, 1.56), (.1, 2.3), (.078, 3.86), (.09, 3.92), (.09, 4.06), (.08, 4.1), (.05, 4.1), (.05, 3.5), (0, 3.5)], x, ty, tz, 'z', 20, 'grey'); g.box(.24, .34, .5, x, ty, tz+1.1, .05, 'grey')
    return ty, tz


def house203(b, g, rf=False):
    """Her 203 mm turret: upright sides to a knuckle, over it a plate leaned in to the roof; the face laid back, its corners cut off with a window in each, an open slot for
    either gun run up over the roof's edge; on the roof a cover behind each slot; `rf`: the ranging turret with its two thick arms."""
    ty, tz = 1.62, 1.15; GX = (-.94, .94); hw = .42; zf = lambda y: 2.78-.42*(y-.1); ZT = zf(2.5); yr = lambda z: 2.5+(ZT-z)*.075; ZS = .55; RE = -4.15
    low = [(1.75, .1), (3.0, .1), (3.05, .1), (2.0, .1)]; A = [(1.75, 2.78), (3.0, 2.05), (3.05, -2.95), (2.05, RE)]; K = [(1.64, 1.8, zf(1.8)), (3.0, 1.72, 1.4), (3.05, 2.05, -2.95), (2.05, 2.1, RE)]; Z_ = [(1.55, ZT), (2.25, 1.15), (2.35, -2.75), (1.6, -3.85)]; R = [(x, yr(z), z) for x, z in Z_]
    b.lathe([(0, -.06), (2.95, -.06), (2.95, .06), (2.82, .1), (0, .1)], ax='y', seg=60, mat='grey'); b.prism(mirror(A[::-1]), .08, .1, 'grey'); a = [(x, .1, z) for x, z in A]
    for q in (-1, 1):
        m = lambda p_: (q*p_[0], p_[1], p_[2])
        for U, V in ((a, K), (K, R)):
            for i in range(3): b.add([m(U[i]), m(U[i+1]), m(V[i+1]), m(V[i])], [(0, 1, 2), (0, 2, 3)], 'grey')
        # the face outboard of each slot and the roof above it, back to where the slots end
        x0 = .94+hw; E = [(x0, zf), (1.75, zf)]; b.add([m((x0, .1, 2.78)), m(a[0]), m(K[0]), m(R[0]), m((x0, 2.5, ZT))], [(0, 1, 2), (0, 2, 3), (0, 3, 4)], 'grey')
        b.add([m((x0, yr(ZS), ZS)), m((x0, 2.5, ZT)), m(R[0]), m(R[1]), m((2.265, yr(ZS), ZS))], [(0, 1, 2), (0, 2, 3), (0, 3, 4)], 'grey')
        for P0, P1 in ((K[1], K[2]), (R[1], R[2]), (K[0], R[0]), (K[2], K[3]), (R[2], R[3]), (a[1], K[1]), (a[2], K[2]), (K[1], R[1]), (K[2], R[2]), (a[0], K[0])): b.tube([m(P0), m(P1)], .022, 5, 'grey')
        b.tube([m((3.01, .12, 2.0)), m((3.06, .12, -2.95))], .035, 5, 'grey')
        # the window in the cut-off corner, hooded; the pale ready lamp under it
        c = (Vector(a[0])+Vector(a[1])+Vector(K[0])+Vector(K[1]))/4; yw = math.atan2(1.25, .75); tl = -.36
        b.push(T(q*c.x, c.y+.12, c.z-.02) @ RY(q*(pi/2-yw)) @ RX(tl)); b.box(.62, .95, .08, 0, .1, .02, .03, 'grey'); b.cube(.4, .68, .02, 0, .12, .066, 'black'); b.box(.66, .06, .22, 0, .62, .1, .02, 'grey'); b.box(.34, .26, .08, 0, -.6, .03, .02, 'white'); b.pop()
        for z in (.6, -.6, -1.8): x = lerp(3.0, 3.05, (1.4-z)/4.35); y = lerp(1.72, 2.05, (1.4-z)/4.35)-.12; b.box(.06, .22, .42, q*(x+.0), y, z, .02, 'grey'); b.cube(.02, .12, .13, q*(x+.035), y, z+.09, 'black'); b.cube(.02, .12, .13, q*(x+.035), y, z-.09, 'black')
        b.box(.1, .2, .5, q*3.06, .3, -1.3, .04, 'grey'); rivets_(b, (q*3.03, .35, 1.6), (q*3.07, .35, -2.9), 22, 'x' if q > 0 else '-x', .018); rivets_(b, (q*3.03, 1.5, 1.35), (q*3.07, 1.82, -2.9), 22, 'x' if q > 0 else '-x', .018)
        b.push(T(q*1.0, .4, RE) @ RY(pi)); b.door(0, 0, 0, 'z+', .66, 1.4); b.pop()
    F = lambda x, y, d=0.0: (x, y+.387*d, zf(y)+.922*d); xi = .94-hw
    quad = lambda P_, m='grey': b.add(P_, [(0, 1, 2), (0, 2, 3)], m); quad([F(-xi, .1), F(xi, .1), F(xi, 2.5), F(-xi, 2.5)]); quad([(-xi, 2.5, ZT), (xi, 2.5, ZT), (xi, yr(ZS), ZS), (-xi, yr(ZS), ZS)])
    b.add([(-2.265, yr(ZS), ZS), (2.265, yr(ZS), ZS), R[2], R[3], (-R[3][0], *R[3][1:]), (-R[2][0], *R[2][1:])], [(0, 1, 2), (0, 2, 5), (5, 2, 3), (5, 3, 4)], 'grey'); b.add([(-2.05, .1, RE), (2.05, .1, RE), (2.05, 2.1, RE), (-2.05, 2.1, RE)], [(0, 1, 2), (0, 2, 3)], 'grey'); b.add([(-2.05, 2.1, RE), (2.05, 2.1, RE), R[3], (-R[3][0], *R[3][1:])], [(0, 1, 2), (0, 2, 3)], 'grey')
    for x in GX:
        u, v = x-hw, x+hw; y0 = .72; quad([F(u, .1), F(v, .1), F(v, y0), F(u, y0)])
        for e, f_ in ((u, 1), (v, -1)): b.add([(e, yr(ZS), ZS), (e, yr(ZS+.45), ZS+.45), (e+f_*.3, yr(ZS), ZS)], [(0, 1, 2)], 'grey'); b.add([(e, y0, zf(y0)), (e, 2.5, ZT), (e, yr(ZS), ZS), (e, y0, .1)], [(0, 1, 2), (0, 2, 3)], 'dark')
        quad([(u, y0, .1), (v, y0, .1), (v, yr(ZS), ZS), (u, yr(ZS), ZS)], 'black'); quad([(u, y0, zf(y0)), (v, y0, zf(y0)), (v, y0, .1), (u, y0, .1)], 'dark')
        ln = [F(u, y0, .01), F(u, 2.5, .01), (u, yr(ZS+.45)+.01, ZS+.45), (u+.3, yr(ZS)+.01, ZS), (v-.3, yr(ZS)+.01, ZS), (v, yr(ZS+.45)+.01, ZS+.45), F(v, 2.5, .01), F(v, y0, .01)]; b.tube(ln, .035, 5, 'grey')
        for y in (.95, 1.45, 1.95, 2.35): [b.push(T(*F(e, y, .05))) or b.box(.07, .16, .12, 0, 0, 0, .02, 'grey') or b.pop() for e in ()]
        # the cover let into the roof behind it: a rounded plate, its strap, two curved horns
        o = [(.3, .72), (.34, .3), (.3, -.75)]; n = [(x+.34*math.sin(t), .35+.45*math.cos(t)) for t in [lerp(-pi/2, pi/2, i/10) for i in range(11)]]; T_ = [(x-.34, -.8)]+n+[(x+.34, -.8)]; b.tube([(p_, yr(z)+.005, z) for p_, z in T_], .032, 5, 'grey'); b.beam((x-.34, yr(-.25), -.25), (x+.34, yr(-.25), -.25), .05, .12, 'grey')
        for q in (-1, 1): b.tube([(x+q*.34, yr(-.8)+.005, -.8), (x+q*.34, yr(-1.45)+.005, -1.45), (x+q*.2, yr(-1.45)+.005, -1.45), (x+q*.17, yr(-1.1)+.005, -1.1), (x, yr(-.9)+.005, -.9)], .03, 5, 'grey')
    z = -2.95; y = yr(z); ra = 3.1 if rf == 1 else 4.15
    if rf:
        b.lathe([(.86, -.06), (.86, .1), (.78, .14), (.74, .62), (.8, .66), (.82, .74), (.7, .96), (.4, 1.08), (0, 1.12)], 0, y, z, 'y', 36, 'grey'); b.bolts(20, .82, 0, y+.1, z, r=.02); yc = y+.5
        for q in (-1, 1):
            X = 'x' if q > 0 else '-x'; b.lathe([(.27, .6), (.27, 1.35), (.36, 1.37), (.36, 1.5), (.3, 1.52), (.3, 2.0), (.38, 2.02), (.38, 2.16), (.34, 2.2), (.34, ra-.1), (.28, ra), (0, ra)], 0, yc, z, X, 24, 'grey'); b.box(.44, .34, .24, q*(ra-.5), yc-.02, z+.36, .04, 'grey'); b.cube(.28, .2, .02, q*(ra-.5), yc-.02, z+.49, 'glass'); b.box(.1, .36, .5, q*(ra-.26), yc, z+.3, .03, 'grey')
            for t in (-1.0, 1.0): b.beam((q*1.42, yc+.33*math.sin(t), z+.33*math.cos(t)), (q*2.1, yc+.35*math.sin(t), z+.35*math.cos(t)), .05, .05, 'grey')
            b.push(T(q*.56, y+.38, z+.5) @ RY(q*.8)); b.box(.3, .46, .14, 0, 0, .06, .03, 'grey'); b.cube(.16, .22, .02, 0, .04, .14, 'glass'); b.pop()
    else: b.lathe([(.42, -.05), (.42, .16), (.34, .24), (0, .28)], 0, y, z, 'y', 24, 'grey')
    for x in GX:
        g.lathe([(0, .5), (.34, .5), (.34, 1.35), (.32, 1.4), (.32, 2.4)], x, ty, tz, 'z', 28, 'canvas'); g.lathe([(.33, 1.75), (.335, 1.75), (.335, 2.55), (.3, 2.68), (.22, 3.5), (.2, 4.4), (.18, 5.6), (.15, 7.2), (.15, 7.3), (.18, 7.5), (.18, 7.66), (.17, 7.7), (.107, 7.7), (.1015, 7.55), (.1015, 7.0), (0, 7.0)], x, ty, tz, 'z', 28, 'grey')
        V = [(x+e*(hw-.03), ty+.8*math.sin(t), tz+.8*math.cos(t)) for t in [lerp(-1.0, 1.25, i/14) for i in range(15)] for e in (-1, 1)]; g.add(V, [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(14)], 'grey')
    return ty, tz


def house203r(b, g): return house203(b, g, 1)
def house203l(b, g): return house203(b, g, 2)
