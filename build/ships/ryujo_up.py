"""The Ryujo (Remodeled): everything over her hull, traced off the owner's five pictures of her, each picture's camera worked out and her
places read through it: the long shut house of her hangars, her bridge under the lip of her flight deck with its platforms, directors and
lattice masts, the six tubs of her 12.7 cm on great trunks, her boats and galleries, the flaps and nets of her deck's after end. Her
starboard side isn't in the pictures: it is her port side's mirror, but for her two funnels. Clean plating, no more on it than the pictures have.

Metres: x to port, z ahead of her middle, y over her waterline."""
import os, re
from ijn import *
from hullform import FT
from ryujo_hull import L, STATIONS, STERN, F0, T0
from parts import rudder
from keels import keels
import ijn as jn
from usn_battleship import side
from decks import *

K_ = Deck(L, None); MD, ME = K_.MD, K_.ME
fr = lambda z: F0-z; hf = lambda v: (v+T0)/FT; ZB = L.zb; MY = L.main_y; FY = L.upper_y; HL = L.half
def _lift(name, *fns, **new):
    t = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), name+'.py')).read()
    for f in fns:
        m = re.search(r'^def '+f+r'\(.*?(?=^\S|\Z)', t, re.S | re.M); s = m.group(0)
        for a, b in new.get(f, ()): assert a in s, (f, a); s = s.replace(a, b)
        exec(compile(s, name+'.py: '+f, 'exec'), globals())
_lift('bearn', 'on', 'run_'); _lift('nagato', 'one_anchor'); _lift('ryujo', 'duct', 'smooth')
def tube(p, q, r, n=6, mat='grey', **k): p.tube(q, r, n, mat, **k)
def rail_(p, q, y, sg=1, every=1.7, h=1.0): lines_on(p, side(q, sg), y, every=every, h=h)

# ---- her flight deck ------------------------------------------------------------------------------------------------------------------------
FD = 15.7; ZF, ZA = 68.2, -83.5; U = FD-.45
E_ = table([(-83.5, 11.1), (-76, 11.6), (-46, 11.75), (33, 11.6), (35, 10.3), (44, 9.1), (57, 8.55), (62.5, 8.6), (64.3, 8.2), (65.6, 7.25), (66.8, 5.8), (67.6, 4.4), (68.2, 3.0)])
LIFTS = [(7.7, 18.5, 30.5), (4.0, -69.6, -58.8)]
KN = [-76, -46, 33, 35, 44, 57, 64.3, 65.6, 66.8, 67.6]
def flight_deck(out):
    D_ = P('Flight_Deck'); D_.solid = True; out.append(D_); Q = P('Deck_Under'); out.append(Q)
    def plate(p, y, mat, ins, grow, up):
        fs = sorted({ZA, ZF, *KN}|set(run_(ZA, ZF, 4.0))|{v for _, a, b in LIFTS for v in (a-grow, b+grow)})
        for a, b in zip(fs, fs[1:]):
            if b-a < 1e-6: continue
            c = (a+b)/2; hole = next((h for h, u, v in LIFTS if u-grow < c < v+grow), None)
            for lo, hi in ((-1, 1),) if hole is None else ((-1, 'a'), ('b', 1)):
                X = lambda k, z: k*(E_(z)-ins) if k in (-1, 1) else -(hole+grow) if k == 'a' else hole+grow
                p.add([(X(lo, a), y, a), (X(hi, a), y, a), (X(hi, b), y, b), (X(lo, b), y, b)], [(0, 3, 2, 1) if up else (0, 1, 2, 3)], mat)
    plate(D_, FD, 'deck', 0, 0, True); plate(Q, U, 'grey', .1, .5, False)
    F = P('Deck_Edges'); out.append(F); zs = sorted({ZA, ZF, *KN}|set(run_(ZA, ZF, 4.0))); zs = [z for i, z in enumerate(zs) if not i or z-zs[i-1] > .05]
    o = [(E_(z), z) for z in zs]; o = o+[(-x, z) for x, z in o[::-1]]; q = o[::-1]
    F.wall(o, U, FD-.004, .06, 'grey'); tube(F, [(x, FD-.05, z) for x, z in o], .05, 6); tube(F, [(x, U, z) for x, z in o], .05, 6)
    for sg in (1, -1):                                                                # the lamps that stand along her deck's edge
        for z in (62.6, 50.2, 38.4, 12, -4, -24, -47, -57, -68, -76): x = sg*(E_(z)+.16); F.box(.5, .1, .5, x, FD-.14, z, .02, 'grey'); F.lathe([(.17, 0), (.17, .22), (.11, .32), (0, .34)], x, FD-.09, z, 'y', 14, 'canvas')
    # her after end: the striped slope abaft the deck, the striped flaps either side, the nets
    R = P('Round_Down'); R.crease = 30; out.append(R); y0, y1 = FD-.02, FD-.16; z0, z1 = ZA, -88.4; n = 40
    for i in range(n):
        u0, u1 = lerp(-1, 1, i/n), lerp(-1, 1, (i+1)/n); R.add([(u0*11.1, y0, z0), (u1*11.1, y0, z0), (u1*8.3, y1, z1), (u0*8.3, y1, z1)], [(0, 1, 2, 3)], 'red' if i % 3 == 0 else 'white')
    R.add([(-11.1, y0-.42, z0), (11.1, y0-.42, z0), (8.3, y1-.42, z1), (-8.3, y1-.42, z1)], [(0, 3, 2, 1)], 'grey')
    b = [(11.1, y0, z0), (8.3, y1, z1), (-8.3, y1, z1), (-11.1, y0, z0)]
    for (ax, ay, az), (bx, by, bz) in zip(b, b[1:]): R.add([(ax, ay, az), (bx, by, bz), (bx, by-.42, bz), (ax, ay-.42, az)], [(0, 1, 2, 3)], 'grey')
    tube(R, b, .05, 6); N = P('Nets'); out.append(N)
    def net(a, c, d, e, nx, ny):
        f = lambda s, t: tuple(lerp(lerp(a[i], c[i], s), lerp(e[i], d[i], s), t)-(.16*math.sin(pi*t) if i == 1 else 0) for i in range(3))
        for s in range(nx+1): N.tube([f(s/nx, t/3) for t in range(4)], .03 if s in (0, nx) else .018, 4, 'grey' if s in (0, nx) else 'rail')
        for t in range(ny+1): N.tube([f(s/4, t/ny) for s in range(5)], .018, 3, 'rail')
        N.rod(d, e, .03, 5, 'grey')
    net((-8.2, y1-.2, z1), (8.2, y1-.2, z1), (8.2, y1-.1, -89.7), (-8.2, y1-.1, -89.7), 34, 5)
    for sg in (1, -1):
        net((sg*9.6, y1-.3, -86.2), (sg*8.5, y1-.3, z1), (sg*9.9, y1-.2, -89.4), (sg*11.2, y1-.2, -87.0), 8, 5)
        x0, x1, za, zf, n = 11.15, 17.5, -83.4, -79.7, 13; yf = lambda x: FD-.06-(x-x0)*.06
        for i in range(n):
            a, c = lerp(x0, x1, i/n), lerp(x0, x1, (i+1)/n); V = [(sg*a, yf(a), zf), (sg*c, yf(c), zf), (sg*c, yf(c), za), (sg*a, yf(a), za)]; R.add(V, [(0, 1, 2, 3)[::1 if sg > 0 else -1]], 'red' if i % 2 == 0 else 'white')
        V = [(sg*x, yf(x)-d, z) for d in (.01, .4) for x, z in ((x0, zf), (x1, zf), (x1, za), (x0, za))]; R.add(V, [f[::1 if sg > 0 else -1] for f in ((4, 7, 6, 5), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3))], 'grey')
        for z in (-80.5, -82.6): R.front([(sg*x0, FD-.5), (sg*16.4, yf(16.4)-.4), (sg*x0, FD-1.9)][::sg], .07, z, mat='grey')
        for z0_, z1_, x_ in ((-71, -66, 1.9),) if sg > 0 else ((-28, -9.6, 1.7), (-45.6, -33.6, 1.7)): m = round(abs(z1_-z0_)*1.3); net((sg*E_(z0_), U-.1, z0_), (sg*E_(z1_), U-.1, z1_), (sg*(E_(z1_)+x_), U+(.1 if sg > 0 else 2.0), z1_), (sg*(E_(z0_)+x_), U+(.1 if sg > 0 else 2.0), z0_), m, 5)


# ---- the long house of her hangars ------------------------------------------------------------------------------------------------------------
XT = table([(-64.1, 6.2), (-60, 6.9), (-50, 7.7), (-40, 8.7), (30, 8.9), (45, 8.6), (54, 7.9), (62.4, 7.1)]); XB = table([(-64.1, 5.9), (-50, 7.2), (-40, 7.7), (30, 7.9), (45, 7.7), (54, 7.3), (62.4, 7.1)])
def XW(z, v):
    t = max(0, min(1, (v-5)/7.3)); return lerp(XB(z), XT(z), t)
NOSE = [(7.1, 64.4), (6.6, 65.6), (5.4, 66.7), (3.6, 67.45), (2.0, 67.75), (.7, 67.8)]; TAIL = [(1.2, -73.6), (2.4, -73.4), (3.7, -72.9), (4.7, -71.8), (5.3, -70.0)]
def house(out):
    H = P('Hangar_House'); H.crease = 40; out.append(H); lv = [5.0, 8.65, 12.3, U+.03]; zz = [-64.1]+run_(-60, 60, 5.0)+[62.4]
    def ring(v, tail=None): h = (tail or TAIL+[(XW(-64.1, v), -64.1)])+[(XW(z, v), z) for z in zz[1:]]+NOSE; return [(x, (MY(z)-.15 if v == 5.0 and z < ZB else v), z) for x, z in h+[(-x, z) for x, z in h[::-1]]]
    low = [(1.0, -72.6), (2.2, -72.4), (3.0, -71.8), (3.0, -66.0), (3.0, -62.4), (4.4, -62.2), (5.4, -61.8)]; G_ = [[ring(v, low) for v in (5.0, 9.1)], [ring(v) for v in (9.1, 12.3)]]
    for R in G_[:1]: n = len(R[0]); H.add([q for r in R for q in r], [(j, n+j, n+(j+1) % n, (j+1) % n) for j in range(n)], 'grey')
    deck_plate(H, [(a, c) for a, b, c in ring(9.1) if c < -61], 9.12, .1, 'grey'); R = G_[1]; n = len(R[0])
    up = [(a if z < 52 else min(a, lerp(a, 5.7, min(1, (z-52)/5))), v, z) for a, v, z in ring(12.3)]; up = TAIL+[(XW(z, 12.3) if z < 52 else 5.8, z) for z in run_(-64.1, 51.9, 5.0)+[52.1, 60, 66.3]]+[(5.0, 66.4), (5.0, 66.87), (3.6, 67.45), (2.0, 67.75), (.7, 67.8)]; up = up+[(-x, z) for x, z in up[::-1]]
    H.prism(up, 12.28, U+.03, 'grey', top=False, bottom=False); deck_plate(H, [(a, c) for a, b, c in ring(12.3) if c > 51.5], 12.34, .1)
    H.add([q for r in R for q in r], [(i*n+j, (i+1)*n+j, (i+1)*n+(j+1) % n, i*n+(j+1) % n) for i in range(len(R)-1) for j in range(n)], 'grey')
    S = P('Wall_Lines'); S.port_seg = 12; out.append(S); w = lambda sg, z, v: on(sg, z, v, XW)
    at = lambda sg, z: any(abs(z-b) < 2.6 for _, b in HAG[sg])
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'
        for z in run_(-60, 61, 2.35):
            for v, k in ((6.95, 1), (9.3, 2), (13.95, 3)):
                if v < 9.2 and at(sg, z) or v > 9.5 and -52 < z < 48 or (round(z*k) % 7) == 0: continue
                S.push(w(sg, z+k*.3, v)); S.port(0, 0, 0, 'z+', .17); S.pop()
        for z in (58.6, 36, 21.5, 0, -8, -21, -32, -41, -56):
            if not at(sg, z): S.push(w(sg, z, MY(z)+.1)); S.door(0, 0, 0, 'z+', .74, 1.65); S.pop()
        for z in (40.8, -43.6): [S.tube([(sg*(XW(z, v)+a), v, z+b) for a, b in ((0, -.2), (.13, -.2), (.13, .2), (0, .2))], .016, 4, 'rail') for v in run_(6, 11, .34)]
    for a in (.35, .62, .9): x = 5.9*math.sin(a*1.3); S.port(x, 9.3, {.35: 69.55, .62: 69.25, .9: 68.65}[a]+.02, 'z+', .17) if False else None


# ---- her bridge, under the lip of her flight deck ------------------------------------------------------------------------------------------------
def post(p, x, y0, y1, z, r=.09): p.lathe([(r, 0), (r, y1-y0)], x, y0, z, 'y', 10, 'grey')
def plat(p, o, y, th=.12, sg=1, mat='deck'):
    a = sum(u[0]*v[1]-v[0]*u[1] for u, v in zip(o, o[1:]+o[:1])); deck_plate(p, side(o if a < 0 else o[::-1], sg), y, th, mat)
def dtower(p, x, y0, y1, z, r=1.16):
    "a director: a drum on a narrower drum, its roof cut by slots"
    p.lathe([(r*.98, y0), (r*.98, lerp(y0, y1, .52)), (r, lerp(y0, y1, .54)), (r, y1-.04), (r*.94, y1), (0, y1)], x, 0, z, 'y', 32, 'grey')
def bigdir(p, sg, x, y0, z):
    "her high-angle director: the drum, the rangefinder's arms out of it fore and aft, the slots in its roof"
    dtower(p, sg*x, y0, 15.45, z, 1.2); p.cyl(.33, 3.9, sg*x, 14.6, z, 'z', 18, .03, 'grey'); [p.cyl(.37, .3, sg*x, 14.6, z+q*1.8, 'z', 18, .02, 'grey') for q in (1, -1)]
    p.box(.5, .9, .5, sg*(x+1.0), 14.8, z, .05, 'canvas'); p.box(.7, .05, .34, sg*(x+.3), 15.47, z+.35, .01, 'dark'); p.box(.34, .05, .7, sg*(x-.5), 15.47, z-.2, .01, 'dark')
def hood(p, sg, x, y0, y1, z, r=.8):
    "a sight in its drum, the hood over it cut open outboard"
    p.lathe([(r*.8, y0), (r, y0+.5), (r, y1-.75)], sg*x, 0, z, 'y', 26, 'grey'); R = [[(sg*x+r*math.cos(a), y1-.75+t*(.75-.28*(sg*math.cos(a)+1)), z+r*math.sin(a)) for a in [2*pi*i/26 for i in range(26)]] for t in (0, 1)]; p.loft([r_[::-1] for r_ in R], 'grey', caps=True)
    p.push(T(sg*(x+r*.72), y1-.5, z) @ RZ(-sg*.5)); p.box(.1, .45, .5, 0, 0, 0, .02, 'dark'); p.pop()
def lattice(p, x, z, y0, y1, yr, top, a=.95, b=.62):
    "a lattice mast: four legs drawn in, its bracing, the ring of its crow's nest, the topmast"
    y1 = yr+.1; n = 11; f = lambda t, k: (x+(1 if k in (0, 3) else -1)*lerp(a, b, t)/2, lerp(y0, y1, t), z+(1 if k < 2 else -1)*lerp(a, b, t)/2)
    for k in range(4): p.beam(f(0, k), f(1, k), .1, .1, 'grey')
    for i in range(n):
        for k in range(4): m = (k+1) % 4; p.rod(f(i/n, k), f((i+1)/n, m), .028, 4, 'grey'); p.rod(f(i/n, m), f((i+1)/n, k), .028, 4, 'grey'); p.rod(f((i+1)/n, k), f((i+1)/n, m), .028, 4, 'grey')
    R = 1.05; c = [(x+R*math.cos(q), yr, z+R*math.sin(q)) for q in [pi/4+pi/2*i for i in range(4)]]; tube(p, c, .06, 6, closed=True)
    for i, q in enumerate(c): d = Vector(q)-Vector((x, yr, z)); p.rod(q, (x+d.x*.3, yr-2.3, z+d.z*.3), .04, 5, 'grey'); p.rod(q, (x+d.x*.1, yr+3.6, z+d.z*.1), .03, 5, 'grey')
    p.lathe([(.16, y1-.6), (.14, lerp(y1, top, .55)), (.07, top), (0, top)], x, 0, z, 'y', 12, 'grey')
def bridge(out):
    B = P('Bridge'); B.port_seg = 12; out.append(B); G = P('Bridge_Gear'); out.append(G)
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'
        # the compass bridge: its windowed front, and abaft that on either side the open wing under the deck behind canvas screens
        w_ = [(0, 67.8), (.7, 67.8), (2.0, 67.75), (3.6, 67.45), (5.0, 66.87)]; q = [(a, b+.03) for a, b in w_]; G.wall(side(q[::-1], sg), 13.95, 15.05, .03, 'dark'); [tube(B, [(sg*a, v, b+.02) for a, b in q], .05, 6) for v in (13.9, 15.08)]
        for t in run_(.0, 1, .125): k = min(3, int(t*4)); a, b = q[k], q[k+1]; f = t*4-k; B.beam((sg*lerp(a[0], b[0], f), 13.9, lerp(a[1], b[1], f)+.03), (sg*lerp(a[0], b[0], f), 15.08, lerp(a[1], b[1], f)+.03), .07, .06, 'grey')
        cv = [(5.05, 66.85), (6.55, 65.6), (7.05, 64.4)]; cv2 = [(7.07, 63.8), (7.07, 60.9)]
        for q in (cv, cv2): B.wall(side(q[::-1], sg), 12.55, 13.65, .05, 'canvas'); tube(B, [(sg*x, 13.66, z) for x, z in q], .05, 6, 'canvas')
        for x, z in ((6.9, 64.7), (7.6, 59.4), (8.0, 57.4)): post(B, sg*x, 12.36, U, z, .11)
        for z in (64.4, 62.9, 61.0, 60.0, 59.2, 58.4, 57.6, 55.8): B.port(sg*5.805, 14.2, z, X, .17)
        # the gun's tub below it, shallow, carried on a bracket
        tb = [(7.0, 62.0), (10.4, 61.9), (11.8, 61.2), (12.5, 59.9), (12.5, 56.6), (11.9, 55.5), (7.4, 55.0)]; plat(B, tb, 11.05, .14, sg); B.wall(side(tb[::-1], sg), 10.92, 12.05, .05, 'grey'); tube(B, [(sg*x, 12.06, z) for x, z in tb], .05, 6)
        for z in (59.8, 57.0): B.front([(sg*(XW(z, 10)-.05), 10.92), (sg*11.6, 10.92), (sg*(XW(z, 8)-.05), 7.7)][::sg], .09, z, mat='grey')
        # the wing platform on its lattice of beams, the house that stands on it, the mast's foot and searchlight
        pf = [(6.9, 61.9), (8.5, 60.4), (9.6, 58.0), (11.6, 56.9), (13.0, 57.1), (14.4, 55.6), (14.2, 52.2), (12.4, 50.9), (7.6, 50.9)]; plat(B, pf, 12.55, .14, sg); rail_(B, [(7.1, 61.8), (8.45, 60.3), (9.55, 57.95)], 12.55, sg); rail_(B, [(13.1, 56.95), (14.3, 55.55), (14.1, 52.3), (12.5, 51.1)], 12.55, sg)
        for z in (56.2, 53.4): B.beam((sg*(XW(z, 11)-.05), 11.3, z), (sg*13.9, 12.35, z-.3), .14, .16, 'grey'); [B.rod((sg*lerp(8.5, 13.5, t), 12.42, z-.15), (sg*lerp(8.5, 13.5, t+.13), lerp(11.3, 12.3, t+.2), z-.2), .05, 5, 'grey') for t in (0, .25, .5, .7)]
        h = [(7.0, 57.2), (9.3, 56.9), (10.7, 55.6), (10.9, 53.9), (10.9, 50.0), (7.0, 50.0)]; B.prism(side(h, sg), 12.56, 14.55, 'grey', top=False); plat(B, h, 14.62, .1, sg); rail_(B, [(9.25, 56.8), (10.62, 55.55), (10.82, 53.9), (10.82, 50.1)], 14.62, sg); B.stairs((sg*9.4, 12.56, 59.2), (sg*9.0, 14.6, 57.0), .6)
        for z in (54.9, 51.7): B.box(.06, .86, 1.25, sg*10.95, 13.55, z, .02, 'wood'); B.box(.34, .22, 1.5, sg*11.05, 14.12, z, .03, 'canvas')
        for z, w in ((53.4, 1.3), (51.3, 1.5)): B.box(.8, .9, w, sg*9.9, 15.1, z, .04, 'grey')
        G.lathe([(.48, 0), (.48, .9), (.36, 1.0), (.3, 1.15), (0, 1.15)], sg*11.9, 12.56, 57.0, 'y', 20, 'grey')
        # the chart column under the searchlight sights, and the round house of the sight on top of it
        q = [(7.2, 52.4), (12.6, 52.4), (13.0, 50.0), (12.9, 48.9), (7.2, 48.9)]; lo = [(x*.985, 9.3, z) for x, z in q]; [B.beam((sg*8.0, v, z), (sg*8.0, 9.4, z), 1.5, .22, 'grey') for z, v in ((51.9, 7.8), (50.6, 7.7), (49.3, 7.7))]; B.loft([[(sg*a, b, c) for a, b, c in r][::sg] for r in (lo, [(x, 12.5, z) for x, z in q])], 'grey', caps=True); B.port(sg*12.85, 10.4, 50.8, X, .17)
        plat(B, [(7.2, 50.9), (13.1, 50.9), (13.4, 44.0), (12.9, 42.0), (7.2, 42.0)], 12.55, .14, sg); G.lathe([(1.0, 11.4), (1.28, 12.3), (1.28, 14.1), (1.2, 14.15)], sg*12.3, 0, 48.7, 'y', 28, 'grey'); G.lathe([(1.26, 14.1), (1.1, 14.16), (0, 14.2)], sg*12.3, 0, 48.7, 'y', 28, 'grey'); G.box(.12, .9, .9, sg*13.52, 13.45, 48.5, .02, 'dark')
        bigdir(G, sg, 12.2, 12.56, 46.0); hood(G, sg, 12.5, 12.56, 15.0, 40.9, 1.05); hood(G, sg, 14.0, 11.4, 13.85, 42.5, .85); B.box(3.4, .12, 1.4, sg*14.3, 12.5, 55.7, .02, 'grey'); rail_(B, [(13.3, 44.3), (12.95, 42.9)], 12.55, sg)
        for z in (47.2, 44.2): B.front([(sg*(XW(z, 12)-.05), 12.42), (sg*12.9, 12.42), (sg*(XW(z, 11)-.05), 10.9)][::sg], .08, z, mat='grey')
        # the great box, flush with her deck's edge, that her deck broadens over
        bx = [(8.0, 40.0), (10.2, 39.2), (11.9, 38.0), (12.3, 36.0), (12.3, 29.4), (11.9, 28.8), (8.0, 28.8)]; B.prism(side(bx, sg), 12.15, U+.25, 'grey')
    # her low director before the bridge on its bracket, a side each, and the screens' chart table
    for sg in (1, -1):
        G.lathe([(.62, 11.35), (.62, 12.45), (.7, 12.5), (.7, 12.7), (.6, 13.4), (.52, 13.56), (0, 13.58)], sg*7.7, 0, 64.8, 'y', 28, 'grey'); G.cyl(.22, 2.9, sg*7.7, 13.05, 64.8, 'z', 16, .03, 'dark'); G.front([(sg*6.8, 12.0), (sg*7.7, 12.0), (sg*6.8, 10.3)][::sg], .5, 64.8, mat='grey')
    G.box(1.7, .08, 1.0, 5.9, 13.2, 64.6, .03, 'wood'); G.box(.3, .9, .3, 5.9, 12.8, 64.6, .03, 'grey')
MAST = [(13.0, 53.7, 12.6, 22.5, 21.0, 36.7), (-13.6, 36.7, 13.2, 22.5, 21.0, 28.9), (13.7, -25.9, 12.7, 22.0, 20.8, 29.0), (-14.0, -31.0, 12.7, 22.5, 21.0, 29.0)]
def masts(out):
    M_ = P('Masts'); out.append(M_); W = P('Aerials'); out.append(W)
    for x, z, y0, y1, yr, top in MAST:
        M_.box(1.7, .9, 1.7, x, y0+.4, z, .05, 'grey'); lattice(M_, x, z, y0, y1, yr, top); v = top-2.0 if top < 35 else 28.2; M_.cyl(.06, 3.6, x, v, z, 'x', 8, .01, 'grey')
        if y0 > 13 or z < 0 and x < 0: sg = -1; plat(M_, [(8.6, z+2.2), (14.9, z+1.8), (14.9, z-1.8), (8.6, z-2.2)], y0, .14, sg); [M_.front([(-8.5, y0-.12), (-14.6, y0-.12), (-8.5, y0-2.2)][::-1], .09, z+e, mat='grey') for e in (1.3, -1.3)]
    for a, b in ((0, 2), (1, 3)): p, q = MAST[a], MAST[b]; W.rod((p[0], p[5]-.4, p[1]), (q[0], q[5]-.4, q[1]), .02, 4, 'rail')
    for a, e in ((0, (3.0, FD-1.0, 68.0)), (1, (-3.0, FD-1.0, 68.0))): p = MAST[a]; W.rod((p[0], p[5]-.4, p[1]), e, .02, 4, 'rail')


# ---- her forecastle -------------------------------------------------------------------------------------------------------------------------------
def tub8(p, x, z, r, y0, y1, n=8, a0=pi/8):
    o = [(x+r*math.sin(a0+2*pi*i/n), z+r*math.cos(a0+2*pi*i/n)) for i in range(n)]; c = o+[o[0]]; deck_plate(p, o, y0, .12); p.wall(c, y0-.1, y1, .05, 'grey', closed=False); tube(p, [(a, y1, b) for a, b in o], .05, 6, closed=True)
def forecastle(out):
    F = P('Forecastle'); out.append(F); u = lambda x, z: MD(x, z)
    for z in (82.3, 74.8):
        tub8(F, 0, z, 2.25, 9.95, 11.0)
        for sx in (1, -1):
            for e in (1, -1): F.beam((sx*1.2, u(1, z)-.03, z+e*1.2), (sx*1.4, 9.85, z+e*1.45), .13, .13, 'grey')
        F.lathe([(.5, 0), (.5, 9.85-u(0, z))], 0, u(0, z), z, 'y', 20, 'grey')
    F.lathe([(.55, 8.0), (.4, 8.8), (.38, 10.3), (1.15, 10.75), (1.2, 12.3)], 0, 0, 70.7, 'y', 30, 'grey'); R = [[(1.2*math.sin(a), 12.3+t*(.35-.35*math.cos(a)), 70.7+1.2*math.cos(a)) for a in [2*pi*i/30 for i in range(30)]] for t in (0, 1)]; F.loft(R, 'grey', caps=True); [F.box(.3, .1, .62, x, 12.62, 70.75, .02, 'dark') for x in (.45, -.35)]; F.beam((0, 11.0, 67.9), (0, 11.0, 69.7), 1.0, .5, 'grey')
    for sg in (1, -1):
        o = [(2.3, 67.6)]+[(4.1-1.95*math.cos(t), 68.7+1.95*math.sin(t)) for t in [pi*i/14 for i in range(15)]]+[(6.2, 65.4)]; plat(F, o, 10.35, .14, sg); F.wall(side(o[::-1], sg), 10.22, 11.35, .05, 'grey'); tube(F, [(sg*x, 11.36, z) for x, z in o], .05, 6)
        F.lathe([(.5, 8.0), (.33, 8.7), (.33, 10.25)], sg*4.1, 0, 68.6, 'y', 20, 'grey')
        rail_(F, [(ME(z)-.12, z) for z in run_(66.9, 88.6, 1.7)], lambda x, z: MD(x, z)-.01, sg)
        # cable, capstan, bitts, chocks; her anchor
        xh, zh, xc, zc = sg*3.4, 79.8, sg*1.9, 72.2; f_ = lambda t: (lerp(xh, xc, t), lerp(zh, zc+.8, t)); F.cable([(f_(i/16)[0], u(*f_(i/16))+.1, f_(i/16)[1]) for i in range(17)], .075); F.lathe([(.5, 0), (.5, .14), (.28, .24), (.26, .02), (0, .02)], xh, u(xh, zh), zh, 'y', 22, 'grey')
        F.lathe([(.8, -.03), (.8, .08), (.55, .2), (.4, .36), (.38, .7), (.58, .95), (.58, 1.08), (0, 1.16)], xc, u(xc, zc), zc, 'y', 28, 'grey')
        for x, z in ((1.6, 86.0), (4.9, 75.8)): [F.lathe([(.18, 0), (.17, .62), (.23, .68), (.23, .76), (0, .8)], sg*x, u(x, z), z+e, 'y', 14, 'grey') for e in (.38, -.38)]; F.box(.5, .08, 1.3, sg*x, u(x, z)+.04, z, .02, 'grey')
        one_anchor(F, sg, 80.4, 6.0, 1.0)
        
        # the ledge that begins under her forecastle deck's side and runs on aft as her main deck; her accommodation ladder stowed on her side over it
        LX = table([(ZB-.02, 9.05), (64.5, 8.75), (66.34, 8.1), (68.0, 7.2), (69.5, 5.9)]); zz = run_(ZB-.02, 69.5, 1.1); c = [(HL(z, MY(z))-.3, z) for z in zz]; e = [(max(LX(z), HL(z, MY(z))+.02), z) for z in zz]; plat(F, e+c[::-1], lambda x, z: MY(z), .06, sg); n = len(zz)
        V = [(sg*x, MY(z)-.05, z) for x, z in e]+[(sg*(HL(z, 2.4)), 2.4, z) for z in zz]; [F.front([(sg*(HL(z, MY(z))-.1), MY(z)-.05), (sg*LX(z), MY(z)-.05), (sg*(HL(z, MY(z)-.9)-.1), MY(z)-.95)][::sg], .07, z, mat='grey') for z in zz[:-1:2]]; rail_(F, [(a-.1, z) for a, z in e], lambda x, z: MY(z), sg)
        for a, b, h, s_ in ((68.9, 66.9, 2.0, 1), (66.7, 62.4, 1.25, 0), (62.2, 61.0, 1.2, 1)):
            w = lambda z: max(HL(z, 6.4), XW(min(z, 62.4), 6.4))+.12; F.beam((sg*w(a), 5.75, a), (sg*w(b), 5.7, b), .1, .1, 'wood'); F.beam((sg*w(a), 5.75+h, a), (sg*w(b), 5.7+h, b), .1, .1, 'wood'); [F.beam((sg*w(z), 5.72, z), (sg*w(z), 5.72+h, z), .07, .07 if s_ else .16, 'wood') for z in run_(b, a, .22 if s_ else .42)]
    for z, r, hh in ((87.0, .2, .6), (78.4, .32, .9)): F.lathe([(r*.6, 0), (r*.6, hh*.65), (r, hh*.7), (r, hh*.9), (0, hh)], .0, u(0, z), z, 'y', 16, 'grey')
    b = u(0, 88.2); tube(F, [(0, b, 88.2), (0, b+6.9, 89.6)], .06, 8)


# ---- the tubs of her 12.7 cm on their trunks -------------------------------------------------------------------------------------------------------
HAG = {1: [(15.25, 27.0), (15.25, 5.9), (15.25, -15.7)], -1: [(15.25, 27.0), (15.25, 13.6), (15.25, -1.1)]}; HY, HR = 12.3, 3.4
def sponsons(out):
    A = P('Sponsons'); A.crease = 40; out.append(A); B = P('Sponson_Gear'); out.append(B)
    for sg in (1, -1):
        for i, (x, z) in enumerate(HAG[sg]):
            n = 30; a_ = [lerp(-pi/2-.5, pi/2+.5, k/n) for k in range(n+1)]; o = [(x+HR*math.cos(a), z+HR*math.sin(a)) for a in a_]; w = XW(z, 12)
            pl = [(w-.1, z-3.1)]+o+[(w-.1, z+3.1)]; deck_plate(A, side(pl[::-1], sg), HY, .25); q = [(w, z-3.1)]+o+[(w, z+3.1)]; q = q if sg < 0 else q[::-1]; A.wall([(sg*a, b) for a, b in q], HY-.2, 13.6, .07, 'grey'); tube(A, [(sg*a, 13.61, b) for a, b in q], .06, 6)
            # the trunk: as deep as the tub at its head, drawn in and down to her side
            yb = 3.2; rows = []
            for t in (0, .25, .5, .76, .92, 1): v = lerp(HY-.2, yb, t); h = 2.1+(.12 if t == 1 else 0); xo = lerp(16.6, HL(z, MY(z))+.55, min(1, t/.76)) if t < .9 else HL(z, v)+(.5 if t < 1 else .75); xi = (XW(z, v) if v > MY(z) else HL(z, v))-.3; rows.append([(sg*a, v, b) for a, b in ((xi, z-h), (xo-.55, z-h), (xo-.16, z-h+.16), (xo, z-h+.55), (xo, z+h-.55), (xo-.16, z+h-.16), (xo-.55, z+h), (xi, z+h))])
            m = 8; A.add([p for p in rows[-1]], [tuple(range(8))[::1 if sg > 0 else -1]], 'grey'); A.add([p for r in rows for p in r], [(j*m+k, j*m+k+1, (j+1)*m+k+1, (j+1)*m+k)[::1 if sg > 0 else -1] for j in range(5) for k in range(7)], 'grey')
            for d in (-1, 1):
                for x_ in (12.2, 14.6, 16.6): A.side([(z+d*2.08, 12.12), (z+d*3.0, 12.12), (z+d*2.08, 11.2)][::d], .08, sg*x_, mat='grey')
            for d in (-1, 1): B.push(T(sg*9.1, MY(z)+.05, z+d*2.12) @ (Matrix() if d > 0 else RY(pi))); B.door(0, 0, 0, 'z+', .8, 1.75) ; B.pop()
            B.lathe([(1.95, 0), (1.95, .04), (0, .05)], sg*x, HY, z, 'y', 40, 'grey')
SIDEBOX = [(23.0, 9.9), (2.2, -11.6), (-18.6, -28.6), (-31.6, -40.6)]
BD = 7.5                                     # her boat deck
def galleries(out):
    "what stands out under her deck's edge between the guns: the long shut boxes, her boat deck on its posts, the platforms aft"
    G = P('Galleries'); G.port_seg = 12; out.append(G); S = P('Side_Gear'); out.append(S)
    for sg in (1, -1):
        bx = SIDEBOX if sg > 0 else [(23.2, 17.3), (9.9, 2.7), (-4.6, -12.3), (-24, -27.8), (-34.2, -38.8)]
        for a, b in bx:
            y0, x = (12.3, 12.25 if sg > 0 else 13.9) if a > -15 else (12.4, 12.0); G.prism(side([(8.4, a), (x-.25, a), (x, a-.25), (x, b+.25), (x-.25, b), (8.4, b)], sg), y0, 14.45 if a > -15 else U+.02, 'grey'); X = 'x+' if sg > 0 else 'x-'
            if a-b > 5 and a > -15: G.box(1.1, .95, 2.6, sg*(x-.7), 14.9, a-2.4, .06, 'grey'); G.box(1.1, .95, 3.0, sg*(x-.7), 14.9, b+2.2, .06, 'grey') if a < 10 else None
        # the trunks and the mouths of her ventilators under them
        for a, b, x, y1 in ((3.1, .0, 10.6, 12.35), (-10.1, -12.9, 10.6, 12.35), (-18.6, -25.2, 10.2, 12.45)) if sg > 0 else ((-24.0, -27.6, 10.2, 12.45),): G.prism(side([(7.6, a), (x, a), (x, b), (7.6, b)], sg), MY(a)-.05, y1, 'grey')
        for z in (-1.9, -4.0, -7.5, -9.0) if sg > 0 else (): G.side([(z-.38, 7.5), (z+.38, 7.5), (z+.38, 12.0), (z-.38, 12.0)], 2.2, sg*9.5, mat='grey'); G.front([(9.0*sg, 11.9), (11.5*sg, 12.35), (11.5*sg, 12.0), (9.0*sg, 11.2)][::-sg], .9, z, mat='grey')
        # her boat deck, out over the walk on posts, railed
        zf, za = (23.4 if sg > 0 else 10.8), -46.6; runs = [(24.8, 8.2), (-18.2, -46.6)] if sg > 0 else [(23.4, 18.0), (10.6, 5.2), (-24.0, -46.6)]
        for a, b in runs:
            o = [(7.8, a), (11.5, a), (11.5, b)]+([(9.6, -50.0), (6.6, -53.0)] if b < -46 else [(7.8, b)]); plat(G, o, BD, .12, sg); rail_(G, [(11.4, z) for z in run_(a-.1, b+.1, 1.9)][::1]+([(9.55, -49.95), (6.7, -52.9)] if b < -46 else []), BD, sg)
            for z in run_(b+.4, a-.4, 2.6): G.beam((sg*11.3, BD-.1, z), (sg*(HL(z, MY(z))-.12), MY(z), z), .13, .13, 'grey')
        rail_(G, [(HL(z, MY(z))-.1, z) for z in run_(-86.6, ZB-1, 2.0) if not any(abs(z-c) < 2.1 for _, c in HAG[sg])] if False else [(HL(z, MY(z))-.1, z) for z in run_(30, ZB-1.2, 2.0)], lambda x, z: MY(z), sg)
        for a, b in ((-86.2, -19 if sg > 0 else -24),)+(((-12.4, 3.8), (8.8, 24.9)) if sg > 0 else ((-22, -.9), (4, 12), (16.8, 24.9))): rail_(G, [(HL(z, MY(z))-.1, z) for z in run_(a, b, 2.0)], lambda x, z: MY(z), sg)
        # the brackets cut with holes, out over the boats
        for z, k in [(-30.3, 1), (-41.4, 1)]+([(23.1, 0), (16.6, 0), (10.8, 0)] if sg > 0 else [(20.3, 0), (6.4, 0)]):
            y = 14.9 if k else 12.28; w = XW(z, 11)-.05; S.front([(sg*w, y), (sg*(11.0+1.2*(1-k)), y-.35*k), (sg*(15.1+1.6*(1-k)), y-1.7+.9*(1-k)), (sg*(15.1+1.6*(1-k)), y-2.0+.9*(1-k)), (sg*w, y-3.1+1.2*(1-k))][::sg], .16, z, mat='grey')
            for t, r_ in ((.14, .34), (.32, .28), (.48, .2), (.62, .14)): S.lathe([(r_, -.1), (r_, .1), (0, .1)], sg*lerp(w, 15.1, t), y-lerp(1.3 if k else .8, 1.75 if k else .95, t/.62), z, 'z', 14, 'dark')
            v = y-2.0+.9*(1-k); S.rod((sg*(14.9+1.6*(1-k)), v, z), (sg*(14.9+1.6*(1-k)), v-.9, z), .03, 5, 'rail'); S.box(.2, .34, .2, sg*(14.9+1.6*(1-k)), v-1.0, z, .02, 'dark')
        # the mast's platform; the long platform aft with its rail
        if sg > 0: plat(G, [(8.6, -23.5), (15.6, -23.5), (15.6, -28.7), (8.6, -28.7)], 12.65, .14, sg); rail_(G, [(8.8, -23.6), (15.5, -23.6), (15.5, -28.6), (8.8, -28.6)], 12.65, sg); [G.front([(8.6, 12.5), (14.7, 12.5), (8.6, 10.4)], .09, z, mat='grey') for z in (-24.3, -27.6)]
        plat(G, [(7.4, -42.4), (10.9, -42.4), (11.3, -51.7), (9.5, -53.0), (7.0, -53.0)], 10.45, .14, sg); rail_(G, [(8.6, -42.5), (10.8, -42.5), (11.2, -51.6)], 10.45, sg)
        # the gratings she hangs out over her side
        z = -47.8; q = [(HL(z, 4.6)+.12)]; [S.beam((sg*(HL(z, 4.4)-.1), 4.75, z+e), (sg*(HL(z, 4.4)+.3), 5.1, z+e), .14, .2, 'grey') for e in (.9, -.9)]; S.push(T(sg*(HL(z, 4.4)+.42), 5.95, z) @ RY(sg*pi/2) @ Matrix.Scale(1.95, 4)); o = [(1.25*math.cos(t), .95*math.sin(t)) for t in [2*pi*i/28 for i in range(28)]]; S.lathe([(.95, -.12), (.95, .12)], 0, 0, 0, 'z', 30, 'grey'); S.lathe([(.95, .1), (0, .1)], 0, 0, 0, 'z', 30, 'dark'); [S.beam((-(.9*.9-k*k)**.5, k, .12), ((.9*.9-k*k)**.5, k, .12), .05, .05, 'grey') for k in run_(-.75, .75, .25)]; [S.beam((k, -(.9*.9-k*k)**.5, .13), (k, (.9*.9-k*k)**.5, .13), .05, .05, 'grey') for k in run_(-.75, .75, .25)]; S.pop()
    return out


# ---- her after guns, the legs of her deck, her quarterdeck ------------------------------------------------------------------------------------------
AZ = {1: (-55.6, -65.9), -1: (-51.2, -65.6)}
TUBS = [((10.1, 15.2), (-52.1, -58.1)), ((9.6, 15.1), (-62.9, -68.7))]
def aft(out):
    A = P('After_Tubs'); out.append(A); F = P('After_Deck'); out.append(F)
    for z in run_(-88.0, -74.6, 1.62):                                                                      # the deep beams under her deck where it stands clear, cut with holes
        w = E_(max(z, -83.5))*min(1, 1-.0*z)-(0 if z > -83.5 else (-83.5-z)*.75)-.35; F.box(2*w, .95, .09, 0, U-.47, z, .01, 'grey')
        for k in range(int(w/.95)):
            for q in (1, -1): F.lathe([(.27, -.06), (.27, .06), (0, .06)], q*(.55+k*.95), U-.5, z, 'z', 12, 'dark'); F.add([(q*(.55+k*.95)+.27*math.cos(a), U-.5+.27*math.sin(a), z-.06) for a in [2*pi*i/12 for i in range(12)]], [tuple(range(12))[::-1]], 'dark')
    for x in (-7.2, -3.6, 0, 3.6, 7.2): F.beam((x, U-.3, -74.0), (x, U-.3, -87.6 if abs(x) < 5 else -84.5), .1, .6, 'grey')
    for sg in (1, -1):
        def tub(o, y, top, foot):
            plat(A, o, y, .2, sg); A.wall(side(o[::-1], sg), y-.2, top, .06, 'grey'); tube(A, [(sg*a, top+.01, b) for a, b in o], .05, 6)
            z = sum(b for _, b in o)/len(o)
            if foot < 9:                                                                                   # a broad leg drawn in to her deck's edge, a trunk beside it
                A.loft([[(sg*(x+a*d), y_, z-.3+b*w) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))][::-sg] for x, y_, w, d in ((7.9, 7.4, .75, .3), (12.2, y-.19, 1.5, .5))], 'grey', caps=True); A.prism(side([(6.6, z-1.1), (9.4, z-1.1), (9.4, z-3.3), (6.6, z-3.3)], sg), 7.7, y-.15, 'grey')
            for e in (-1.5, 1.5) if foot > 9 else ():
                A.front([(sg*(XW(z, 12)-.1), y-.18), (sg*(max(a for a, _ in o)-1.1), y-.18), (sg*(XW(z, 10)-.1), foot)][::sg], .14, z+e, mat='grey'); [A.lathe([(r, -.09), (r, .09), (0, .09)], sg*q, y-v, z+e, 'z', 14, 'dark') for q, v, r in ((8.9, 1.15, .3), (10.2, .9, .24), (11.5, .6, .17))]
        c_ = lambda x, z, r: [(x+r*math.cos(t), z+r*math.sin(t)) for t in [lerp(pi/2+.35, -pi/2-.35, i/18) for i in range(19)]]
        tz = AZ[sg]; tub([(8.6, tz[0]+2.9)]+c_(13.0, tz[0], 2.75)+[(8.6, tz[0]-3.1)], 13.75, 14.85, 8.4); tub([(7.6, tz[1]+2.9)]+c_(13.05, tz[1], 2.7)+[(7.2, tz[1]-2.2)], 13.35, 14.35, 9.7)
        tub([(8.0, -57.9)]+c_(10.3, -60.4, 1.9)+[(8.0, -63.0)], 13.55, 14.5, 11.6); hood(A, sg, 13.1, 12.4, 15.5, -60.3, .8); A.front([(sg*7.5, 12.8), (sg*13.3, 12.8), (sg*13.3, 12.3), (sg*7.5, 10.4)][::sg], .5, -60.3, mat='grey')
        # the run of low tubs at her deck's edge, one plate waved round both guns
        o = [(7.0, -71.3), (10.6, -71.5), (11.9, -72.4), (12.3, -73.6), (11.5, -75.0), (11.4, -77.2), (12.2, -78.4), (12.3, -79.6), (11.2, -80.6), (7.0, -80.8)]; plat(A, o, 13.55, .18, sg); A.wall(side(o[::-1], sg), 13.37, 14.55, .06, 'grey'); tube(A, [(sg*a, 14.56, b) for a, b in o], .05, 6)
        o = [(7.0, -83.0), (11.2, -83.0), (11.4, -84.4), (10.4, -85.5), (7.0, -85.7)]; plat(A, o, 13.55, .18, sg); A.wall(side(o[::-1], sg), 13.37, 14.55, .06, 'grey'); [post(A, sg*x, 7.6, 13.4, z, .1) for x, z in ((8.6, -83.6), (9.2, -85.0))]
        A.lathe([(.28, 0), (.28, .8), (.55, 1.0), (.6, 1.45), (0, 1.5)], sg*11.5, 13.55, -77.4, 'y', 16, 'grey')
        # the great flat legs that carry her deck aft: a pair under the hangars' after end, a pair right aft
        for x0, x1, w, z0, z1, d in ((7.9, 7.6, .55, -68.8, -68.8, 1.15), (7.4, 4.9, .5, -81.6, -82.6, .95)):
            R = [[(sg*x+a*w/2, y, z+b*h) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for x, y, z, h in ((x1, MY(z1)-.05, z1, d*1.5), (x1+(x0-x1)*.1, MY(z1)+1.1, z1, d), (x0, U+.02, z0, d))]; F.loft([r[::-1] for r in R], 'grey', caps=True)
        F.beam((sg*4.3, 12.2, -73.8), (sg*5.4, U, -78.2), .35, .5, 'grey'); F.beam((sg*6.7, 12.8, -82.5), (sg*6.7, U, -87.6), .3, .35, 'grey')
        rail_(F, [(ME(z)-.12, z) for z in run_(-89.3, -86.6, .9)], lambda x, z: MD(x, z), sg, every=1.2)
        # the drum of her round stern stowage, bitts, reels
        x, z = 4.9, -87.5; F.cyl(.42, 1.5, sg*6.0, MY(-72)+.75, -72.6, 'x', 18, .02, 'canvas'); F.cyl(.42, 1.5, sg*4.9, MY(-79)+.75, -79.4, 'x', 18, .02, 'canvas')
        [F.beam((sg*(6.0 if z > -75 else 4.9)+q*.85, MY(z), z), (sg*(6.0 if z > -75 else 4.9)+q*.85, MY(z)+.8, z), .08, .3, 'grey') for z in (-72.6, -79.4) for q in (-1, 1)]
        for z in (-77.4, -87.0): x = ME(z)-.7; [F.lathe([(.16, 0), (.15, .56), (.21, .62), (.21, .7), (0, .74)], sg*x, MD(x, z), z+e, 'y', 14, 'grey') for e in (.34, -.34)]; F.box(.45, .08, 1.2, sg*x, MD(x, z)+.04, z, .02, 'grey')
    # the stage over her quarterdeck: its rounded plate on a pierced arch
    w = lambda z: lerp(4.9, 3.4, min(1, max(0, (-83.0-z)/5.2))); o = [(w(z), z) for z in run_(-81.6, -88.2, 1.1)] if False else [(4.6, -81.4), (4.5, -84.0), (4.2, -86.4), (3.3, -88.2), (1.9, -88.9)]; f = o+[(-x, z) for x, z in o[::-1]]; deck_plate(F, f, 7.85, .16); F.wall(f[::-1], 7.3, 7.72, .09, 'grey'); rail_(F, f[::-1], 7.85)
    for x, z in ((4.35, -84.9), (3.3, -87.9)):
        for q in (1, -1): F.beam((q*x, MD(x, z)-.02, z), (q*x, 7.72, z), .16, .36, 'grey')
    F.cyl(.5, .9, 2.2, 8.6, -85.2, 'x', 22, .04, 'canvas'); F.beam((2.2, 7.85, -85.2), (2.2, 8.6, -85.2), .5, .1, 'grey')
    for i in range(6): F.beam((-1.3+.28*i, 8.3, -87.9), (-1.3+.28*i, 8.3, -82.6), .24, .5, 'wood')
    tube(F, [(0, 4.3, -88.8), (0, 14.1, -89.7)], .075, 8); [F.rod((q*.9, 7.85, -88.6), (0, 9.4, -89.3), .04, 5, 'grey') for q in (1, -1)]; F.box(2.6, .1, 1.5, 0, 4.9, -90.3, .02, 'grey') if False else None
    K_.gear(F, (), (), (), nets=(), rafts=()) if False else None


# ---- her boats -----------------------------------------------------------------------------------------------------------------------------------
def cabin(p, x, y, z, l, b, h=1.15, mat='grey'):
    "a boat's long cabin: round-ended, its top rounded over, small square lights along it"
    R = []
    for t, k in ((0, 1), (.55, .99), (.82, .9), (.96, .7), (1, .45)): w, q = b/2*k, l/2-.25*(1-k); R.append([(x+w*math.copysign(abs(math.cos(a))**.5, math.cos(a)), y+h*t, z+q*math.copysign(abs(math.sin(a))**.35, math.sin(a))) for a in [2*pi*(i+.5)/24 for i in range(24)]])
    p.loft([r[::-1] for r in R], mat, caps=True)
    for s in (1, -1): [p.box(.05, .26, .38, x+s*b/2*.985, y+h*.42, z+e, .01, 'dark') for e in run_(-l*.36, l*.36, 1.25)]
def boat(p, x, y, z, l, b, h, cab=None, deck='grey', yaw=0.0):
    "a round-bilged power boat: stem raked, transom aft"
    p.push(T(x, y, z) @ RY(yaw)); n = 15; R = []
    for i in range(n+1):
        t = i/n; q = lerp(-l/2, l/2, t); w = b/2*(1-max(0, (t-.55)/.45)**2.2)*(lerp(.78, 1, min(1, t/.35))); k = h*(max(0, (t-.8)/.2)**2)*.55; top = h+.22*t*t*h; w = max(w, .03)
        R.append([(w*c, k+(top-k)*v, q) for c, v in ((1, 1), (.99, .72), (.9, .42), (.6, .14), (.05, 0), (-.05, 0), (-.6, .14), (-.9, .42), (-.99, .72), (-1, 1))])
    p.loft(R, 'grey', caps=True); d = [(r[0][0]*.97, r[0][1]-.05, r[0][2]) for r in R]; V = d+[(-a, b_, c) for a, b_, c in d]; m = n+1; p.add(V, [(i, m+i, m+i+1, i+1) for i in range(n)], deck); tube(p, [r[0] for r in R]+[r[-1] for r in R[::-1]], .05, 6)
    if cab: cabin(p, 0, h, cab[0], cab[1], b*.78, cab[2], 'canvas')
    p.pop(); [p.beam((x-b*.36, y-.45, z+e), (x+b*.36, y-.45, z+e), .2, .3, 'wood') for e in (-l*.27, l*.27)]; [p.beam((x+s*b*.3, y-.6, z+e), (x+s*b*.3, y+.25, z+e), .14, .18, 'wood') for e in (-l*.27, l*.27) for s in (1, -1)]
def boats(out):
    B = P('Boats'); B.crease = 40; out.append(B)
    for sg in (1, -1):
        for z in (-30.3, -42.1): boat(B, sg*10.3, 8.1, z, 11.2, 2.7, 1.1, (.2, 8.3, 1.0))
        boat(B, sg*8.0, MY(-58)+.6, -59.0, 11.0, 2.9, 1.25, (-2.6, 4.0, 1.0), 'wood', sg*-.06); B.box(1.5, 1.3, 1.6, sg*8.05, MY(-58)+2.5, -57.6, .06, 'grey')
        for z, l in (((20.0, 8.9), (11.9, 6.6)) if sg > 0 else ((20.0, 6.0), (6.3, 6.0))): boat(B, sg*10.0, 8.1, z, l, 2.0, .9, None, 'wood')


# ---- her two funnels, out of her starboard side, bent aft and down -----------------------------------------------------------------------------------
FUN = [dict(p0=(8.0, 10.5, -7.35), p1=(16.35, 9.9, -12.3), a=3.45, b=1.85), dict(p0=(8.0, 10.5, -16.7), p1=(16.75, 9.9, -22.0), a=2.55, b=1.85)]
def funnel(out):
    "two broad ducts straight out of her side, slanting aft, their mouths open; a grating let into the top of each near its mouth"
    for i, f in enumerate(FUN):
        A = P(f'Funnel_{i+1}'); A.crease = 40; out.append(A); a, b = f['a'], f['b']; p0, p1 = [Vector((-x, y, z)) for x, y, z in (f['p0'], f['p1'])]; t = (p1-p0).normalized(); s_ = t.cross(Vector((0, 1, 0))).normalized(); u = s_.cross(t).normalized(); l = (p1-p0).length; n = 48
        c = lambda q, k, e: math.copysign(abs(k(q))**e, k(q)); rg = lambda d, k=1.0, j=0.0: [tuple(p0+t*d+s_*((a*k+j)*c(q, math.cos, .62))+u*((b*k+j)*c(q, math.sin, .62))) for q in [2*pi*(m+.5)/n for m in range(n)]]
        A.loft([rg(0), rg(l*.35), rg(l*.35, 1, .07), rg(l*.35+.16, 1, .07), rg(l*.35+.16), rg(l-1.1)], 'grey', caps=False); A.loft([rg(l-1.1), rg(l-1.1, 1, .05), rg(l, 1, .05), rg(l, 1, -.07), rg(l-2.2, 1, -.1)], 'black', caps=False); A.add(rg(l-2.2, 1, -.1), [tuple(range(n))[::-1]], 'black')
        G = lambda e, d, h: tuple(p0+t*d+s_*e+u*(b+h)); w = a*.72; d0, d1 = l-4.6, l-1.35                  # the grating
        for q in (((-w, d0), (w, d0)), ((w, d0), (w, d1)), ((w, d1), (-w, d1)), ((-w, d1), (-w, d0))): A.beam(G(*q[0], .04), G(*q[1], .04), .14, .14, 'grey')
        v = [G(-w, d0, .03), G(w, d0, .03), G(w, d1, .03), G(-w, d1, .03)]; A.add(v, [(0, 1, 2, 3) if (Vector(v[1])-Vector(v[0])).cross(Vector(v[2])-Vector(v[0])).y > 0 else (3, 2, 1, 0)], 'dark'); [A.beam(G(lerp(-w, w, k/16), d0, .06), G(lerp(-w, w, k/16), d1, .06), .05, .05, 'grey') for k in range(1, 16)]
        for e in (-a*.55, a*.55):                                                                          # the brackets it lies on
            m = p0+t*(l*.62)+s_*e-u*(b-.05); r = p0+t*(l*.2)+s_*e-u*(b-.05); A.beam(tuple(m), (-(HL(r.z, 5.0)-.15), 5.2, r.z), .24, .3, 'grey'); A.beam(tuple(m), tuple(r), .2, .24, 'grey')


# ---- below her waterline, and on her side ----------------------------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K)
    K_.screws(K, [(2.7/FT, fr(-54.0), hf(-3.9), 3.1/FT, fr(-77.9), hf(-3.43), [(fr(-75.9), 1.1/FT, 3.5/FT)], 6.4)])
    rudder(K, [(-5.25, -79.6), (-3.4, -78.9), (-1.7, -78.6), (-.5, -78.6)], [(-5.25, -83.2), (-3.0, -84.3), (-.5, -84.3)], .5); K.lathe([(.34, -1.4), (.34, .3)], 0, 0, -80.2, 'y', 20, 'hull')
    keels(K, L, -37, 24, -5.6, -.5, .95)
BT = table([(-64.5, .1), (-63, .7), (-60, 1.25), (-54.5, 2.0), (-46.5, 2.7), (-32, 3.35), (-19, 3.65), (10, 3.75), (28, 3.45), (38, 2.9), (44, 2.2), (47.5, 1.5), (50, .7), (51, .1)])
def bulge(p, sg):
    "the bulge built on to her side: its upper edge a long curve, its foot run into her bottom"
    zz = run_(-64.5, 51, 1.05); n = 9; V = []
    for z in zz:
        t = BT(z); e = min(1, (z+64.5)/6, (51-z)/6)**.5*.24
        for k in range(n):
            v = t+.02 if k == 0 else t-.05 if k == 1 else lerp(t-.05, -2.6, (k-1)/(n-2)); d = -.03 if k in (0, n-1) else e*min(1, (n-1-k)/3); V.append((sg*(HL(z, v)+d), v, z))
    p.add(V, [(i*n+k, i*n+k+1, (i+1)*n+k+1, (i+1)*n+k)[::-sg] for i in range(len(zz)-1) for k in range(n-1)], 'hull')
def on_side(out):
    F = P('Hull_Fittings'); F.port_seg = 12; out.append(F)
    for sg in (1, -1):
        tube(F, [(sg*(ME(z)+.01), FY(z)+.01, z) for z in run_(89.4, ZB, 1.4)], .05, 6); tube(F, [(sg*(HL(z, MY(z))+.01), MY(z)+.01, z) for z in run_(ZB-.02, -86.4, 1.6)+[-87.6, -88.6, -89.2]], .05, 6)
        for z in run_(40, 71, 2.3): F.push(on(sg, z, 2.8, HL)); F.port(0, 0, 0, 'z+', .16); F.pop()
        for z in run_(-82, 71, 3.1): F.push(on(sg, z, MY(z)-.75, HL)); F.port(0, 0, 0, 'z+', .16); F.pop()
        for z in run_(71, 84, 2.3): F.push(on(sg, z, 6.6, HL)); F.port(0, 0, 0, 'z+', .16); F.pop()
        for z in (50.7, 48.3, 43.3, 40.9, 24.4, 16.0, 8.0, -1.3, -13.2, -25.0, -32.3): tube(F, [(sg*(HL(z, v)+(.1 if v > 3.4 else .26)), v, z) for v in (MY(z)-.1, 4.2, 3.4, 2.6, 1.7)], .12, 8)
        bulge(F, sg)
        zz = run_(-70.5, 64.5, 1.35); wd = lambda z: .5*min(1, (z+70.6)/4); c = [(HL(z, MY(z))-.05, z) for z in zz]; e = [(HL(z, MY(z))+max(.03, wd(z)), z) for z in zz]      # the walk's lip out past her side, on small brackets
        plat(F, e+c[::-1], lambda x, z: MY(z)+.012, .07, sg); [F.front([(sg*(HL(z, MY(z))-.06), MY(z)-.06), (sg*(HL(z, MY(z))+wd(z)-.03), MY(z)-.06), (sg*(HL(z, MY(z)-.62)-.04), MY(z)-.68)][::sg], .05, z, mat='grey') for z in zz[2:]]


# ---- what she mounts ----------------------------------------------------------------------------------------------------------------------------------------
KINDS = {**jn.KINDS, 'h127m': jn.KINDS['h127t']}; SEATS = []
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z) in enumerate(HAG[sg]): SEATS.append(('h127m', f'High_{s}{i+1}', sg*x, HY+.05, z, sg*pi/2))
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, y, z) in enumerate(((12.9, 13.77, AZ[sg][0]), (12.95, 13.37, AZ[sg][1]), (10.7, 13.57, -73.3))): SEATS.append(('aa25t', f'Triple25_{s}{i+1}', sg*x, y, z, sg*1.57))
for i, z in enumerate((82.3, 74.8)): SEATS.append(('aa25d', f'Twin25_F{i+1}', 0, 9.97, z, 0))
for sg, s in ((1, 'P'), (-1, 'S')): SEATS.append(('aa25d', f'Twin25_{s}1', sg*10.2, 11.07, 58.9, sg*1.57))
SHEET = {'main': ['h127m'], 'piece': 'main', 'names': ['P1', 'P2', 'P3', 'S1', 'S2', 'S3'], 'aa': [
    ('aa25t', '25 mm Type 96 triple', 25, .16, 3000, 'aa', (-.175, 1.396), ['Her six Type 96 25 mm triples, three a side in the tubs along her deck aft.']),
    ('aa25d', '25 mm Type 96 twin', 25, .24, 3000, 'aa25d', (-.17, 1.4), ['Her four twins: two on her forecastle, one a side in the tub under her bridge.'])]}
VIEWS = {'port': ((210, 13, 0), (0, 6, 0), 46)}
PARTS = [underwater, on_side, house, flight_deck, bridge, masts, forecastle, sponsons, galleries, aft, boats, funnel]
def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=30); H.crease = 40; out.append(H); dk(top, lambda z: 'deck'); dk(low, lambda z: 'deck')
    for f in PARTS: f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'h127m': 34})
