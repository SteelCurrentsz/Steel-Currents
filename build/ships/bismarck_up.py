"""Steel Currents: Naval Battles. KMS Bismarck's upperworks, traced off the owner's pictures of her (2 Jan 2027): one lens and a camera each were
solved for the five of them together off where her guns, masts, ends, bridge front and rangefinders stand, and every place and height below was read
through them. Her superstructure deck with the bays her 15 cm stand in; the sloped armoured front under her bridge, the walk round it, the slit wall,
the conning tower with its raised collar; the block and the lobed stages of her bridge tower; the funnel on its great trunk, a ribbed hangar for a lamp on
either side; boats, cranes, catapult, the lamp columns and the drums aft. Outlines run up her port side from aft to forward. Her plating is bare, as the
owner asked: nothing is on a wall that the pictures do not show. Metres: z from her middle, y from her waterline."""
from common import *
from usn_cruiser import pole, yard_on
from usn_battleship import side
from kriegsmarine import *
from parts import rudder, bilge_keel
import panzer, faceout                                                       # panzer first: it and panzer_up.py take from each other
from kitship import turn_out
import bismarck as bk
from bismarck import on, footband
import hipper_up as hu
from hipper_up import both, lay, ease, launch_, white_, buoy, louvres, sheet_, smooth_, grow, port_
from panzer import rangetube, window, span
from panzer_up import reel_, chest, pale, outside, fish_
def on(x, z): return bk.MD(x, z)
bk.on = hu.on = on                                                            # panzer.py had set it to her own deck
D1, W2, W3, BR = 8.85, 14.0, 16.15, 19.1                                     # her superstructure deck, the walk round her armoured front, her bridge deck, the top of the block
AB, AR, FP, FT, FR_ = 21.95, 24.55, 25.55, 28.45, 30.85                      # the admiral's bridge and its roof, the lamp's stage, the foretop's floor and its roof
E1, E2, E3 = 11.7, 14.4, 17.0                                                # her after house: its first roof, its second, the top of the round house under her after director
GF = 18.6                                                                    # her funnel's gallery
CZ = -9.8                                                                    # her catapult
LAMPS = []                                                                   # (x, y, z, side) of her great lamps, which the game hangs itself (shared/lampSeats.js)
full = lambda o: o+[(-x, z) for x, z in o[::-1] if abs(x) > 1e-6]
def arc(cx, cz, r, a, b, n=12): return [(cx+r*math.sin(D(t)), cz+r*math.cos(D(t))) for t in [lerp(a, b, i/n) for i in range(n+1)]]
def cap_(p, pts, mat='smooth', up=True):
    "a flat lid, its face up (or down)"
    A = sum(a[0]*b[2]-b[0]*a[2] for a, b in zip(pts, pts[1:]+pts[:1])); f = tuple(range(len(pts))); p.add(pts, [f if (A < 0) == up else f[::-1]], mat)
def plate_(p, V, mat='grey', th=.03):
    "a flat plate with a face either side, the thickness between them"
    V = [Vector(v) for v in V]; n = sum(((a-V[0]).cross(b-V[0]) for a, b in zip(V[1:], V[2:])), Vector()).normalized()*th/2; k = len(V); p.add([tuple(v+n) for v in V]+[tuple(v-n) for v in V], [tuple(range(k)), tuple(range(k, 2*k))[::-1]]+[(i, k+i, k+(i+1) % k, (i+1) % k) for i in range(k)], mat)
def box_(p, o, y0, y1, top='deck', mat='grey', over=.05, band=True):
    "a house: its walls off the whole outline, its deck with a thin lip over them"
    p.prism(o, y0, y1-.04, mat, bottom=False, top=False)
    if top: deck_plate(p, outset(o, over, True) if over else o, y1, .07, top)
    if band: footband(p, o, y0, .14)
def screen(p, pts, y0, y1, closed=False, rib=1.6, mat='grey', lip=.035):
    "a bulwark of bare plate: both its faces, a round lip, and thin knees behind it"
    a = pts+pts[:1] if closed else pts; A = sum(x0*z1-x1*z0 for (x0, z0), (x1, z1) in zip(pts, pts[1:]+pts[:1])); q = outset(a[:-1], -.05, True)+[None] if closed else outset(a, -.05); q = q[:-1]+q[:1] if closed else q
    f = lambda v: v if callable(v) else (lambda x, z: v); s, t = f(y0), f(y1)
    sheet_(p, [[(x, s(x, z), z) for x, z in a], [(x, t(x, z), z) for x, z in a]], mat); sheet_(p, [[(x, t(*c), z) for (x, z), c in zip(q, a)], [(x, s(*c), z) for (x, z), c in zip(q, a)]], mat); p.tube([(x, t(x, z), z) for x, z in a], lip, 6, 'grey')
def canvas(p, pts, y0, y1, n=3):
    "canvas laced along a rail: it bellies between its stanchions"
    q = []
    for (a, b), (c, d) in zip(pts, pts[1:]):
        k = max(1, round(math.dist((a, b), (c, d))/.55)); q += [(lerp(a, c, i/k), lerp(b, d, i/k)) for i in range(k)]
    q.append(pts[-1]); A = sum(x0*z1-x1*z0 for (x0, z0), (x1, z1) in zip(q, q[1:]+q[:1])); o = outset(q, .05); w = [o[i] if i % 2 else q[i] for i in range(len(q))]; R = [lay(q, y0), lay(w, lerp(y0, y1, .5)), lay(q, y1)]; sheet_(p, R, 'canvas'); i_ = outset(q, -.03); sheet_(p, [lay(i_, y1), lay(i_, lerp(y0, y1, .5)), lay(i_, y0)], 'canvas')
    p.tube(lay(q, y1), .035, 6, 'canvas'); p.tube(lay(q, y0), .025, 5, 'grey')
def rail_(p, pts, y, h=1.0, every=1.5): lines_on(p, pts, y, h=h, every=every)
def sight(p, x, y, z, a):
    "a captain's aiming sight on its post, its two eyes in one hood"
    with p.at(T(x, y, z) @ RY(a)): p.lathe([(.16, 0), (.16, .05), (.09, .1), (.08, .85), (.13, .9), (.13, .98), (0, .98)], ax='y', seg=12, mat='grey'); p.box(.5, .2, .3, 0, 1.1, 0, .04, 'grey'); [p.cyl(.085, .3, q*.14, 1.24, .05, 'z', 12, .02, 'dark') for q in (-1, 1)]; [p.cyl(.06, .02, q*.14, 1.24, .21, 'z', 10, 0, 'glass') for q in (-1, 1)]
def door_(p, a, b, t, y, sg=(1, -1), w=.72, h=1.62):
    x, z, W = wallspot(a, b, t)
    for q in sg: p.push(T(q*x, y+.14, z) @ RY(q*W)); p.door(0, 0, 0, 'z+', w, h); p.pop()
def ports_(p, a, b, ts, y, sg=(1, -1), r=.16):
    for t in ts:
        x, z, W = wallspot(a, b, t)
        for q in sg: port_(p, q*x, y, z, q*W, r)
def grille_(p, a, b, t, y, w, h, n=8, sg=(1, -1)):
    "a great opening for her boiler rooms' air, slatted across"
    x, z, W = wallspot(a, b, t)
    for q in sg:
        with p.at(T(q*x, y, z) @ RY(q*W)): p.cube(w, h, .03, 0, 0, .012, 'black'); [p.cube(.09, h+.14, .1, e*(w/2+.02), 0, .03, 'grey') for e in (-1, 1)]; [p.cube(w, .05, .12, 0, lerp(-h/2, h/2, k/n), .05, 'grey', RX(.5)) for k in range(n+1)]
def float_(p, x, y, z, a, w=1.5, h=1.5):
    "a raft stood on its edge against a wall"
    with p.at(T(x, y, z) @ RY(a)): o = rrect(-w/2, -h/2, w/2, h/2, .3, 5); p.tube([(u, v, .16) for u, v in o], .13, 9, 'smooth', closed=True); p.cube(w-.3, h-.3, .05, 0, 0, .12, 'dark'); [p.cube(w-.2, .05, .06, 0, v, .17, 'canvas') for v in (-.35, 0, .35)]; [p.cube(.05, h-.2, .06, v, 0, .18, 'canvas') for v in (-.35, 0, .35)]


# ---- her superstructure deck -----------------------------------------------------------------------------------------------------------------
TT = [(70.6, 7.5), (52.1, 10.9), (-57.5, 11.3), (-76.0, 8.2)]                                # her four turrets, from forward
S15 = [(10.2, 29.5, 0), (14.1, 9.6, 0), (13.9, -24.7, pi)]
DF = 8.45
S10 = [(10.4, 19.5, 0), (12.3, 1.3, 0), (11.2, -16.2, pi), (9.9, -32.4, pi)]                  # all lie fore and aft
S37 = [(5.15, 43.1, DF, .5), (2.1, 19.9, BR, .6), (5.95, -36.9, E1, pi/2), (6.1, -48.8, D1, 2.4)]
S2 = [(9.5, 45.0, None, .7), (5.0, 24.2, W3, pi/2), (4.2, -43.6, E1, 2.0), (10.9, -66.6, None, 2.6)]
S2Q = (4.25, 18.0, FP, 1.0)
WA = arc(10.2, 29.5, 6.3, 212, 312)                                           # the bays round the inboard side of her 15 cm
WB = arc(14.1, 9.6, 5.1, 205, 335)
WC = arc(13.9, -24.7, 6.0, 217, 327)
PA = [(0, -61.9), (3.6, -61.8), (5.9, -60.6), (8.5, -55.6), (10.3, -41.6), (11.6, -30.2)]+WC+[(12.8, -19.5), (12.75, -10.6), (10.4, -10.2), (10.4, -2.3), (13.55, -.4), (13.65, 4.2), (13.0, 5.05)]+WB[1:-1]+[(12.05, 14.3), (12.1, 19.8), (11.15, 22.1), (9.45, 24.1)]+WA+[(6.9, 34.3), (7.35, 34.6), (7.3, 36.2), (7.2, 40.8), (5.95, 48.0), (5.15, 52.9), (0, 53.0)]
DF = 8.45                                                                     # her superstructure deck before her bridge lies lower than in her waist


def deck_one(out):
    A = P('Deck_One'); out.append(A); A.crease = 28; o = full(PA)
    A.prism(o, lambda x, z: on(x, z)-.05, lambda x, z: (DF if z > 33 else D1)-.04, 'grey', bottom=False, top=False); footband(A, o, on, .16)
    # her deck: planked abaft the catapult and before her bridge, bare steel in her waist
    def cap(a, b, mat):
        q = [p_ for p_ in PA if a-1e-6 <= p_[1] <= b+1e-6]
        if a > -60: q = [(0, a), (cut(a), a)]+q
        if b < 48: q += [(cut(b), b), (0, b)]
        deck_plate(A, full(q), D1, .07, mat)
    def cut(z):
        for (a, b), (c, d) in zip(PA, PA[1:]):
            if min(b, d) <= z <= max(b, d) and abs(b-d) > 1e-6: return lerp(a, c, (z-b)/(d-b))
        return 5
    cap(-62, -11.9, 'wood'); cap(-11.9, 33.0, 'deck'); deck_plate(A, full([(0, 33.0), (6.6, 33.5)]+[p_ for p_ in PA if p_[1] > 34.2]), DF, .07, 'wood'); A.prism(full([(6.5, 32.9), (6.5, 33.1)]), DF, D1, 'grey', bottom=False)
    for sg in (1, -1):
        A.tube([(sg*(x+.0), D1-.02, z) for x, z in PA if z < 33.5], .05, 6, 'grey'); A.tube([(sg*x, DF-.02, z) for x, z in PA if z > 33.9], .06, 6, 'grey')
        # the guns' tubs: the front quarter of each has a bulwark
        screen(A, side(ease([(12.1, 16.6), (12.1, 19.8), (11.15, 22.1), (9.45, 24.1), (8.2, 24.2)], .5), sg), D1, 9.95); screen(A, side([(13.5, -12.0), (13.1, -10.65), (11.0, -10.4)], sg), D1, 9.4)
        screen(A, side(smooth_([(12.75, -13.0), (13.3, -14.8), (13.3, -17.6), (12.8, -19.4)], 3), sg), D1-.5, 9.4)
        rail_(A, side([(12.1, 16.4), (12.1, 14.5)]+WB[::-1][1:-1]+[(13.0, 5.0), (13.6, 4.1), (13.5, -.3), (10.5, -2.2)], sg), D1); rail_(A, side(WC[::-1]+[(11.5, -30.1), (10.2, -41.6), (8.4, -55.5), (5.8, -60.5), (3.6, -61.7)], sg), D1); rail_(A, side([(7.2, 34.7), (7.15, 36.2), (7.1, 39.4)], sg), DF); rail_(A, side([(6.05, 46.8), (5.85, 48.0), (5.4, 50.6)], sg), DF)
        screen(A, side([(3.3, 44.4), (5.2, 45.3), (6.5, 45.5), (7.0, 42.8), (7.18, 40.2)], sg), DF, DF+.95); A.tube([(sg*(a+.03), DF+.93, b) for a, b in ((3.3, 44.4), (5.2, 45.3), (6.5, 45.5), (7.0, 42.8), (7.18, 40.2))], .04, 6, 'grey'); A.push(T(sg*7.03, 0, 0)); buoy(A, 0, DF+.5, 43.0, sg*pi/2); A.pop()
        for d in (0, .6): A.tube([(sg*(3.1+d*.5), DF+.42, 47.0-d), (sg*(5.5+d*.35), DF+.42, 48.4-d)], .2, 14, 'smooth'); [A.cube(.3, .25, .6, sg*(lerp(3.1, 5.5, t)+d*.4), DF+.13, lerp(47, 48.4, t)-d, 'grey') for t in (.15, .85)]
        reel_(A, sg*2.5, DF, 43.9, 0, .5, .95); reel_(A, sg*6.75, on(6.7, 53.3), 53.2, sg*-.35, .55, 1.2); reel_(A, sg*8.3, on(8.3, 34.9), 34.9, 0, .6, 1.2)
        # what hangs on that wall: a boat boom in its hooks, the vents and boards forward of it
        wall_ = table([(36.2, 7.3), (40.8, 7.2), (48.0, 5.95), (52.9, 5.15)]); A.tube([(sg*(wall_(z)+.3), 7.2, z) for z in (47.2, 44, 41.0)], .13, 12, 'smooth'); [A.lathe([(.17, -.25), (.17, .25), (0, .27)], sg*(wall_(z)+.3), 7.2, z, 'z', 12, 'smooth') for z in (47.1, 44.1, 41.1)]
        for z in (46.3, 41.8): A.tube([(sg*(wall_(z)+.05), 7.95, z-.3), (sg*(wall_(z)+.36), 7.35, z), (sg*(wall_(z)+.3), 6.8, z), (sg*(wall_(z)+.05), 6.9, z)], .05, 6, 'smooth')
        for z in (51.6, 50.9, 50.1, 48.4): A.push(T(sg*wall_(z), 7.5, z) @ RY(sg*(pi/2-.16))); A.box(.5, .95, .2, 0, 0, .08, .03, 'smooth'); [A.cube(.34, .05, .05, 0, e*.2, .2, 'dark') for e in (-1, 0, 1)]; A.pop()
        # the second breakwater, in two lengths either side of a way through
        for q_ in ([(5.3, 52.4), (7.95, 49.75)], [(8.95, 48.95), (12.6, 45.85), (14.6, 43.7)]):
            hh = lambda a, b: on(a, b)+max(.12, .75*min(1, (14.9-a)/3.6)); screen(A, side(q_, sg), lambda a, b: on(a, b)-.05, hh); n = [(a+.38, b+.42) for a, b in q_]; sheet_(A, [[(sg*a, hh(c, d)-.02, b) for (a, b), (c, d) in zip(q_, q_)], [(sg*a, on(a, b)-.02, b) for a, b in n]][::sg], 'deck')
        for x, z, _ in S10: A.lathe([(1.62, -.02), (1.62, .28), (1.5, .36), (1.5, .45), (0, .45)], sg*x, D1, z, 'y', 40, 'grey')
        for x, z, v, _ in S37: A.lathe([(.95, -.02), (.95, .06), (0, .06)], sg*x, v, z, 'y', 32, 'grey')
        # her side aft: scuttles in pairs, one door, paravanes, lockers and reels along the foot of the wall
        q = [(11.6, -30.2), (10.3, -41.6), (8.5, -55.6), (5.9, -60.6)]; v = on(11, -40)+1.95
        ports_(A, q[0], q[1], (.09, .15, .32, .5, .58, .96), v, (sg,)); ports_(A, q[1], q[2], (.07, .13, .31, .36, .54, .59, .77, .82, .94, .98), v, (sg,)); ports_(A, q[2], q[3], (.35, .5), v, (sg,)); door_(A, q[0], q[1], .72, on(11, -38), (sg,))
        for z in (-38.3, -43.4, -47.3, -52.0, -54.9): x = table([(a[1], a[0]) for a in q[::-1]])(z)+1.05; chest(A, sg*x, on(x, z), z, 1.25, .8, .75, sg*(pi/2-.1), 'grey')
        for z in (-40.0, -44.9): x = table([(a[1], a[0]) for a in q[::-1]])(z)+1.15; reel_(A, sg*x, on(x, z), z, sg*pi/2, .5, .95)
        for z in (-49.8, -57.3): x = table([(a[1], a[0]) for a in q[::-1]])(z)+.75; A.push(T(sg*x, on(x, z)+.65, z) @ Matrix.Scale(1.3, 4)); fish_(A, 0, 0, 0, sg*.13 if z > -55 else sg*.48); A.pop()
        reel_(A, sg*8.3, on(8, -59.4), -59.3, sg*1.0, .6, 1.3); reel_(A, sg*6.1, on(6, -63.4), -63.3, sg*.7, .6, 1.3); A.stairs((sg*6.6, on(6, -62), -62.9), (sg*5.3, D1, -60.9), .7)
        for z, k in ((-46.3, 1), (-50.6, 1), (-56.0, 1)): x = table([(a[1], a[0]) for a in q[::-1]])(z); A.tube([(sg*(x+.1), on(x, z)+.2, z), (sg*(x+.1), D1+.5, z), (sg*(x+.3), D1+.66, z), (sg*(x+.45), D1+.4, z)], .05, 7, 'grey')
        ports_(A, (12.75, -10.6), (12.8, -19.5), (.12, .24, .72, .9), v, (sg,)); door_(A, (12.75, -10.6), (12.8, -19.5), .56, on(12, -15), (sg,)); buoy(A, sg*12.15, 7.7, 17.5, sg*pi/2)
        ports_(A, (12.05, 14.3), (12.1, 19.8), (.25, .62), v, (sg,)); ports_(A, (13.55, -.4), (13.65, 4.2), (.6,), v, (sg,)); door_(A, (10.4, -2.3), (13.55, -.4), .6, on(12, -1), (sg,)); grille_(A, (10.4, -10.2), (10.4, -2.3), .55, 7.5, 3.0, 1.1, 5, (sg,))
        ports_(A, (7.2, 40.8), (5.95, 48.0), (.03, .22, .33, .52, .63, .84, .97), 7.78, (sg,)); ports_(A, (7.3, 36.2), (7.2, 40.8), (.18, .4), 7.78, (sg,))
        # the folding cradle and the boom's hook hung on the wall before her second 15 cm; the bent pipes by the door
        A.tube([(sg*(a+.16), y, z) for a, y, z in ((12.1, 6.6, 21.0), (12.1, 8.0, 19.4), (12.1, 8.1, 18.9), (12.1, 6.5, 17.2))], .11, 7, 'grey'); A.tube([(sg*(a+.16), y, z) for a, y, z in ((12.1, 6.5, 20.4), (12.1, 7.6, 19.2), (12.1, 6.4, 17.6))], .07, 6, 'grey'); [A.tube([(sg*12.2, 6.2, z), (sg*12.2, 8.2, z), (sg*12.32, 8.35, z+.2), (sg*12.42, 8.1, z+.35)], .05, 6, 'grey') for z in (15.6, 16.6)]
        # what stands on the planking aft: the low curved screen round her after 3.7 cm, spare barrels in their crutches
        screen(A, side(ease([(7.25, -45.6), (8.4, -46.9), (8.3, -49.6), (6.9, -51.0), (4.6, -50.6)], .5), sg), D1, 9.95)
        for a, b in (((7.6, -51.6), (6.0, -52.4)), ((8.0, -53.6), (6.9, -58.4))): A.tube([(sg*a[0], D1+.45, a[1]), (sg*b[0], D1+.45, b[1])], .17, 12, 'smooth'); [A.cube(.3, .4, .22, sg*lerp(a[0], b[0], t), D1+.2, lerp(a[1], b[1], t), 'grey') for t in (.2, .8)]
        chest(A, sg*8.0, D1, -42.9, 1.9, .5, .55, sg*pi/2, 'grey')


# ---- the armoured front of her bridge ------------------------------------------------------------------------------------------------------------
NF = [(2.75, 42.3), (7.35, 36.4)]                                              # her sloped front: its two corners to port
def bridge_low(out):
    A = P('Bridge_House'); out.append(A); A.crease = 24
    # the storey on her superstructure deck: bayed in over the forward 15 cm, a full breadth over it
    low = [(4.2, 10.9), (7.9, 11.5), (7.9, 24.3)]+[(x, z) for x, z in WA if x < 7.6]+[(7.35, 34.4), (7.35, 36.4), (2.75, 42.3)]; lo = full(low)
    A.prism(lo, DF-.02, 11.45, 'grey', bottom=False, top=False); footband(A, lo, D1, .16)
    up = [(4.2, 10.9), (7.9, 11.5), (7.9, 34.7), (7.35, 36.4), (2.75, 42.3)]; u = full(up); k = up[:-2]; top = lambda x, z: lerp(14.55, 14.3, (z-36.4)/5.9)
    A.prism(u, 11.45, lambda x, z: top(x, z) if z > 36 else W2-.04, 'grey', bottom=True, top=False)
    A.tube([(x*1.002, 11.47, z) for x, z in u], .04, 5, 'grey', closed=True); [A.tube([(sg*x, y, z) for x, y, z in ((2.75, DF, 42.32), (2.75, 14.3, 42.32))], .035, 5, 'grey') for sg in (1, -1)]
    # the armoured slope itself: one broad plate with its edge rolled over
    f = [(7.35, 36.4), (2.75, 42.3), (-2.75, 42.3), (-7.35, 36.4)]; cap_(A, [(x, top(x, z), z) for x, z in f]+[(-5.35, 15.15, 36.0), (5.35, 15.15, 36.0)]); A.tube([(x, top(x, z)-.03, z) for x, z in f], .12, 8, 'smooth')
    # the walk round the foot of the slit wall, and its bulwark
    w = [(7.9, 11.5), (7.9, 24.0), (7.9, 34.7), (7.6, 35.9), (5.3, 36.5), (0, 36.75)]; d = full([(4.2, 10.9)]+w); deck_plate(A, d, W2, .07, 'deck')
    for sg in (1, -1):
        b = side([(7.95, 33.9), (7.95, 34.9), (7.6, 36.0), (5.3, 36.6), (0, 36.85)], sg); screen(A, b, W2-.02, 15.5); rail_(A, side([(7.85, 33.8), (7.85, 25.0)], sg), W2, every=1.4); rail_(A, side([(7.85, 23.2), (7.85, 18.4)], sg), W2); rail_(A, side([(7.85, 14.6), (7.85, 11.6), (5.0, 11.1)], sg), W2)
        [A.box(.85, 1.15, .7, sg*6.7, W2+.55, 35.3, .04, 'grey'), A.box(.95, .1, .8, sg*6.7, W2+1.15, 35.3, .02, 'grey')]
        # the folding wing of her bridge: canvas round a narrow stage that reaches out over her 15 cm
        g = [(7.9, 34.0), (14.4, 34.75), (14.4, 35.65), (7.9, 35.3)]; deck_plate(A, side(g, sg), W2+.1, .08, 'deck'); canvas(A, side([(8.0, 33.95), (14.45, 34.7), (14.45, 35.7), (8.0, 35.35)], sg), W2+.05, 15.35); A.rod((sg*7.9, 12.2, 34.6), (sg*13.2, W2+.02, 35.0), .07, 7, 'grey'); A.lathe([(.1, 0), (.1, .25), (.13, .28), (.13, .42), (0, .44)], sg*14.5, 14.7, 35.2, 'y', 12, 'white')
        ports_(A, NF[1], NF[0], (.35, .72), 12.55, (sg,)); ports_(A, NF[1], NF[0], (.12, .62), 10.45, (sg,)); door_(A, NF[1], NF[0], .33, DF, (sg,)); ports_(A, (7.9, 34.7), (7.35, 36.4), (.5,), 12.7, (sg,)); ports_(A, (7.9, 24.3), (7.9, 34.7), (.12, .47, .82), 13.1, (sg,))
        A.tube([(sg*(lerp(7.35, 2.75, t)+.06), 11.1, lerp(36.4, 42.3, t)+.06) for t in (.08, .95)], .035, 6, 'grey'); A.box(.5, .32, .34, sg*8.1, 13.2, 28.6, .03, 'grey')
        x, z, W = wallspot(NF[1], NF[0], .06); A.push(T(sg*x, 14.0, z) @ RY(sg*W)); A.box(1.1, .5, .12, .1, 0, .08, .02, 'red' if sg > 0 else 'dark'); A.lathe([(.16, -.2), (.16, .2), (0, .22)], -.55*sg, 0, .18, 'y', 12, 'white'); A.pop()
        # the air trunk abaft the bay, its box drawn out from the wall, and the two tall gratings behind it
        q = [(7.8, 23.0), (9.55, 23.3), (9.55, 24.9), (7.8, 24.9)]; A.prism(side(q, sg), 11.45, 14.3, 'grey', top=False); deck_plate(A, side(q, sg), 14.33, .06, 'grey'); rail_(A, side([(7.9, 24.9), (9.5, 24.9), (9.5, 23.3), (7.9, 23.0)], sg), 14.33, every=.9)
        grille_(A, (7.9, 20.55), (7.9, 22.9), .5, 12.7, 2.1, 2.2, 9, (sg,)); grille_(A, (7.9, 17.9), (7.9, 20.5), .5, 11.9, 2.5, 3.8, 15, (sg,)); door_(A, (7.9, 11.5), (7.9, 17.9), .35, D1, (sg,)); A.stairs((sg*8.5, D1, 13.6), (sg*8.5, W2, 11.2), .6)
    # the slit wall: her bridge deck's front, with the five slits across it and one on each cheek
    B = [(3.9, 11.1), (5.1, 13.4), (6.35, 14.2), (6.35, 31.7), (5.5, 31.9), (5.95, 32.2), (5.75, 33.7), (2.9, 35.0), (0, 35.1)]; b = full(B); A.prism(b, W2-.02, W3-.04, 'grey', bottom=False, top=False); footband(A, b, W2, .14); deck_plate(A, outset(b, .04, True), W3, .08, 'wood')
    for sg in (1, -1):
        screen(A, side([(6.35, 27.5), (6.35, 31.7), (5.5, 31.9), (5.95, 32.2), (5.75, 33.7), (2.9, 35.0), (0, 35.1)], sg), W3-.02, 17.7); canvas(A, side([(6.33, 27.4), (6.33, 18.1)], sg), W3+.05, 17.1); rail_(A, side([(6.3, 14.3), (5.1, 13.45), (4.0, 11.2)], sg), W3)
        for (a, c), ts in (((B[7], B[8]), (.39,)), ((B[6], B[7]), (.3, .78))):
            for t in ts:
                x, z, W = wallspot(a, c, t); A.push(T(sg*x, 15.55, z) @ RY(sg*W)); A.cube(.78, .34, .05, 0, 0, .0, 'grey'); A.cube(.66, .22, .03, 0, 0, .025, 'black'); A.pop()
        ports_(A, (6.35, 14.2), (6.35, 31.7), (.3, .5, .66, .86), 15.2, (sg,)); door_(A, (6.35, 14.2), (6.35, 31.7), .94, W2, (sg,)); door_(A, (6.35, 14.2), (6.35, 31.7), .6, W2, (sg,)); float_(A, sg*6.38, 15.05, 27.6, sg*pi/2)
        A.prism(side([(5.7, 32.1), (6.7, 32.1), (6.7, 33.5), (5.0, 34.4)], sg), W2, 15.35, 'grey')
        for x, z, a in ((5.2, 33.5, .6), (3.5, 34.4, .3), (1.2, 34.7, 0), (5.7, 29.4, 1.3), (5.7, 31.0, 1.0)): sight(A, sg*x, W3+.25, z, sg*a)
    A.cube(.66, .22, .03, 0, 15.55, 35.11, 'black'); A.cube(.78, .34, .05, 0, 15.55, 35.085, 'grey')


CT = [(1.6, 24.3), (2.9, 25.3), (3.45, 27.0), (3.55, 29.4), (3.4, 31.2), (2.5, 32.9), (1.2, 33.7), (0, 33.9)]
def conning_tower(out):
    A = P('Conning_Tower'); out.append(A); A.crease = 30; q = [CT[0]]+[p_ for p_ in smooth_(CT, 3)][1:]; o = full(q); g = lambda k, d=0.0: [(x*k, 29+(z-29)*k+d) for x, z in o]
    A.loft([lay(o, W3-.05), lay(o, 19.15), lay(g(.985), 19.3), lay(g(.95), 19.36)], 'smooth', caps=False); cap_(A, lay(g(.95), 19.36)); footband(A, o, W3, .12)
    # the collar over its after half: a broad low hood drawn back to the director's ring
    c = [(1.75, 24.9), (2.25, 26.6), (2.1, 28.6), (1.75, 30.6), (1.1, 32.0), (0, 32.4)]; c = full([c[0]]+smooth_(c, 3)[1:]); h = lambda k: [(x*k, 28+(z-28)*k) for x, z in c]; A.loft([lay(c, 19.3), lay(h(.96), 19.75), lay(h(.85), 19.95), lay(h(.6), 20.0)], 'smooth', caps=False); cap_(A, lay(h(.6), 20.0))
    for a, b, t in ((2, 3, .5), (3, 4, .5), (4, 5, .5), (5, 6, .5)):                      # the sight slits under the roof
        x, z, w = wallspot(CT[a], CT[b], t)
        for sg in (1, -1): A.push(T(sg*x, 18.75, z) @ RY(sg*w)); A.cube(.62, .2, .05, 0, 0, .0, 'grey'); A.cube(.5, .1, .03, 0, 0, .022, 'black'); A.pop()
    for sg in (1, -1):
        for x, z in ((2.6, 31.4), (1.7, 32.9), (2.9, 29.0)): A.lathe([(.2, 0), (.2, .3), (.14, .34), (0, .34)], sg*x, 19.34, z, 'y', 14, 'grey'); A.cyl(.13, .3, sg*x, 19.62, z+.05, 'z', 12, .02, 'dark')
        door_(A, CT[1], CT[2], .6, W3, (sg,)); A.push(T(sg*3.5, 0, 27.6) @ RY(sg*pi/2)); A.rungs(0, W3+.3, 19.2, .02, 'z+', .42, .33, .12); A.pop(); A.box(.16, 1.25, 1.5, sg*3.56, W3+1.35, 30.2, .03, 'grey', RY(-sg*.06))
        A.cyl(.24, .5, sg*1.5, 20.0, 27.9, 'x', 16, .04, 'smooth')
    A.lathe([(.16, 0), (.16, .5), (.24, .54), (.24, .74), (0, .78)], -.6, 19.8, 30.9, 'y', 14, 'grey'); A.lathe([(.13, 0), (.13, .36), (.2, .4), (0, .5)], .2, 19.9, 31.4, 'y', 12, 'grey')
    director(out, 'Director_Forward', 26.1, 19.95, 20.25, 22.55, half=5.35, pot=True)


def radar(B, y, z, w, h):
    "the mattress of her radar: a stiff frame, a close screen of wires, its rows of dipoles"
    for a in (-1, 1): B.beam((a*w/2, y-h/2, z), (a*w/2, y+h/2, z), .09, .09, 'grey'); B.beam((-w/2, y+a*h/2, z), (w/2, y+a*h/2, z), .09, .09, 'grey')
    B.cube(w-.04, h-.04, .03, 0, y, z-.06, 'grey')
    for i in range(1, 22): x = lerp(-w/2, w/2, i/22); B.rod((x, y-h/2, z-.03), (x, y+h/2, z-.03), .017, 4, 'grey')
    for i in range(1, 12): v = lerp(y-h/2, y+h/2, i/12); B.rod((-w/2, v, z-.03), (w/2, v, z-.03), .015, 4, 'grey')
    for v in (y-h*.25, y+h*.25): B.beam((-w/2, v, z+.06), (w/2, v, z+.06), .05, .08, 'grey'); [B.rod((x, v-.2, z+.14), (x, v+.2, z+.14), .02, 4, 'grey') for x in [lerp(-w/2+.12, w/2-.12, i/15) for i in range(16)]]


def director(out, name, z, y0, y1, y2, half=5.4, fd=1, pot=False, mast=None, w=2.0):
    """One of her 10.5 m rangefinders: a round drum, the armoured house with its corners turned off, an arm in its sleeve out of either cheek, and the mattress
    of its radar stood off its face."""
    B = P(name); out.append(B); B.crease = 30
    with B.at(T(0, 0, z) @ RY(0 if fd > 0 else pi)):
        B.lathe([(1.95, -.1), (1.95, .02), (1.75, .1), (1.7, y1-y0-.05), (1.8, y1-y0)], 0, y0, 0, 'y', 48, 'smooth'); o = mirror(ease([(1.2, -1.95), (w, -1.1), (w, 1.05), (1.25, 1.9), (0, 1.95)] if pot else [(1.5, -1.85), (w, -1.35), (w, 1.35), (1.5, 1.85)], .35)); o = [p_ for i, p_ in enumerate(o) if i == 0 or math.dist(p_, o[i-1]) > 1e-4]
        g = lambda k: [(x*k, z_*k) for x, z_ in o]; n = len(o); B.loft([lay(g(.97), y1), lay(o, y1+.06), lay(o, y2-.1), lay(g(.965), y2)], 'smooth', caps=False); cap_(B, lay(g(.97), y1), 'smooth', False); cap_(B, lay(g(.965), y2))
        v = lerp(y1, y2, .5); B.tube(lay(g(1.002), y2-.1), .02, 4, 'grey', closed=True)
        for q in (-1, 1):
            if pot: B.cyl(.62, .3, q*(w+.1), v, .3, 'x', 28, .05, 'smooth'); B.cyl(.48, .5, q*(w+.35), v, .3, 'x', 26, .06, 'smooth')
            else: B.box(.7, 1.15, 1.5, q*(w+.3), v, .15, .06, 'smooth')
            B.cyl(.34, half-w-1.0, q*lerp(w, half-.7, .5), v, .3, 'x', 22, .03, 'smooth'); B.cyl(.45, .95, q*(half-.5), v, .3, 'x', 24, .05, 'smooth'); B.cyl(.3, .06, q*(half-.45), v, .74, 'z', 20, 0, 'dark'); B.cyl(.24, .03, q*(half-.45), v, .775, 'z', 18, 0, 'glass')
            B.tube([(q*(w+.5), v+.5, .3), (q*(half-.9), v+.52, .3)], .02, 5, 'rail')
        for x in (-.7, .7): B.beam((x, v-.2, 1.9), (x, v-.2, 2.95), .07, .09, 'grey'); B.beam((x, v+.7, 1.9), (x, v+.7, 2.95), .07, .09, 'grey')
        radar(B, lerp(y1, y2, .55), 3.0, 4.1, 2.0)
        if pot: B.lathe([(.75, 0), (.75, .06), (.2, .1), (.16, .35), (.34, .42), (.34, .62), (0, .66)], 0, y2, -.1, 'y', 28, 'grey'); [B.cube(.42, .05, .1, -.9, lerp(y1+.3, y2-.3, k/5), 1.96, 'grey') for k in range(6)]
        B.push(T(0, y1+.1, -1.95) @ RY(pi)); B.door(0, 0, 0, 'z+', .6, 1.4); B.pop()
    return B


# ---- the block under her bridge tower, and the tower --------------------------------------------------------------------------------------------------
BK = [(3.7, 11.0), (3.7, 21.4), (3.35, 21.7), (1.35, 22.0), (1.0, 21.7), (0, 21.7)]                     # the block
SH = [(0, 10.9), (1.5, 10.95), (2.15, 11.7), (2.35, 13.6), (2.3, 15.6), (1.75, 17.2), (.9, 18.0), (0, 18.2)]                     # the round trunk of the tower over it
SU = [(0, 10.95), (1.6, 11.05), (2.35, 11.8), (2.5, 13.4), (2.4, 14.8), (1.6, 15.9), (.8, 16.3), (0, 16.4)]                   # and over her admiral's bridge
def bridge_tower(out):
    A = P('Bridge_Tower'); out.append(A); A.crease = 30
    b = full(BK); box_(A, b, W3, BR, 'deck', over=.03); bay = lambda r: [(3.68, 18.1), (3.68+r, 18.4), (3.68+r, 20.2), (3.68, 20.5)]
    for sg in (1, -1):
        bb = side([(3.7, 15.6), (3.7, 18.1)]+ease(bay(.65), .25)[1:-1]+[(3.7, 20.5), (3.7, 21.4), (3.35, 21.72), (1.35, 22.02), (1.0, 21.72), (0, 21.72)], sg); screen(A, bb, BR-.05, 19.85); q = side(ease(bay(.65), .25), sg); A.prism(q, 17.95, BR-.02, 'grey'); deck_plate(A, q, BR, .05, 'deck')
        ports_(A, BK[0], BK[1], (.87,), 17.75, (sg,)); door_(A, BK[0], BK[1], .97, W3, (sg,)); door_(A, BK[0], BK[1], .2, W3, (sg,)); rail_(A, side([(3.6, 15.5), (3.6, 11.1)], sg), BR, every=1.2); float_(A, sg*3.74, 18.2, 13.6, sg*pi/2, 1.9, 1.9)
        canvas(A, side([(5.1, 13.5), (4.0, 11.2)], sg), W3+.05, 17.1); rail_(A, side([(4.0, 22.2), (4.0, 20.9), (5.0, 20.9), (5.0, 22.2)], sg), W3, every=.9); hatch(A, sg*4.5, W3, 21.5, .8, 1.0)
        # the trunks up her after corners, the long pipes and the sloped stay
        A.tube([(sg*2.5, W3, 10.75), (sg*2.5, AB-.1, 10.75)], .13, 9, 'grey'); A.tube([(sg*3.4, D1, 10.75), (sg*3.4, W3+1, 10.75)], .16, 9, 'grey'); A.tube([(sg*3.5, 19.85, 15.0), (sg*3.1, AB-.1, 13.7)], .05, 6, 'grey')
    # the trunk, round before and square behind, its door and scuttle
    R = lambda o, k=1.0: full([o[0]]+smooth_(o, 3)[1:-1]+[o[-1]]); s = R(SH); A.prism(s, BR-.02, AB+.1, 'grey', bottom=False, top=False); footband(A, s, BR, .12)
    for sg in (1, -1): port_(A, sg*1.55, 20.55, 17.45, sg*.75, .16); door_(A, SH[3], SH[4], .2, BR, (sg,))
    # the shaft down her after side to her superstructure deck
    A.prism(full([(3.6, 9.9), (3.6, 11.3)]), D1, W3+.6, 'grey', bottom=False); A.prism(full([(1.5, 10.0), (1.5, 11.5)]), W3, AB, 'grey', bottom=False, top=False)

    # her admiral's bridge: a room of bent plate, seven windows across it and three on either cheek, a stage out to a round tub each side
    F_ = [(3.45, 14.6), (3.35, 17.4), (3.15, 19.05), (0, 19.75)]; fl = [(0, 8.5), (2.6, 8.6), (3.55, 9.5), (3.6, 14.2)]; tub = arc(5.25, 15.65, 1.45, 165, 385, 16)
    o = full(fl+[(3.9, 14.3)]+[t_ for t_ in tub]+[(4.2, 17.6), (3.45, 18.7), (3.25, 19.15), (0, 19.9)]); deck_plate(A, o, AB, .1, 'deck'); A.tube(lay(o, AB-.06), .05, 6, 'grey', closed=True)
    w = full(F_); wall = [q for q in w]; A.prism(w, AB, 23.0, 'grey', bottom=False, top=False); A.prism(w, 23.95, AR, 'grey', bottom=False, top=False); deck_plate(A, outset(w, .1, True), AR, .08, 'grey')
    A.prism([(x*.9, 15+(z-15)*.9) for x, z in full([(3.3, 11.2), (3.3, 14.6), (3.2, 17.3), (3.0, 18.9), (0, 19.5)])], AB, AB+.02, 'deck')
    def panes(a, b_, n, m=.1, e=.1):
        L_ = math.dist(a, b_); ww = (L_-2*e-(n-1)*m)/n
        for sg in (1, -1):
            for i in range(n+1):                                                              # the posts between them
                t = ((e+i*(ww+m)-m/2)/L_ if 0 < i < n else (e/2/L_ if not i else 1-e/2/L_)); x, z, W = wallspot(a, b_, t); A.push(T(sg*x, 23.475, z) @ RY(sg*W)); A.cube(m if 0 < i < n else e, .97, .06, 0, 0, -.03, 'grey'); A.pop()
            for i in range(n): x, z, W = wallspot(a, b_, (e+i*(ww+m)+ww/2)/L_); A.push(T(sg*x, 23.475, z) @ RY(sg*W)); A.cube(ww, .95, .02, 0, 0, -.04, 'glass'); A.pop()
    panes(F_[2], (.0, 19.75), 3, .42, .26); panes(F_[1], F_[2], 1, .1, .5); panes(F_[0], F_[1], 3, .2, .42)
    for sg in (1, -1):
        screen(A, side([t_ for t_ in tub[2:-1]], sg), AB, 23.0); canvas(A, side([(4.85, 16.8), (4.35, 17.5), (3.5, 18.75), (3.3, 19.1)], sg), AB+.1, 22.95) ; screen(A, side([(3.55, 14.3), (3.6, 9.6), (2.65, 8.65), (0, 8.55)], sg), AB-.05, 23.2)
        A.lathe([(.5, 0), (.5, .1), (.22, .2), (.2, 1.0), (.3, 1.05), (.3, 1.2), (0, 1.2)], sg*5.25, AB, 15.65, 'y', 20, 'grey')                       # the night sight in the tub
        with A.at(T(sg*5.25, AB+1.35, 15.65) @ RY(sg*.9)): A.box(.5, .42, .7, 0, 0, 0, .06, 'grey'); [A.cyl(.13, 1.5, q*.2, .1, .25, 'z', 14, .02, 'smooth') for q in (-1, 1)]; [A.cyl(.16, .1, q*.2, .1, .98, 'z', 14, .02, 'white') for q in (-1, 1)]
        A.lathe([(.07, 0), (.07, .5), (.2, .55), (.2, .6), (0, .6)], sg*3.75, 23.15, 13.5, 'y', 12, 'grey'); A.box(.42, .5, .42, sg*3.75, 24.05, 13.5, .05, 'grey'); A.cyl(.17, .05, sg*3.97, 24.05, 13.5, 'x', 16, 0, 'glass')
        A.lathe([(.16, 0), (.16, 1.7), (.1, 1.8), (0, 1.8)], sg*3.9, 21.2, 10.9, 'y', 12, 'grey'); A.rod((sg*3.2, 20.0, 14.6), (sg*5.0, AB-.1, 15.6), .07, 7, 'grey'); A.rod((sg*2.2, 19.9, 12.0), (sg*3.4, AB-.1, 10.2), .06, 6, 'grey')
    # the tower above it
    s = R(SU); A.prism(s, AB, FT-.05, 'grey', bottom=False, top=False); A.prism(full([(1.9, 8.9), (2.3, 9.2), (2.3, 11.6)]), AB, AR, 'grey', bottom=False)
    for sg in (1, -1): port_(A, sg*2.5, 26.3, 12.6, sg*pi/2, .15); port_(A, sg*1.95, 26.2, 15.35, sg*.9, .15); port_(A, sg*2.45, 27.45, 12.4, sg*pi/2, .15)

    # the lamp's stage: a lobe before the tower for the great searchlight, one on either side for a fourfold 2 cm, canvas all round
    fp = [(0, 14.9), (2.4, 15.0), (4.4, 15.5), (5.9, 16.6), (6.35, 18.0), (6.05, 19.3), (5.1, 20.25), (3.7, 20.55), (2.6, 20.3), (2.05, 20.35), (1.95, 21.2), (1.45, 22.0), (.75, 22.4), (0, 22.5)]; h = [fp[0]]+smooth_(fp[1:-1], 2)+[fp[-1]]; o = full(h)
    deck_plate(A, o, FP, .08, 'deck'); A.loft([lay(o, FP-.02), lay([(x*.985, 18+(z-18)*.985) for x, z in o], 25.28)], 'grey', caps=False); cap_(A, lay([(x*.985, 18+(z-18)*.985) for x, z in o], 25.28), 'grey', False)
    for sg in (1, -1): q = side(h[1:], sg); screen(A, q, FP-.02, 26.25); canvas(A, side(outset(h[1:], .02), sg), 26.2, 26.85)
    LAMPS.append((0, FP+.02, 20.3, 0)); A.lathe([(.8, 0), (.8, .1), (.5, .2), (.45, .5), (0, .5)], 0, FP, 20.3, 'y', 28, 'grey')
    for sg in (1, -1):
        # the two fins that run up from the stage to the tower, a ladder on the after side of each
        A.stairs((sg*2.2, FP, 17.2), (sg*2.1, FT-.1, 15.9), .5)
        A.rod((sg*2.2, 24.6, 15.6), (sg*4.6, 25.3, 17.2), .06, 6, 'grey'); A.rod((sg*.8, 24.6, 18.0), (sg*.8, 25.3, 20.6), .06, 6, 'grey'); A.box(.6, .7, .5, sg*3.6, FP+.35, 15.9, .03, 'grey')
    V = [(s_*x, y, z) for x, y, z in ((1.35, FP, 19.75), (1.35, 26.15, 19.75), (1.9, 28.2, 15.9), (1.9, FP, 15.7)) for s_ in (1, -1)]; A.add(V, [(0, 2, 4, 6)[::-1], (1, 3, 5, 7), (0, 1, 3, 2), (2, 3, 5, 4)], 'grey')
    [A.box(4.5, .34, .1, .3, v, 21.85, .02, 'deck') for v in (24.45, 25.15)]; [A.cube(.07, 1.15, .1, x, 24.85, 21.77, 'smooth') for x in (-1.5, -.4, .7, 1.8)]; A.cyl(.2, .5, -4.1, 24.95, 20.0, 'z', 16, .03, 'yellow')
    # the rail of slats hung under it round her windows, the yards that stick out before her for her signal lanterns
    for v in (24.75, 25.05): A.tube(lay(full([(3.75, 15.0), (3.65, 17.6), (3.4, 19.4), (0, 20.2)]), v), .045, 5, 'grey')
    for sg in (1, -1): [A.rod((sg*x, AR, z*.97), (sg*x, 25.3, z), .025, 5, 'grey') for x, z in ((3.7, 15.6), (3.6, 17.9), (3.3, 19.3), (1.7, 19.8))]
    Y = P('Tower_Yards'); out.append(Y); Y.crease = 30
    for sg in (1, -1): Y.tube([(sg*.9, 29.0, 19.6), (sg*.2, 30.15, 22.8)], .05, 7, 'grey'); Y.tube([(sg*1.3, 25.4, 22.0), (sg*.1, 25.7, 24.9)], .05, 7, 'grey')
    Y.tube([(0, 30.15, 22.8), (0, 25.7, 24.9)], .015, 4, 'rail')
    a, c = (-5.5, 25.48, 19.4), (-8.5, 25.48, 19.9); arm(Y, a, c)


def foretop(out):
    A = P('Foretop'); out.append(A); A.crease = 30
    O_ = [(5.08, 10.2), (5.25, 12.0), (5.25, 14.6), (5.05, 15.15), (2.3, 17.95), (2.05, 18.35), (1.95, 18.8), (1.6, 19.3), (.9, 19.6), (0, 19.7)]; o = [(2.3, 9.5), (4.3, 9.6)]+O_; f = full(o); deck_plate(A, f, FT, .09, 'wood'); A.tube(lay(f, FT-.07), .05, 6, 'grey', closed=True)
    for sg in (1, -1):
        screen(A, side([(4.75, 9.95)]+[(x+.08, z+.03) for x, z in O_[:-1]]+[(0, 19.78)], sg), FT-.15, 30.1); A.tube([(sg*(x+.1), 30.1, z+.03) for x, z in [(4.75, 9.95)]+O_], .07, 6, 'grey'); rail_(A, side([(4.7, 9.9), (4.2, 9.65), (2.3, 9.55)], sg), FT)
        for v in (28.75, 29.4): A.box(.1, .34, 4.3, sg*5.42, v, 12.7, .02, 'deck')                                        # the two planks slung along her wing
        [A.cube(.16, 1.15, .07, sg*5.33, 29.1, z, 'grey') for z in (10.9, 12.2, 13.5, 14.8)]; A.rod((sg*2.3, 26.1, 11.4), (sg*4.9, FT-.1, 10.2), .09, 8, 'grey'); A.rod((sg*2.4, 26.6, 13.6), (sg*5.2, FT-.1, 13.4), .07, 7, 'grey')
        sight(A, sg*4.3, FT+.35, 14.9, sg*.9); sight(A, sg*3.3, FT+.35, 16.3, sg*.5); A.box(.9, .9, .6, sg*4.4, FT+.45, 9.7, .04, 'grey')
    h = [(0, 10.9), (1.9, 11.0), (2.6, 11.9), (2.75, 13.6), (2.5, 16.2), (1.6, 17.5), (0, 17.9)]; s = full([h[0]]+smooth_(h, 3)[1:-1]+[h[-1]]); A.prism(s, FT, FR_-.05, 'smooth', bottom=False, top=False); deck_plate(A, outset(s, .05, True), FR_, .09, 'grey')
    A.prism(full([(1.0, 9.9), (2.7, 10.0), (2.7, 12.0)]), FT, 30.1, 'grey', bottom=False)
    for sg in (1, -1): door_(A, h[4], h[5], .45, FT, (sg,)); A.tube([(sg*(2.72+.02), 29.0+.75*math.sin(t), 14.2+.9*math.cos(t)) for t in [pi*k/8 for k in range(9)]], .035, 5, 'grey'); A.lathe([(.14, 0), (.14, .35), (.22, .4), (.22, .6), (0, .62)], sg*2.2, FR_, 15.6, 'y', 12, 'grey'); A.lathe([(.12, 0), (.12, .4), (0, .42)], sg*1.2, FR_, 17.0, 'y', 12, 'grey')
    lines_on(A, [(2.3, 11.2), (-2.3, 11.2)], FR_, h=.9, every=1.0)
    B = director(out, 'Director_Foretop', 14.35, FR_, 31.7, 33.65, half=5.7)
    B.tube([(0, 33.6, 14.4), (0, 35.5, 14.4)], .05, 6, 'grey'); [B.rod((q*.5, 33.6, 14.2), (0, 34.6, 14.4), .03, 5, 'grey') for q in (-1, 1)]; B.lathe([(.09, 0), (.09, .25), (0, .3)], 0, 34.9, 14.4, 'y', 10, 'grey')


def foremast(out):
    N = P('Foremast'); out.append(N); N.crease = 30; zt = table([(23, 8.0), (40, 8.55)]); pole(N, (0, AB, zt(23)), (0, 40.0, zt(40)), table([(21, .3), (30, .25), (40, .17)]), 20); N.tube([(0, 39.9, zt(40)), (0, 42.2, zt(40)+.05)], .05, 6, 'grey')
    N.tube([(.42, 23.5, 7.8), (.3, 39.0, 8.5)], .05, 6, 'grey'); [N.rungs(0, a, a+2, zt(a+1)-.24, 'z-', .34, .33, .1) for a in range(24, 38, 2)]
    yd(N, 35.8, zt(35.8)+.45, 6.1, 1.2); yd(N, 39.2, zt(39.2), 2.2, 1.15, 3); [arm(N, (q*4.86, 28.74, 10.1), (q*9.6, 28.74, 9.0), 1.05, 5) for q in (-1, 1)]; [N.rod((q*4.9, 28.3, 10.1), (q*4.0, FT, 10.6), .05, 6, 'grey') for q in (-1, 1)]; N.lathe([(.5, 0), (.5, .08), (0, .1)], 0, 37.6, zt(37.6), 'y', 16, 'grey')
    # the gallery that leads from her tower past the mast to her funnel
    for sg in (1, -1): rail_(N, side([(.75, 8.5), (.75, 4.4)], sg), 22.2, h=1.1, every=.8); N.beam((sg*.7, 22.1, 9.0), (sg*.7, 22.1, 4.2), .07, .16, 'grey')
    deck_plate(N, [(-.8, 4.2), (.8, 4.2), (.8, 9.0), (-.8, 9.0)], 22.2, .05, 'dark'); deck_plate(N, full([(2.6, 3.9), (2.9, 5.2), (1.6, 6.3), (0, 6.5)]), 22.2, .08, 'deck'); [rail_(N, side([(2.6, 4.0), (2.85, 5.2), (1.6, 6.2), (.8, 6.4)], sg), 22.2) for sg in (1, -1)]
    N.lathe([(.05, 0), (.05, .5), (.3, .7), (.55, 1.3), (.6, 1.34), (0, 1.0)], 0, 18.1, 5.6, 'y', 24, 'dark'); N.rod((0, 19.1, 5.6), (0, 22.1, 6.0), .03, 5, 'grey')                     # her bell of a loudspeaker hung under it


def arm(p, a, c, d=1.0, n=3):
    "a signal yard out from her tower: a stout spar, the rail hung under it"
    e = tuple(lerp(u_, v, .93) for u_, v in zip(a, c)); p.tube([a, c], .075, 8, 'grey'); p.tube([(a[0], a[1]-d, a[2]), (e[0], e[1]-d, e[2])], .05, 7, 'grey'); [p.rod(tuple(lerp(u_, v, i/n) for u_, v in zip(a, c)), (lerp(a[0], e[0], i/n), a[1]-d, lerp(a[2], e[2], i/n)), .045, 6, 'grey') for i in range(n+1)]


def taper(p, pts, rs, seg=8, mat='grey'):
    "a spar that thins toward its ends"
    d = (Vector(pts[-1])-Vector(pts[0])).normalized(); u = d.orthogonal().normalized(); w = d.cross(u); p.loft([[tuple(Vector(c)+(u*math.cos(t)+w*math.sin(t))*r) for t in [2*pi*k/seg for k in range(seg)]] for c, r in zip(pts, rs)], mat)


def yd(N, v, z, h, d=.9, n=4, rake=0.0):
    "a yard with the flag jackstay under it on its short hangers"
    taper(N, [(-h, v, z), (-h*.5, v, z), (h*.5, v, z), (h, v, z)], [.07, .12, .12, .07]); N.tube([(-h*.92, v-d, z), (h*.92, v-d, z)], .055, 6, 'grey')
    for q in (-1, 1): [N.rod((q*h*t, v, z), (q*h*(t if t < 1 else .92), v-d, z), .045, 5, 'grey') for t in [(i+1)/n for i in range(n)]]


# ---- her funnel ---------------------------------------------------------------------------------------------------------------------------------
def fo(w, za, zf, n=12, e=3.3):
    a = [(w*math.cos(pi/2*i/n), zf-e+e*math.sin(pi/2*i/n)) for i in range(n+1)]; b = [(w*math.cos(pi/2*i/n), za+e-e*math.sin(pi/2*i/n)) for i in range(n+1)]
    r = b[::-1]+[(w, lerp(za+e, zf-e, t)) for t in (.25, .5, .75)]+a; return r+[(-x, z) for x, z in r[1:-1][::-1]]
FW, FA, FF = 3.35, -6.25, 4.4                                                                                          # half her funnel's breadth, its after and its fore end
def funnel(out):
    A = P('Funnel'); out.append(A); A.crease = 28; R = lambda v, w=FW, a=FA, f=FF, e=3.3: lay(fo(w, a, f, e=e), v)
    # the trunk: broad on her deck, its fore side swept up and aft to the funnel's foot
    A.loft([R(D1-.05), R(24.3)], 'grey', caps=False); A.tube(R(11.55, FW+.02, FA-.02, FF+.02), .045, 5, 'grey', closed=True)
    S = [(D1, 11.2, 4.5), (12.4, 10.6, 4.3), (14.0, 9.4, 3.9), (15.3, 8.0, 3.55), (16.6, 6.8, 3.25), (17.9, 5.9, 2.9), (19.2, 5.1, 2.4), (20.0, 4.3, 1.9)]; A.loft([[(w*math.cos(t)*(1 if abs(math.cos(t)) > .7 else 1.0), v, lerp(-1.5, zf, max(0, math.sin(t))**.55)) for t in [pi*k/24 for k in range(25)]]+[(-w, v, -1.6), (w, v, -1.6)] for v, zf, w in S], 'grey', caps=False)
    for v in (13.0, 15.0, 16.4): A.tube(R(v, FW+.015, FA-.015, FF+.015), .03, 5, 'grey', closed=True)
    for v in (19.7, 21.9, 23.2): A.tube(R(v, FW+.015, FA-.015, FF+.015), .03, 5, 'grey', closed=True)
    # the four domed heads of her boiler rooms' vents on the trunk's shoulder
    for sg in (1, -1):
        for x, y, z, r in ((1.5, 16.6, 6.6, 1.05), (2.9, 15.1, 7.4, .95)): A.lathe([(r, -1.2), (r, .05), (r*.92, .42), (r*.65, .74), (r*.3, .88), (0, .9)], sg*x, y, z, 'y', 28, 'smooth')
    # her cap: a rolled shelf with its row of pipes' heads, the dark mouth over it raked down aft
    A.loft([R(24.05), R(24.2, FW+.12, FA-.12, FF+.12), R(24.3, FW+.32, FA-.32, FF+.32), R(24.62, FW+.34, FA-.34, FF+.34), R(24.72, FW+.26, FA-.26, FF+.26), R(24.74, FW-.3, FA+.5, FF-.4)], 'smooth', caps=False); A.tube(R(24.28, FW+.33, FA-.33, FF+.33), .06, 7, 'grey', closed=True)
    sh = fo(FW+.2, FA-.2, FF+.2)
    for i, (x, z) in enumerate(sh): x1, z1 = sh[(i+1) % len(sh)]; L_ = math.dist((x, z), (x1, z1)); [A.lathe([(.13, 0), (.13, .6), (.1, .62), (0, .62)], lerp(x, x1, t), 24.7, lerp(z, z1, t), 'y', 10, 'grey') for t in ((.25, .75) if L_ > .8 else (.5,) if i % 2 == 0 or L_ > .55 else ())]
    rise = lambda z: 25.05+(z+5.9)*.2; m = [fo(FW-.25, FA+.35, FF-.3, e=3.0), fo(FW-.3, FA+.2, FF-.25, e=3.0)]; B = [lay(m[0], 24.7), [(x, rise(z), z) for x, z in m[1]]]; A.loft(B, 'deck', caps=False); A.tube(B[1], .06, 7, 'dark', closed=True)
    inn = [[(x*.97, rise(z)-.01, -.95+(z+.95)*.975) for x, z in m[1]], [(x*.95, 24.5, -.95+(z+.95)*.96) for x, z in m[1]]]; A.loft(inn, 'black', caps=False); cap_(A, inn[1], 'black')
    A.tube([(x*1.05, 25.9, .8+(z-.8)*1.06) for x, z in [q for q in m[0][5:-5] if q[1] > -1.0]], .035, 5, 'grey')
    # the frame of bars that carries her funnel's cover
    g = lambda x, z, d=0.0: (x, rise(z)+d, z)
    for sg in (1, -1): A.tube([g(sg*1.9, 3.1, .0), g(sg*1.75, 1.6, .75), g(sg*1.75, -3.0, .8), g(sg*1.0, -5.9, .05)], .05, 6, 'dark'); [A.rod(g(sg*1.75, z, .78), g(sg*(FW-.35), z, 0), .035, 5, 'dark') for z in (1.6, -.7, -3.0)]
    for z in (1.6, -.7, -3.0): A.rod(g(-1.75, z, .78), g(1.75, z, .78), .04, 5, 'dark')
    for z in (2.2, .4, -1.4, -3.2): A.beam((-2.7, rise(z)-.35, z), (2.7, rise(z)-.35, z), .07, .3, 'dark')
    # her gallery: along either side from her lamps' hangars and round her after end, canvas on its rails, a great lamp at each after corner
    G = [(0, -8.15), (1.6, -8.1), (4.3, -8.0), (5.2, -7.3), (5.45, -6.0), (5.45, -.7), (3.3, -.7)]; o = full(G); deck_plate(A, o, GF, .09, 'deck'); A.tube(lay(o, GF-.07), .045, 6, 'grey', closed=True)
    for sg in (1, -1):
        canvas(A, side([(1.6, -8.12), (4.3, -8.02), (5.22, -7.32), (5.47, -6.0), (5.47, -.7)], sg), GF, 19.55); rail_(A, side([(1.6, -8.1), (0, -8.15)], sg), GF); LAMPS.append((sg*4.1, GF+.02, -6.7, sg)); A.lathe([(.75, 0), (.75, .1), (.5, .2), (.45, .55), (0, .55)], sg*4.1, GF, -6.7, 'y', 28, 'grey')
        for z in (-1.3, -2.7): A.box(.5, 1.0, .5, sg*4.7, GF+.5, z, .04, 'grey')
        for z in (-1.6, -3.6, -5.4): bracket(A, (sg*FW, z), (sg*5.3, z), GF-.1, 1.3, .05)
        for x in (1.0, 2.4): bracket(A, (sg*x, FA+.1), (sg*x, -7.9), GF-.1, 1.2, .05)
        # the hangar: a drum let into her side, its roof of ribbed slats rolled over like a shell
        hx, hz, r, hy = 4.35, 1.85, 2.25, 20.95; A.lathe([(0, 18.9), (r-.25, 18.9), (r-.05, 19.0), (r, 19.15), (r, hy), (r-.05, hy+.05)], sg*hx, 0, hz, 'y', 52, 'smooth'); A.ring(r+.01, .035, sg*hx, hy, hz, 'y', 48, 5, 'grey')
        K = []; nl = 15
        for i in range(nl+1):
            t = pi*i/nl; c = math.cos(t); s = math.sin(t); K.append([(sg*hx+(r-.02)*math.sin(e)*c, hy+(r-.02)*math.sin(e)*s, hz+(r-.02)*math.cos(e)) for e in [pi*k/20 for k in range(21)]])
        sheet_(A, K, 'smooth'); sheet_(A, K[::-1], 'smooth'); [A.tube([(a, b, c) for a, b, c in q_], .035, 5, 'smooth') for q_ in K[1:-1]]; [A.cyl(.34, .1, sg*hx, hy+.1, hz+q*(r-.05), 'z', 22, .03, 'grey') for q in (-1, 1)]
        for z in (1.0, 2.7): A.tube([(sg*(FW+.95), 19.0, z), (sg*(FW+.95), 17.0, z), (sg*(FW+.75), 16.7, z), (sg*(FW+.02), 16.7, z)], .07, 7, 'grey'); A.tube([(sg*(FW+.55), 19.0, z), (sg*(FW+.55), 17.4, z), (sg*FW, 17.1, z)], .07, 7, 'grey')
        # the slatted mouths low on her side, cut on the slope of her uptakes
        V = [(-3.2, 13.9), (-.95, 13.9), (.95, 11.6), (-3.2, 11.6)]; X = sg*(FW+.02); plate_(A, [(X, y, z) for z, y in V], 'black'); A.tube([(X, y, z) for z, y in V], .06, 6, 'grey', closed=True)
        for k in range(1, 10): y = lerp(11.6, 13.9, k/10); zf = lerp(.95, -.95, (y-11.6)/2.3); A.beam((sg*(FW+.06), y, -3.2), (sg*(FW+.06), y, zf), .1, .05, 'grey')
        A.tube([(sg*(FW+.1), 11.0, 1.5), (sg*(FW+.1), 14.4, -1.5), (sg*(FW+.1), GF-.1, -1.5)], .09, 8, 'grey'); A.tube([(sg*(FW+.1), GF, -1.0), (sg*(FW+.1), 21.3, -1.0), (sg*(FW+.1), 24.2, -1.0)], .07, 8, 'grey'); A.rungs(sg*FW, 9.3, 18.3, -4.3, 'x+' if sg > 0 else 'x-', .42, .35, .13); A.rungs(sg*FW, GF+.3, 24.2, -.45, 'x+' if sg > 0 else 'x-', .42, .35, .13)
        A.box(.2, .9, 2.6, sg*(FW+.02), 15.65, -3.9, .03, 'black')
        for v in (24.35, 22.2): A.tube([(sg*(1.6+.55*math.cos(t)), v, FA+.1-.1-.95*math.sin(t)) for t in [pi*k/8 for k in range(9)]], .035, 5, 'grey')
        # the jibs for her boats' falls folded along her side under the gallery
        A.tube([(sg*(FW+.35), 16.75, -7.0), (sg*(FW+2.0), 16.35, 1.2)], .07, 7, 'grey'); A.tube([(sg*(FW+.35), 18.3, -6.6), (sg*(FW+2.0), 16.45, 1.2)], .05, 6, 'grey'); A.lathe([(.5, 0), (.5, .12), (.2, .2), (.2, 2.4), (0, 2.4)], sg*(FW+.35), 16.2, -6.6, 'y', 16, 'grey')
        # the stacked pipes against her after end
        [A.tube([(sg*1.1, y, FA-.05), (sg*1.1, y, FA-.75), (sg*2.9, y, FA-.55), (sg*3.0, y, FA+1.0)], .06, 6, 'grey') for y in (9.6, 10.0, 10.4, 10.8, 11.2)]; A.tube([(sg*1.0, D1, FA-1.0), (sg*1.0, 11.9, FA-1.0), (sg*1.0, 12.35, FA-.75), (sg*1.0, 12.2, FA-.1)], .15, 9, 'grey')
    # the house under the trunk on either side, where her boats lie
    for sg in (1, -1): q = [(3.3, .6), (5.4, .9), (6.0, 4.0), (6.0, 11.0), (3.3, 11.0)]; A.prism(side(q, sg), D1-.02, 13.1, 'grey', bottom=False, top=False); deck_plate(A, side(q, sg), 13.1, .07, 'grey'); door_(A, (5.4, .9), (6.0, 4.0), .5, D1, (sg,)); door_(A, (6.0, 4.0), (6.0, 11.0), .5, D1, (sg,))


# ---- her boats, cranes and catapult ------------------------------------------------------------------------------------------------------------------
def boat_(p, m, *a, **k):
    "a launch in other paints"
    n = len(p.F); launch_(p, *a, **k)
    for u, v in m.items():
        p.mats.append(v) if v not in p.mats else None; i, j = p.mats.index(u), p.mats.index(v); p.M[n:] = [j if c == i else c for c in p.M[n:]]


def boats(out):
    B = P('Boats'); out.append(B); B.crease = 30
    for sg in (1, -1):
        boat_(B, {'strip': 'smooth'}, sg*10.0, 12.05, 8.6, 11.4, 2.9, 1.7, cabin=True); [B.box(2.6, .2, .3, sg*9.9, 11.95, z, .03, 'yellow') for z in (5.6, 11.6)]
        for z in (5.6, 11.6): B.beam((sg*7.8, 11.85, z), (sg*11.3, 11.85, z), .16, .18, 'grey'); B.rod((sg*9.6, D1, z), (sg*9.6, 11.8, z), .1, 8, 'grey'); B.rod((sg*9.6, 10.2, z), (sg*7.9, 11.7, z), .06, 6, 'grey')
        for x, y, z, l in ((7.55, 14.0, 6.4, 8.6), (5.55, 14.55, 6.3, 8.2)): white_(B, B.whaleboat, sg*x, y, z, l, 2.1, 1.15, yaw=0, cover=False); [B.box(.3, y-13.05, .25, sg*x, (y+13.05)/2, z+e, .03, 'grey') for e in (-2.3, 2.3)]; [B.box(1.7, .18, .25, sg*x, y+.02, z+e, .03, 'yellow') for e in (-2.3, 2.3)]
        B.whaleboat(sg*3.7, 15.5, 6.6, 5.6, 1.7, .85, yaw=0, cover=False); [B.box(.25, 2.3, .2, sg*3.9, 14.3, 6.6+e, .03, 'grey') for e in (-1.5, 1.5)]
        boat_(B, {'white': 'smooth', 'strip': 'red'}, sg*6.9, 12.85, -19.3, 12.1, 3.0, 1.75); B.push(T(sg*3.25, 14.7, -19.3) @ RY(sg*.15)); boat_(B, {'white': 'smooth', 'strip': 'red'}, 0, 0, 0, 11.9, 2.8, 1.7); B.pop()
        for z in (-16.4, -22.4): B.beam((sg*1.6, 14.55, z), (sg*5.0, 14.55, z), .18, .2, 'grey'); [B.rod((sg*x, E1, z), (sg*x, 14.5, z), .11, 8, 'grey') for x in (2.4, 4.8)]; B.box(2.3, .9, .3, sg*6.9, E1+.5, z, .04, 'grey'); B.box(2.0, .2, .32, sg*6.9, 12.8, z, .03, 'yellow'); B.box(2.0, .2, .3, sg*3.55, 14.68, z, .03, 'yellow')


# (the gallows is kept low enough for the catapult's car, and the lines lie along the jib, clear of a scout's floats)
def cranes(out):
    for sg, s in ((1, 'P'), (-1, 'S')):
        A = P(f'Crane_{s}'); out.append(A); A.crease = 30; X, Z, v, yaw = sg*13.6, -8.6, on(13.6, -8.6), -sg*.26; m_ = T(X, v, Z) @ RY(yaw); wd = lambda x, y, z: m_ @ Vector((x, y, z))
        with A.at(m_):
            A.lathe([(1.75, -.1), (1.75, .1), (1.5, .16), (1.45, .3), (0, .3)], ax='y', seg=40, mat='grey')
            A.box(1.9, 1.9, 1.5, 0, 1.25, 1.2, .05, 'grey'); A.box(2.2, .14, 4.1, 0, .32, 0, .03, 'smooth'); A.cyl(.5, 1.5, 0, 1.15, -.55, 'x', 24, .03, 'dark'); A.cyl(.62, .1, -.8, 1.15, -.55, 'x', 24, .02, 'grey'); A.cyl(.62, .1, .8, 1.15, -.55, 'x', 24, .02, 'grey'); A.box(1.2, .8, .9, 0, .8, -1.45, .05, 'grey')
            for q in (-1, 1):                                                                   # either side a frame of broad plates: an upright slab before, a triangle open abaft it
                x = q*1.05; plate_(A, [(x, y, z) for z, y in ((2.0, .3), (2.0, 2.4), (1.35, 2.4), (1.35, .3))], 'smooth', .12)
                for a, b, w in (((.35, 2.0), (.35, -2.0), .3), ((2.25, 2.0), (1.75, -1.3), .24), ((1.8, -1.2), (.4, -2.0), .28), ((.5, 1.2), (1.9, -.9), .14)): A.beam((x, a[0], a[1]), (x, b[0], b[1]), .12, w, 'smooth')
                # and the gallows over it, a plate bent and lightened with holes, stayed from behind
                B_ = [(x*lerp(1, .6, t), lerp(2.4, 3.05, t)+.2*math.sin(pi*t), lerp(1.85, -2.1, t)-.4*math.sin(pi*t)) for t in [i/8 for i in range(9)]]
                for o_, h_ in ((-.22, .12), (.22, .12)): A.tube([(a, b+o_*.6, c+o_) for a, b, c in B_], 1, mat='smooth', sq=(.12, h_))
                for a, b, c in B_[::2]: A.beam((a, b-.15, c-.25), (a, b+.15, c+.25), .1, .16, 'smooth')
                A.tube([(x, 1.5, -1.55), (x*.6, 3.0, -2.1)], .075, 9, 'smooth')
            A.cyl(.13, 1.5, 0, 3.0, -2.1, 'x', 16, .02, 'smooth'); [A.cyl(.26, .08, e, 3.0, -2.1, 'x', 22, .01, 'dark') for e in (-.3, -.1, .1, .3)]; A.beam((-1.05, 2.3, 1.9), (1.05, 2.3, 1.9), .2, .2, 'smooth'); A.lathe([(.17, -.15), (.17, .15), (0, .16)], 1.15, 1.75, -1.55, 'x', 14, 'smooth')
        # its jib, housed up and forward across her to lie over her bridge deck: two box girders drawn together at the head
        foot, tip = wd(0, 2.45, 1.95), Vector((sg*4.0, 23.1, 8.7)); d = tip-foot; u = Vector((d.z, 0, -d.x)).normalized(); m = d.cross(u).normalized(); at = lambda t, e: foot+d*t+u*e*lerp(1.0, .3, t)
        for q in (-1, 1):
            R = []
            for t, h in ((0, .3), (.06, .6), (.5, .8), (.94, .5), (1, .35)): c = at(t, q); R.append([tuple(c+u*a+m*b) for a, b in ((-.14, -h/2), (.14, -h/2), (.14, h/2), (-.14, h/2))])
            A.loft(R, 'smooth')
        for t in (.19, .41, .63): A.beam(tuple(at(t, -1)), tuple(at(t, 1)), .24, .34, 'smooth')
        for e in (-.35, 0, .35): c = tip+u*e; A.push(T(*c) @ RY(math.atan2(u.x, u.z)) @ RY(pi/2)); A.pop(); A.lathe([(.42, -.05), (.48, 0), (.42, .05), (.3, .05), (.3, -.05), (.42, -.05)], *c, 'x' if abs(u.x) > .7 else 'z', 22, 'white')
        h = wd(0, 3.05, -2.1); m2 = lambda e: at(.2, 0)+m*-.62+u*e; [(A.rod(tuple(h+u*e), tuple(m2(e)), .018, 4, 'rail'), A.rod(tuple(m2(e)), tuple(tip+u*e*.4+Vector((0, .3, 0))), .018, 4, 'rail')) for e in (-.4, -.15, .15, .4)]; c = at(.63, 0)+Vector((0, .5, 0)); A.cyl(.14, 1.5, *c, 'x', 12, .02, 'grey')


def catapult(out):
    K = P('Catapult_Track'); out.append(K); K.crease = 30; cat_track(K, D1+.38, CZ, 17.4)
    for x in [lerp(-16.4, 16.4, i/12) for i in range(13)]:
        if abs(x) < 10: K.box(.3, .4, 2.6, x, D1+.2, CZ, .02, 'grey')
        else: s = 1 if x > 0 else -1; [K.rod((x, D1+.36, CZ+e), (s*(12.6 if abs(x) < 14 else 13.2), D1-1.6, CZ+e), .08, 7, 'grey') for e in (-.95, .95)]
    for e in (-1, 1):                                                                                     # the plated walks along either side of it
        plate_(K, [(x, D1+.1, CZ+e*w) for x, w in ((-10.2, 1.2), (10.2, 1.2), (10.2, 2.0), (-10.2, 2.0))], 'smooth'); [K.cube(.06, .03, .8, x, D1+.11, CZ+e*1.6, 'deck') for x in [lerp(-9.6, 9.6, i/12) for i in range(13)]]


# ---- her after house ------------------------------------------------------------------------------------------------------------------------------------
O1 = [(5.0, -45.9), (7.0, -45.5), (7.35, -43.0), (7.35, -35.6), (5.9, -30.8), (5.9, -15.4)]                          # its lower storey
O2 = [(0, -44.2), (1.6, -44.1), (3.0, -42.9), (3.75, -41.6), (3.75, -28.9)]                                       # the upper
O3 = [(0, -41.5), (1.3, -41.45), (1.85, -40.8), (2.05, -38.0), (2.0, -35.2), (1.5, -34.3), (0, -34.1)]          # the round house under her after director
def after_house(out):
    A = P('After_House'); out.append(A); A.crease = 26; o = full(O1); box_(A, o, D1-.02, E1, 'wood'); q = full(O2); box_(A, q, E1, E2, 'wood')
    for sg in (1, -1):
        rail_(A, side([(4.0, -45.8), (6.0, -45.6), (6.95, -45.3), (7.3, -43.0), (7.3, -40.2)], sg), E1); rail_(A, side([(7.0, -34.8), (5.85, -30.8), (5.85, -25.2)], sg), E1); rail_(A, side([(0, -44.1), (1.6, -44.0), (3.0, -42.8), (3.7, -41.6), (3.7, -37.6)], sg), E2); rail_(A, side([(3.7, -33.4), (3.7, -29.0), (1.5, -28.95)], sg), E2)
        screen(A, side([(7.4, -39.6), (7.9, -38.9), (8.0, -36.2), (7.0, -34.9), (5.2, -34.6)], sg), E1-.9, 12.7); deck_plate(A, side([(5.5, -39.6), (7.4, -39.6), (7.85, -38.9), (7.95, -36.2), (7.0, -34.9), (5.5, -34.7)], sg), E1+.01, .07, 'wood')
        # the bulwark that bows out round the director's crew
        g = ease([(1.6, -33.1), (3.7, -33.3), (4.6, -34.6), (4.6, -36.2), (3.7, -36.9), (3.7, -38.6)], .5); screen(A, side(g, sg), E2-.5, 15.5); deck_plate(A, side(g+[(1.6, -38.6)], sg), E2+.02, .05, 'wood')
        ports_(A, O2[3], O2[4], (.33, .78, .87), 13.3, (sg,)); grille_(A, O2[3], O2[4], .2, 13.1, 1.7, 1.3, 7, (sg,)); grille_(A, O2[3], O2[4], .925, 13.05, .9, 1.6, 8, (sg,))
        A.lathe([(.32, 0), (.32, 1.9), (0, 1.95)], sg*4.1, E1, -35.2, 'y', 16, 'grey'); chest(A, sg*4.4, E1, -40.9, 1.0, .7, .7, sg*pi/2, 'grey')
        [A.box(1.9, .24, 1.2, sg*2.8, E2+.16+.27*k, -31.0, .06, 'canvas') for k in range(3)]; A.box(1.3, .9, 1.1, sg*2.9, E2+.48, -29.6, .05, 'grey') ; [A.box(1.7, .24, 1.3, sg*2.7, E2+.16+.27*k, -40.3, .06, 'canvas') for k in range(3)]
        A.stairs((sg*4.35, E1, -27.6), (sg*4.35, E2, -29.6), .55); A.stairs((sg*8.5, D1, -40.3), (sg*7.35, E1, -40.3), .6)
        door_(A, O1[3], O1[4], .5, D1, (sg,)); door_(A, O1[4], O1[5], .45, D1, (sg,)); buoy(A, sg*7.4, 10.9, -37.0, sg*pi/2); A.push(T(sg*7.37, 10.0, -38.2) @ RY(sg*pi/2)); A.box(1.5, 1.3, .05, 0, 0, 0, .02, 'white'); A.cube(1.35, 1.15, .03, 0, 0, .025, 'black'); A.pop()
        for z, w, h in ((-15.9, 2.0, 1.7),): A.prism(side([(5.9, -19.2), (7.5, -19.2), (7.5, -15.6), (5.9, -15.6)], sg), D1, 11.3, 'grey', bottom=False); grille_(A, (7.5, -19.2), (7.5, -15.6), .5, 10.5, 3.0, 1.1, 5, (sg,))
        for z, w in ((-20.3, 1.2), (-21.9, 1.5)): A.box(1.0, 1.9, w, sg*6.4, D1+.95, z, .05, 'grey')
        grille_(A, O1[4], O1[5], .36, 10.1, 1.6, 1.5, 7, (sg,)); A.cube(.04, .5, 3.1, sg*5.93, 11.35-.1, -25.0, 'dark'); A.rod((sg*5.9, 10.9, -16.0), (sg*6.5, 12.1, -16.0), .1, 8, 'grey')
        A.tube([(sg*7.0, 12.1, -16.0), (sg*7.0, 12.1, -25.2)], .12, 9, 'grey'); [A.beam((sg*5.9, 11.75, z), (sg*7.1, 12.0, z), .14, .14, 'grey') for z in (-16.6, -19.4, -22.4, -24.8)]
        for z in (-39.3, -41.6, -44.6): A.box(.1, .5, .5, sg*7.38, 10.5, z, .02, 'grey')
    # the round house and its director, the gun's drum abaft it
    B = P('After_Director_House'); out.append(B); B.crease = 30; h = full([O3[0]]+smooth_(O3, 2)[1:-1]+[O3[-1]]); B.loft([lay(h, E2-.02), lay(h, E3-.12), lay([(x*.96, -37.8+(z+37.8)*.97) for x, z in h], E3)], 'smooth', caps=False); cap_(B, lay([(x*.96, -37.8+(z+37.8)*.97) for x, z in h], E3)); footband(B, h, E2, .12)
    for sg in (1, -1): door_(B, O3[4], O3[3], .7, E2, (sg,)); B.lathe([(.2, 0), (.2, .5), (.26, .55), (.26, .8), (0, .82)], sg*1.1, E3, -40.6, 'y', 14, 'grey'); sight(B, sg*3.3, E2+.1, -35.4, sg*1.4)
    d = director(out, 'Director_Aft', -36.45, E3, 17.8, 19.65, half=5.6, fd=-1); M_ = P('After_Pole'); out.append(M_); z = -36.35; M_.lathe([(.5, 0), (.42, .12), (.36, .2), (.34, 1.4), (.24, 1.5), (0, 1.5)], 0, 19.62, z, 'y', 20, 'grey'); pole(M_, (0, 21.0, z), (0, 28.6, z), table([(20, .22), (29, .11)]), 12); yd(M_, 26.7, z, 2.15, 1.25, 3); [M_.rod((q*2.15, 26.7, z), (0, 28.1, z), .02, 4, 'rail') for q in (-1, 1)]; M_.tube([(.2, 21.2, z+.2), (.1, 27.0, z+.1)], .025, 5, 'grey')
    drum(out, 'After_Drum', 0, -46.7, E1, 14.1, 1.85, 2.45, 15.15)
    V = P('After_Vents'); out.append(V); V.crease = 30
    for sg in (1, -1):                                                                                     # the two tall hoods beside it, slatted abaft
        q = [(2.35, -48.4), (4.0, -48.4), (4.0, -45.95), (2.35, -45.95)]; p_ = side(q, sg); V.prism(p_, D1, 13.0, 'grey', bottom=False, top=False); R = [lay(p_, 13.0)]
        V.loft([[(x, 13.0+1.15*math.sin(t), -47.17-1.22*math.cos(t)) for t in [pi*k/10 for k in range(11)]] for x in sorted((sg*2.35, sg*4.0))], 'grey'); V.push(T(sg*4.0, 0, -47.17) @ RY(sg*pi/2)); V.cube(1.9, 3.3, .03, 0, 12.0, .012, 'black'); [V.cube(1.95, .06, .12, 0, 10.5+.33*k, .05, 'grey', RX(.5)) for k in range(10)]; V.pop(); reel_(V, sg*5.1, E1, -44.9, sg*.3, .42, .8)
    deck_plate(V, full([(0, -49.8), (2.3, -49.6), (4.0, -48.4), (5.0, -45.9)]), E1, .07, 'wood'); V.prism(full([(0, -49.7), (2.25, -49.5), (3.95, -48.3), (4.95, -45.9)]), D1, E1-.05, 'grey', bottom=False, top=False)


def drum(out, name, x, z, y0, y1, r0, r1, y2):
    "a round post with a broad railed stage on it, and in the stage a tub with a layer's sight"
    B = P(name); out.append(B); B.crease = 30
    with B.at(T(x, 0, z)):
        B.lathe([(r0, y0-.02), (r0, y1-.35), (r1-.1, y1-.12), (r1, y1-.08), (r1, y1+.02), (0, y1+.02)], ax='y', seg=48, mat='smooth'); B.lathe([(1.6, y1), (1.6, y2-.0), (1.52, y2+.03), (1.5, y1+.03), (0, y1+.03)], ax='y', seg=44, mat='smooth'); rail_(B, [(a, b) for a, b in [((r1-.06)*math.sin(t), (r1-.06)*math.cos(t)) for t in [2*pi*k/24 for k in range(25)]]], y1+.02, every=.9)
        B.lathe([(.4, 0), (.4, .1), (.2, .2), (.2, .9), (0, .9)], 0, y1+.03, 0, 'y', 18, 'grey'); B.box(.7, .5, .8, 0, y2+.15, 0, .08, 'grey'); [B.cyl(.17, 1.5, q*.3, y2+.3, .45, 'z', 16, .03, 'smooth') for q in (-1, 1)]; [B.cyl(.2, .14, q*.3, y2+.3, 1.2, 'z', 16, .02, 'white') for q in (-1, 1)]; B.cyl(.16, 2.3, 0, y2+.45, -.1, 'x', 16, .03, 'smooth')
        B.push(RY(pi/2)); B.door(0, y0+.15, r0-.01, 'z+', .6, 1.5); B.pop()


# ---- her mainmast and what stands round it -----------------------------------------------------------------------------------------------------------
def mainmast(out):
    N = P('Mainmast'); out.append(N); N.crease = 30; z = -20.1; pole(N, (0, E1, z), (0, 46.0, z), table([(11, .52), (30, .44), (37, .36), (46, .2)]), 26); N.tube([(0, 45.9, z), (0, 49.4, z+.1)], .05, 6, 'grey'); N.lathe([(1.0, 0), (1.0, .1), (.75, .2), (.7, .5), (0, .5)], 0, E1, z, 'y', 30, 'grey')
    N.tube([(0, 12, z-.72), (0, 36.2, z-.56)], .05, 6, 'grey'); N.rungs(0, 13.0, 31.0, z-.62, 'z-', .4, .34, .12); N.tube([(0, 37.4, z+.52), (0, 44.6, z+.34)], .04, 6, 'grey'); [N.rod((0, v, z), (0, v, z+.5), .03, 5, 'grey') for v in (38, 39.5, 41, 42.5, 44)]; N.lathe([(.3, 0), (.3, 3.0), (.2, 3.1), (0, 3.1)], .2, E1+5.1, z+1.15, 'y', 16, 'grey')
    o = [(-1.25, z-1.45), (1.25, z-1.45), (1.25, z+1.2), (-1.25, z+1.2)]; N.prism(o[::-1], 30.0, 32.1, 'grey', top=False); deck_plate(N, o[::-1], 30.1, .06, 'deck'); lines_on(N, o+o[:1], 32.0, h=.45, every=.7); N.lathe([(.1, 0), (.1, .9), (.16, .95), (.16, 1.1), (0, 1.1)], .9, 32.0, z-1.2, 'y', 10, 'white')
    for v, q in ((23.0, 1),): N.lathe([(.62, 0), (.62, .06), (0, .06)], 0, v, z-1.35, 'y', 20, 'dark'); [N.ring(.64, .025, 0, v+h, z-1.35, 'y', 20, 5, 'grey') for h in (.5, 1.0, 1.4)]; [N.rod((.64*math.cos(t), v, z-1.35+.64*math.sin(t)), (.64*math.cos(t), v+1.4, z-1.35+.64*math.sin(t)), .02, 4, 'grey') for t in [2*pi*k/8 for k in range(8)]]; N.lathe([(.14, 0), (.14, .8), (.22, .85), (.22, 1.2), (0, 1.25)], 0, v, z-1.35, 'y', 12, 'grey')
    # the spreader under her topmast, the great yard stood off abaft it on two arms, her gaff, the small yard at the head
    N.beam((-2.1, 36.75, z-.1), (2.1, 36.75, z-.1), .16, .16, 'grey'); N.beam((0, 36.75, z+.7), (0, 36.75, z-.9), .16, .16, 'grey'); [N.rod((q*2.0, 36.7, z-.1), (q*.4, 35.8, z), .07, 7, 'grey') for q in (-1, 1)]; zy = z-3.95; yd(N, 39.75, zy, 6.5, 1.25, 7)
    for q in (-1, 1): N.tube([(q*.35, 36.8, z-.5), (q*2.1, 39.7, zy)], .08, 7, 'grey'); N.tube([(q*.35, 37.1, z-.4), (q*2.1, 38.6, zy)], .05, 6, 'grey'); N.tube([(q*1.9, 36.8, z-.15), (q*2.0, 39.3, zy+.1)], .05, 6, 'grey')
    taper(N, [(0, 38.9, z-2.9), (0, 41.3, z-6.8)], [.07, .045]); yd(N, 39.55, z-.5, 2.6, 1.2, 3); yd(N, 45.8, z+.3, 2.25, 1.15, 3)
    # the trays of wireless trunks abaft its foot: two boxes on legs, a tall one between
    N.prism(full([(1.25, -23.1), (1.25, -21.1)]), 18.4, 21.2, 'grey'); N.cube(2.2, .04, 1.7, 0, 21.21, -22.1, 'deck'); N.prism(full([(1.0, -26.0), (1.0, -23.4)]), 18.3, 19.9, 'grey'); N.cube(1.8, .04, 2.3, 0, 19.91, -24.7, 'deck'); [N.rod((q*.9, E1, zz), (q*.9, 18.4, zz), .1, 8, 'grey') for q in (-1, 1) for zz in (-21.6, -25.4)]
    for sg in (1, -1): q = [(1.25, -24.9), (3.25, -24.9), (3.25, -21.7), (1.9, -20.9), (1.25, -20.9)]; deck_plate(N, side(q, sg), 17.35, .08, 'deck'); screen(N, side([(1.3, -24.9), (3.25, -24.9), (3.25, -21.7), (1.9, -20.9)], sg), 17.3, 18.5); [N.rod((sg*x, E1, zz), (sg*x, 17.3, zz), .1, 8, 'grey') for x, zz in ((3.1, -24.7), (3.0, -21.9))]


def lamps_aft(out):
    "the two square-footed columns abreast her mainmast for a great lamp each, the tall drum between them"
    for sg, s in ((1, 'P'), (-1, 'S')):
        B = P(f'Lamp_Column_{s}'); out.append(B); B.crease = 30; x0, z0 = 4.3, -26.6; k = [(x0+1.5*math.cos(t)*(1.0 if math.sin(t) > 0 else 1.0), z0-.15+1.55*math.sin(t)) for t in [2*pi*i/32 for i in range(32)]]; r = [(x0+max(-1.45, min(1.45, 1.9*math.cos(t))), z0-.1+max(-1.55, min(1.55, 2.0*math.sin(t)))) for t in [2*pi*i/32 for i in range(32)]]
        f = lambda o: [(sg*x, z) for x, z in (o if sg > 0 else o[::-1])]; B.loft([lay(f(r), E1-.02), lay(f(r), 14.9), lay(f(k), 15.5), lay(f(k), 15.95)], 'grey', caps=False); deck_plate(B, f([(x0+(x-x0)*1.14, z0-.15+(z-z0+.15)*1.14) for x, z in k]), 16.0, .08, 'deck'); rail_(B, f([(x0+(x-x0)*1.1, z0-.15+(z-z0+.15)*1.1) for x, z in k+k[:1]]), 16.0, every=.9); LAMPS.append((sg*x0, 16.02, z0-.15, sg))
        B.lathe([(.8, 0), (.8, .1), (.5, .2), (.45, .55), (0, .55)], sg*x0, 16.0, z0-.15, 'y', 28, 'grey'); [port_(B, sg*(x0+1.46), 15.25, z0+e, sg*pi/2, .14) for e in (.2, -.5)]; door_(B, (x0+1.45, -28.0), (x0+1.45, -25.0), .5, E1, (sg,)); footband(B, f(r), E1, .14)
    drum(out, 'Director_Drum', 0, -26.55, E1, 19.0, 1.95, 2.75, 20.55)


def domes(out):
    "her two flak directors in their balls, each on a post of its own beside her bridge"
    for sg, s in ((1, 'P'), (-1, 'S')):
        B = P(f'HA_Director_{s}'); out.append(B); B.crease = 30; x, z, yc, r = sg*7.1, 16.05, 18.15, 2.1
        B.lathe([(1.42, 11.05), (1.5, 11.15), (1.5, 15.3), (1.56, 15.7), (1.8, 16.25), (2.1, 16.65), (2.16, 16.75), (2.16, 16.95), (2.08, 17.0)], x, 0, z, 'y', 56, 'smooth'); B.lathe([(0, 11.05), (1.42, 11.05)], x, 0, z, 'y', 56, 'smooth'); [B.ring(1.505, .02, x, v, z, 'y', 48, 4, 'grey') for v in (12.3, 13.4, 14.5)]; [B.cube(.1, .2, .1, x+2.17*math.sin(t), 16.85, z+2.17*math.cos(t), 'grey', RY(t)) for t in [2*pi*k/24 for k in range(24)]]
        with B.at(T(x, yc, z) @ RY(sg*.5)):
            B.lathe([(r*math.cos(t), r*.86*math.sin(t)) for t in [lerp(-.6, pi/2, i/20) for i in range(20)]]+[(0, r*.86)], ax='y', seg=56, mat='smooth')
            for q in (-1, 1): B.cyl(.42, .6, q*(r-.35), .55, .55, 'x', 24, .05, 'smooth'); B.cyl(.3, .85, q*(r+.0), .55, .55, 'x', 22, .03, 'smooth'); B.cyl(.33, .12, q*(r+.38), .55, .55, 'x', 22, .03, 'grey'); B.cyl(.16, .04, q*(r+.25), .55, .87, 'z', 14, 0, 'glass'); B.tube([(q*.55, r*.83*math.sin(t), r*.99*math.cos(t)*.97) for t in [lerp(-.3, 1.3, i/10) for i in range(11)]], .025, 5, 'grey')
            B.lathe([(.2, 0), (.2, .24), (.12, .28), (0, .28)], .5, r*.8, -.5, 'y', 14, 'grey')


def rigging(out):
    w = P('Rigging'); out.append(w); z = -20.1
    for q in (-1, 1):
        span(w, (q*5.6, 35.8, 8.9), (q*5.9, 39.75, z-3.9), .5); span(w, (q*3.2, 35.8, 8.9), (q*3.4, 39.75, z-3.9), .5); span(w, (q*.9, 39.3, 8.5), (q*2.1, 45.8, z+.3), 1.1); span(w, (q*.2, 38.2, 8.5), (q*1.0, 45.0, z+.3), 1.2); w.rod((q*2.0, 36.7, z-.1), (q*3.4, GF+1.0, -7.4), .014, 4, 'rail'); w.rod((q*.5, 36.4, z), (q*3.9, E1, -14.9), .014, 4, 'rail'); span(w, (q*6.3, 39.6, z-3.95), (q*2.1, 26.7, -36.35), .35); w.rod((q*.45, 36.0, z), (q*3.4, E2, -29.2), .016, 4, 'rail')
        for t in (.28, .42, .57, .71, .86): w.rod((q*6.5*t, 38.5, z-3.95), (q*(1.2+1.9*t), 18.5, -22.2-2.4*t), .009, 3, 'rail')
        for t in (.3, .5, .7, .9): w.rod((q*6.3*t, 34.6, 8.9), (q*(1.2+2.4*t), 23.3, 9.2), .009, 3, 'rail'); w.rod((q*(4.8+4.4*t), 27.75, lerp(10.1, 9.1, t)), (q*(1.2+2.3*t), 23.3, 9.1), .009, 3, 'rail')
        [w.rod((q*5.75, lerp(35.8, 39.75, t)-.5, lerp(8.9, -24, t)), (q*x_, 28.2-.1*i, -2.5-.8*i), .009, 3, 'rail') for i, (t, x_) in enumerate(((.5, 2.6), (.54, 2.2)))]; w.rod((q*5.8, 30.1, 10.2), (q*6.1, 35.8, 8.9), .01, 3, 'rail')
    span(w, (0, 41.2, z-6.7), (0, 28.3, -36.35), .5)


# ---- her guns' houses -----------------------------------------------------------------------------------------------------------------------------------
H38 = [(-8.1, .45, 2.3, 1.95, 1.9, 2.95), (-7.75, .42, 3.15, 1.95, 2.6, 3.2), (-5.9, .2, 4.1, 1.9, 3.05, 3.5), (-2.2, .0, 4.58, 1.85, 3.12, 3.52), (.6, -.05, 4.6, 1.85, 3.1, 3.52), (3.55, -.08, 4.25, 1.85, 2.95, 3.46), (5.5, -.1, 3.95, 1.78, 3.1, 2.62), (5.82, -.1, 3.85, -.02, 3.75, .0)]
def horn(b, x, y, z, k=1.0):
    "the tongue of a gun's canvas, laced back up over the slope of the roof"
    R = []
    for w, h, v, d in ((.6, .5, .35, .3), (.58, .42, .8, .42), (.52, .36, 1.15, .28), (.46, .3, 1.4, -.12), (.42, .24, 1.6, -.58), (.4, .2, 1.76, -1.0), (.34, .14, 1.87, -1.3), (.12, .05, 1.9, -1.45)):
        R.append([(x+w*k*math.cos(a), y+v*k+h*k*math.sin(a)*.9, z+d*k+h*k*math.sin(a)*.45) for a in [2*pi*i/16 for i in range(16)]])
    b.loft(R, 'canvas')
def house38(rf=True):
    """Her 38 cm turret as the pictures have it: plain plates riveted along their seams, the face laid back over the guns, a dark seam round
    it at the shoulder, each gun in a bag of canvas whose tongue is laced up the slope of the roof. rf: with the boxes of its rangefinder."""
    def made(b, g):
        ty, tz, L, S = 1.5, 3.35, 15.2, H38; house_(b, S, bead=.022); face = math.atan2(.32, 2.62); fz = lambda y: lerp(5.82, 5.5, y/2.62); fast = lambda x, y, z, ax='y': b.lathe([(.045, 0), (.04, .035), (0, .04)], x, y, z, ax, 6, 'grey')
        b.lathe([(0, -.5), (5.42, -.5), (5.42, -.36), (5.25, -.3), (5.25, -.16), (5.1, -.12), (5.1, 0), (0, 0)], ax='y', seg=72, mat='grey')
        for q in (1, -1):
            b.tube([(on_slope(S, z, 0, q)[0]*lerp(1, .93, 0)+q*.012, 1.87, z) for z in [lerp(-7.5, 5.4, i/16) for i in range(17)]], .022, 5, 'grey')
            for i in range(28): z = lerp(-7.3, 5.2, i/27); x, y, a = on_slope(S, z, .07, q); fast(x, y, z); x, y, a = on_slope(S, z, .97, q); fast(x, y, z)
            for z in (-2.45, 1.2, 3.6):                                                     # butts of her side plates, a row of rivets down each
                x0, y0, a = on_slope(S, z, 0, q); x1, y1, a = on_slope(S, z, 1, q); b.tube([(x0*1.0-q*.02, .05, z), (x0+q*.008, y0, z), (x1+q*.006, y1+.004, z)], .018, 5, 'grey')
                for i in range(7): fast(lerp(x0, x1, (i+.5)/7), lerp(y0, y1, (i+.5)/7), z-.16)
            z = -1.95; x, y, a = on_slope(S, z, 0, q); X, Y, a = on_slope(S, z, 1, q)                            # the ladder up her side
            for e in (-.19, .19): b.tube([(x+q*.03, .1, z+e), (x+q*.1, .2, z+e), (x+q*.1, y, z+e), (X+q*.07, Y+.08, z+e), (X-q*.15, Y, z+e)], .02, 5, 'rail')
            for i in range(11): t = (i+.5)/11; p0 = (lerp(x+q*.1, X+q*.07, max(0, t*2-1)), lerp(.2, y, t*2) if t < .5 else lerp(y, Y+.08, t*2-1)); b.rod((*p0, z-.19), (*p0, z+.19), .014, 4, 'rail')
            # the curved plate that hangs over the ring at her foot
            R = []
            for i in range(17): z = lerp(-3.4, 3.2, i/16); x = math.sqrt(5.15**2-z*z); k = min(1, i/2, (16-i)/2); R.append([(q*4.3, .3, z), (q*lerp(4.45, x-.1, k), .12, z), (q*lerp(4.45, x+.03, k), -.02, z), (q*lerp(4.45, x+.03, k), -.28*k-.03, z), (q*4.3, -.3, z)])
            b.loft(R if q < 0 else [r[::-1] for r in R], 'grey')
            zc = -3.4
            if rf:
                R = [[(q*x, y, zc+z) for z, y in ((e1, 1.86), (e1, h), (-e0, h), (-e0-.16, h-.22), (-e0-.2, h-.7), (-e0-.14, 2.05), (-e0+.1, 1.86))] for x, e0, e1, h in ((2.9, 1.15, 1.2, 3.34), (5.55, 1.02, 1.1, 3.3), (5.62, .98, 1.06, 3.26))]
                b.loft(R if q < 0 else [r[::-1] for r in R], 'grey'); b.push(T(q*5.1, 2.6, zc+1.13)); b.box(.72, .95, .06, 0, 0, 0, .05, 'grey'); b.box(.42, .6, .05, q*.05, 0, .03, .1, 'dark'); b.pop()
            else:
                x, y, a = on_slope(S, zc, .55, q); b.push(T(x, y, zc) @ RY(q*pi/2) @ RX(-a)); b.plate(rrect(-1.15, -.8, 1.15, .8, .2, 4), .07, m=T(0, 0, .02), c=.015, mat='grey'); b.pop()
            # the periscope in its oval socket on the slope
            x, y, a = on_slope(S, 1.0, .45, q)
            with b.at(T(x, y, 1.0) @ RY(q*pi/2) @ RX(-a)): b.ring(.42, .07, 0, -.05, .03, 'z', 24, 6, 'grey')
            b.lathe([(.26, -.5), (.26, .55), (.33, .6), (.33, .74), (.24, .8), (0, .82)], x+q*.1, y, 1.0, 'y', 20, 'grey'); b.cube(.22, .16, .03, x+q*.1, y+.42, 1.255, 'black')
            for y in (.85, 1.62): b.push(T(q*3.33, y, fz(y)) @ RX(-face)); b.box(.5, .62, .1, 0, 0, .015, .03, 'grey'); b.cube(.34, .44, .02, 0, 0, .07, 'black'); b.cube(.54, .05, .14, 0, .33, .07, 'grey'); b.pop()
            for i in range(7): y = .1+.38*i; fast(q*lerp(3.72, 3.1, i/6), y, fz(y), 'z')
        for z, n in ((-5.6, 14), (-2.3, 16), (.9, 16), (3.55, 16)): x = on_slope(S, z, 1)[0]; y = on_slope(S, z, 1)[1]; b.tube([(-x, y+.004, z), (x, y+.004, z)], .016, 5, 'grey'); [fast(lerp(-x+.15, x-.15, i/(n-1)), y, z+.17 if z < 3 else z-.15) for i in range(n)]
        for q in (-1, 1): b.beam((q*.35, on_slope(S, 3.8, 1)[1]+.02, 3.8), (q*.35, on_slope(S, 4.9, 1)[1]+.02, 4.9), .1, .07, 'grey')
        b.tube([(-.9, 3.5, -.6), (-.9, 5.3, -.6)], .018, 5, 'grey'); b.box(.9, .09, .9, 1.9, 3.54, -4.4, .03, 'grey'); b.push(T(0, .75, -8.1) @ RY(pi)); b.door(0, 0, 0, 'z+', .7, 1.2); b.pop()
        for x in (-2.1, 2.1):
            b.add([(x+a*.74, y, fz(y)+.012) for a, y in ((-1, .55), (1, .55), (1, 2.5), (-1, 2.5))], [(0, 1, 2, 3)], 'dark'); horn(b, x, 1.45, 5.3)
            boot(g, x, ty, 5.15, 7.55, .5, [(0, .62, .95, .8), (.2, .68, .95, .98), (.42, .68, .8, .96), (.62, .62, .66, .8), (.82, .56, .56, .62), (1, .52, .52, .52)], beads=(.84, .93))
            barrel(g, x, ty, tz, [(.5, 1.0), (.5, 4.95), (.455, 4.98), (.44, 7.2), (.41, 7.26), (.375, 10.5), (.355, 10.56), (.31, 13.8), (.3, 14.9)], .19, L, 32)
        return ty, tz
    return made
H15 = [(-4.05, .1, .95, 1.9, .7, 2.3), (-3.8, .06, 1.6, 1.95, 1.15, 2.5), (-3.25, 0, 2.15, 1.98, 1.45, 2.68), (-2.3, 0, 2.43, 1.98, 1.6, 2.76), (-1.0, 0, 2.5, 1.95, 1.62, 2.74), (.9, 0, 2.43, 1.9, 1.9, 2.42), (2.5, 0, 2.34, 1.82, 2.12, 2.12), (2.62, 0, 2.34, .1, 2.3, .12)]
def house15(rf=False):
    """Her 15 cm twin, as the pictures have it: an upright face the full breadth of the house, side plates that lean in more the further aft,
    a round tail; each gun in a studded slot that runs over the edge of the roof. rf: the middle one's rangefinder."""
    def made(b, g):
        ty, tz, L = 1.5, 1.2, 6.5; S = H15; house_(b, S, bead=.022); top = lambda z: on_slope(S, z, 1)[1]; fz = lambda y: lerp(2.62, 2.5, (y-.1)/2)
        b.lathe([(0, -.12), (2.42, -.12), (2.42, -.02), (2.3, .02), (0, .02)], ax='y', seg=56, mat='grey')
        for q in (1, -1):
            b.beam((q*2.5, .03, -.9), (q*2.47, .03, 1.0), .08, .16, 'smooth'); b.tube([(q*2.53, 1.62, -2.0), (q*2.47, 1.56, 2.3)], .018, 5, 'rail'); b.beam((q*.55, .03, 2.68), (q*1.65, .03, 2.68), .16, .08, 'smooth') if q < 0 else None
            b.tube([(q*2.52, .03, -1.0), (q*2.52, 1.95, -1.0), (q*1.63, 2.76, -1.0)], .02, 5, 'grey')
            with b.at(T(q*1.72, 1.45, fz(1.45)+.02)): b.box(.62, .5, .05, 0, 0, 0, .02, 'grey'); b.cube(.28, .26, .03, -q*.12, .02, .03, 'black'); b.box(.72, .06, .12, 0, .3, .02, .01, 'grey')
            for k in range(4): b.tube([(q*1.9, .45+.32*k, -3.45), (q*2.1, .45+.32*k, -3.7), (q*1.75, .45+.32*k, -4.0), (q*1.45, .45+.32*k, -3.85)], .016, 4, 'rail')
            x = q*.82; slot(b, x, .27, [(.98, fz(.98)), (2.12, 2.49), (top(1.0)+.01, 1.0)], .05, .15, .03, 'black'); g.lathe([(0, .2), (.24, .2), (.24, 1.3), (.2, 1.42), (.2, 1.5), (0, 1.5)], x, ty, tz, 'z', 20, 'smooth')
            barrel(g, x, ty, tz, [(.182, .6), (.182, 3.0), (.2, 3.02), (.2, 3.16), (.165, 3.2), (.15, 4.4), (.132, 5.6), (.128, 6.1)], .0746, L, 24)
        b.tube([(-1.62, top(-1.0)+.005, -1.0), (1.62, top(-1.0)+.005, -1.0)], .02, 5, 'grey')
        if rf:
            zc = -1.1
            for q in (1, -1):
                R = [[(q*x, y, zc+z) for z, y in rrect(-e1, h0, e0, h1, r, 6)] for x, e0, e1, h0, h1, r in ((1.9, .95, 1.1, 1.15, 2.42, .12), (3.05, .95, 1.1, 1.15, 2.42, .12), (3.2, .9, 1.02, 1.2, 2.36, .16), (3.24, .7, .82, 1.4, 2.16, .16))]
                b.loft(R if q > 0 else [r[::-1] for r in R], 'grey'); b.cube(.4, .42, .03, q*2.85, 1.75, zc+.96, 'dark')
            for x, z in ((-.75, -1.55), (.35, -1.75), (.95, -2.55)): b.box(.8, .62, .8, x, top(z)+.28, z, .02, 'grey')
        else:
            b.box(.85, .62, .85, -.35, top(-2.6)+.26, -2.6, .02, 'grey'); b.box(.5, .05, .6, .9, top(-2.9)+.02, -2.9, .01, 'grey')
        b.lathe([(.3, -.05), (.3, .14), (.22, .18), (.22, .72), (.16, .82), (0, .84)], .85, top(-1.55), -1.55, 'y', 20, 'grey'); b.push(T(0, .15, -4.05) @ RY(pi)); b.door(0, 0, 0, 'z+', .6, 1.4); b.pop()
        return ty, tz
    return made


# ---- her hull's own fittings -------------------------------------------------------------------------------------------------------------------------------
from bismarck import L, K_, MD, ME, FR, FEET, hatch, capstan, side_port
LEDGE = table([(-97, 5.1), (-91, 4.95), (-80, 4.58), (-37, 3.94), (6, 3.62), (49, 3.84), (75, 4.16), (80, 4.3)])
FIN = 1.7                                                                            # how deep her bilge keels are
def fin(K, w, z0=-28.0, z1=27.3):
    "her bilge keels, as the pictures from ahead and astern have them: blades standing down and out from under the turn of her bilge, never as far out as her side"
    n = 36; G = []
    for i in range(n+1):
        z = lerp(z0, z1, i/n); d = w*min(1, 1-abs(2*i/n-1)**7)+.02; want = L.half(z, 0)-.62*w-.25; a, b = -8.9, -3.0
        for _ in range(24): m = (a+b)/2; a, b = (m, b) if L.half(z, m) < want else (a, m)
        G.append((z, d, a))
    G = [(z, d, sum(q[2] for q in G[max(0, i-3):i+4])/len(G[max(0, i-3):i+4])) for i, (z, d, y) in enumerate(G)]
    for s in (1, -1):
        V = []
        for z, d, y in G: x = L.half(z, y); V += [(s*(x-.2), y+.12, z), (s*(x-.28), y-.0, z), (s*(x+.5*d-.03), y-.85*d-.02, z), (s*(x+.5*d+.03), y-.85*d+.02, z)]
        K.add(V, [((4*i+k, 4*i+4+k, 4*i+4+(k+1) % 4, 4*i+(k+1) % 4) if s < 0 else (4*i+(k+1) % 4, 4*i+4+(k+1) % 4, 4*i+4+k, 4*i+k)) for i in range(n) for k in (1, 2, 3)], 'hull')


def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); m = FEET
    K_.screws(K, [(5.3*m, FR(-78.0), 2.9*m, 6.0*m, FR(-99.6), 3.35*m, ((FR(-97.6), 3.6*m, 7.4*m),), 12.5)])
    # the long fairings her wing shafts come out of
    for s in (1, -1):
        R = []
        for i in range(13):
            z = lerp(-60, -88.5, i/12); t = i/12; x = lerp(4.6, 5.65, t); ys = lerp(-6.95, -6.1, t)
            h = next((v/20 for v in range(-186, 0) if L.half(z, v/20) > x), -1.0)+.35; lo = min(h-.1, ys-.5); w = lerp(.35, .62, t) if i < 12 else .48; R.append([(s*(x+w*c*(1.3 if f > .9 else 1)), lerp(lo, h, f), z) for c, f in ((.35, 0), (.85, .12), (1, .4), (1, 1), (-1, 1), (-1, .4), (-.85, .12), (-.35, 0))])
        K.loft(R if s < 0 else [r[::-1] for r in R], 'hull')
    # the deep fin under her run, the middle shaft out of its after edge
    R = []
    for z, y0 in ((-70, -9.25), (-78, -8.95), (-85.5, -8.65), (-92, -8.62), (-98.2, -8.6), (-99.6, -7.85), (-101, -7.15), (-102.8, -6.95), (-104.6, -6.8), (-105.0, -6.2)):
        w = lerp(.55, .28, (z+70)/-36.3) if z > -104 else .24; h = max(L.y(L.foot(FR(z)))+.3, y0+.2); R.append([(w*.7, y0, z), (w, lerp(y0, h, .3), z), (w*1.25, h, z), (-w*1.25, h, z), (-w, lerp(y0, h, .3), z), (-w*.7, y0, z)])
    K.loft(R, 'hull'); K.lathe([(.2, 0), (.42, 2.0), (.47, 7.0), (.47, 9.0), (0, 9.0)], 0, -6.2, -96.1, '-z', 22, 'hull'); K.tube([(0, -6.2, -104.8), (0, -6.2, -105.6)], .27, 18, 'hull')
    for s in (1, -1):
        with K.at(T(s*2.75, -3.2, 0) @ RZ(s*-.14) @ T(0, 3.2, 0)):
            rudder(K, [(-6.2, -109.1), (-5.62, -108.95), (-5.5, -106.5), (-1.95, -105.9)], [(-6.2, -114.15), (-5.62, -114.2), (-5.5, -114.2), (-1.75, -114.65)], .7, x=0); K.lathe([(.45, -2.6), (.45, -.9)], 0, 0, -109.6, 'y', 20, 'hull')
    fin(K, FIN)
STEM = (6.95, .25)                                                                   # her stem anchor's height, and how far before her stem it stands
def anchor(F, M_, k=1.0):
    "a Hall anchor: z ahead along its shank to the ring, its crown at the origin, the flukes turned back along it"
    with F.at(M_ @ Matrix.Scale(k, 4)):
        F.beam((0, 0, -.1), (0, 0, 3.3), .34, .3, 'smooth'); F.box(2.1, .5, .62, 0, 0, -.1, .1, 'smooth'); F.ring(.24, .06, 0, 0, 3.5, 'x', 18, 6, 'smooth')
        for q in (-1, 1): R = [[(q*.72+a*w, b*h, z) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for z, w, h in ((-.3, .32, .2), (.5, .36, .22), (1.4, .24, .14), (2.05, .03, .03))]; F.loft(R, 'smooth')
BED = (114.6, 3.1, .12)                                                              # where her side anchors' crowns lie: z, x, and how far each is rolled over her side
def stockless(F, M_, arm=1.3):
    "a stockless anchor: its broad crown across (x), its face to +z, a lobed fluke at either end running back to -z by `arm`"
    C_ = [(-1.52, .4, .12), (-1.44, .6, .24), (-1.15, .64, .32), (-.92, .52, .32), (-.76, .42, .32), (-.66, .56, .44), (0, .6, .46), (.66, .56, .44), (.76, .42, .32), (.92, .52, .32), (1.15, .64, .32), (1.44, .6, .24), (1.52, .4, .12)]
    with F.at(M_):
        F.loft([[(x, h*math.sin(t), d*math.cos(t)+.28-.16*abs(x)) for t in [2*pi*(k+.5)/16 for k in range(16)]] for x, h, d in C_], 'smooth'); F.box(.95, .5, .1, 0, .02, .74, .03, 'dark'); F.ring(.3, .07, 0, 0, .8, 'z', 20, 6, 'smooth'); F.beam((0, 0, .3), (0, .1, -1.6), .5, .4, 'smooth')
        for q in (-1, 1): F.loft([[(q*(1.15+a*w-o), b*.13-.02, .15-t*arm) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for t, w, o in ((0, .3, 0), (.5, .3, -.04), (.85, .2, .1), (1.0, .04, .22))], 'smooth')
def sides(out):
    F = P('Hull_Fittings'); out.append(F)
    F.tube([(0, y, L.z(L.stem((y+9.3)*FEET))+.02) for y in [lerp(-8.6, 8.8, i/22) for i in range(23)]], .09, 8, 'hull'); zz = [lerp(-124.5, 124.2, i/130) for i in range(131)]
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.015), L.sheer(z)+.012, z) for z in zz], .07, 6, 'grey'); F.tube([(sg*(ME(z)-.32), MD(ME(z)-.32, z)+.05, z) for z in zz[2:-2]], 1, mat='grey', sq=(.06, .1))
        F.tube([(sg*(L.half(z, LEDGE(z))+.02), LEDGE(z), z) for z in [lerp(-97, 80, i/80) for i in range(81)]], 1, mat='grey', sq=(.13, .1))                  # the ledge along the head of her armour belt
        for zs, y in (((105.1, 97.9, 95.3, 92.9, 90.4, 87.9), 5.35), ((104.2, 102, 99.8, 97.6, 95.5, 93.4, 91.2, 89, 86.8), 2.75), ((-91.6, -95, -96.3, -98.9, -101.1, -102.4, -103.7, -104.7, -105.6, -109.1, -110, -111.2, -112.2, -113.2, -115.4, -116.2, -117.4), 6.3), ((-96.7, -99.1, -101.6, -103.9, -105.4, -106.3, -108.5, -109.4, -111.6, -112.2, -113.5, -114.7, -115.9, -117.1), 3.85)): [side_port(F, L, sg, z, y, .15) for z in zs]
        for z in (-97.8, -110.2, -112.7, -115.0):                                                                             # the rungs down her quarter
            v = 5.3 if z < -100 else 4.0
            while v < L.sheer(z)-.3: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.11), v, z-.2), (sg*(x+.11), v, z+.2), (sg*(x-.02), v, z+.2)], .02, 4, 'rail'); v += .36
        for z0, z1, v0, v1, mat in ((80.5, 70.5, 5.55, 5.25, 'grey'), (-110.5, -116.5, 4.9, 5.0, 'smooth')):                                 # her boat booms housed along her side
            q = [(sg*(L.half(z, v)+.2), v, z) for z, v in [(lerp(z0, z1, i/6), lerp(v0, v1, i/6)) for i in range(7)]]; F.tube(q, .12, 10, mat); [F.cube(.4, .12, .2, a-sg*.12, b-.15, c, 'grey') for a, b, c in q[::3]]; F.lathe([(.24, -.12), (.24, .12), (0, .14)], *q[0], 'z', 12, 'grey')
        # the round bed cut in her deck's edge for the anchor that lies there, and the anchor in it
        z, xa, ro = BED; x = ME(z); v = on(x-.3, z); R = []
        for i in range(9):
            t = lerp(-pi/2, pi/2, i/8); R.append([(sg*(L.half(z+1.25*math.sin(t)*c, v-1.5*(1-c*math.cos(t)*.0)*s_+.05)+.16*c), v-1.5*s_*math.cos(t)+.05, z+1.25*math.sin(t)*c) for c, s_ in ((1, 0), (.98, .35), (.85, .68), (.55, .9), (.05, 1.0))])
        sheet_(F, R, 'smooth'); sheet_(F, R[::-1], 'smooth'); stockless(F, T(sg*xa, v+.36-.3*ro, z) @ RY(sg*-.05) @ RZ(-sg*ro), 2.1); F.loft([[(sg*xa+a*w, on(xa, z+q)+h, z+q) for a, h in ((-1, .02), (-1, .34), (1, .34), (1, .02))] for q, w in ((-1.5, .72), (-4.3, .55), (-4.6, .3))], 'smooth')
    # the anchor at her stem, housed flat against her
    y, z = STEM; stockless(F, T(0, y, L.z(L.stem((y+9.3)*FEET))+z) @ RX(-.18))
    # the bed of the stern anchor in her port quarter
    z = -121.0; v = 5.6
    F.add([(L.half(z+1.3*math.cos(t), v+1.25*math.sin(t))+.03, v+1.25*math.sin(t), z+1.3*math.cos(t)) for t in [2*pi*i/24 for i in range(24)]], [tuple(range(24)), tuple(range(24))[::-1]], 'dark'); F.tube([(L.half(z+1.3*math.cos(t), v+1.25*math.sin(t))+.03, v+1.25*math.sin(t), z+1.3*math.cos(t)) for t in [2*pi*i/24 for i in range(24)]], .07, 6, 'grey', closed=True)
def lid(F, x, z, w=.9, l=.9, h=.32):
    "one of her small white hatches: a round-cornered coaming, its lid a little domed, two clips"
    v = on(x, z); F.box(w+.28, .1, l+.28, x, v+.03, z, .05, 'deck'); F.box(w, h, l, x, v+h/2+.03, z, .12, 'smooth'); [F.cyl(.03, .2, x+e*w*.25, v+h+.06, z-l*.3, 'x', 8, .005, 'grey') for e in (-1, 1)]
def cowl(F, x, z, s=1):
    "a hatch with the hooped guard of its ladder"
    lid(F, x, z, 1.25, 1.25, .3); v = on(x, z); [F.tube([(x+q*.55, v+.3, z-.55), (x+q*.55, v+1.35, z-.55), (x+q*.55, v+1.35, z+.1), (x+q*.55, v+.3, z+.55)], .03, 6, 'smooth') for q in (-1, 1)]; [F.rod((x-.55, v+h, z-.55), (x+.55, v+h, z-.55), .025, 5, 'smooth') for h in (.8, 1.35)]
def bitts(F, x, z, a=0.0):
    "two round bollards on one plate"
    with F.at(T(x, on(x, z), z) @ RY(a)): F.box(1.1, .18, 2.35, 0, .09, 0, .05, 'smooth'); [F.lathe([(.36, .15), (.32, .22), (.31, .58), (.42, .64), (.42, .78), (.32, .84), (0, .85)], 0, 0, e, 'y', 22, 'smooth') for e in (-.55, .55)]
def chock(F, x, z, a=0.0):
    "a fairlead: two horns leant to each other on a plate"
    with F.at(T(x, on(x, z), z) @ RY(a)): F.box(.7, .12, 2.1, 0, .06, 0, .04, 'smooth'); [F.side([(e*.95, .1), (e*.95, .24), (e*.55, .5), (e*.22, .52), (e*.24, .38), (e*.5, .1)][::e], .34, 0, mat='smooth') for e in (-1, 1)]
def drum_(F, x, z, r=.95, kids=True):
    "one of the cable capstans: its plated bed, the chain's wheel, the broad drum with a wheel laid on top"
    v = on(x, z); F.prism([(x+a, z+b) for a, b in rrect(-1.25, -1.15, 1.25, 1.15, .3, 3)], v-.05, v+.3, 'smooth'); F.lathe([(.95, .25), (.8, .45), (.62, .6), (.62, .72), (1.0, .85), (.8, 1.0), (.8, 1.12), (1.0, 1.25), (r, 1.35), (r*.97, 2.2), (r*1.05, 2.26), (r*1.05, 2.36), (r*.8, 2.4), (r*.55, 2.38), (r*.5, 2.28), (0, 2.28)], x, v, z, 'y', 36, 'smooth'); F.handwheel(r*.95, x, v+2.45, z, ax='y', mat='smooth', knob=False)


# her forecastle's gear, read off the picture from straight above: the cables on either side (x, z from forward), the cable holders, where the cables go below, bollards and fairleads,
# the stem anchor's legs, the pair of bollards amidships, the winch's bed (z, breadth, length, paint), the breakwater
CABLES = {1: [(3.1, 109.5), (2.95, 104), (3.4, 99), (3.5, 95), (3.72, 90.9)], -1: [(3.1, 109.5), (2.6, 104), (2.05, 99), (2.0, 95), (1.8, 90.9)]}
CAP, SPOUT, BITTS, CHOCKS, LEGS, PAIR, WINCH, PLATED = (2.75, 90.5), 94.6, [(7.3, 94.0), (10.35, 73.0)], [(5.95, 102.3), (12.1, 66.4)], (121.6, 117.6, 117.2), 111.75, (91.9, 1.7, 2.6, 'smooth'), True
BREAK = [(10.5, 78.7), (8.4, 81.4), (5.1, 83.9), (1.9, 85.7), (0, 85.8)]
def small_(F, x, z, a=0.0):
    "a pair of plain bollards standing on her planking"
    for e in (-.45, .45): u, w = x+e*math.sin(a), z+e*math.cos(a); F.lathe([(.3, 0), (.3, .06), (.22, .12), (.22, .5), (.29, .56), (.29, .66), (.2, .72), (0, .73)], u, on(u, w), w, 'y', 20, 'smooth')
def forecastle(out):
    F = P('Forecastle'); out.append(F)
    for sg in (1, -1):
        z0 = BED[0]-5.2; c = CABLES[sg]; n = 34; q = table([(z, x) for x, z in c[::-1]]); za, zb = c[0][1], c[-1][1]; F.cable([(sg*q(z), on(3, z)+.14, z) for z in [lerp(za, zb, i/n) for i in range(n+1)]]+[(sg*(q(zb)+(CAP[0]-q(zb))*.12), on(2, zb)+.75, zb-.3)], .11)
        x, z = CAP; F.cable([(sg*lerp(x+.72, x+.05, i/5), on(x, z)+.75-.11*i, lerp(z+.5, SPOUT-.2, i/5)) for i in range(6)], .11); [F.cable([(sg*(BED[1]+e*.5), on(3, z0)+.12, z0), (sg*(BED[1]+e*2.2), on(3, z0-2)+.1, z0-2.1)], .07) for e in (.5, -.5)]
        drum_(F, sg*x, z); F.lathe([(.5, -.05), (.52, .2), (.44, .45), (.25, .6), (0, .62)], sg*x, on(x, SPOUT), SPOUT, 'y', 22, 'smooth'); F.box(.7, .42, .8, sg*x, on(x, SPOUT)+.18, SPOUT-.45, .1, 'smooth')                        # where the cable goes below
        for x, z in BITTS: (bitts if PLATED else small_)(F, sg*x, z, -sg*.2)
        for x, z in CHOCKS: chock(F, sg*x, z, -sg*(.24 if z > 80 else .08))
        F.cable([(sg*lerp(.2, 1.35, i/8), on(1, 120)+.1, lerp(LEGS[0], LEGS[1], i/8)) for i in range(9)], .07); buoy_(F, sg*1.45, 122.4)
        lid(F, sg*3.9, 79.6, 1.0, 1.0, .5); cowl(F, sg*6.1, 62.4); lid(F, sg*2.6, 60.4, 1.2, 1.0, .55); lid(F, sg*.85, 59.2, 1.1, .9, .5)
        # the low armoured hatch before her first turret, its roof sloped forward and down
        x, z = sg*2.6, 80.9; v = on(x, z); V = [(x-1.45, v, z+1.6), (x+1.45, v, z+1.6), (x+1.45, v, z-1.5), (x-1.45, v, z-1.5), (x-1.35, v+.3, z+1.4), (x+1.35, v+.3, z+1.4), (x+1.35, v+.75, z-1.4), (x-1.35, v+.75, z-1.4)]; F.add(V, [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7)], 'grey'); F.box(.1, .04, 2.2, x, v+.6, z, .01, 'grey', RX(.16))
        F.tube([(sg*.1, on(0, 125)+.1, 124.9), (sg*.62, on(1, 123)+.05, 122.9)], .04, 6, 'smooth')
    F.cable([(0, on(0, 120)+.1, lerp(LEGS[0], LEGS[2], i/8)) for i in range(9)], .07); z = LEGS[0]; F.box(.6, .22, 2.0, 0, on(0, z+.7)+.1, z+.9, .06, 'smooth')
    small_(F, 0, PAIR, 0); z = WINCH[0]; v = on(0, z); F.box(WINCH[1], .16, WINCH[2], 0, v+.07, z, .04, WINCH[3]); lid(F, 0, 79.2, 1.0, 1.0, .4); F.lathe([(.5, 0), (.5, .3), (.42, .38), (0, .4)], 0, on(0, 77.5), 77.5, 'y', 24, 'smooth')
    if PLATED: [F.lathe([(.5, .1), (.5, .5), (.38, .6), (.34, .8), (0, .82)], 0, v, z+e, 'y', 24, 'smooth') for e in (-.72, .72)]; F.box(.5, .7, .6, 0, v+.5, z, .05, 'smooth'); lid(F, -1.4, 115.9, .85, .95, .45)
    # her breakwater, and the struts before it
    q = BREAK; q = q+[(-a, b) for a, b in q[:-1][::-1]]; hh = lambda a, b: on(a, b)+(1.25 if abs(a) < 7.5 else lerp(1.25, .25, (abs(a)-7.5)/3)); screen(F, q, lambda a, b: on(a, b)-.05, hh)
    for (a, b), (c, d) in zip(q, q[1:]) if PLATED else ():
        for t in ((.12, .4, .68, .94) if abs(a) > 2.5 or abs(c) > 2.5 else (.2, .8)): x, z = lerp(a, c, t), lerp(b, d, t); F.beam((x, hh(x, z)-.05, z+.03), (x, on(x, z), z+.8), .05, .05, 'smooth')
    a, b = 125.0, on(0, 124.9); F.tube([(0, b, a), (0, b+5.4, a+.1)], .06, 9, 'smooth')
    K_.lines(F, FR(56), FR(123.4), 1.8)
def buoy_(F, x, z): F.push(T(x, on(x, z)+.75, z)); F.ring(.4, .12, 0, 0, 0, 'x', 22, 8, 'red'); F.pop()


def barbettes(out):
    A = P('Barbettes'); out.append(A)
    for i, (z, y1) in enumerate(TT):
        K_.barbette(A, FR(z), y1-.16, 5.02, 5.1); A.lathe([(5.45, on(5.1, z)-.3), (5.45, on(5.1, z)+.28), (5.2, on(5.1, z)+.4), (5.09, on(5.1, z)+.4)], 0, 0, z, 'y', 64, 'grey') if i in (0, 3) else None
        if i not in (1, 2): continue
        with A.at(T(0, 0, z) @ RY(0 if z > 0 else pi)):                                          # the trunks and shelves on its free face
            f = 6.0 if i == 1 else on(3, -62)
            for s, a in (((1, .18), (1, .32), (1, .95), (-1, .18), (-1, .32), (-1, .95)) if i == 1 else ((1, .2), (1, .5), (1, .8), (-1, .2), (-1, .5), (-1, .8))): A.push(RY(s*a)); A.box(.62, 2.0, .5, 0, f+1.0, 5.25, .05, 'smooth'); A.box(.9, .08, .95, 0, f+2.25, 5.5, .02, 'smooth'); A.box(.66, .9, .3, 0, f+2.9, 5.15, .03, 'smooth'); A.cube(.44, .34, .03, 0, f+3.0, 5.31, 'black'); A.pop()
            for s in (1, -1): A.push(RY(s*1.12)); A.rungs(0, f+.4, y1-.5, 5.02, 'z+', .42, .33, .11); A.pop()


def wells(out):
    A = P('Gun_Rings'); out.append(A)
    for sg in (1, -1):
        for x, z, _ in S15: v = on(x, z); A.lathe([(2.95, v-.15), (2.95, v+.1), (2.62, v+.16), (2.62, 6.72), (2.5, 6.82), (0, 6.82)], sg*x, 0, z, 'y', 56, 'grey')
        for x, z, v, _ in S2:
            if v is None: A.lathe([(.55, -.08), (.55, .03), (0, .03)], sg*x, on(x, z), z, 'y', 28, 'grey')


def waist(out):
    F = P('Lifelines'); out.append(F); K_.lines(F, FR(54), FR(-58), 1.8)
    for sg in (1, -1):
        for z in (3.6, -33.4): bitts(F, sg*(ME(z)-.95), z)
        for z in (-64.4,): chock(F, sg*(ME(z)-.75), z)
        for z in (20.6, 17.4, 14.4):                                                       # three boat chocks folded flat on the planking
            x = sg*15.3; v = on(15, z); F.beam((x-1.1, v+.1, z+.25), (x+1.1, v+.1, z-.25), .16, .14, 'grey'); [F.beam((x+e*.95, v+.15, z-e*.2), (x+e*.55, v+.7, z-e*.12), .12, .1, 'yellow' if e < 0 else 'smooth') for e in (-1, 1)]
        for z in (-3.0, 13.5): buoy_(F, sg*(ME(z)-.5), z)
        for x, z in ((13.5, 41.0), (16.0, 24.0), (15.9, 12.5), (16.2, -2.0), (16.1, -14.0), (14.5, -33.0), (13.0, -43.0), (11.5, -53.0), (10.5, 58.0)): F.box(.5, .05, .36, sg*x, on(x, z)+.02, z, .02, 'grey')


def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F)
    for sg in (1, -1):
        x, z = sg*2.25, -84.3; v = on(x, z); V = [(x-1.5, v, z+1.55), (x+1.5, v, z+1.55), (x+1.5, v, z-1.55), (x-1.5, v, z-1.55), (x-1.35, v+.75, z+1.35), (x+1.35, v+.75, z+1.35), (x+1.35, v+.45, z-1.35), (x-1.35, v+.45, z-1.35)]; F.add(V, [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7)], 'grey'); [F.beam((x+e, v+.78, z+.9), (x+e, v+.62, z-.9), .07, .08, 'grey') for e in (.35, .7, 1.05)]; F.beam((x-.9, v+.76, z+.7), (x-.2, v+.56, z-1.1), .09, .05, 'grey')
        for z in (-89.3, -92.3): lid(F, sg*2.5, z)
        for z in (-92.9, -94.3): lid(F, sg*6.8, z, 1.0, 1.15)
        for z in (-106.8, -108.25): lid(F, sg*1.7, z, 1.0, 1.15)
        F.box(.55, .32, .5, sg*1.7, on(1.7, -109.3)+.75, -109.3, .03, 'smooth'); F.rod((sg*1.7, on(1.7, -109.3), -109.3), (sg*1.7, on(1.7, -109.3)+.6, -109.3), .06, 7, 'smooth')
        # a pair of warping capstans on one bed, a round head over them
        x, z = sg*2.3, -98.0; v = on(x, z); F.prism([(x+a*1.3, z+b*1.45) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))][::-1], v, v+.15, 'deck'); F.loft([[(x+a*k*1.2, v+y, z+b*k*1.35) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for y, k in ((.1, 1), (.3, .97), (.5, .86), (.52, .8))], 'smooth')
        for e in (-.72, .72): F.lathe([(.45, .5), (.4, .6), (.36, .75), (.34, 1.3), (.46, 1.4), (.46, 1.5), (0, 1.52)], x, v, z+e, 'y', 24, 'smooth'); [F.ring(.37, .03, x, v+h, z+e, 'y', 20, 5, 'smooth') for h in (.85, 1.0, 1.15)]
        F.lathe([(.16, .5), (.16, 1.45), (.62, 1.62), (.62, 1.78), (.5, 1.84), (0, 1.86)], x, v, z, 'y', 24, 'smooth')
        # the gabled lights
        x, z = sg*1.25, -100.9; v = on(x, z); F.box(2.4, .12, 1.9, x, v+.04, z, .04, 'deck'); F.loft([[(x-1.1, v+.05, z+e), (x+1.1, v+.05, z+e), (x+1.1, v+.55, z+e*.97), (x, v+1.0, z+e*.95), (x-1.1, v+.55, z+e*.97)] for e in (-.85, .85)], 'grey')
        bitts(F, sg*8.5, -97.2, sg*.2); bitts(F, sg*12.3, -71.4, sg*.14); F.lathe([(.5, 0), (.5, .08), (.2, .2), (.17, 1.5), (.3, 1.6), (0, 1.62)], sg*3.5, on(3.5, -65.2), -65.2, 'y', 18, 'smooth'); F.box(.7, .55, .8, sg*3.5, on(3.5, -65.2)+1.85, -65.2, .05, 'smooth', RY(sg*.5)); chock(F, sg*8.1, -101.7, sg*.22); chock(F, sg*3.6, -118.5, sg*.45); chock(F, sg*(ME(-80)-.8), -80, -sg*.14)
        for x, z in ((6.0, -88.0), (9.5, -84), (5.5, -112), (8.0, -104), (4.0, -95)): F.box(.5, .05, .36, sg*x, on(x, z)+.02, z, .02, 'grey')
        for x, z, k in ((3.2, -65.6, 1),): lid(F, sg*x, z, 1.5, 1.1, .5)
    cowl(F, 0, -87.6); cowl(F, 0, -103.0); cowl(F, 5.6, -68.6)
    # where the stern anchor's cable runs below: two long open frames in the planking, the brake's wheel beside one
    for x, z in ((.45, -114.6), (1.6, -120.2)):
        v = on(x, z); F.push(T(x, v, z)); [F.box(.14, .14, 2.9, e*.42, .07, 0, .03, 'smooth') for e in (-1, 1)]; [F.box(.95, .14, .14, 0, .07, e*1.4, .03, 'smooth') for e in (-1, 1)]; F.cube(.72, .03, 2.7, 0, .03, 0, 'dark'); F.beam((-.2, .1, 1.2), (.2, .1, -1.2), .12, .08, 'smooth'); F.pop()
    v = on(0, -114); F.lathe([(.28, 0), (.24, .1), (.1, .2), (.09, .75), (0, .76)], -.35, v, -114.2, 'y', 14, 'smooth'); F.handwheel(.52, -.35, v+.85, -114.2, ax='y', mat='smooth', knob=False)
    for x, z, r in ((-.15, -122.3, .72), (-.25, -123.6, .45), (.95, -123.3, .45)): v = on(x, z); F.lathe([(r+.12, 0), (r+.12, .08), (r, .14), (r*.9, .16), (0, .18)], x, v, z, 'y', 26, 'grey')
    K_.lines(F, FR(-58), FR(-117), 1.8); o = [(ME(z)-.12, z) for z in (-117, -119.6, -121.6, -123.2, -124.2)]; lines_on(F, o+[(0, -124.95)]+[(-x, z) for x, z in o[::-1]], lambda x, z: on(x, z)-.01, every=1.6)
    # her ensign staff on its four legs, raked well aft
    h = (0, 11.2, -125.25); v = on(0, -124); F.tube([(0, v, -124.5), h, (0, 16.6, -127.45)], .07, 9, 'smooth'); F.lathe([(.12, 0), (.12, .1), (0, .16)], 0, 16.6, -127.45, 'y', 10, 'smooth')
    for q in (-1, 1): F.tube([(q*2.0, on(2, -122.9), -122.9), h], .055, 7, 'smooth'); F.tube([(q*.95, on(1, -124.4), -124.4), h], .055, 7, 'smooth'); F.tube([(q*.5, v, -124.9), (0, 10.6, -125.2)], .05, 7, 'smooth')
