"""Steel Currents: Naval Battles. KMS Admiral Hipper's upperworks, traced off the owner's pictures of her (2 Jan 2027): one lens and a camera each were
solved for five of them together off where her guns, masts, funnel and ends stand, and every place and height below was read through them. Her
superstructure deck that falls two feet from her bridge to her after house; the tall riveted wedge of her bridge with the gun pockets let into its
shoulders; the round tower with its three galleries and the drum of her director; the trunk of her uptakes that sweeps up and aft into her funnel,
its cap raked and barred; the lamps' stage in her mainmast; her after house with its boat-shaped pod, and the round after tower. Outlines run up her
port side from aft to forward. Metres: z from her middle, y from her waterline."""
from common import *
from usn_cruiser import pole, yard_on
from usn_battleship import side
from kriegsmarine import *
import random
import bismarck as bk, faceout
from kitship import turn_out
from bismarck import footband, shield, wall_at
from panzer import rangetube, window
on = MD = ME = raft = hooded = jib = nightsight = siren_ = X_ = TT = LAMPS = None                 # lent by hipper.py


def lend(m): globals().update({k: m[k] for k in ('on', 'MD', 'ME', 'raft', 'hooded', 'jib', 'nightsight', 'siren_', 'X_', 'TT', 'LAMPS')})


D2, D3, S1 = 10.0, 12.3, 14.6                                                            # the first deck, her bridge, the stage round the tower's foot
AB, FP, TB = 18.72, 22.85, 25.75                                                         # the admiral's gallery, the forward stage, the foretop
FL, MA = 16.72, 15.95                                                                    # the funnel's platform, the lamps' stage in her mainmast
E2, E3, E4 = 9.65, 12.0, 14.55                                                           # the three levels of her after house
def d1(x, z): return lerp(7.5, 8.2, max(0, min(1, (z+34)/72)))                           # her superstructure deck
def nose(w, z0, z1, n=7): return [(w*math.cos(pi/2*i/n), lerp(z0, z1, math.sin(pi/2*i/n))) for i in range(n+1)]
def both(o): return o+[(-x, z) for x, z in (o[:-1] if abs(o[-1][0]) < 1e-6 else o)[::-1]]                                # an open run, port round to starboard
def grow(o, k, zc, kz=None): return [(x*k, zc+(z-zc)*(kz or k)) for x, z in o]
def lay(o, y): return [(x, y(x, z) if callable(y) else y, z) for x, z in o]
def ease(o, r=.5):
    "an outline's corners rounded, each to the same small radius, its long sides left straight"
    q = [o[0]]
    for a, b, c in zip(o, o[1:], o[2:]):
        u, v = math.dist(a, b), math.dist(b, c); k, m = min(.45, r/max(u, 1e-6)), min(.45, r/max(v, 1e-6)); p0, p2 = tuple(lerp(x, y, k) for x, y in zip(b, a)), tuple(lerp(x, y, m) for x, y in zip(b, c))
        q += [tuple((1-t)**2*x+2*t*(1-t)*y+t*t*z for x, y, z in zip(p0, b, p2)) for t in (0, .33, .67, 1)]
    return q+[o[-1]]
def port_(p, x, y, z, a, r=.15):
    "a scuttle as her pictures show them: a dark glass in a thin rim, its deadlight's ring hung under it"
    p.rec.append(('hole', tuple(p.stack[-1] @ Vector((x, y, z))), r+.14))
    with p.at(T(x, y, z) @ RY(a)): p.lathe([(r+.035, -.02), (r+.035, .012), (r, .016), (r, .006)], ax='z', seg=20, mat='grey'); p.cyl(r+.004, .05, 0, 0, -.018, 'z', 20, 0, 'black'); p.ring(r*.9, .013, 0, -.44, .02, 'z', 18, 4, 'grey')
def fit(p, o, y0, y1, plan='', sg=(1, -1)):
    "what hangs on her walls, and nothing between: (wall, share of the way, what): s scuttle, d door, g louvre, G a wide one, h hose reel, b the boxes of her switchgear, r rungs"
    for i, t, what in plan:
        x, z, w = wallspot(o[i], o[i+1], t)
        for q in sg:
            X, W = q*x, q*w; v = y0(x, z) if callable(y0) else y0
            if what in 'sp': port_(p, X, v+1.5, z, W)
            elif what == 'o': p.rec.append(('hole', tuple(p.stack[-1] @ Vector((X, v+1.35, z))), .4)); p.push(T(X, v+1.35, z) @ RY(W)); p.plate(rrect(-.19, -.33, .19, .33, .17, 5), .03, c=.008, mat='grey'); p.plate(rrect(-.15, -.29, .15, .29, .14, 5), .012, m=T(0, 0, .032), c=0, mat='black'); p.pop()
            elif what == 'd': p.push(T(X, v+.16, z) @ RY(W)); p.door(0, 0, 0, 'z+', .72, 1.6); p.pop()
            elif what in 'gG': w_, h_ = (.62, .5) if what == 'g' else (1.3, .8); p.push(T(X, v+.75, z) @ RY(W)); p.box(w_+.08, h_+.08, .05, 0, h_/2, .0, .01, 'grey'); p.cube(w_, h_, .02, 0, h_/2, .025, 'black'); [p.cube(w_, .05, .05, 0, h_*(k+.5)/5, .04, 'grey') for k in range(5)]; p.pop()
            elif what == 'h': hose_(p, X, v+1.25, z, W)
            elif what == 'b': p.push(T(X, v+.5, z) @ RY(W)); [p.box(.2, .3, .09, .26*(k-1), .2, .05, .02, 'grey') for k in range(3)]; p.cube(.5, .34, .03, 0, .68, .02, 'black'); p.pop()
            elif what == 'r': p.push(T(X, 0, z) @ RY(W)); p.rungs(0, v+.3, y1-.06, 0, 'z+', .42, .33, .12); p.pop()
def hood2(p, x, y, z, yaw=0.0, r=1.6):
    "a director under its square-shouldered hood on a round table in the dish of its tub: two slots right over the roof, a sight on a bracket at either side"
    with p.at(T(x, y, z) @ RY(yaw) @ Matrix.Scale(.88, 4)):
        p.lathe([(0, -.1), (r-.1, -.06), (r, .03), (r, .09), (r-.12, .1), (.9, .02), (0, .02)], ax='y', seg=48, mat='grey'); n = [(-1.25, .05), (1.22, .05), (1.25, .7), (.95, 1.2), (.55, 1.42), (-.85, 1.46), (-1.15, 1.3), (-1.28, .95)]
        R_ = [[(X, lerp(.05, v, k) if v > 1 else v, w*k2) for w, v in n] for X, k, k2 in ((-.9, .9, .97), (-.82, .985, 1), (-.72, 1, 1), (.72, 1, 1), (.82, .985, 1), (.9, .9, .97))]; p.loft(R_, 'smooth')
        for X in (-.42, .42): p.tube([(X, v+.012, w*1.008) for w, v in n[2:7]], .032, 5, 'black')
        for X in (-.9, .9): p.tube([(X*.95, v, w*1.004) for w, v in n[1:]], .018, 4, 'grey')
        for a, b in ((-.35, .15), (.4, .15)): p.lathe([(.14, 0), (.14, .03), (.09, .035), (0, .035)], a, 1.44, b-.3, 'y', 16, 'black')
        p.cube(.3, .26, .03, 0, .82, 1.215, 'black', RX(0)); p.cube(.26, .24, .03, .0, .78, -1.27, 'black')
        for q in (-1, 1): p.cube(.03, .26, .24, q*.915, .84, .62, 'black'); p.cyl(.15, .5, q*1.13, .5, .7, 'x', 18, .03, 'smooth'); p.cyl(.2, .14, q*1.28, .5, .7, 'x', 18, .02, 'smooth'); p.cyl(.13, .26, q*1.28, .5, .88, 'z', 14, .02, 'smooth'); p.cyl(.09, .02, q*1.28, .5, 1.02, 'z', 12, 0, 'glass'); p.tube([(q*.94, .95, -1.0), (q*1.01, .95, -.9), (q*1.01, .95, .3), (q*.94, .95, .4)], .014, 5, 'grey')
def launch_(p, x, y, z, L=11.9, B=2.95, H=1.6, cabin=False, hoops=True, wells=None, top=None):
    "one of her motor boats: white hull with its dark bottom, red-brown decks, a glazed wheelhouse, an open well under hoops, or a closed boat with a cabin; `wells` and `top` are another boat's: where her deck is open, and what stands on it"
    n, m = 24, 9
    def at(t, u): k = max(0, t); a = B/2*(1-.99*k**2.6)*(1-.14*max(0, -t)**2); sh = H*(1+.2*k*k+.03*max(0, -t)); f = lerp(.55, 1.25, k); return max(.015, a*math.sin(pi/2*min(1, 1.1*u))**f if u else .03), lerp(.35*k**5, sh, u**1.25), t*L/2-.07*L*(1-u)*k**4
    T_ = [-1+2*i/n for i in range(n+1)]; w = m+1; dy = -.14
    with p.at(T(x, y, z)):
        G = [[at(t, j/m) for j in range(w)] for t in T_]
        for lo, hi, mat in ((0, 3, 'dark'), (3, m, 'white')):
            for sg in (1, -1): p.add([(sg*a, b, c) for r in G for a, b, c in r], [((i*w+j, i*w+j+1, (i+1)*w+j+1, (i+1)*w+j) if sg > 0 else (i*w+j, (i+1)*w+j, (i+1)*w+j+1, i*w+j+1)) for i in range(n) for j in range(lo, hi)], mat)
            r = G[0]; p.add(r+[(-a, b, c) for a, b, c in r], [(j+1, j, w+j, w+j+1) for j in range(lo, hi)], mat)
            r = [(a*.99, b, c+.02) for a, b, c in G[0]]; p.add(r+[(-a, b, c) for a, b, c in r], [(w+j+1, w+j, j, j+1) for j in range(lo, hi)], mat)
        dk = lambda i, k=1, d=dy: (G[i][-1][0]*k, G[i][-1][1]+d, G[i][-1][2]); wl = wells or [(1, 0) if cabin else (2, 13)]
        for i in range(n):
            a, b = dk(i), dk(i+1); hole = any(u <= i < v for u, v in wl); k = .74 if hole else 0
            for sg in (1, -1): q = [(sg*a[0], a[1], a[2]), (sg*b[0], b[1], b[2]), (sg*b[0]*k, b[1], b[2]), (sg*a[0]*k, a[1], a[2])]; p.add(q, [(0, 1, 2, 3) if sg > 0 else (3, 2, 1, 0)], 'strip')
            if hole:
                for sg in (1, -1): q = [(sg*a[0]*.74, a[1], a[2]), (sg*b[0]*.74, b[1], b[2]), (sg*b[0]*.66, .55, b[2]), (sg*a[0]*.66, .55, a[2])]; p.add(q, [(3, 2, 1, 0) if sg > 0 else (0, 1, 2, 3)], 'strip'); p.add([(sg*a[0]*.66, .55, a[2]), (sg*b[0]*.66, .55, b[2]), (0, .55, b[2]), (0, .55, a[2])], [(0, 1, 2, 3) if sg > 0 else (3, 2, 1, 0)], 'strip')
        for i in range(n):
            for sg in (1, -1): a, b = dk(i, .985), dk(i+1, .985); q = [(sg*a[0], a[1], a[2]), (sg*b[0], b[1], b[2]), (sg*b[0], b[1]-dy, b[2]), (sg*a[0], a[1]-dy, a[2])]; p.add(q, [(0, 1, 2, 3) if sg > 0 else (3, 2, 1, 0)], 'white')
        for sg in (1, -1):
            p.tube([(sg*(r[-1][0]+.01), r[-1][1], r[-1][2]) for r in G], .055, 6, 'white'); p.tube([(sg*(at(t, .74)[0]+.01), *at(t, .74)[1:]) for t in T_], .03, 5, 'white')
            for t in (.28, .46, .62): a, b, c = at(t, .82); p.cyl(.1, .03, sg*(a+.0), b, c, 'x', 12, .005, 'dark')
            f = [(sg*G[i][-1][0]*.86, G[i][-1][1]-.12, G[i][-1][2]) for i in (17, 19, 21, 23)]; p.tube([(a, b+.55, c) for a, b, c in f], .02, 5, 'rail'); [p.rod((a, b, c), (a, b+.55, c), .018, 5, 'rail') for a, b, c in f]
        p.tube([(-G[0][-1][0], G[0][-1][1], G[0][-1][2]), (G[0][-1][0], G[0][-1][1], G[0][-1][2])], .055, 6, 'white')
        if top: top(p, L, B, H, at); return
        h = lambda y: H+y; za, zb = (L*-.02, L*.13) if not cabin else (-L*.12, L*.06); W = B*.33
        o = [(W, za), (W, lerp(za, zb, .62)), (W*.55, zb)]; r = lambda k, v: [(a*k, v, b) for a, b in mirror(o)]; p.loft([r(1, h(-.2)), r(.97, h(.72))], 'strip', caps=False); p.loft([r(1.08, h(.72)), r(1.05, h(.8))], 'strip')
        for (a, b), ts in (((o[0], o[1]), (.28, .74) if not cabin else (.3, .7)), ((o[1], o[2]), (.5,))):
            for t in ts:
                x_, z_, w_ = wallspot(a, b, t); l = math.dist(a, b)/len(ts)*.8
                for sg in (1, -1):
                    with p.at(T(sg*x_*.985, h(.36), z_) @ RY(sg*w_)): p.box(l+.07, .55, .03, 0, 0, .0, .01, 'brass'); p.cube(l, .46, .03, 0, 0, .012, 'glass')
        with p.at(T(0, h(.36), zb)): p.box(W*1.0, .52, .03, 0, 0, 0, .01, 'brass'); p.cube(W*.9, .44, .03, 0, 0, .012, 'glass')
        if not cabin and hoops:
            for z_ in [lerp(-L*.42, -L*.07, k/5) for k in range(6)]: p.tube([(B*.36*math.cos(a)*(1 if math.sin(a) > .3 else 1.05), h(-.1)+.95*min(1, 1.35*math.sin(a)), z_) for a in [pi*k/10 for k in range(11)]], .02, 5, 'white')
            for a in (-.9, 0, .9): p.rod((a*B*.3, h(.82 if not a else .5), -L*.42), (a*B*.3, h(.82 if not a else .5), -L*.07), .015, 4, 'white')
        if not cabin: [p.box(.36, .1, L*.3, q*B*.27, .95, -L*.24, .02, 'strip') for q in (-1, 1)]; p.box(B*.5, .34, .5, 0, 1.0, -L*.4, .04, 'yellow')
        p.box(.5, .3, .05, 0, h(.95), za+.5, .01, 'red') if not cabin else None; p.cyl(.035, 1.5, 0, h(1.5), za+.7, 'y', 8, .004, 'white'); p.lathe([(.14, 0), (.14, .05), (.05, .1), (.05, .3), (.13, .34), (.13, .42), (0, .44)], .25, h(.02), L*.36, 'y', 12, 'white')
def white_(p, f, *a, **k):
    "a pulling boat in white, her woodwork bare"
    n = len(p.F); f(*a, **k); p.mats.append('white') if 'white' not in p.mats else None; g = [p.mats.index(q) for q in ('grey', 'smooth') if q in p.mats]; w = p.mats.index('white'); p.M[n:] = [w if m in g else m for m in p.M[n:]]
def hull_port(p, L, sg, z, y, r=.15):
    "a scuttle in her side: a dark glass in a thin rim, lying to the slope of her plating"
    x = L.half(z, y); a = math.atan2(L.half(z-.3, y)-L.half(z+.3, y), .6); b = math.atan2(L.half(z, y+.3)-L.half(z, y-.3), .6); p.rec.append(('hole', (sg*x, y, z), r+.14))
    with p.at(T(sg*(x+.005), y, z) @ RY(sg*(pi/2-a)) @ RX(b)): p.lathe([(r+.035, -.03), (r+.035, .012), (r, .018), (r, -.0)], ax='z', seg=18, mat='grey'); p.cyl(r+.004, .06, 0, 0, -.02, 'z', 18, 0, 'black')
def settled(p, box, **k):
    "her small open work, turned to face out here, closely, so the ship's own pass may leave it be"
    turn_out(p); faceout.each([p], *box, **k); p.solid = True
def near_(f, *box, step=.17):
    "a part drawn and then settled by itself at close quarters, both leaves of every bulwark with it"
    def made(out):
        n = len(out); f(out)
        for p in out[n:]:
            if not getattr(p, 'solid', False): settled(p, box, step=step, tilts=(.08, .6, 1.2), ways=12)
    return made
def smooth_(o, n=3):
    "an outline's corners eased: each cut twice"
    for _ in range(n-1): o = [o[0]]+[p for a, b in zip(o, o[1:]) for p in (tuple(lerp(u, v, .25) for u, v in zip(a, b)), tuple(lerp(u, v, .75) for u, v in zip(a, b)))]+[o[-1]]
    return o
def sheet_(p, rows, mat):
    "a plate run between lines and left open at its ends; loft would shut it with a chord from the last to the first"
    w = len(rows[0]); p.add([q for r in rows for q in r], [(i*w+j, i*w+j+1, (i+1)*w+j+1, (i+1)*w+j) for i in range(len(rows)-1) for j in range(w-1)], mat)
def rim(p, pts, y0, y1, flare=0.0, zc=0.0, closed=False, every=1.3, r=.045):
    "a bulwark with the turned lip her galleries have: its plate, its straps, the lip rolled out over the top"
    shield(p, pts, y0, y1, closed=closed, every=every)
    if flare:
        a = lay(pts, y1); b = []
        for i, (x, z) in enumerate(pts):
            q0, q1 = pts[max(0, i-1)], pts[min(len(pts)-1, i+1)]; l = math.dist(q0, q1) or 1; b.append((x+(q1[1]-q0[1])/l*flare, y1+flare*.55, z-(q1[0]-q0[0])/l*flare))
        sheet_(p, [a, b], 'grey'); sheet_(p, [b, [(x, y+.012, z) for x, y, z in a]], 'grey'); p.tube(b, r*.7, 5, 'grey')
def sights(p, x, y, z, a):
    "one of the twin-eyed aiming sights that stand all along her rails: its box, its two eyes, the lamp beside it"
    with p.at(T(x, y, z) @ RY(a)): p.box(.3, .42, .3, 0, .78, 0, .03, 'grey'); p.cyl(.07, .8, 0, .4, 0, 'y', 10, .01, 'grey'); [p.cyl(.085, .3, q*.11, 1.12, .06, 'z', 12, .012, 'grey') for q in (-1, 1)]; [p.cyl(.06, .02, q*.11, 1.12, .22, 'z', 12, 0, 'glass') for q in (-1, 1)]; p.box(.16, .14, .2, .27, .95, 0, .02, 'grey')
def buoy(p, x, y, z, a, r=.36):
    with p.at(T(x, y, z) @ RY(a)): p.lathe([(r+.075*math.cos(2*pi*k/8), .1+.075*math.sin(2*pi*k/8)) for k in range(9)], ax='z', seg=22, mat='red'); [p.ring(.085, .012, r*math.cos(e), r*math.sin(e), .1, 'x', 8, 4, 'canvas') for e in (.78, 2.36, 3.93, 5.5)]
def hose_(p, x, y, z, a):
    with p.at(T(x, y, z) @ RY(a)): p.ring(.25, .035, 0, 0, .06, 'z', 18, 5, 'dark'); [p.beam((0, 0, .06), (.25*math.cos(q), .25*math.sin(q), .06), .03, .03, 'dark') for q in (.3, 1.87, 3.44, 5.0)]; p.cyl(.07, .1, 0, 0, .06, 'z', 10, .01, 'dark')
def louvres(p, x, y, z, a, w, h, n=5):
    with p.at(T(x, y, z) @ RY(a)): p.box(w+.1, h+.1, .05, 0, h/2, .02, .01, 'grey'); [p.box(w, h/n*.55, .1, 0, h*(i+.5)/n, .07, .02, 'grey', RX(-.45)) for i in range(n)]
def raftrack(p, x, y, z, a, n=9, w=1.45):
    "rafts of reed mats piled against a wall, one on another"
    with p.at(T(x, y, z) @ RY(a)): [p.box(w, .15, .42, 0, .12+.165*i, .24, .05, 'grey') for i in range(n)]; [p.beam((q*w*.36, .02, .47), (q*w*.36, .165*n+.1, .47), .05, .03, 'grey') for q in (-1, 1)]


# ---- her superstructure deck -----------------------------------------------------------------------------------------
W1 = [(1.5, -52.2), (3.15, -50.9), (7.12, -45.1), (7.45, -41.9), (7.45, -34.9), (6.0, -32.6), (6.0, -17.2), (5.7, -16.4), (5.7, 4.6), (6.0, 5.6), (6.0, 26.8), (6.7, 28.4), (7.35, 34.4), (6.5, 44.7), (4.95, 48.2), (3.3, 50.2), (1.5, 51.8)]
D1O = [(1.5, -52.4), (3.3, -51.0), (7.3, -45.15), (7.62, -41.9), (7.62, -34.9), (9.45, -34.1), (9.75, -33.0), (9.75, -28.2), (9.1, -26.6), (7.4, -24.4), (7.2, -16.4), (6.4, -15.8), (6.4, 4.8), (6.9, 5.6), (6.9, 26.6), (10.2, 28.6), (10.2, 33.6), (9.9, 33.8), (6.75, 44.8), (5.2, 48.3), (3.5, 50.4), (1.5, 52.0)]
S10 = [(8.36, 31.3), (8.45, -10.3), (7.55, -30.4)]


def deck_one(out):
    A = P('Superstructure_Deck'); out.append(A); H = mirror(W1); A.prism(H, lambda x, z: on(x, z)-.06, lambda x, z: d1(x, z)-.06, 'grey', bottom=False, top=False); A.tube([(x*1.002, on(x, z)+.05, z) for x, z in H], .045, 5, 'dark', closed=True); footband(A, H, on); deck_plate(A, mirror(D1O), d1, .1, 'wood')
    fit(A, W1, on, 7.6, [(1, t, 'o') for t in (.3, .38, .46, .54)]+[(1, .16, 'g'), (1, .8, 'g'), (2, .35, 's'), (3, .06, 's'), (3, .16, 'o'), (3, .36, 'o'), (3, .44, 'o'), (3, .6, 'd'), (3, .78, 's'), (3, .9, 'o'), (5, .06, 's'), (5, .16, 'g'), (5, .27, 'd'), (5, .4, 's'), (5, .52, 's'), (5, .64, 'b'), (5, .76, 'd'), (5, .9, 's'),
        (7, .04, 's'), (7, .11, 'd'), (7, .19, 'g'), (7, .27, 'g'), (7, .36, 's'), (7, .45, 'h'), (7, .54, 's'), (7, .64, 'd'), (7, .73, 's'), (7, .82, 'G'), (7, .94, 's'), (9, .05, 's'), (9, .13, 's'), (9, .22, 'd'), (9, .32, 'g'), (9, .4, 's'), (9, .5, 'b'), (9, .6, 's'), (9, .7, 'd'), (9, .8, 's'), (9, .9, 'g'),
        (11, .3, 's'), (11, .75, 'g')]+[(12, t, 's') for t in (.08, .2, .27, .45, .52, .75, .86)]+[(12, .36, 'b'), (12, .64, 'h'), (13, .3, 's'), (13, .6, 's'), (14, .5, 's')])
    for sg in (1, -1):
        S_ = lambda q: side(q, sg)
        for i, (x, z) in enumerate(S10):                                                 # the stands of her 10.5 cm
            v0 = on(x, z) if i == 1 else d1(x, z); A.lathe([(1.62, -.08), (1.62, .26), (1.5, .33), (1.5, .42), (0, .42)], sg*x, v0, z, 'y', 40, 'grey'); A.bolts(24, 1.56, sg*x, v0+.33, z, r=.025)
            if i != 1: A.lathe([(1.0, on(x, z)-.05), (1.0, v0-.1)], sg*x, 0, z, 'y', 36, 'grey'); A.port(sg*(x+1.0), 6.9, z, X_(sg), .15)
        for x, z in ((10.0, 30.2), (10.0, 32.4), (9.5, -28.8), (9.5, -32.8), (8.5, 37.8), (7.6, 41.0), (7.15, -25.2), (6.7, 24.4), (6.7, 20.4), (6.7, 16.4), (6.7, 12.4), (6.7, 8.4)): v = d1(x, z)-.1; A.beam((sg*x, on(x, z), z), (sg*x, v, z), .14, .14, 'grey'); A.box(.3, .05, .3, sg*x, on(x, z)+.03, z, .01, 'grey'); [A.rod((sg*x, v-.6, z), (sg*x, v-.02, z+e*.6), .035, 5, 'grey') for e in (-1, 1)]
        for z in (29.6, 31.3, 33.0, 34.8, 36.6, 38.4, 40.2, 42.0): x0 = lerp(7.35, 6.2, max(0, (z-34.4)/10.2)); x1 = lerp(9.9, 6.75, max(0, (z-33.8)/11.0)) if z > 33.8 else 10.2; bracket(A, (sg*x0, z), (sg*(x1-.1), z), d1(0, z)-.1, .55, .05)
        for z in (-28.8, -30.4, -32.0): bracket(A, (sg*6.0, z), (sg*9.5, z), d1(0, z)-.1, .7, .06)
        for z in (-20.0, -17.6, 6.8, 10.4, 14.4, 18.4, 22.4, 26.0): bracket(A, (sg*6.0, z), (sg*6.8, z), d1(0, z)-.1, .5, .05)
        A.stairs((sg*7.35, on(7.3, 45.2), 41.2), (sg*6.7, d1(0, 44)-.1, 44.0), .66); A.stairs((sg*7.75, on(7.7, 25.4), 24.4), (sg*7.75, d1(0, 27), 27.2), .7); A.stairs((sg*8.3, on(8.2, -36.4), -37.4), (sg*8.3, d1(0, -35), -34.9), .7); A.stairs((sg*6.5, on(6.5, -47), -48.1), (sg*5.5, d1(0, -46), -46.6), .62); km_drum(A, sg*4.75, on(4.75, -53.4), -53.4, sg*.45); hosereel(A, sg*5.9, on(5.9, -51.5), -51.6, sg*.9, .3, .46)
        for x, z, r, hh in ((6.2, 17.6, .36, .95), (5.7, 13.4, .32, .9), (6.0, -14.8, .3, .8), (5.9, -45.6, .28, .7), (3.6, 47.3, .28, .7)): mushroom(A, sg*x, d1(x, z), z, r*.8, hh)
        for x, z, a in ((7.6, 29.0, 0), (6.9, -25.4, 0), (6.9, -35.4, 0), (6.2, 19.0, sg*pi/2)): ready_box(A, sg*x, d1(x, z), z, 1.0, .8, .48, a)
        hosereel(A, sg*6.3, d1(0, 16), 16.0, sg*pi/2, .34, .52); cowl(A, sg*6.9, d1(0, -24.0), -23.4, sg*2.0, .27, 1.45); A.locker(sg*6.4, d1(0, 9.6), 9.6, 1.4, .85, .5, sg*pi/2, 'grey')
        x, z = 6.35, 40.3; km_drum(A, sg*x, d1(x, z), z, sg*.55)                            # the big drum of rope abreast her bridge
        paravane_(A, sg*6.0, d1(0, 45.0)+.3, 45.6, sg*.2, 3.0)
        R = [(x*.985, z) for x, z in D1O]; f = lambda a, b: S_([(x, z) for x, z in R[a:b]])
        for q in ([(3.9, -49.9), (7.15, -45.1), (7.47, -41.9), (7.47, -36.2)], [(9.3, -34.05), (9.6, -33.0), (9.6, -28.3), (9.0, -26.8), (7.3, -24.6), (7.1, -16.6)], [(6.8, 17.0), (6.8, 23.6)], [(8.3, 27.9), (10.05, 28.7), (10.05, 33.5), (9.75, 33.9), (7.0, 43.1)], [(6.6, 44.9), (5.05, 48.25), (3.95, 49.6)]): lines_on(A, S_(q), d1, every=1.5)


def km_drum(p, x, y, z, a):
    with p.at(T(x, y, z) @ RY(a)):
        p.cyl(.82, 1.35, 0, 1.0, 0, 'x', 36, .02, 'wood'); [p.ring(.83, .018, q*.1, 1.0, 0, 'x', 36, 4, 'canvas') for q in range(-6, 7)]
        for q in (-1, 1): p.ring(1.0, .045, q*.72, 1.0, 0, 'x', 32, 6, 'grey'); [p.beam((q*.72, 1.0, 0), (q*.72, 1.0+math.cos(e)*.98, math.sin(e)*.98), .05, .05, 'grey') for e in [2*pi*k/6 for k in range(6)]]; p.cyl(.16, .1, q*.76, 1.0, 0, 'x', 16, .02, 'dark'); [p.beam((q*.82, 1.0, 0), (q*.86, 0, e), .1, .12, 'grey') for e in (-.75, .75)]


# ---- her bridge ------------------------------------------------------------------------------------------------------------
BL = [(4.3, 20.2), (7.0, 21.4), (7.75, 23.4), (7.75, 26.1), (6.6, 27.6), (5.2, 28.9), (5.0, 31.5), (7.95, 33.5), (7.35, 35.05), (7.3, 37.2), (2.62, 43.58), (0, 43.72)]       # from the superstructure deck to the first deck
BU = [(4.3, 21.0), (4.3, 36.9), (5.2, 38.35), (5.2, 40.05), (2.62, 43.58), (0, 43.72)]                                                                   # from there to her bridge
BT = [(5.2, 38.35), (5.22, 40.1), (2.64, 43.62), (0, 43.78)]
OB = [(4.0, 20.2), (4.9, 21.4), (6.1, 26.4), (6.15, 28.7), (4.95, 30.65), (4.95, 35.0), (5.2, 38.4), (5.22, 40.1), (2.64, 43.62), (0, 43.78)]
CF = [(2.35, 37.6), (2.5, 39.0), (1.55, 42.0), (0, 42.15)]                               # her conning tower, its lower roof
CA_ = [(0, 33.1), (1.5, 33.2), (2.35, 34.1), (2.7, 35.4), (2.7, 36.6), (2.3, 37.7), (1.3, 38.3), (0, 38.4)]   # and the higher part abaft


def bridge(out):
    B = P('Bridge'); out.append(B); B.crease = 24; o = mirror(BL); D1 = 8.1; B.prism(o, lambda x, z: d1(x, z)-.02, D2-.06, 'grey', bottom=False, top=False); B.tube([(x*1.003, d1(x, z)+.05, z) for x, z in o], .045, 5, 'dark', closed=True); footband(B, o, d1); B.prism(mirror(BU), D2-.02, D3-.06, 'grey', bottom=False, top=False); deck_plate(B, o, D2, .1, 'wood')
    fit(B, BL, d1, D2-.05, [(3, .5, 'G'), (4, .5, 's'), (5, .3, 'g'), (5, .75, 'g'), (6, .2, 'd'), (6, .5, 'h'), (6, .8, 'g'), (8, .5, 's'), (9, .1, 'p'), (9, .2, 's'), (9, .42, 's'), (9, .5, 's'), (9, .9, 's'), (10, .5, 's')])
    fit(B, BU, D2, D3-.1, [(0, .18, 's'), (0, .3, 'd'), (0, .38, 'g'), (0, .5, 's'), (0, .58, 'g'), (0, .66, 'g'), (0, .74, 's'), (0, .86, 'd'), (0, .93, 's'), (2, .5, 's'), (3, .15, 's'), (3, .55, 's'), (3, .88, 's'), (4, .5, 's')])
    fr = both(BT); rim(B, fr, D3-.12, 14.1, .09, 40, every=1.05)                         # one flush wall from the deck to her bridge's rail: its seams and the ribs that stiffen it
    for sg in (1, -1):
        for (a, b), ts, y0 in (((BL[9], BL[10]), (.03, .2, .36, .52, .68, .84, .97), D2+1.1), ((BU[3], BU[4]), (), 0), ((BL[10], BL[11]), (.35, .8), d1(0, 43))):
            for t in ts:
                x, z, w = wallspot(a, b, t)
                if x > 5.2: y1 = 11.1; y0_ = d1(x, z)+.25
                else: y1 = 13.95; y0_ = d1(x, z)+1.3
                with B.at(T(sg*x, 0, z) @ RY(sg*w)): B.side([(0, y0_), (.045, y0_+.1), (.045, y1-.1), (0, y1)], .03, 0, mat='grey')
        B.tube([(sg*x*1.002, 11.13, z+.005) for x, z in BL[9:]], .018, 4, 'grey')
        S_ = lambda q: side(q, sg)
        # the gun pocket let into her shoulder: its bulwark the same plate carried up, the athwartship screen that shuts it aft
        q = [(5.0, 31.5), (7.95, 33.5), (7.35, 35.05), (7.3, 37.2), (5.2, 40.06)]; shield(B, S_(q[1:]), D2-.08, 11.13, every=1.1); rim(B, S_(q[:2]), D2-.08, 12.0, 0, every=1.0)
        x, z = 6.35, 34.9; B.lathe([(.95, -.02), (.95, .06), (0, .06)], sg*x, D2, z, 'y', 32, 'grey'); ready_box(B, sg*4.75, D2, 35.6, .9, .7, .42, sg*pi/2); ready_box(B, sg*5.45, D2, 38.0, .8, .65, .4, sg*.95)
        # the walk aft of it, out round the post of her flak director
        lines_on(B, S_([(7.65, 26.0), (6.5, 27.5), (5.1, 28.85), (4.92, 31.2)]), D2, every=1.2); lines_on(B, S_([(4.6, 20.35), (6.9, 21.5), (7.65, 23.4), (7.65, 25.2)]), D2, every=1.2)
        B.stairs((sg*5.6, d1(0, 17.4), 17.6), (sg*5.6, D2, 20.7), .7); hose_(B, sg*4.95, 9.2, 30.0, sg*(pi/2+.15)); hose_(B, sg*4.33, 11.5, 31.4, sg*pi/2); ready_box(B, sg*6.9, D2, 24.8, .8, .65, .4, sg*pi/2); hosereel(B, sg*4.75, D2, 27.8, sg*pi/2, .3, .46)
        # a hooded director in its tub on a flared foot, out on an arm of her bridge deck
        x, z = sg*7.05, 26.55; B.lathe([(.5, D2-.02), (.42, D2+.15), (.44, 11.0), (.62, 11.15), (1.3, 11.4), (1.42, 11.7), (1.42, 12.42), (1.62, 12.5), (1.62, 12.56), (0, 12.56)], x, 0, z, 'y', 36, 'grey'); hood2(B, x, 12.52, z, sg*.55, 1.5)
    # her bridge deck in red lino, the walls that stand along it: each side in two steps, drawn out to a bay by the side director
    deck_plate(B, mirror(OB), D3, .11, 'lino'); deck_plate(B, mirror([(x*.985, 32+(z-32)*.99) for x, z in OB]), D3+.01, .01, 'lino', edge=False)
    for sg in (1, -1):
        S_ = lambda q: side(q, sg)
        shield(B, S_([(4.95, 35.9), (4.95, 34.1)]), D3-.1, 14.45, every=.9); shield(B, S_([(4.95, 34.1), (4.95, 30.65)]), D3-.1, 14.6, every=1.1); shield(B, S_([(4.95, 30.65), (6.12, 28.75)]), D3-.1, 13.78, every=1.1); shield(B, S_([(6.12, 28.75), (5.3, 28.2)]), D3, 13.78, every=1.1)
        rim(B, S_([(4.95, 35.9), (4.35, 36.05), (3.95, 35.6)]), D3, 13.95, .05); B.prism(S_([(4.0, 33.95), (4.9, 33.95), (4.9, 34.05), (4.0, 34.05)]), D3, 14.5, 'grey', bottom=False); B.prism(S_([(4.2, 30.6), (4.9, 30.6), (4.9, 30.68), (4.2, 30.68)]), D3, 14.5, 'grey', bottom=False)
        for z in (35.1, 33.2, 32.0, 29.5): sights(B, sg*(4.45 if z > 30 else 5.35), D3+.35, z, sg*(1.9 if z < 33 else 1.2))
        g = [(4.0, 31.0), (4.9, 31.0), (4.9, 35.7), (4.0, 35.7)]; B.prism(S_(g), D3, D3+.34, 'grey', bottom=False, top=False); deck_plate(B, S_(g), D3+.36, .05); lines_on(B, S_([(6.0, 28.4), (6.0, 26.7)]), D3, every=1.0); lines_on(B, S_([(5.9, 25.8), (4.9, 22.2), (4.1, 20.5)]), D3, every=1.2)
        # the canvas box of her side lights, the lifebuoy and its float hung on it
        q = [(4.35, 35.5), (5.9, 35.15), (5.9, 39.0), (5.25, 39.4)]; deck_plate(B, S_(q), D3+.02, .1); shield(B, S_(q[1:]), D3-.05, 13.7, every=3); B.tube(lay(S_(q[1:]), 13.95), .035, 6, 'grey'); [B.rod((sg*5.9, 13.6, z), (sg*5.9, 13.95, z), .03, 5, 'grey') for z in (35.2, 36.5, 37.8, 39.0)]
        B.box(.07, 1.42, 3.84, sg*5.945, D3+.72, 37.08, .03, 'grey'); sheet_(B, [lay(side([(5.95, 39.0), (5.27, 39.42)], sg), D3+.02), lay(side([(5.95, 39.0), (5.27, 39.42)], sg), 13.72)], 'grey'); sheet_(B, [lay(side([(5.95, 39.0), (5.27, 39.42)], sg), 13.72), lay(side([(5.95, 39.0), (5.27, 39.42)], sg), D3+.02)], 'grey'); buoy(B, sg*5.96, D3+.95, 36.4, sg*pi/2, .38); B.box(.16, .42, 1.15, sg*6.05, D3+.75, 35.75, .06, 'red'); [bracket(B, (sg*5.2 if z > 38 else sg*4.3, z), (sg*5.8, z), D3-.08, .8, .05) for z in (35.6, 36.8, 38.4)]
        for x, z, a in ((4.65, 39.7, 1.2), (3.7, 41.4, .95), (1.9, 43.1, .3)): sights(B, sg*x, D3, z, sg*a)
        voicepipes(B, sg*1.3, D3, 43.35, pi-sg*.15, 3); stand_box(B, sg*.6, D3, 43.4, pi, 1); phone(B, sg*4.9, D3+.65, 38.9, sg*-pi/2); speaker(B, sg*3.4, D3+1.5, 42.4, sg*.5); duckboard(B, sg*3.4, D3, 39.9, .7, 1.8); duckboard(B, sg*1.3, D3, 42.75, 1.5, .5); mushroom(B, sg*3.6, D3, 31.9, .22, .6)
        for z in (30.2, 33.0, 36.0): bracket(B, (sg*4.3, z), (sg*4.9, z), D3-.1, .5, .05)
        bracket(B, (sg*4.3, 27.6), (sg*6.0, 27.8), D3-.1, 1.0, .06)
    pelorus(B, 0, D3, 42.9)
    # her conning tower: a low armoured front, a higher part behind, a sloped step between; flat grey roofs with their periscopes
    t0, t1 = 14.28, 14.95; w = mirror(CF); B.prism(w, D3, t0-.08, 'grey', bottom=False, top=False); deck_plate(B, w, t0, .1, 'deck'); footband(B, w, D3); w2 = [(x, z) for x, z in CA_]+[(-x, z) for x, z in CA_[1:-1][::-1]]; B.prism(w2, D3, t1-.08, 'grey', bottom=False, top=False); deck_plate(B, w2, t1, .1, 'deck')
    m = [(2.3, 37.7), (1.3, 38.3), (0, 38.4)]; hi = both(m); lo = [(x*1.1, z+.75) for x, z in hi]; B.loft([lay(lo, t0), lay(hi, t1-.05)], 'smooth', caps=False)
    for i, ts in ((1, (.12, .9)), (2, (.3, .72))):
        for t in ts:
            for sg in (1, -1):
                with B.at(wall_at(B, D3+1.42, CF, i, t, sg)): B.box(.5, .38, .05, 0, 0, .0, .015, 'grey'); B.cube(.38, .26, .03, 0, 0, .02, 'glass')
    for sg in (1, -1):
        for t in (.35, .8):
            with B.at(wall_at(B, D3+2.2, CA_, 2, t, sg)): B.cube(.5, .07, .04, 0, 0, .02, 'black')
        B.push(T(sg*2.7, D3+.14, 36.0) @ RY(sg*pi/2)); B.door(0, 0, 0, 'z+', .7, 1.6); B.pop(); B.side([(37.2, D3), (38.9, D3), (38.3, D3+.6), (37.7, D3+1.8), (37.2, D3+1.9)], .05, sg*2.95, mat='grey')
        for x, z, v in ((1.5, 39.8, t0), (1.05, 41.0, t0), (.45, 40.2, t0), (1.9, 36.4, t1), (1.2, 34.9, t1), (.8, 37.0, t1)): B.lathe([(.14, -.02), (.14, .03), (.09, .06), (.09, .16), (0, .16)], sg*x, v, z, 'y', 14, 'dark'); B.box(.21, .24, .24, sg*x, v+.27, z, .04, 'dark'); B.cube(.13, .09, .02, sg*x, v+.3, z+.125, 'glass')
    B.lathe([(.34, 0), (.34, .3), (.26, .38), (0, .38)], 0, t1, 36.9, 'y', 20, 'dark')
    # the long rangefinder across its after end
    z = 34.4; B.lathe([(.85, 0), (.85, .4), (.7, .5), (0, .5)], 0, t1, z, 'y', 32, 'grey'); rangetube(B, 0, t1+.78, z, 3.05, .3, box=(1.0, .5, .8))
    # a lookout's round post on its middle line, open at the top, a ladder up it
    z = 29.66; B.lathe([(.98, D3), (.98, 14.7), (1.15, 14.85), (1.18, 15.05)], 0, 0, z, 'y', 40, 'grey'); B.lathe([(1.18, 15.0), (1.18, 15.06), (0, 15.06)], 0, 0, z, 'y', 40, 'deck'); shield(B, [(1.18*math.sin(a), z+1.18*math.cos(a)) for a in [lerp(-2.6, 2.6, i/24) for i in range(25)]], 15.0, 16.2, every=.9); sights(B, 0, 15.06, z+.45, 0); [sights(B, q*.6, 15.06, z+.1, q*1.2) for q in (-1, 1)]; B.push(T(0, 0, z) @ RY(2.2)); B.rungs(0, D3+.3, 15.2, .98, 'z+', .42, .33, .12); B.pop()


# ---- her tower ------------------------------------------------------------------------------------------------------------------------
FH = [(3.4, 20.6), (3.45, 26.4), (3.3, 27.0), (0, 27.25)]                                    # the house at its foot
SH = [(0, 18.9), (.9, 19.05), (1.48, 19.8), (1.5, 24.0), (1.2, 24.85), (.65, 25.3), (0, 25.42)]  # the shaft
AHF = [(2.68, 23.0), (2.72, 25.4), (2.5, 25.95), (2.05, 26.2), (0, 26.3)]                       # the admiral's bridge
AG_ = [(0, 17.0), (1.2, 17.05), (2.05, 17.45), (2.5, 18.25), (2.62, 20.4), (3.5, 21.2), (5.25, 21.5), (5.33, 23.05), (2.7, 23.1)]  # the gallery round from its after end
PF = [(1.5, 23.5), (2.1, 26.1), (2.16, 27.3), (1.95, 28.3), (1.5, 29.15), (.85, 29.7), (0, 29.88)]
PT = [(3.9, 18.95), (4.78, 19.05), (4.92, 22.7), (4.5, 25.35), (3.3, 26.0), (0, 26.2)]
IH = [(0, 20.6), (1.1, 20.7), (1.85, 21.6), (1.9, 23.6), (1.45, 24.7), (.7, 25.15), (0, 25.25)]


def tower_(out):
    B = P('Tower'); out.append(B); B.crease = 24; rng = random.Random(37); whole = lambda h: h+[(-x, z) for x, z in h[1:-1][::-1]]
    # the house at her foot, a canvas dodger round the stage on its roof
    o = mirror(FH); B.prism(o, D3-.02, S1-.06, 'grey', bottom=False, top=False); footband(B, o, D3); deck_plate(B, o, S1, .1, 'lino'); fit(B, FH, D3, S1-.1, [(0, .2, 's'), (0, .5, 'g'), (0, .74, 'g'), (2, .3, 's'), (2, .75, 's')]); [hose_(B, sg*3.47, D3+1.5, 25.6, sg*pi/2) for sg in (1, -1)]
    f = both([(3.43, 24.6), (3.47, 26.4), (3.32, 27.02), (0, 27.27)]); shield(B, f, S1-.25, S1+1.05, every=1.1); B.tube(lay([(x*1.012, 20+(z-20)*1.004) for x, z in f], S1-.2), .03, 5, 'canvas')
    for sg in (1, -1):
        shield(B, side([(3.42, 20.7), (3.42, 23.4)], sg), S1-.1, S1+.95, every=1.0); B.stairs((sg*4.35, D3, 22.4), (sg*3.75, S1, 24.3), .62); [sights(B, sg*x, S1, z, sg*a) for x, z, a in ((2.6, 26.2, .8), (1.7, 26.5, .3))]
    # the shaft, cut back where the admiral's bridge is, so a man can stand in it: round-ended, its skirt, its plates' laps, its pipes and ladders
    s = whole(SH); ring = lambda v, k=1.0: lay(grow(s, k, 22.2), v); foot = [(x*1.32, 22.2+(z-22.2)*1.05) for x, z in s]; B.loft([lay(foot, S1-.05), lay(foot, AB-.6), ring(AB-.1)], 'grey', caps=False); back = lambda v: [(x, v, min(z, 23.35)) for x, y, z in ring(v)]; B.loft([back(AB-.1), back(21.0)], 'grey', caps=False); B.loft([ring(20.95), ring(TB-.1)], 'grey', caps=False); deck_plate(B, mirror([(2.5, 23.3), (2.55, 25.3), (2.35, 25.8), (1.95, 26.05), (0, 26.12)]), AB, .1, 'lino', edge=False); [B.tube(lay(grow(foot, 1.003, 22.2), v), .024, 4, 'grey', closed=True) for v in (16.25, 17.5)]; [B.tube(ring(v, 1.003), .018, 4, 'grey', closed=True) for v in (21.6, 24.4)]; footband(B, foot, S1)
    for sg in (1, -1):
        for z, v in ((20.6, 17.4), (23.6, 17.4), (20.0, 22.0), (20.7, 22.3), (20.0, 24.4), (20.7, 24.5), (23.4, 24.3)): port_(B, sg*(1.98 if v < 18 else 1.5), v, z, sg*pi/2, .13)
        B.push(T(sg*1.98, S1+.1, 23.4) @ RY(sg*pi/2)); B.door(0, 0, 0, 'z+', .64, 1.6); B.pop(); B.push(T(sg*1.5, AB+.1, 21.9) @ RY(sg*pi/2)); B.door(0, 0, 0, 'z+', .62, 1.55); B.pop(); hose_(B, sg*1.95, 16.0, 24.4, sg*pi/2); jbox(B, sg*1.98, 17.3, 22.2, sg*pi/2, .26, .34, .6, 2)
        for z, r_ in ((21.2, .07), (21.5, .045), (24.0, .05)): B.tube([(sg*(1.52+r_), AB, z), (sg*(1.52+r_), TB-.5, z)], r_, 7, 'grey')
        B.rungs(sg*.45, S1+.3, TB, 18.98, 'z-', .4, .34, .13)
    # the long stage abaft her foot, its rafts, the posts that carry its end
    q = [(3.0, 20.7), (2.6, 19.6), (2.6, 16.25), (0, 16.2)]; deck_plate(B, mirror(q), S1-.02, .1, 'lino')
    for sg in (1, -1):
        shield(B, side([(3.35, 20.7), (2.62, 19.5), (2.62, 16.3)], sg), 13.55, 15.25, every=1.0); [raft(B, sg*1.9, 15.2+.4*k, 17.2, 1.5, 1.75) for k in range(2)]; B.box(1.3, .6, 1.5, sg*1.9, 14.9, 17.2, .03, 'grey')
        for z in (16.6, 18.9): B.beam((sg*1.15, d1(0, z), z), (sg*1.15, S1-.1, z), .12, .12, 'grey')
        B.rod((sg*1.15, 10.4, 16.6), (sg*1.15, S1-.2, 18.9), .035, 5, 'grey'); B.rod((sg*1.15, S1-.2, 16.6), (sg*1.15, 10.4, 18.9), .035, 5, 'grey')
    lines_on(B, [(2.5, 16.3), (-2.5, 16.3)], S1, every=1.0); B.rungs(0, d1(0, 16)+.3, S1, 16.35, 'z-', .42, .33, .12)
    # the hooded director on the front of her, its tub out on an arm
    z = 27.35; v = 17.05; B.lathe([(0, -1.0), (1.05, -.98), (1.25, -.85), (1.36, -.15), (1.55, -.08), (1.55, -.03), (0, -.03)], 0, v, z, 'y', 44, 'grey'); hood2(B, 0, v, z, 0.0, 1.5); deck_plate(B, mirror([(1.0, 24.8), (1.0, 27.0)]), v, .09); [lines_on(B, [(q*.95, 26.0), (q*.95, 25.2)], v, every=.8) for q in (-1, 1)]; [B.beam((q*.7, v-.15, 25.0), (q*.7, v-.15, 27.0), .09, .2, 'grey') for q in (-1, 1)]; [B.rod((q*.8, D3+2.3, 26.6), (q*.9, v-.1, 26.0), .06, 7, 'grey') for q in (-1, 1)]
    # her admiral's bridge: a house with its edges rolled over, five square windows before and three each side
    H_ = mirror(AHF); zc = 24.4; r = lambda v, k, kz=None: lay(grow(H_, k, zc, kz), v); W0, W1_ = AB-.1, 21.0
    B.loft([r(W0-.55, .72, .8), r(W0-.2, .9), r(W0, .975), r(W0+.16, 1), r(W1_-.42, 1), r(W1_-.16, .975), r(W1_-.02, .91), r(W1_+.04, .8)], 'smooth'); B.tube(r(W0+.5, 1.003), .018, 4, 'grey', closed=True)
    for sg in (1, -1):
        for i, t in ((0, .2), (0, .52), (0, .84)):
            with B.at(wall_at(B, AB+1.42, AHF, i, t, sg)): B.box(.52, .5, .04, 0, 0, .01, .015, 'grey'); B.cube(.38, .36, .03, 0, 0, .025, 'glass'); B.cube(.56, .03, .12, 0, .29, .05, 'grey')
    for x in (-1.7, -.85, 0, .85, 1.7):
        with B.at(T(x, AB+1.42, 26.3-abs(x)*.045)): B.box(.52, .5, .05, 0, 0, .0, .015, 'grey'); B.cube(.38, .36, .03, 0, 0, .025, 'glass'); B.cube(.56, .03, .12, 0, .29, .05, 'grey')
    # the gallery that runs from it round the after side, its square wings with their sights
    g = AG_; deck_plate(B, whole(g), AB, .1, 'lino'); lo = whole(AG_[:5]+[(2.7, 22.9)]); B.loft([lay(grow(lo, .985, 20.5), AB-.08), lay(grow(lo, .9, 20.5), AB-.35), lay(grow(lo, .62, 20.5, .72), AB-.75)], 'grey', caps=False)
    for sg in (1, -1):
        a = smooth_(AG_[:5]); shield(B, side(a, sg)[::-1], AB-.1, AB+1.48, every=.95); w = AG_[4:]; rim(B, side(w, sg)[::-1], AB-.15, AB+1.38, .1, every=1.0); buoy(B, sg*5.3, AB+.95, 22.3, sg*pi/2, .38)
        B.loft([lay(side([(2.7, 23.0), (5.25, 22.95), (5.2, 21.6), (2.7, 21.2)], sg), AB-.1), lay(side([(2.5, 22.6), (4.6, 22.5), (4.6, 21.9), (2.5, 21.8)], sg), AB-.32)], 'grey'); [bracket(B, (sg*1.5, z), (sg*4.9, z), AB-.1, 1.5, .06) for z in (21.9, 22.8)]
        sights(B, sg*4.5, AB+.1, 22.3, sg*1.3); target_post(B, sg*3.6, AB, 22.3, sg*pi/2); signal12(B, sg*3.3, AB, 20.9+.5, sg*2.0, 1.3); voicepipes(B, sg*2.9, AB, 22.7, pi, 2); [B.box(.07, .1, .3, sg*(1.3+.25*i), AB+1.35, 17.0+.28*i, .01, 'dark', RY(sg*.8)) for i in range(4)]; phone(B, sg*1.55, AB+.8, 23.0-.3, sg*pi/2); duckboard(B, sg*2.05, AB, 19.6, .8, 2.0)
    # the forward stage: a round-ended pulpit, a rail over its plate, one 4 cm in it
    a = PF; o = mirror(PF); deck_plate(B, mirror([(x*.985, 24+(z-24)*.99) for x, z in PF]), FP, .1, 'deck'); f = both(a); shield(B, f, FP-.42, FP+1.0, every=1.0); B.loft([lay(f, FP-.42), lay([(x*.9, 24+(z-24)*.95) for x, z in f], FP-.58), lay([(x*.62, 24+(z-24)*.62) for x, z in f], FP-.66)], 'grey', caps=False); B.tube(lay(f, FP+1.34), .03, 6, 'grey'); [B.rod((x, FP+1.0, z), (x, FP+1.34, z), .022, 5, 'grey') for x, z in f[::2]]
    B.lathe([(.95, -.02), (.95, .06), (0, .06)], 0, FP, 27.7, 'y', 32, 'grey'); [ready_box(B, q*1.25, FP, 25.8, .7, .8, .5, q*pi/2) for q in (-1, 1)]; B.box(.5, .05, .4, 0, FP-.2, 30.05, .02, 'grey'); B.lathe([(.09, 0), (.09, .3), (.14, .34), (.14, .46), (0, .48)], 0, FP-.18, 30.1, 'y', 12, 'grey')
    B.loft([lay(grow(s, .985, 22.2), 21.0), lay([(x*.985, z*.999+.02 if z < 24 else 24+(z-24)*1.6) for x, z in s], FP-.55)], 'grey')
    # her foretop: a broad screened platform with a turned lip, the low house in the middle of it
    a = ease(PT, .55); m = mirror(PT); deck_plate(B, m, TB, .1, 'deck'); f = both(a); rim(B, f, TB-.3, 26.95, .2, 22.5, every=1.15); aft = [(3.9, 18.95), (2.4, 19.0), (1.8, 19.6), (-1.8, 19.6), (-2.4, 19.0), (-3.9, 18.95)]; rim(B, aft[::-1], TB-.3, 26.95, .12, every=1.1)
    B.loft([lay(grow(m, .985, 22.5), TB-.28), lay(grow(m, .9, 22.5), TB-.42), lay(grow(m, .5, 22.5, .62), TB-.9), lay(grow(m, .32, 22.5, .48), TB-1.5)], 'grey', caps=False)
    i_ = whole(IH); rr = lambda v, k=1: lay(grow(i_, k, 22.8), v); B.loft([rr(TB), rr(27.6), rr(27.72, .985)], 'grey', caps=False); deck_plate(B, grow(i_, .985, 22.8), 27.73, .05, 'deck'); [B.box(.3, .34, .26, x, 27.88, z, .03, 'dark') for x, z in ((0, 24.95), (1.3, 24.3), (-1.3, 24.3), (1.55, 21.9), (-1.55, 21.9))]
    for sg in (1, -1):
        for i, t in ((3, .3), (3, .8), (2, .5)):
            with B.at(wall_at(B, 26.9, IH[::1], i, t, sg)): B.cube(.36, .07, .04, 0, 0, .02, 'black')
        for x, z, e in ((4.2, 24.4, 1.0), (4.35, 22.6, 1.5), (2.4, 25.4, .3)): sights(B, sg*x, TB-.1, z, sg*e)
        B.lathe([(.55, -.02), (.55, .05), (0, .05)], sg*3.35, TB, 20.6, 'y', 28, 'grey'); ready_box(B, sg*2.5, TB, 20.3, .7, .6, .38, sg*pi/2)
        # the rungs and the long grabs on its outside, her signal yards' arms at its foot
        for z in (19.7, 22.3): B.rungs(sg*4.9, TB-.2, 26.9, z, X_(sg), .5, .3, .1)
        for v in (25.75, 26.1, 26.45): B.tube([(sg*4.93, v, 20.0), (sg*4.99, v, 20.1), (sg*4.99, v, 21.9), (sg*4.93, v, 22.0)], .016, 5, 'grey')
        for p0, p1 in (((4.7, 25.6, 24.75), (8.8, 25.5, 25.9)), ((4.6, 25.5, 19.2), (7.3, 25.7, 17.6))): a0, a1 = [(sg*q[0], q[1], q[2]) for q in (p0, p1)]; B.tube([a0, a1], .085, 9, 'grey'); [B.box(.05, .12, .05, *(lerp(u, w_, k) for u, w_ in zip(a0, a1)), .01, 'dark') for k in (.45, .6, .75, .9)]
    # her director: a round drum, the rangefinder's housings on its shoulders, her radar before and abaft, the lookouts' glazed cap
    zc = 22.4; B.lathe([(1.6, 27.72), (1.6, 27.85), (1.4, 27.92), (1.4, 32.2), (1.34, 32.33), (0, 32.33)], 0, 0, zc, 'y', 56, 'smooth'); [B.ring(1.405, .018, 0, v, zc, 'y', 56, 4, 'grey') for v in (28.9, 31.2)]
    for q in (-1, 1):
        B.box(1.0, 1.05, 1.2, q*1.68, 29.72, zc+.05, .05, 'smooth'); B.box(1.1, .07, 1.3, q*1.7, 30.27, zc+.05, .02, 'grey'); B.loft([[(q*1.25, 29.2, zc-.5), (q*2.25, 29.2, zc-.5), (q*2.25, 29.2, zc+.7), (q*1.25, 29.2, zc+.7)], [(q*1.2, 28.5, zc-.2), (q*1.4, 28.5, zc-.2), (q*1.4, 28.5, zc+.4), (q*1.2, 28.5, zc+.4)]], 'smooth'); B.cyl(.29, 2.1, q*3.2, 29.62, zc+.1, 'x', 24, .05, 'smooth'); B.cyl(.34, .2, q*2.4, 29.62, zc+.1, 'x', 24, .03, 'smooth')
        for x in (2.85, 3.65): B.cyl(.17, .42, q*x, 29.62, zc+.5, 'z', 18, .03, 'grey'); B.cyl(.11, .02, q*x, 29.62, zc+.72, 'z', 16, 0, 'glass')
        B.box(.55, .5, .6, q*1.5, 28.95, zc+.7, .04, 'smooth'); B.push(T(0, 0, zc) @ RY(q*2.5)); B.rungs(0, 28.1, 32.3, 1.4, 'z+', .38, .3, .11); B.pop()
    for d, w, h, y in ((1, 4.45, 2.0, 31.32), (-1, 3.95, 1.85, 31.2)): mattress(B, 0, y, zc+d*1.95, w, h, 0 if d > 0 else pi); [B.beam((q*.95, y+u, zc+d*1.0), (q*1.0, y+u, zc+d*1.9), .07, .08, 'grey') for q in (-1, 1) for u in (-.7, .7)]; [B.beam((q*w*.47, y+u, zc+d*1.92), (q*1.1, y+u*.6, zc+d*.85), .05, .06, 'grey') for q in (-1, 1) for u in (-.7, .7)]
    B.lathe([(1.08, 32.3), (1.08, 33.15), (1.2, 33.2), (1.2, 33.28), (1.08, 33.32), (1.08, 34.02), (1.13, 34.05), (1.13, 34.13), (0, 34.16)], 0, 0, zc, 'y', 48, 'smooth')
    for k in range(8):
        B.push(T(0, 33.68, zc) @ RY(pi/8+k*pi/4)); B.box(.7, .6, .04, 0, 0, 1.06, .02, 'grey'); B.cube(.58, .48, .03, 0, 0, 1.09, 'glass'); B.pop()
    B.box(.42, .42, .42, 0, 34.34, zc+.1, .05, 'grey')
    # the balls of her flak directors on their flared posts, either side of her
    for sg in (1, -1): ball(B, sg*5.04, 22.49, D2-.02, 15.47, rng, sg)
    # her foremast, a stout raked pole from her superstructure deck up the back of the tower
    F0, F1 = (0, S1, 18.25), (0, 40.58, 18.2); at = lambda v: lerp(F0[2], F1[2], (v-F0[1])/(F1[1]-F0[1])); pole(B, F0, F1, table([(F0[1], .27), (26, .25), (32, .19), (36, .13), (40.6, .06)]), 20)
    [B.lathe([(.22, -.06), (.44, -.05), (.44, .05), (.22, .06)], 0, v, at(v), 'y', 20, 'grey') for v in (17.0, 20.9, 23.6, 25.6)]
    for v in (19.9+.55, 22.4, 24.2): [B.loft([[(q*.9, v, 19.1), (q*1.0, v-.1, 19.1)], [(q*.2, v, at(v)+.3), (q*.25, v-.1, at(v)+.3)]], 'grey', caps=False) for q in ()]; B.prism([(-.9, 19.15), (.9, 19.15), (.3, at(v)+.25), (-.3, at(v)+.25)], v-.07, v, 'grey')
    for q in (-1, 1): B.tube([(q*2.3, TB-.15, 19.3), (q*.2, TB-.3, at(TB))], .07, 8, 'grey')
    yard_on(B, 34.6, at(34.6)-.12, 2.8, .055); B.rungs(0, S1, 36.0, at(28)-.34, 'z-', .36, .34, .12) if False else ladder_(B, lambda v: at(v)-lerp(.42, .2, (v-16)/22), 17, 36.5)


def ladder_(p, zf, y0, y1, w=.17):
    "a ship's ladder up a raked mast"
    [p.tube([(q*w, y, zf(y)) for y in (y0, (y0+y1)/2, y1)], .018, 5, 'rail') for q in (-1, 1)]; n = int((y1-y0)/.34); [p.rod((-w, lerp(y0, y1, i/n), zf(lerp(y0, y1, i/n))), (w, lerp(y0, y1, i/n), zf(lerp(y0, y1, i/n))), .012, 4, 'rail') for i in range(n+1)]


def ball(p, x, z, y0, yc, rng, sg, r=2.0, a=1.52):
    "a flak director in its ball, drawn in the plain round plate her pictures show: a flared post, a girdle, the two eyes of its rangefinder in their cut-outs"
    f = yc-1.5; p.lathe([(a+.1, y0-.02), (a+.1, y0+.1), (a, y0+.16), (a, f-.75), (a+.05, f-.45), (a+.2, f-.1), (a+.28, f+.12), (a+.28, f+.3), (a+.1, f+.36)], x, 0, z, 'y', 52, 'grey'); [p.ring(a+.005, .02, x, v, z, 'y', 44, 4, 'grey') for v in (y0+1.9, y0+.16)]
    with p.at(T(x, yc, z)):
        p.lathe([(0, -r)]+[(r*math.cos(t), r*math.sin(t)) for t in [lerp(-pi/2, pi/2, i/22) for i in range(1, 22)]]+[(0, r)], ax='y', seg=52, mat='smooth')
        for e in (.5, 1.57, 2.64, 3.67, 4.71, 5.76): p.tube([(r*1.003*math.cos(t)*math.sin(e), r*1.003*math.sin(t), r*1.003*math.cos(t)*math.cos(e)) for t in [lerp(-.72, 1.3, i/12) for i in range(13)]], .016, 4, 'grey')
        for q in (-1, 1):
            e = .62; d = Vector((q*math.cos(e), .36, .12)); p.cyl(.3, .5, q*(r-.18), .72, .1, 'x', 24, .05, 'smooth'); p.cyl(.2, .75, q*(r+.2), .72, .1, 'x', 20, .03, 'grey'); p.cyl(.23, .1, q*(r+.5), .72, .1, 'x', 20, .02, 'grey'); p.cyl(.15, .02, q*(r+.56), .72, .1, 'x', 18, 0, 'glass'); p.cyl(.1, .12, q*(r+.38), .72, .32, 'z', 12, .01, 'grey'); p.cyl(.07, .02, q*(r+.38), .72, .39, 'z', 12, 0, 'glass')
        p.lathe([(.16, 0), (.16, .14), (.1, .16), (.1, .34), (.14, .36), (.14, .44), (0, .46)], .1, r-.03, -.1, 'y', 14, 'grey'); p.box(.5, .1, .5, -.3, r*.965, .2, .03, 'grey', RZ(.16))
    [p.tube([(x+math.sin(t)*(a+.05), y0+.15, z+math.cos(t)*(a+.05)), (x+math.sin(t)*(a+.05), f-.5, z+math.cos(t)*(a+.05))], .04, 6, 'grey') for t in (sg*.6, sg*.72, sg*2.3)]; hose_(p, x+math.sin(sg*1.1)*a, y0+1.4, z+math.cos(1.1)*a, sg*1.1); p.push(T(x, y0+.14, z) @ RY(sg*pi/2)); p.door(0, 0, a-.01, 'z+', .62, 1.5); p.pop(); p.push(T(x, 0, z) @ RY(sg*2.7)); p.rungs(0, y0+.3, f-1.2, a, 'z+', .4, .33, .13); p.pop()


# ---- her uptakes and her funnel -----------------------------------------------------------------------------------------------------------
def fo(w, za, zf, n=9, e=2.35):
    """A round-ended oblong: half breadth w, from za to zf, each end an ellipse e deep."""
    a = [(w*math.cos(pi/2*i/n), zf-e+e*math.sin(pi/2*i/n)) for i in range(n+1)]; b = [(w*math.cos(pi/2*i/n), za+e-e*math.sin(pi/2*i/n)) for i in range(n+1)]
    r = b[::-1]+[(w, lerp(za+e, zf-e, t)) for t in (.25, .5, .75)]+a; return r+[(-x, z) for x, z in r[1:-1][::-1]]


PL = [(0, 2.55), (1.9, 2.75), (3.0, 3.6), (4.3, 5.2), (5.05, 7.0), (5.15, 8.4), (4.6, 9.6), (3.7, 10.35), (3.05, 11.2), (2.9, 12.4), (2.85, 14.0), (2.2, 15.0), (1.3, 15.3), (0, 15.35)]


def funnel(out):
    A = P('Funnel'); out.append(A); A.crease = 30; ring = lambda w, v, za, zf, e=2.35: lay(fo(w, za, zf, e=e), v); Z0, Z1 = 4.75, 14.25
    # the trunk of her uptakes: it comes up out of her deck as broad as her boiler rooms and sweeps in and aft to her funnel's foot
    b = d1(0, 12); A.loft([ring(3.35, b-.05, 4.35, 19.0, 2.6), ring(3.3, b+.5, 4.35, 18.5, 2.6), ring(3.05, 9.6, 4.4, 17.45, 2.55), ring(2.75, 11.0, 4.55, 15.8, 2.45), ring(2.42, 12.1, 4.65, 14.65), ring(2.2, 12.62, Z0, Z1), ring(2.2, 20.0, Z0, Z1), ring(2.16, 20.14, Z0+.03, Z1-.03)], 'grey', caps=False)
    for v, w, za, zf in ((9.9, 3.0, 4.42, 17.1), (12.75, 2.2, Z0, Z1), (13.9, 2.2, Z0, Z1), (15.2, 2.2, Z0, Z1), (18.6, 2.2, Z0, Z1), (19.85, 2.2, Z0, Z1)): A.tube(ring(w*1.004, v, za, zf), .024, 5, 'grey', closed=True)
    for v, k in ((13.4, .07), (14.6, .07), (18.9, .07)): A.tube([(x*(1+k), v, 9.5+(z-9.5)*(1+k*.4)) for x, _, z in ring(2.2, v, Z0, Z1)], .017, 5, 'rail', closed=True)     # the grab rods round it
    A.tube([(x*1.004, b+.06, z) for x, _, z in ring(3.35, b, 4.35, 19.0, 2.6)], .05, 5, 'dark', closed=True)
    # the shelf of her cap: a rolled lip, a row of bolts and clips, a low rail
    A.loft([ring(2.16, 20.14, Z0+.03, Z1-.03), ring(2.5, 20.24, 4.44, 14.56, 2.5), ring(2.56, 20.34, 4.38, 14.62, 2.5), ring(2.56, 20.5, 4.38, 14.62, 2.5), ring(2.48, 20.58, 4.46, 14.54, 2.5), ring(2.1, 20.6, 4.85, 14.15)], 'smooth', caps=False)
    sh = fo(2.48, 4.46, 14.54, e=2.5); [A.lathe([(.022, 0), (.022, .24), (0, .25)], x, 20.56, z, 'y', 6, 'grey') for x, z in sh[::2]]; A.tube(lay(sh, 20.8), .022, 5, 'rail', closed=True); [A.lathe([(.05, 0), (.05, .09), (0, .1)], x*.95, 20.58, 9.5+(z-9.5)*.97, 'y', 8, 'dark') for x, z in sh]
    for sg in (1, -1): [A.box(.14, .24, .16, sg*2.12, 20.78, z, .02, 'dark') for z in (5.6, 6.1, 6.9, 7.5, 8.1, 8.9, 10.4, 11.0, 11.6, 12.3, 12.9)]
    # the cap itself: its front curves up and over, its mouth raked down aft, a lattice of bars across it
    rise = lambda z: 20.98+max(0, z-4.8)*.388; base = fo(2.1, 4.85, 14.15); mid = fo(2.08, 4.9, 13.95); mid2 = fo(2.0, 5.0, 13.4, e=2.2); rm = fo(1.82, 4.82, 12.45, e=2.0); N = len(base)
    C = [lay(base, 20.58), [(x, lerp(20.58, rise(z), .3), z) for x, z in mid], [(x, lerp(20.58, rise(z), .72), z) for x, z in mid2], [(x, rise(z), z) for x, z in rm]]; A.loft(C, 'deck', caps=False)
    inn = [[(x*.955, rise(z)+.015, 8.8+(z-8.8)*.97) for x, z in rm], [(x*.95, 20.75, 8.8+(z-8.8)*.965) for x, z in rm]]; A.loft([C[-1], inn[0], inn[1]], 'black', caps=False); A.add(inn[1], [tuple(range(N)), tuple(range(N))[::-1]], 'black'); A.tube([(x, rise(z)+.02, z) for x, z in rm], .055, 7, 'smooth', closed=True); A.tube([(x*1.03, rise(z)+.3, z) for x, z in rm[2:-2]], .02, 5, 'rail'); [A.rod((x, rise(z), z), (x*1.03, rise(z)+.3, z), .018, 5, 'rail') for x, z in rm[2:-2:3]]
    for z in (6.5, 7.7, 8.9, 10.1, 11.3): A.beam((-1.72, rise(z)-.12, z), (1.72, rise(z)-.12, z), .06, .2, 'dark')
    for x in (-.85, 0, .85): A.beam((x, rise(5.5)-.1, 5.5), (x, rise(12.1)-.1, 12.1), .06, .2, 'dark')
    for t in (.3, .62): A.tube([(x*1.002, y, z) for x, y, z in [tuple(lerp(u, v, t) for u, v in zip(a, c)) for a, c in zip(C[1], C[2])]], .012, 4, 'grey', closed=True)
    # her platform: a long bay each side for the big lamp, a beak aft for a light gun, canvas stretched along its rails
    o = [PL[0]]+[(-x, z) for x, z in PL[1:-1]]+[PL[-1]]+[(x, z) for x, z in PL[1:-1][::-1]]; deck_plate(A, o, FL, .11, 'deck')
    top = lambda x, z: 17.72+max(0, 6.2-z)*.12+max(0, z-13.6)*.22; f = smooth_(PL[1:], 2)
    for sg in (1, -1):
        q = side(f, sg); sheet_(A, [[(x, FL-.14, z) for x, z in q], [(x*1.03, top(x, z), 9+(z-9)*1.012) for x, z in q]], 'grey'); sheet_(A, [[(x*1.03, top(x, z), 9+(z-9)*1.012) for x, z in q], [(x*1.0, FL-.12, z) for x, z in [(a*.985, 9+(b-9)*.99) for a, b in q]]], 'grey'); A.tube([(x*1.032, top(x, z), 9+(z-9)*1.012) for x, z in q], .035, 6, 'grey'); A.tube([(x, FL-.14, z) for x, z in q], .035, 5, 'grey')
        [A.rod((x*1.01, FL, z), (x*1.025, top(x, z), 9+(z-9)*1.012), .022, 5, 'grey') for x, z in q[::3]]
        LAMPS.append((sg*4.05, FL+.02, 8.0, sg)); z = 3.7; A.lathe([(.55, -.02), (.55, .05), (0, .05)], sg*1.35, FL, z, 'y', 28, 'grey')
        for z, x1 in ((5.6, 4.0), (7.2, 4.9), (8.8, 4.9), (10.3, 3.6), (12.4, 2.8)): bracket(A, (sg*2.18, z), (sg*x1, z), FL-.12, 1.1, .05)
        bracket(A, (sg*.8, 4.9), (sg*.8, 2.9), FL-.12, 1.1, .05); bracket(A, (sg*.8, 14.1), (sg*.8, 15.2), FL-.12, 1.0, .05)
        # the folding stage under the lamp, the pipes and ladders up her, the sirens before her cap
        A.prism(side([(2.25, 6.5), (4.4, 6.9), (4.4, 7.9), (2.25, 8.5)], sg), 15.3, 15.38, 'dark'); lines_on(A, side([(4.35, 6.95), (4.35, 7.85)], sg), 15.38, h=.7, every=.9); A.rod((sg*4.2, 15.3, 7.4), (sg*2.2, 14.4, 7.4), .035, 5, 'grey')
        for z, r in ((6.6, .07), (7.9, .11), (8.25, .07), (12.0, .05)): x = sg*(2.22+r); A.tube([(sg*(3.1+r), b+.4, z), (sg*(2.85+r), 10.6, z), (x, 12.7, z), (x, FL-.2, z)], r, 8, 'grey'); A.tube([(x, FL+.1, z), (x, 20.05, z)], r, 8, 'grey')
        A.rungs(sg*2.2, 12.9, 20.0, 10.6, X_(sg), .44, .33, .14); ladder = [(3.15, b+.5), (2.9, 10.2), (2.3, 12.75)]; [A.tube([(sg*(x+.14), y, 10.6+e*.22) for x, y in ladder], .02, 5, 'rail') for e in (-1, 1)]; [A.rod((sg*(lerp(3.15, 2.3, t)+.14+.1*math.sin(pi*t)), lerp(b+.5, 12.75, t), 10.38), (sg*(lerp(3.15, 2.3, t)+.14+.1*math.sin(pi*t)), lerp(b+.5, 12.75, t), 10.82), .014, 4, 'rail') for t in [k/12 for k in range(13)]]
        for z, v in ((Z1+.2, 18.9), (Z1+.2, 15.0), (Z1-.5, 13.2), (Z0+.4, 18.9), (Z0+.3, 13.4)): A.tube([(sg*(1.0+.6*math.cos(t)), v+.55*math.sin(t), z+(.35 if z > 9 else -.35)*math.sin(t/2)) for t in [2*pi*k/14 for k in range(14)]], .018, 5, 'rail', closed=True)
        siren_(A, sg*.95, 19.0, 14.75); ready_box(A, sg*2.3, FL, 4.3, .8, .9, .5, sg*.7); ready_box(A, sg*3.4, FL, 5.3, .7, .65, .4, sg*.7); sights(A, sg*3.9, FL-.1, 6.1, sg*1.8); jbox(A, sg*2.2, FL+1.2, 9.4, sg*pi/2, .28, .4, .5, 2); valve(A, sg*2.2, 14.3, 9.2, sg*pi/2, .15, 1.0, .85); mushroom(A, sg*3.4, FL, 9.4, .2, .5)
        # the tall square vents that stand against the trunk, their mouths cut on the slope
        for za, zf, x1 in ((14.15, 15.45, 2.95), (5.35, 7.05, 2.95)):
            x0 = 2.0; zf = za+1.0 if za > 10 else zf; q = [(x0, za), (x1, za), (x1, zf), (x0, zf)]; A.prism(side(q, sg), b-.05, 12.0, 'grey', bottom=False, top=False); A.loft([lay(side(q, sg), 12.0), [(sg*(x1+.12 if a > 2.5 else a), 12.72 if a > 2.5 else 12.9, lerp(za-.07, zf+.07, (z-za)/(zf-za))) for a, z in q]], 'grey'); A.cube(.04, .42, zf-za-.1, sg*(x1+.075), 12.38, (za+zf)/2, 'black'); [A.cube(.05, .035, zf-za-.1, sg*(x1+.09), 12.24+.14*k, (za+zf)/2, 'grey') for k in range(3)]; footband(A, side(q, sg), b); hose_(A, sg*(x1+.01), 9.6, (za+zf)/2, sg*pi/2)
        # the long low locker in the lee of it, the louvred casing forward
        A.box(1.0, 1.5, 4.0, sg*3.75, b+.75, 9.8, .08, 'grey'); [A.cube(.03, .05, 3.7, sg*4.26, b+.35+.2*k, 9.8, 'dark') for k in range(5)]; A.loft([lay(side([(4.9, 19.6), (6.0, 19.6), (6.0, 20.5), (4.9, 20.5)], sg), d1(0, 20)), lay(side([(4.9, 19.6), (6.0, 19.6), (6.0, 20.5), (4.9, 20.5)], sg), 9.7), lay(side([(5.1, 19.7), (5.8, 19.7), (5.8, 20.4), (5.1, 20.4)], sg), 10.05)], 'grey') if False else None
    # the gangway from its fore end across to the tower
    g = [(.55, 15.3), (.55, 16.7)]; deck_plate(A, mirror(g), FL, .07, 'dark'); [lines_on(A, [(q*.5, 15.4), (q*.5, 16.6)], FL, h=.95, every=.6) for q in (-1, 1)]; [A.beam((q*.4, FL-.12, 15.1), (q*.4, FL-.12, 16.7), .07, .14, 'grey') for q in (-1, 1)]; [A.rod((q*.45, S1, 16.45), (q*.45, FL-.1, 16.55), .05, 6, 'grey') for q in (-1, 1)]; A.stairs((1.6, S1, 18.0), (1.6, FL, 16.4), .5) if False else None


# ---- her mainmast ---------------------------------------------------------------------------------------------------------------------------------
MS = [(0, -16.3), (2.5, -16.3), (2.85, -17.4), (2.9, -18.9), (2.4, -20.1), (1.62, -20.7), (1.7, -21.6), (1.3, -22.5), (.6, -22.9), (0, -23.0)]


def mainmast(out):
    N = P('Mainmast'); out.append(N); zm = -17.55; D1 = d1(0, zm); pole(N, (0, D1, zm), (0, 28.6, zm), table([(D1, .45), (20, .4), (28.6, .3)]), 24); N.lathe([(.75, 0), (.75, .1), (.55, .2), (.5, .5), (0, .5)], 0, D1, zm, 'y', 28, 'grey'); N.tube([(.5, D1, zm+.35), (.5, 24.4, zm+.35)], .16, 12, 'grey'); N.lathe([(.2, 0), (.2, .12), (0, .2)], .5, 24.4, zm+.35, 'y', 12, 'grey')
    for a, b in (((4.8, D1, -17.3), (.2, 26.4, -17.45)), ((-4.8, D1, -17.3), (-.2, 26.4, -17.45)), ((0, E2, -22.9), (0, 27.6, zm-.3))):
        if a[0]: [N.tube([tuple(lerp(p_, q_, t)+(.33*math.cos(k) if i == 2 else .33*math.sin(k) if not i else 0) for i, (p_, q_) in enumerate(zip(a, b))) for t in (.02, .93)], .06, 6, 'grey') for k in (.5, 2.4)]
        r = .28 if a[0] else .3; N.tube([a, b], r, 16, 'grey'); N.lathe([(.5, 0), (.5, .08), (.36, .16), (.34, .4)], a[0], a[1], a[2], 'y', 20, 'grey'); [N.lathe([(r+.03, -.05), (r+.06, 0), (r+.03, .05)], *(lerp(p_, q_, t) for p_, q_ in zip(a, b)), 'y', 16, 'grey') for t in (.2, .45, .7, .9)]
    at = lambda v: lerp(-22.9, zm-.3, (v-E2)/(27.6-E2)); ladder_(N, lambda v: at(v)-.44, E2+.4, 27.0); N.tube([(.42, E2+.6, at(E2+.6)), (.42, 25.4, at(25.4))], .1, 9, 'grey')
    # the lamps' stage between its legs: canvas round a boat-shaped floor drawn in at the waist
    o = [MS[0]]+[(-x, z) for x, z in MS[1:-1]]+[MS[-1]]+[(x, z) for x, z in MS[1:-1][::-1]]; deck_plate(N, o[::-1], MA, .11, 'deck')
    for sg in (1, -1):
        q = smooth_(MS[1:], 2); q = side(q, sg); sheet_(N, [lay(q, MA-.12), [(x*1.03, MA+1.0, -19+(z+19)*1.02) for x, z in q]], 'grey'); sheet_(N, [[(x*1.03, MA+1.0, -19+(z+19)*1.02) for x, z in q], lay([(x*.985, -19+(z+19)*.99) for x, z in q], MA-.1)], 'grey'); N.tube([(x*1.032, MA+1.0, -19+(z+19)*1.02) for x, z in q], .035, 6, 'grey'); N.tube(lay(q, MA-.12), .035, 5, 'grey'); [N.rod((x, MA, z), (x*1.03, MA+1.0, -19+(z+19)*1.02), .02, 5, 'grey') for x, z in q[::3]]
        LAMPS.append((sg*1.5, MA+.02, -18.9, sg)); N.rod((sg*.3, MA-2.0, zm), (sg*2.5, MA-.1, -17.0), .08, 8, 'grey'); N.rod((sg*.2, MA-1.6, -21.6), (sg*1.6, MA-.1, -19.9), .07, 8, 'grey'); N.beam((sg*2.3, MA-.18, -16.5), (sg*1.5, MA-.18, -21.8), .08, .16, 'grey'); N.beam((sg*.2, MA-.2, -18.6), (sg*2.8, MA-.2, -18.6), .1, .18, 'grey'); N.lathe([(.07, 0), (.07, 1.2), (.1, 1.22), (.1, 1.3)], sg*1.15, MA, -22.2, 'y', 10, 'grey'); N.box(.3, .34, .24, sg*1.15, MA+1.45, -22.2, .04, 'grey')
    v = 13.0; N.beam((-3.5, v, zm-.45), (3.5, v, zm-.1), .14, .18, 'grey'); N.beam((0, v, zm-.3), (0, v, -22.9), .14, .18, 'grey'); [N.lathe([(.44, -.06), (.52, -.05), (.52, .05), (.44, .06)], 0, u, zm, 'y', 22, 'grey') for u in (10.5, 15.0, 19.0, 23.0)]; N.rungs(0, D1+.4, 15.6, zm+.45, 'z+', .4, .34, .12)
    # the small stage at the head of the legs, the topmast, the crow's nest and the yards
    o = [(-.95, zm-1.5), (.95, zm-1.5), (1.2, zm-.4), (.95, zm+.9), (-.95, zm+.9), (-1.2, zm-.4)]; deck_plate(N, o[::-1], 27.6, .09, 'dark'); lines_on(N, [(a*.95, b) for a, b in o+o[:1]], 27.6, h=1.0, every=.9); N.loft([lay([(a*.5, zm+(b-zm)*.6) for a, b in o[::-1]], 27.52), lay([(a*.25, zm+(b-zm)*.2) for a, b in o[::-1]], 26.6)], 'grey')
    zt = zm+.2; pole(N, (0, 27.4, zt), (0, 48.3, -17.62), table([(27.4, .25), (37, .19), (45, .1), (48.3, .05)]), 14); tz = lambda v: lerp(zt, -17.62, (v-27.4)/20.9); [N.cube(.3, .14, .6, 0, u, zm+.2, 'grey') for u in (27.9, 28.5)]; ladder_(N, lambda v: tz(v)+.27, 28.6, 37.0)
    N.lathe([(.35, 0), (.8, .5), (.85, .52), (.85, 1.65), (.8, 1.65), (.8, .56), (0, .56)], 0, 38.2, tz(38.5), 'y', 28, 'grey'); N.ring(.86, .03, 0, 39.85, tz(38.5), 'y', 28, 5, 'grey'); yard_on(N, 37.74, tz(37.7)-.1, 4.7, .075); yard_on(N, 45.0, tz(45)-.04, 1.5, .045); N.tube([(0, 36.9, zm), (0, 38.0, zm-4.1)], .065, 8, 'grey'); N.rod((0, 40.2, zm), (0, 38.05, zm-4.0), .015, 4, 'rail')
    # the raft house abaft it: rafts three deep each side on its roof, reels and lockers between
    h = [(2.55, -26.9), (2.55, -24.9)]; hv = 12.9
    for sg in (1, -1):
        q = side([(.9, -27.1), (2.5, -27.1), (2.5, -24.7), (.9, -24.7)], sg); N.prism(q, E2, hv-.05, 'grey', bottom=False, top=False); footband(N, q, E2); deck_plate(N, [(x+(.1 if abs(x) > 1 else 0)*sg, -25.9+(z+25.9)*1.08) for x, z in q], hv, .08); [raft(N, sg*1.75, hv+.04+.4*k, -25.9, 1.5, 1.9) for k in range(3)]; lines_on(N, side([(1.0, -27.2), (2.55, -27.2), (2.55, -24.6), (1.0, -24.6)], sg), hv, h=.95, every=1.0); port_(N, sg*2.5, E2+1.9, -26.3, sg*pi/2); N.rungs(sg*2.5, E2+.3, hv-.1, -25.1, X_(sg), .4, .33, .12)
        q = side([(1.1, -22.2), (2.4, -22.2), (2.4, -20.6), (1.1, -20.6)], sg); N.prism(q, D1, 11.2, 'grey', bottom=False, top=False); deck_plate(N, q, 11.25, .07); footband(N, q, D1); [raft(N, sg*1.75, 11.3+.4*k, -21.4, 1.4, 1.5) for k in range(3)]; cable_drum(N, sg*3.3, D1, -18.4, 0, .5, .9)


# ---- her after house ------------------------------------------------------------------------------------------------------------------------------------------
AL = [(0, -44.5), (2.1, -44.35), (5.85, -40.55), (5.7, -37.8), (5.2, -36.4), (4.45, -32.6), (4.45, -18.4)]                      # its lower storey
AU = [(0, -36.95), (3.62, -36.92), (3.62, -30.2)]                                                                                      # the upper, a plain box
OV = [(0, -38.25), (.9, -38.0), (1.5, -37.2), (1.78, -36.0), (1.8, -34.6), (1.7, -33.0), (1.3, -32.0), (.7, -31.5), (0, -31.4)]       # the round house on that
WG = [(3.62, -36.94), (1.95, -39.2), (1.75, -39.9), (1.85, -41.6), (1.6, -42.5), (.9, -43.15), (0, -43.3)]                         # the bulwark drawn out into the pod over her stern guns


def after_house(out):
    A = P('After_House'); out.append(A); A.crease = 24; D1 = 7.5; o = [AL[0]]+[(-x, z) for x, z in AL[1:]]+AL[1:][::-1]; o = o[::-1]; A.prism(o, lambda x, z: d1(x, z)-.02, E2-.06, 'grey', bottom=False, top=False); A.tube([(x*1.003, d1(x, z)+.05, z) for x, z in o], .045, 5, 'dark', closed=True); footband(A, o, d1)
    fit(A, AL, d1, E2-.05, [(1, .15, 'd'), (1, .8, 'r'), (2, .4, 'g'), (3, .5, 's'), (4, .25, 'h'), (4, .55, 'g'), (4, .8, 's'), (5, .1, 's'), (5, .25, 'd'), (5, .36, 's'), (5, .5, 'g'), (5, .62, 's'), (5, .78, 'd'), (5, .92, 's')])
    dk = [(0, -44.6), (2.15, -44.42), (5.92, -40.6), (5.78, -37.8), (5.72, -33.6), (5.0, -31.4), (4.6, -23.6), (4.6, -18.2)]; deck_plate(A, [dk[0]]+[(-x, z) for x, z in dk[1:]]+dk[1:][::-1], E2, .1, 'wood')
    # the bulwark round her stern guns, low abreast them, higher right aft, as they fire over Caesar
    for sg in (1, -1):
        S_ = lambda q: side(q, sg); rim(A, S_([(5.2, -36.9), (5.85, -38.6), (5.9, -40.55), (3.6, -42.95)]), E2-.1, 10.85, .03, every=1.15); shield(A, S_([(3.6, -42.95), (2.12, -44.4), (0, -44.57)]), E2-.1, 11.55, every=1.1); lines_on(A, S_([(5.6, -36.6), (5.6, -33.7), (4.95, -31.5)]), E2, every=1.25); lines_on(A, S_([(4.5, -23.0), (4.5, -18.3)]), E2, every=1.3)
        # the twin locker that stands on deck against it, the ladder beside, its rafts in racks
        for z in (-37.45, -38.75): A.box(.95, 1.95, 1.24, sg*5.95, D1+.97, z, .03, 'grey'); A.box(1.05, .06, 1.3, sg*5.97, D1+1.97, z, .015, 'grey'); A.cube(.03, 1.6, .9, sg*6.43, D1+.95, z, 'grey')
        [raftrack(A, sg*3.64, E2, z, sg*pi/2) for z in (-36.1, -34.45)]; raftrack(A, sg*2.3, E2, -36.98, pi, 9, 1.5); A.push(T(sg*3.0, E2+.12, -36.95) @ RY(pi)); A.door(0, 0, 0, 'z+', .7, 1.6) if sg < 0 else None; A.pop()
        A.box(1.3, 1.1, .9, sg*2.7, E2+.55, -39.0, .05, 'grey', RY(sg*.4)); ready_box(A, sg*.9, E2, -43.6, .9, .7, .42, pi)
        # the sponsons of plate run out either side by her mainmast, a light gun on each
        g = [(3.5, -31.2), (4.4, -30.56), (5.63, -29.2), (5.95, -27.5), (5.8, -25.87), (4.8, -25.2), (3.5, -25.2)]; v = 10.18; deck_plate(A, S_(g), v, .1, 'wood'); rim(A, S_(smooth_(g[1:6], 2)), v-.35, 11.32, .03, every=1.0); A.loft([lay(S_(g), v-.1), lay(S_([(4.42, -30.4), (4.42, -30.0), (4.42, -29), (4.42, -27.6), (4.42, -26.4), (4.42, -25.6), (4.42, -25.4)]), 8.9)], 'grey', caps=False)
        x, z = 4.55, -28.1; A.lathe([(.95, -.02), (.95, .06), (0, .06)], sg*x, v, z, 'y', 32, 'grey'); ready_box(A, sg*3.3, v, -29.9, .9, .75, .45, sg*pi/2); A.box(.8, 1.9, .75, sg*3.05, E2+.95, -28.4, .03, 'grey')
        # the stairs up to it beside her flak director, the canvas-sided bay forward of it
        A.stairs((sg*6.2, d1(0, -25), -23.6), (sg*5.2, v-.3, -25.6), .62) if False else A.stairs((sg*6.3, d1(0, -24), -22.4), (sg*5.1, E2, -24.3), .66); q = [(4.5, -23.4), (5.9, -23.2), (5.9, -21.2), (4.5, -21.0)]; deck_plate(A, S_(q), E2, .1, 'lino'); shield(A, S_(q[:0]+[(5.85, -23.1), (5.85, -21.25), (4.6, -21.05)]), E2-.1, E2+1.15, every=1.0); [bracket(A, (sg*4.45, z), (sg*5.8, z), E2-.1, .8, .05) for z in (-22.8, -21.4)]; sights(A, sg*5.4, E2+.3, -22.9, sg*1.8)
        hose_(A, sg*3.64, E2+1.55, -32.9, sg*pi/2); port_(A, sg*3.62, E2+2.2, -33.2, sg*pi/2); grille(A, sg*3.63, E2+1.5, -33.9+.1, sg*pi/2, .62, .36); A.locker(sg*2.5, E2, -23.2, 1.0, .8, .45, 0, 'grey'); cowl(A, sg*3.6, E2, -22.0, sg*2.4, .24, 1.25); mushroom(A, sg*1.3, E2, -28.6, .24, .7)
        [A.box(.7, .5, .55, sg*4.95, E2+.3, z, .03, 'grey') for z in (-31.0,)]
    up = [AU[0]]+[(-x, z) for x, z in AU[1:]]+AU[1:][::-1]; up = up[::-1]; A.prism(up, E2-.02, E3-.06, 'grey', bottom=False, top=False); footband(A, up, E2)
    # its deck and the bulwark that runs right round and out over her stern in a boat-shaped pod, on a post
    w = smooth_(WG, 2); pod = [(x, z) for x, z in AU[1:][::-1]]+w[1:]; fl = pod+[(-x, z) for x, z in pod[:-1][::-1]]; fl = fl[::-1]; deck_plate(A, fl, E3, .1, 'lino')
    for sg in (1, -1):
        rim(A, side([(3.62, -30.2), (3.62, -36.94)], sg), E3-.1, 13.07, .03, every=1.2); k = len(w); q = side(w, sg); hi = [13.07+.5*min(1, i/(k*.35)) for i in range(k)]; sheet_(A, [[(x, E3-.55 if z < -38.6 else lerp(E3-.1, E3-.55, (-36.94-z)/1.66), z) for x, z in q], [(x, y, z) for (x, z), y in zip(q, hi)]], 'grey'); sheet_(A, [[(x, y, z) for (x, z), y in zip(q, hi)], lay([(x*.985, -38+(z+38)*.992) for x, z in q], E3-.1)], 'grey'); A.tube([(x*1.01, y, z) for (x, z), y in zip(q, hi)], .035, 6, 'grey')
        rim(A, side([(3.62, -30.2), (2.6, -30.15)], sg), E3-.1, 13.07, 0, every=1.0); A.prism(side([(2.55, -30.2), (3.6, -30.2), (3.6, -30.1), (2.55, -30.1)], sg), E3, 13.0, 'grey', bottom=False) if False else None; A.prism(side([(2.2, -31.2), (3.55, -31.2), (3.55, -31.12), (2.2, -31.12)], sg), E3, 13.35, 'grey', bottom=False)
        sights(A, sg*3.1, E3+.1, -35.9, sg*2.0); sights(A, sg*3.1, E3+.1, -30.7, sg*1.2); sights(A, sg*.95, E3+.1, -41.5, sg*2.5); A.lathe([(.55, -.02), (.55, .05), (0, .05)], sg*2.72, E3, -32.9, 'y', 28, 'grey')
    A.loft([lay([(x*.98, -38+(z+38)*.99) for x, z in w[2:]+[(-a, b) for a, b in w[2:-1][::-1]]], E3-.52), lay([(x*.98, -38+(z+38)*.99) for x, z in w[2:]+[(-a, b) for a, b in w[2:-1][::-1]]], E3-.12)], 'grey') if False else A.prism((w[2:]+[(-a, b) for a, b in w[2:-1][::-1]])[::-1], E3-.55, E3-.45, 'grey'); [A.beam((q*.95, E2, -42.2), (q*.95, E3-.5, -42.2), .2, .2, 'grey') for q in (-1, 1)]; pelorus(A, 0, E3, -42.3); A.box(.8, .7, .6, 0, E3+.35, -40.9, .04, 'grey')
    # the round house on that deck, its flat roof with two sights; the after tower standing in its fore end
    whole = lambda h: h+[(-x, z) for x, z in h[1:-1][::-1]]; r = lambda v, k=1: lay(grow(whole(OV), k, -34.8), v); A.loft([r(E3), r(E4-.1), r(E4, .985)], 'grey', caps=False); deck_plate(A, grow(whole(OV), .985, -34.8), E4+.01, .05, 'deck'); A.tube(r(E4-.06, 1.01), .035, 5, 'grey', closed=True); footband(A, whole(OV), E3)
    for sg in (1, -1):
        for i, t in ((2, .5), (3, .6), (5, .5)):
            with A.at(wall_at(A, E4-.42, OV, i, t, sg)): A.cube(.34, .07, .04, 0, 0, .02, 'black'); A.cube(.44, .03, .1, 0, .07, .04, 'grey')
        A.push(T(sg*1.8, E3+.12, -35.6) @ RY(sg*pi/2)); A.door(0, 0, 0, 'z+', .66, 1.55); A.pop()
    for z, h in ((-36.1, .95), (-37.3, .5)): A.lathe([(.36, 0), (.36, .08), (.26, .14), (.24, h*.6), (.16, h*.64), (.16, h), (.22, h+.03), (.22, h+.2), (0, h+.22)], 0, E4+.01, z, 'y', 20, 'dark')
    zc = -33.2; A.lathe([(1.5, E4), (1.5, E4+.12), (1.36, E4+.2), (1.36, 18.85), (1.3, 18.97), (0, 18.97)], 0, 0, zc, 'y', 56, 'smooth'); [A.ring(1.365, .018, 0, v, zc, 'y', 56, 4, 'grey') for v in (15.6, 17.9)]; A.rungs(-.0, E4+.3, 18.9, zc+1.36, 'z+', .38, .3, .11); A.push(T(0, 0, zc) @ RY(.9)); A.rungs(0, E4+.3, 18.9, 1.36, 'z+', .38, .3, .11); A.pop()
    for q in (-1, 1):
        A.box(1.05, 1.15, 1.25, q*1.7, 16.42, zc-.1, .06, 'smooth'); A.box(1.2, .08, 1.4, q*1.73, 17.03, zc-.1, .02, 'grey'); A.loft([[(q*1.2, 15.9, zc-.6), (q*2.15, 15.9, zc-.6), (q*2.15, 15.9, zc+.4), (q*1.2, 15.9, zc+.4)], [(q*1.2, 15.2, zc-.3), (q*1.36, 15.2, zc-.3), (q*1.36, 15.2, zc+.2), (q*1.2, 15.2, zc+.2)]], 'smooth'); A.cyl(.32, 1.9, q*3.1, 16.3, zc-.1, 'x', 24, .05, 'smooth'); A.cyl(.38, .2, q*2.65, 16.3, zc-.1, 'x', 24, .03, 'smooth')
        for x in (2.8, 3.6): A.cyl(.18, .5, q*x, 16.3, zc-.52, 'z', 18, .03, 'grey'); A.cyl(.13, .02, q*x, 16.3, zc-.78, 'z', 16, 0, 'glass')
        A.cube(.05, .2, .2, q*1.35, 17.2, zc+.5, 'dark')
    mattress(A, 0, 17.75, zc-2.0, 3.95, 1.95, pi); [A.beam((q*.9, 17.75+u, zc-1.0), (q*.95, 17.75+u, zc-1.95), .07, .08, 'grey') for q in (-1, 1) for u in (-.7, .7)]; [A.beam((q*1.85, 17.75+u, zc-1.97), (q*1.05, 17.75+u*.6, zc-.85), .05, .06, 'grey') for q in (-1, 1) for u in (-.7, .7)]
    A.lathe([(.55, 18.97), (.55, 19.08), (.4, 19.12), (.24, 20.9), (.3, 20.94), (.3, 21.06), (.2, 21.1), (.16, 23.0), (.1, 25.9), (0, 25.95)], 0, 0, zc, 'y', 20, 'grey'); [A.side([(.38, 0), (.62, 0), (.24, 1.75), (.2, 1.75)], .03, 0, mat='grey') if False else None for _ in ()]
    for k in range(8): A.push(T(0, 19.05, zc) @ RY(k*pi/4)); A.side([(.3, 0), (.5, 0), (.25, 1.8), (.2, 1.8)], .035, 0, mat='grey'); A.pop()
    yard_on(A, 23.4, zc-.1, 1.7, .045); [A.rod((0, v, zc), (0, v, zc+.6), .03, 5, 'grey') for v in (19.9, 20.3, 20.7)]
    for sg in (1, -1): ball(A, sg*4.7, -20.55, d1(0, -20.5)-.02, 13.8, random.Random(11), sg)


# ---- her hangar and the stand of her catapult ------------------------------------------------------------------------------------------------------------
HA = [(4.05, -16.0), (4.05, -8.5), (5.65, -8.45), (5.65, 3.7), (4.6, 4.05), (0, 4.1)]
HS, LV = 10.35, 9.86                                                                     # the deck abaft the hall, the ledge along the foot of its sloping sides
CAT = (0, 13.0, -10.6)


def hangar(out):
    A = P('Hangar'); out.append(A); A.crease = 24; o = mirror(HA[1:]); b = lambda x, z: d1(x, z)-.02; A.prism(o, b, LV-.05, 'grey', bottom=False, top=False); A.tube([(x*1.002, d1(x, z)+.05, z) for x, z in o], .045, 5, 'dark', closed=True); footband(A, o, d1); h = mirror(HA[:2]); A.prism(h, b, HS-.06, 'grey', bottom=False, top=False); footband(A, h, d1); deck_plate(A, mirror([(4.3, -16.3), (4.3, -8.4)]), HS, .1, 'deck')
    fit(A, HA, d1, LV-.1, [(0, .15, 's'), (0, .32, 'd'), (0, .5, 's'), (0, .62, 's'), (0, .8, 'd'), (2, .06, 's'), (2, .56, 'd'), (2, .68, 's'), (2, .82, 'g'), (2, .92, 's')])
    z0, z1 = -8.5, 4.05; X0, X1, Y1, YC = 5.68, 4.38, 12.34, 13.0
    sec = [(X0, LV), (X0-.03, LV+.1), (X1, Y1), (X1-.02, Y1+.05), (0, YC)]; full = [(x, y) for x, y in sec]+[(-x, y) for x, y in sec[:-1][::-1]]; ring = lambda z: [(x, y, z) for x, y in full]
    A.loft([ring(z1), ring(z0)], 'grey', caps=False); n = len(full); [A.add(ring(z), [tuple(range(n)) if z > 0 else tuple(range(n))[::-1]], 'grey') for z in (z0, z1)]
    for sg in (1, -1):
        # the dark roof with its one long lap, the eaves' strip; the ledge, its little knees, the row of upright slats under it
        q = [(sg*(X1+.03), Y1+.07, z0-.04), (sg*(X1+.03), Y1+.07, z1+.04), (0, YC+.03, z1+.04), (0, YC+.03, z0-.04)]; A.add(q, [(0, 3, 2, 1) if sg < 0 else (0, 1, 2, 3)], 'deck'); k = .42; A.beam((sg*X1*k, lerp(YC, Y1, k)+.06, z0), (sg*X1*k, lerp(YC, Y1, k)+.06, z1), .12, .05, 'deck'); A.beam((sg*X1, Y1+.03, z0), (sg*X1, Y1+.03, z1), .09, .09, 'dark')
        deck_plate(A, side([(5.3, z0-.3), (6.3, z0-.3), (6.35, z1+.2), (4.9, z1+.55)], sg)[::1], LV, .08, 'deck')
        for z in (-7.9, -5.6, -3.3, -1.0, 1.3, 3.5): bracket(A, (sg*5.63, z), (sg*6.25, z), LV-.08, .42, .05); A.push(T(sg*X0, LV, z)); A.side([(-.03, 0), (.03, 0), (.03, .3), (-.03, .3)], .5, sg*.28, mat='grey'); A.pop()
        [A.box(.07, .72, .1, sg*5.68, LV-.52, -2.5-.29*i, .01, 'grey') for i in range(20)]; A.box(.05, .8, 5.9, sg*5.645, LV-.52, -5.25, .01, 'dark')
        # two banks of five louvres let into each sloping side, the coaming round them, the straps at its ends
        al = math.atan2(Y1-LV, X0-X1); nx, ny = math.sin(al), math.cos(al); at = lambda t, e=0: (sg*(lerp(X0, X1, t)+nx*e), lerp(LV, Y1, t)+ny*e)
        for za, zb in ((.65, 3.15), (-6.95, -4.4)):
            A.add([(*at(t, .012), z) for t, z in ((.3, za), (.3, zb), (.86, zb), (.86, za))], [(0, 1, 2, 3) if sg < 0 else (3, 2, 1, 0)], 'dark')
            for i in range(5): t = .34+.115*i; x, y = at(t, .07); A.push(T(x, y, (za+zb)/2) @ RZ(sg*-(pi/2-al))); A.box(.19, .1, zb-za, 0, .0, 0, .03, 'grey', RZ(sg*.5)); A.pop()
            for z in (za-.04, zb+.04): A.beam((*at(.28, .05), z), (*at(.88, .05), z), .06, .08, 'grey')
        for z in (z0+.12, -1.9, z1-.12): A.beam((*at(0, .02), z), (*at(1, .02), z), .22 if abs(z+1.9) > 1 else .05, .03, 'grey')
        x, y = at(.55, .03); A.push(T(x, y, -1.0) @ RZ(sg*-(pi/2-al))); A.box(.7, .05, .6, 0, 0, 0, .02, 'grey'); A.pop()
        A.rungs(sg*4.95, d1(0, 4)+.3, 12.2, 4.1, 'z+', .42, .33, .12); lines_on(A, side([(4.3, 3.9), (4.3, 2.6)], sg), Y1+.02, h=.9, every=1.2); lines_on(A, side([(4.2, -8.9), (4.2, -16.2)], sg), HS, every=1.5)
        for z in (-15.0, -13.0, -11.0): bracket(A, (sg*4.05, z), (sg*4.28, z), HS-.1, .4, .05)
        mushroom(A, sg*3.4, HS, -15.4, .26, .7); ready_box(A, sg*3.6, HS, -9.2, .8, .9, .5, sg*pi/2)
    lines_on(A, [(4.2, -16.2), (-4.2, -16.2)], HS, every=1.4)
    # the wooden crate lashed by her funnel, the shutter of the hall looking aft
    x, y, z = 2.0, 12.72, 2.2
    for q in (-.62, 0, .62): [A.beam((x+q, y, z+e), (x+q*1.12, y+1.35, z+e*1.12), .07, .07, 'wood') for e in (-.5, .5)]
    for v in (.1, .5, .9, 1.3): k = 1+.12*v/1.35; A.tube([(x+a*.66*k, y+v, z+c*.53*k) for a, c in ((1, 1), (1, -1), (-1, -1), (-1, 1))], .035, 4, 'wood', closed=True)
    [A.cube(.07, 2.0, .06, -3.0+.75*i, HS+1.05, z0-.02, 'grey') for i in range(9)]; [A.cube(6.2, .07, .06, 0, HS+v, z0-.03, 'grey') for v in (.1, 1.05, 2.0)]
    # the round stump her catapult turns on, flaring to an eight-sided railed stage; the air flask that fires it along one edge
    x, y, z = CAT; A.lathe([(1.95, HS-.02), (1.95, HS+.1), (1.8, HS+.2), (1.8, y-1.0), (2.05, y-.45), (2.15, y-.1)], 0, 0, z, 'y', 48, 'grey'); A.lathe([(1.25, y), (1.25, y+.18), (1.1, y+.25), (0, y+.25)], 0, 0, z, 'y', 40, 'grey'); A.bolts(28, 1.17, 0, y+.2, z, r=.026); A.bolts(30, 1.87, 0, HS+.1, z, r=.026)
    g = [(1.5, z-2.5), (2.75, z-1.5), (2.75, z+1.0), (1.45, z+2.05)]; deck_plate(A, mirror(g), y, .1, 'deck'); A.push(T(0, 0, z) @ RY(-2.0)); A.rungs(0, HS+.4, y-.2, 1.8, 'z+', .4, .33, .13); A.pop(); A.push(T(0, HS+.2, z) @ RY(2.4)); A.door(0, 0, 1.79, 'z+', .6, 1.4); A.pop()
    for sg in (1, -1): [bracket(A, (sg*1.75, z+e), (sg*2.65, z+e), y-.1, .9, .05) for e in (-1.1, .6)]; lines_on(A, side([(1.5, z-2.45), (2.7, z-1.45), (2.7, z+.95)], sg), y, h=.62, wires=2, every=.8)
    A.cyl(.2, 3.1, 2.25, y+.34, z-.2, 'z', 20, .06, 'grey'); [A.ring(.21, .03, 2.25, y+.34, z-.2+e, 'z', 20, 5, 'dark') for e in (-.9, .9)]; [A.box(.3, .2, .12, 2.25, y+.12, z-.2+e, .02, 'dark') for e in (-.9, .9)]


# ---- her boats ------------------------------------------------------------------------------------------------------------------------------------------------
def rust_(p, f, *a, **k):
    "a pulling boat, her planking white and her inside varnished"
    n = len(p.F); f(*a, **k); [p.mats.append(m) for m in ('white', 'strip') if m not in p.mats]; i = p.mats.index; g = [i(q) for q in ('grey', 'smooth') if q in p.mats]; wd = i('wood') if 'wood' in p.mats else -1; p.M[n:] = [i('white') if m in g else i('strip') if m == wd else m for m in p.M[n:]]


def boats(out):
    A = P('Boats'); out.append(A)
    def skid(x, z, l, v, w=2.4):
        """The skids a boat stands on: two frames of square props with their braces."""
        for e in (-l, l):
            A.beam((x-w/2, v-.1, z+e), (x+w/2, v-.1, z+e), .16, .18, 'grey'); b = lambda u: d1(0, z) if abs(u) < 6.3 else on(u, z+e)
            for q in (-w/2+.1, w/2-.1): A.beam((x+q, b(x+q), z+e), (x+q, v-.15, z+e), .13, .13, 'grey')
            A.rod((x-w/2+.1, d1(0, z)+.1, z+e), (x+w/2-.1, v-.2, z+e), .035, 6, 'grey')
        for q in (-w/2+.1, w/2-.1): A.beam((x+q, v-.1, z-l), (x+q, v-.1, z+l), .1, .14, 'grey')
    for sg in (1, -1):
        # the big motor boats on the deck abreast her funnel, a cutter at the deck's edge outboard of each
        x, z = sg*5.45, 11.0; launch_(A, x, 8.2, z); cradle(A, x, d1(0, z)-.02, z, 10.6, .3); x, z, v = sg*7.85, 10.1, 8.05; rust_(A, A.whaleboat, x, v, z, 7.6, 2.0, .98, yaw=0, cover=False, gripes=(-2.2, 2.2))
        for e in (-2.2, 2.2): A.beam((sg*6.4, v-.2, z+e), (x+sg*.85, v-.2, z+e), .12, .16, 'grey'); A.beam((x+sg*.7, on(x+sg*.7, z+e), z+e), (x+sg*.7, v-.25, z+e), .12, .12, 'grey'); A.side([(z+e-.09, v-.15), (z+e+.09, v-.15), (z+e+.07, v+.5), (z+e-.07, v+.5)], 1.4, x, mat='grey'); A.rod((sg*6.9, 6.6, z+e), (x+sg*.6, v-.3, z+e), .035, 5, 'grey')
        # the great frame that stands over her forward tubes, its corners bent round, braced across in thin rod; a pulling boat slung in it
        X, za, zf, tp, r = sg*9.2, 15.85, 25.35, 11.84, .75; path = [(za, on(9.2, za)-.02), (za, tp-r)]+[(za+r-r*math.cos(t), tp-r+r*math.sin(t)) for t in (.4, .8, 1.2)]+[(za+r, tp), (zf-r, tp)]+[(zf-r+r*math.sin(t), tp-r+r*math.cos(t)) for t in (.4, .8, 1.2)]+[(zf, tp-r), (zf, on(9.2, zf)-.02)]; c = (za+zf)/2; R_ = []
        for i, (u, v) in enumerate(path): q0, q1 = path[max(0, i-1)], path[min(len(path)-1, i+1)]; l = math.dist(q0, q1); nz, ny = -(q1[1]-q0[1])/l*.145, (q1[0]-q0[0])/l*.145; R_.append([(X-.14, v-ny, u-nz), (X+.14, v-ny, u-nz), (X+.14, v+ny, u+nz), (X-.14, v+ny, u+nz)])
        A.loft(R_, 'grey'); [A.box(.6, .08, .6, X, on(9.2, z)+.03, z, .015, 'grey') for z in (za, zf)]; [A.rungs(X+sg*.17, on(9.2, z)+.4, 11.0, z, X_(sg), .34, .33, .1) for z in (za, zf)]
        for a, b in (((za+.1, 8.1), (zf-.5, tp-.1)), ((zf-.1, 8.1), (za+.5, tp-.1))): A.tube([(X, a[1], a[0]), (X, b[1], b[0])], .05, 7, 'grey')
        v = 7.72; A.beam((X, v, za), (X, v, zf), .2, .24, 'grey'); x, z = sg*8.05, 19.1; rust_(A, A.whaleboat, x, v+.2, z, 8.5, 2.05, 1.0, yaw=0, cover=False, gripes=(-2.4, 2.4))
        for e in (-2.9, 2.9): A.beam((sg*6.8, v, z+e), (X, v, z+e), .14, .18, 'grey'); A.side([(z+e-.08, v+.05), (z+e+.08, v+.05), (z+e+.06, v+.5), (z+e-.06, v+.5)], 1.2, x, mat='grey'); A.beam((sg*6.85, d1(0, z)-.1, z+e), (sg*6.85, v-.1, z+e), .1, .1, 'grey') if False else None
        for e in (-3.0, 3.0): A.beam((sg*7.15, 11.7, z+e), (X, 11.75, z+e), .14, .2, 'grey'); A.beam((sg*7.15, 11.7, z+e), (sg*6.75, d1(0, z), z+e), .13, .16, 'grey'); [A.rod((x+q, 8.9, z+e*1.05), (x+q*.6, 11.65, z+e), .014, 4, 'rail') for q in (-.12, .12)]; A.lathe([(.14, -.06), (.14, .06), (0, .07)], x, 11.5, z+e, 'x', 12, 'dark')
        # abaft the hangar: a cutter to starboard, a closed motor boat to port, high on their skids; smaller boats and rafts between
        if sg < 0: x, z = sg*5.6, -12.0; rust_(A, A.whaleboat, x, 10.45, z, 9.4, 2.4, 1.15, yaw=0, cover=False, gripes=(-3.0, 3.0)); skid(x, z, 2.8, 10.1, 2.0); [A.side([(z+e-.1, 10.05), (z+e+.1, 10.05), (z+e+.08, 10.85), (z+e-.08, 10.85)], 1.7, x, mat='grey') for e in (-2.8, 2.8)]
        else: x, z = 5.75, -12.85; launch_(A, x, 10.08, z, 9.15, 2.45, 1.42, True); cradle(A, x, 9.8, z, 8.6, .4); skid(x, z, 2.35, 9.85, 2.1)
        x, z = sg*3.05, -13.6; rust_(A, A.whaleboat, x, HS+.3, z, 5.2, 1.6, .75, yaw=0, cover=sg < 0, gripes=(-1.5, 1.5)); [A.side([(z+e-.08, HS), (z+e+.08, HS), (z+e+.06, HS+.5), (z+e-.06, HS+.5)], 1.2, x, mat='grey') for e in (-1.5, 1.5)]
    for k in range(3): raft(A, 0, HS+.05+.42*k, -14.6, 1.6, 1.8)
    settled(A, (6, 14, -19, 25, 9.5), step=.16, tilts=(.1, .7, 1.25), ways=12)


# ---- her cranes ---------------------------------------------------------------------------------------------------------------------------------------------------
def cranes_(out):
    for sg, nm in ((1, 'Crane_P'), (-1, 'Crane_S')):
        # foot on her upper deck abreast the hangar, the jib laid forward and down along her side, broad at its heel
        C = P(nm); out.append(C); x, z = 9.35, -3.9; y = on(x, z); C.push(T(sg*x, y, z)); C.lathe([(.95, 0), (.95, .12), (.78, .2), (.72, 1.0), (.84, 1.08), (.84, 1.24), (0, 1.24)], ax='y', seg=36, mat='grey'); C.bolts(20, .88, 0, .12, 0, r=.026); C.box(1.1, 1.3, 1.1, 0, .7, 1.4, .04, 'grey'); C.lathe([(.3, 0), (.3, .5), (.36, .55), (.36, .8), (.2, .95), (.12, 1.15), (0, 1.16)], sg*.45, 1.24, -.9, 'y', 18, 'grey')
        J = [(-1.3, 1.95), (1.2, 2.2), (4.5, 2.75), (9.5, 3.7), (13.6, 4.4), (14.7, 4.45), (15.5, 4.0), (18.2, 2.15), (20.2, .95)]; W_ = [.8, .8, .74, .58, .46, .43, .4, .31, .24]; jib(C, J, [.26, .32, .36, .38, .38, .38, .34, .27, .2], W_)
        # the lightening holes through the top of it, the winches at its heel, the frame of bent plate that leans back to carry the topping wires' drum
        for zz, l in ((6.0, 1.5), (9.2, 1.2), (12.0, .9), (16.9, .9)):
            i = max(k for k in range(len(J)) if J[k][0] <= zz); t = (zz-J[i][0])/(J[i+1][0]-J[i][0]); vv, ww = lerp(J[i][1], J[i+1][1], t), lerp(W_[i], W_[i+1], t); a = math.atan2(J[i+1][1]-J[i][1], J[i+1][0]-J[i][0]); hh = .385 if zz < 15 else .335; C.push(T(0, vv+hh*math.cos(a)+.005, zz-hh*math.sin(a)) @ RX(-pi/2-a)); C.plate(rrect(-ww*.62, -l, ww*.62, l, ww*.55, 6), .012, c=0, mat='black'); C.tube([(u, v, .015) for u, v in rrect(-ww*.66, -l-.03, ww*.66, l+.03, ww*.58, 6)], .022, 5, 'grey', closed=True); C.pop()
        for zz, r in ((.3, .3), (1.5, .26)): C.cyl(r, .8, 0, 2.85, zz, 'x', 20, .02, 'dark'); [C.cyl(r+.09, .05, q*.42, 2.85, zz, 'x', 20, .01, 'grey') for q in (-1, 1)];
        C.cyl(.24, .7, -.3, 2.8, 2.5, 'x', 18, .04, 'grey'); C.box(.5, .45, .5, .36, 2.75, 2.5, .04, 'grey'); [C.ring(.27, .02, -.3+e, 2.8, 2.5, 'x', 18, 4, 'dark') for e in (-.2, 0, .2)]
        for q in (-1, 1): C.loft([[(q*.72, 2.1, .9), (q*.86, 2.1, .9), (q*.86, 2.1, -.9), (q*.72, 2.1, -.9)][::q], [(q*.72, 3.2, -.55), (q*.86, 3.2, -.55), (q*.86, 3.0, -1.5), (q*.72, 3.0, -1.5)][::q], [(q*.62, 4.35, -1.75), (q*.76, 4.35, -1.75), (q*.76, 4.15, -2.35), (q*.62, 4.15, -2.35)][::q]], 'grey'); C.cyl(.34, .07, q*.66, 4.3, -2.1, 'x', 20, .015, 'grey')
        C.loft([[(-.72, 3.35, -.75), (.72, 3.35, -.75), (.7, 3.75, -1.15), (-.7, 3.75, -1.15)], [(-.72, 3.27, -.85), (.72, 3.27, -.85), (.7, 3.67, -1.25), (-.7, 3.67, -1.25)]], 'grey'); C.cyl(.26, 1.3, 0, 4.3, -2.1, 'x', 20, .02, 'smooth'); C.box(.9, .06, .7, sg*1.0, 2.0, -1.3, .01, 'grey'); [C.beam((sg*(.55+.1*i), 1.9, 1.2+.3*i), (sg*(1.15+.1*i), 1.9, 1.2+.3*i), .05, .06, 'grey') for i in range(6)]
        for q in (-.42, -.25, .25, .42): C.rod((q, 4.55, -2.05), (q*.7, 4.95, 14.7), .014, 4, 'rail')
        [C.lathe([(.27, -.03), (.27, .03), (.2, .025), (.2, -.025), (.27, -.03)], q*.2, 4.9, 14.9, 'x', 20, 'dark') for q in (-1, 1)]; C.rod((0, 4.95, 15.1), (0, 1.35, 20.2), .015, 4, 'rail'); C.box(.24, .4, .2, 0, .6, 20.3, .04, 'dark'); C.tube([(0, .4, 20.3), (.09, .27, 20.3), (0, .15, 20.3), (-.1, .25, 20.3)], .03, 6, 'dark'); C.pop()
        # the slim props the jib lies in, on her upper deck
        for e, vv in ((9.8, 3.35), (12.6, 3.82), (13.9, 4.0)): X = sg*x; zz = z+e; y1 = y+vv; [C.beam((X+q*.45, on(x, zz), zz), (X+q*.42, y1, zz), .09, .09, 'grey') for q in (-1, 1)]; C.beam((X-.5, y1, zz), (X+.5, y1, zz), .11, .13, 'grey'); C.beam((X-.45, lerp(y, y1, .6), zz), (X+.45, lerp(y, y1, .6), zz), .07, .09, 'grey')


# ---- her turrets ---------------------------------------------------------------------------------------------------------------------------------------
def turret20h(b, g, high=True):
    """Her 20.3 cm twin as her pictures have it: upright slab sides in her light grey, the dark armoured crown sloping off all round a flat ridge, a
    face that leans back with a glazed sight at either corner, pale blast bags that sag under the barrels. Bruno's and Caesar's stand higher, the
    hoods of their rangefinder let through the crown."""
    f, k, h = .25, 1.98 if high else 1.9, 3.58 if high else 2.97; zr, za, zf = (-5.6, -4.3, -.75) if high else (-5.6, -3.75, .4); rb = 1.62 if high else 1.7
    S = [(3.34, f, 2.95, 2.62, 2.62), (za, f, 3.1, 3.06, rb)]
    F0, F1 = [(2.95, f, 3.34), (2.72, k, 3.0)], 2.72
    for q in (1, -1):
        m = [(q*3.1, f, 2.72), (q*3.1, f, za), (q*1.9, f+.1, zr+.1)]; t = [(q*3.06, k, 2.5), (q*3.06, k, za), (q*1.95, k+.1, zr)]
        flip = (lambda c: c) if q > 0 else (lambda c: c[::-1]); A = lambda v, mat='grey': b.add(v, [flip(tuple(range(len(v))))], mat)
        A([m[1], m[0], t[0], t[1]]); A([m[2], m[1], t[1], t[2]]); c0, c1 = (q*2.45, f, 3.36), (q*2.38, k+.12, 2.92); A([m[0], c0, c1, t[0]])
        r0, r1, r2 = (q*(rb-.1), h, zf), (q*rb, h, za+(-.1 if high else 0)), (q*1.3, h-.28, zr+.12); A([t[1], t[0], r0, r1], 'deck'); A([t[2], t[1], r1, r2], 'deck'); A([t[0], c1, r0], 'deck')
        e = [m[0], t[0]]; b.tube([t[2], t[1], t[0], c1], .018, 5, 'grey'); b.tube(e, .016, 4, 'grey'); b.tube([c0, c1], .016, 4, 'grey'); b.tube([t[0], r0, r1, r2], .014, 4, 'deck'); b.tube([t[1], r1], .014, 4, 'deck')
        # the glazed sight in the corner of her face, a ladder up her flank with the pair of wires it goes on over the crown by
        n = ((Vector(c0)+Vector(c1))/2+(Vector(m[0])+Vector(t[0]))/2)/2; u = math.atan2(q*.62, .5); b.push(T(n.x, k-.45, lerp(3.32, 2.78, .72)-.02) @ RY(q*.72) @ RX(-.18)); b.box(.52, .44, .06, 0, 0, .0, .02, 'grey'); b.cube(.38, .3, .03, 0, 0, .025, 'glass'); b.cube(.16, .26, .03, q*-.09, 0, .03, 'white'); b.pop()
        z = -1.3 if high else -1.0; b.rungs(q*3.08, f+.15, k, z, X_(q), .4, .3, .1); [b.tube([(q*3.08, k, z+e_), (q*lerp(3.06, rb, .96), lerp(k, h, .96)+.02, z+e_)], .018, 4, 'black') for e_ in (-.17, .17)]; b.tube([(q*3.1, k-.45, .7), (q*3.19, k-.45, .78), (q*3.19, k-.45, 1.9), (q*3.1, k-.45, 1.98)], .016, 5, 'grey')
        x, y = lerp(3.06, rb, .42), lerp(k, h, .42); z = .15; b.lathe([(.26, -.2), (.26, .06), (.17, .1), (.17, .34), (.21, .37), (.21, .6), (0, .66)], q*x, y-.05, z, 'y', 18, 'grey'); b.cube(.2, .15, .03, q*x, y+.44, z+.2, 'glass')
        b.push(T(q*1.0, 0, zr+.06) @ RY(pi)); b.door(0, f+.15, 0, 'z+', .6, 1.15) if q > 0 else None; b.pop()
        if high:
            v0, v1, a, c = k+.06, k+1.12, -3.4, -1.25; sec = lambda x, e: [(q*x, v0+e, c), (q*x, v0+e, a+.25), (q*x, v0+.3, a-e*.0), (q*x, v1-.3, a), (q*x, v1-e, a+.3), (q*x, v1-e, c)]; R_ = [sec(1.9, 0), sec(4.42, 0), sec(4.6, .1)]; b.loft(R_ if q < 0 else [r[::-1] for r in R_], 'deck')
            b.push(T(q*4.05, (v0+v1)/2, c)); b.box(.7, .8, .06, 0, 0, 0, .05, 'deck'); b.box(.5, .62, .04, 0, 0, .03, .04, 'black'); b.pop()
    w = 2.45; b.add([(-w, f, 3.36), (w, f, 3.36), (2.38, k+.12, 2.92), (-2.38, k+.12, 2.92)], [(0, 1, 2, 3)], 'grey'); b.add([(-2.38, k+.12, 2.92), (2.38, k+.12, 2.92), (rb-.1, h, zf), (-rb+.1, h, zf)], [(0, 1, 2, 3)], 'deck')
    A_ = za+(-.1 if high else 0); b.add([(-rb+.1, h, zf), (rb-.1, h, zf), (rb, h, A_), (-rb, h, A_)], [(0, 1, 2, 3)], 'deck'); b.add([(-rb, h, A_), (rb, h, A_), (1.3, h-.28, zr+.12), (-1.3, h-.28, zr+.12)], [(0, 1, 2, 3)], 'deck'); b.add([(1.3, h-.28, zr+.12), (-1.3, h-.28, zr+.12), (-1.95, k+.1, zr), (1.95, k+.1, zr)], [(3, 2, 1, 0)][::1], 'deck'); b.add([(1.95, k+.1, zr), (-1.95, k+.1, zr), (-1.9, f+.1, zr+.1), (1.9, f+.1, zr+.1)], [(0, 3, 2, 1)], 'grey')
    b.add([(-1.9, f+.1, zr+.1), (1.9, f+.1, zr+.1), (3.1, f, za), (3.1, f, 2.72), (2.45, f, 3.36), (-2.45, f, 3.36), (-3.1, f, 2.72), (-3.1, f, za)], [(7, 6, 5, 4, 3, 2, 1, 0)], 'dark')
    b.beam((0, h+.012, A_+.1), (0, h+.012, zf-.1), .03, .03, 'deck'); b.lathe([(0, -.3), (2.98, -.3), (2.98, .06), (2.88, .14), (2.88, f+.01)], ax='y', seg=72, mat='grey')
    ty, tz = 1.36, 1.9; face = lambda y: lerp(3.36, 2.92, (y-f)/(k+.12-f))
    for x in (-1.1, 1.1):
        b.plate(rrect(-.52, -.72, .52, .72, .3, 5), .03, m=T(x, ty+.12, face(ty+.12)-.005) @ RX(-.235), c=.01, mat='grey')
        boot(g, x, ty, face(ty)-.16-0, 5.2, .29, [(0, .5, .98, .5), (.12, .5, .95, .58), (.3, .48, .62, .66), (.5, .44, .46, .62), (.75, .37, .37, .46), (1, .3, .3, .3)], 'canvas')
        barrel(g, x, ty, tz, [(.3, .2), (.3, 3.3), (.285, 3.34), (.27, 5.4), (.235, 5.46), (.185, 8.9)], .1015, 9.4, 28)
    return ty, tz


def outside(f):
    "a mounting of lone flat plates, each looked at from all round and turned to face out"
    def made(b, g):
        t = f(b, g); turn_out(b); faceout.each([b], -.4, 5, -7, 5, 6, step=.14, passes=2, tilts=(.05, .5, 1.1), ways=12); b.sided = True; return t
    return made


KINDS_ = {'t20h': (outside(turret20h), 2), 't20ha': (outside(lambda b, g: turret20h(b, g, False)), 2)}


# ---- the drums they stand on, and what hangs on them --------------------------------------------------------------------------------------------------------------
def barbettes(out):
    A = P('Barbettes'); out.append(A); R = 2.86
    for i, (z, y1) in enumerate(TT):
        fd = 1 if z > 0 else -1; hi = i in (1, 2); r1 = R+.12; A.lathe([(r1, min(on(0, z+e) for e in (-R, R))-.35), (r1, y1-.34), (R+.24, y1-.3), (R+.24, y1-.12), (R, y1-.1), (0, y1-.1)], 0, 0, z, 'y', 72, 'grey'); v = on(r1, z); A.lathe([(r1+.05, v-.3), (r1+.05, v+.2), (r1, v+.24)], 0, 0, z, 'y', 72, 'dark')
        if not hi: A.bolts(48, r1+.02, 0, y1-.12, z, r=.02); continue
        A.ring(r1+.005, .02, 0, 7.4, z, 'y', 60, 4, 'grey')
        with A.at(T(0, 0, z) @ RY(0 if fd > 0 else pi)):
            for s in (1, -1):
                # a paravane on its crutches along the drum, the tall square lockers at its foot, a ladder, the pipes up it
                A.push(RY(s*.55) @ T(0, 7.55, r1+.42)); A.lathe([(0, -1.5), (.1, -1.42), (.17, -1.0), (.19, 0), (.17, .7), (.05, 1.5), (0, 1.55)], ax='x', seg=16, mat='grey'); A.box(.05, .06, 1.1, -.55, 0, 0, .01, 'grey'); [A.cube(.3, .3, .03, 1.25, 0, 0, 'grey', RZ(.78))]; [A.beam((e, -.16, 0), (e, -.3, -.45), .07, .09, 'grey') for e in (-.6, .6)]; A.pop()
                for a, w, h in ((.95, .62, 1.35), (1.28, .7, .75)): A.push(RY(s*a) @ T(0, v, r1+.3)); A.box(w, h, .6, 0, h/2, 0, .03, 'grey'); A.box(w+.06, .05, .66, 0, h+.02, 0, .01, 'grey'); A.pop()
                A.push(RY(s*.25)); A.rungs(0, v+.2, y1-.4, r1, 'z+', .42, .33, .11); A.pop(); [A.tube([(r1*1.012*math.sin(s*a), v+.1, r1*1.012*math.cos(a)), (r1*1.012*math.sin(s*a), y1-.5, r1*1.012*math.cos(a))], .035, 6, 'grey') for a in (1.1, 1.14, .75)]
