"""(Remodeled) Steel Currents: Naval Battles. The heavy cruiser Sevastopol of Project 69 as she was designed in 1939: nine
305 mm in three triples, eight 152 mm in four twins stepped abreast her tower, twelve 100 mm in six, four round houses of
four 37 mm, a tall tower under her main director, a radar on each mast, two capped funnels and her boats between them.

She was laid down at Nikolayev and never launched. Her upperworks are traced off the owner's five pictures of her, each
through a camera solved for it (build/ships/sevastopol_up.py); her hull was read off a small published copy of the
design's own side view and plan. Her boats lie where the design had a catapult, as the pictures have them, so she flies
no scouts. Metres: x to port, z ahead of her middle, y over her waterline. Her searchlights are the game's own
(shared/lampSeats.js)."""
from soviet_big import *
import soviet_big as sv
import roma as ro, doria as do
from kriegsmarine import smooth, cowl, cable_drum, seabee, cradle, lamp_, windscreen, voicepipes, stand_box, wall_gear, tower_gear, plated
from usn_cruiser import pole, yard_on
from hullform import FT
from sevastopol_lines import L, STATIONS, STERN, F0, T0
from parts import bilge_keel, rudder
import random, types
from marine import windows
from decks import *

import sevastopol_up as up

P.port_seg = 12; P.door_seg = 2; tube_ = P.tube
P.tube = lambda s, pts, r, seg=8, *a, **k: tube_(s, pts, r, 4 if r <= .052 and seg == 5 else seg, *a, **k)
CAM = .018; K_ = Deck(L, CAM); MD, ME = K_.MD, K_.ME; sh = L.sheer
fr = lambda z: F0-z; hf = lambda v: (v+T0)/FT
def U(x, z): return MD(x, z)
up.MD = MD
FC = sh
def FM(z): return L.y(table_mid(L.f(z)))
from sevastopol_lines import MID
from kitship import table
table_mid = table([(f, h/FT) for f, h in MID])
bind = lambda f: types.FunctionType(f.__code__, globals(), f.__name__, f.__defaults__)
scuttle, strake, one_anchor, solid, round_, sight, storey = map(bind, (ro.scuttle, ro.strake, ro.one_anchor, ro.solid, ro.round_, ro.sight, do.storey))
TT = [(69.3, 5.65), (49.3, 9.0), (-71.6, 5.55)]; BR = 5.05
S152 = [(8.1, MD(8.1, 15.9)+.35, 15.9, .0), (11.0, MD(11, -2.3)+.35, -2.3, .0)]
D100 = [(11.35, MD(11.3, -25.4)+.35, -25.4, 2.75), (7.5, MD(7.5, -42.5)+.35, -42.5, 2.9)]; C100, Q37, MG = up.C100, up.Q37, up.MG
KINDS = {**sv.KINDS, 's152k': (lambda b, g: sv.twin_house(b, g, [(1.75, .06, 2.75), (2.7, .06, 1.55), (2.85, .06, -2.0), (2.3, .06, -3.35), (1.2, .06, -3.6)], [(1.5, 2.45, 1.7), (2.2, 2.55, .85), (2.3, 2.55, -2.05), (1.85, 2.45, -3.1), (1.0, 2.42, -3.3)], 1.4, 1.1, .78, 2.55, .48, (.205, 7.65), .38, (1.6, -2.3, 3.75)), 2)}
SEATS = [('t305s', f'Turret_{i+1}', 0, v, z, 0 if i < 2 else pi) for i, (z, v) in enumerate(TT)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, v, z, a) in enumerate(S152): SEATS.append(('s152k', f'Six_{s}{i+1}', sg*x, v, z, sg*a))
    for i, (x, v, z, a) in enumerate(D100): SEATS.append(('d100k', f'Hundred_{s}{i+1}', sg*x, v, z, sg*a))
    for i, (x, v, z, a) in enumerate(Q37): SEATS.append(('q37k', f'Quad37_{s}{i+1}', sg*x, v, z, sg*a))
    SEATS.append(('mg12s', f'MG_{s}', sg*MG[0], MG[1], MG[2], sg*1.4))
SEATS += [('d100k', f'Hundred_C{i+1}', 0, v, z, pi) for i, (v, z) in enumerate(C100)]
SHEET = {'main': ['t305s'], 'sec': ['s152k'], 'aa': [
    ('d100k', '100 mm/56 B-54', 100, 3.5, 8000, 'dp', (-.14, 1.48), ['Her six twin 100 mm: a pair abreast her after funnel, a pair by her after director', 'and two on her middle line abaft it.'], 'dp'),
    ('q37k', '37 mm/67 46-K quad', 37, .4, 3500, 'aa2', (-.17, 1.48), ['Her four quadruple 37 mm in their round houses, abreast her fore funnel and abaft the other.']),
    ('mg12s', '12.7 mm DShK', 12.7, .1, 1400, 'mg', None, ['And her two 12.7 mm DShK on posts, on the wings of her upper bridge.'])]}
VIEWS = {'port': ((342, 18, 0), (0, 11, 0), 43), 'top': ((0, 356, 0), (0, 0, .01), 42), 'bow': ((-84, 32, 194), (0, 8, 38), 32), 'quarter': ((92, 40, -206), (0, 6, -40), 32), 'bridge': ((-30, 23, 60), (0, 15, 28), 38), 'bridgeaft': ((33, 31, -14), (0, 14, 16), 44), 'tower': ((-19, 28, 50), (0, 20, 24), 38), 'ahead': ((0, 19, 92), (0, 15, 24), 28),
         'waist': ((38, 25, -34), (2, 9, -10), 44), 'funnel': ((27, 26, 34), (0, 14, 8), 42), 'after': ((-32, 24, -70), (0, 10, -42), 42), 'mast': ((27, 27, -4), (0, 14, -26), 44), 'fcsl': ((26, 21, 132), (0, 6, 92), 42), 'stern': ((-32, 15, -158), (0, 3, -106), 40), 'under': ((-40, -17, -148), (0, -5, -96), 34), 'side': ((44, 18, 40), (8, 8, 18), 46), 'guns': ((27, 20, 88), (0, 9, 56), 36), 'aft': ((24, 17, -98), (0, 7, -62), 42)}
LAMPS = up.LAMPS


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=38, camber=CAM, across=14, paint=lambda z: 'deck' if z > 84 else 'wood'); H.crease = 40; out.append(H)
    for f in PARTS: f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t305s': 28, 's152k': 28, 'd100k': 28})


def louvre(A, s, x, y, z, w, h=1.0, n=7):
    A.push(T(s*x, y, z) @ RY(s*pi/2)); A.box(w, h, .1, 0, 0, .02, .03, 'grey'); [A.cube(w-.18, .04, .06, 0, -h*.4+h*.8/(n-1)*k, .09, 'dark') for k in range(n)]; A.pop()


# ---- under water: two screws out on their shafts, the third behind her skeg, two rudders in the wash of the outer ones -----------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); q = lambda x0, z0, y0, x1, z1, y1, arms, d: (x0/FT, fr(z0), hf(y0), x1/FT, fr(z1), hf(y1), [(fr(z), a/FT, b/FT) for z, a, b in arms], d)
    K_.screws(K, [q(5.6, -58.0, -7.5, 6.5, -86.6, -6.75, ((-84.8, 3.6, 7.4),), 9.0)])
    for s in (1, -1):
        with K.at(T(s*5.2, 0, 0)): rudder(K, [(-9.1, -89.6), (-7.2, -89.2), (-5.4, -89.1), (-3.3, -89.3)], [(-9.0, -94.3), (-6.0, -95.2), (-3.3, -95.0)], .72); K.lathe([(.5, -4.6), (.5, -2.4)], 0, 0, -91.2, 'y', 20, 'hull')
    K.lathe([(.28, 0), (.28, 3.4), (.62, 3.6), (.62, 7.5)], 0, -7.1, -107.4, 'z', 24, 'hull'); K.lathe([(.62, 0), (.62, .5), (.45, .62), (0, .62)], 0, -7.1, -103.9, 'z', 20, 'hull')
    bilge_keel(K, L, -38, 34, y=lambda z: -7.9+.5*((z+2)/36)**2, d=.95)


# ---- on her side -------------------------------------------------------------------------------------------------------------------------------------------------
def on_side(out):
    F = P('Hull_Fittings'); out.append(F); lo = FM; F.tube([(0, h, z+.02) for h, z in [(v-T0, F0-L.stem(v/FT)) for v in (1.4, 3.0, 5.0, 7.0, 9.0, 11, 13, 14.6, 15.9)]], .1, 8, 'hull'); bt = 2.3; b0, b1 = -84, 92
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.014), sh(z)+.018, z) for z in [lerp(-123.6, 124.7, i/170) for i in range(171)]], .06, 6, 'grey')
        for z in (100, 78, 58, 38, 12, -8, -31, -54, -76, -98, -112):                                                                      # rungs up her side
            v = .8; h1 = sh(z)-.3
            while v < h1: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.12), v, z-.2), (sg*(x+.12), v, z+.2), (sg*(x-.02), v, z+.2)], .016, 4, 'rail'); v += .38
        rnd = random.Random(12)                                                                                                              # her scuttles, all along under her deck, two rows more towards her ends
        z = -115.0
        while z < 114: scuttle(F, sg, z, sh(z)-1.15, .17); z += rnd.choice((2.3, 2.6, 3.0, 3.5))
        for z in (-114, -110.6, -107, -103, -99.4, -96, -92, -88.6, 95.4, 98, 101.6, 104, 107.4): scuttle(F, sg, z, sh(z)-3.2, .16)
        for z in (88, 66, 47, 30, 6, -14, -36, -60, -82, -104): b_ = bt+.14 if b0 < z < b1 else 1.0; F.tube([(sg*(L.half(z, sh(z)-.5)-.05), sh(z)-.5, z)]+[(sg*(L.half(z, v)+.065), v, z) for v in [lerp(sh(z)-.6, b_, k/5) for k in range(6)]], .05, 6, 'grey')
        one_anchor(F, sg, 111.6, sh(111.6)-1.95, 1.35)
        q = [(sg*(L.half(z, 3.1)+.24), 3.1, z) for z in [lerp(44, 29, i/8) for i in range(9)]]; F.tube(q, .13, 10, 'wood'); [F.cube(.38, .1, .16, a-sg*.12, b-.17, c, 'grey') for a, b, c in q[::4]]                                                    # her boat boom
        for z0, z1 in ((-63.4, -57.0), (13.0, 19.4)): x, v = sg*(ME((z0+z1)/2)+.5), sh(z0)-.55; F.stairs((x, v-.05, z0), (x, v+.02, z1), .85); [F.beam((sg*(ME(e)-.25), v-.16, e), (x+sg*.45, v-.13, e), .08, .1, 'grey') for e in (z0+.4, (z0+z1)/2, z1-.4)]


# ---- her forecastle -----------------------------------------------------------------------------------------------------------------------------------------------
def forecastle(out):
    F = P('Forecastle'); out.append(F); zc, zh = 95.2, 108.6
    for sg in (1, -1):
        xc, xh = sg*1.9, sg*2.75; n = 28; f = lambda t: (lerp(xh, xc, t), lerp(zh, zc+1.2, t)); F.cable([(f(i/n)[0], U(*f(i/n))+.15, f(i/n)[1]) for i in range(n+1)]+[(xc, U(xc, zc)+.56, zc+.72)], .1); F.cable([(xc-sg*.78, U(xc, zc)+.48, zc+.1), (xc-sg*.9, U(xc, zc)+.2, zc-1.0), (xc-sg*.45, U(xc, zc)+.16, zc-1.9)], .1)
        F.lathe([(.72, 0), (.72, .18), (.55, .35), (.42, .35), (.4, .02), (0, .02)], xh, U(xh, zh), zh+.15, 'y', 26, 'grey')
        for t in (.28, .6): x, z = f(t); F.box(.56, .32, 1.1, x, U(x, z)+.18, z, .04, 'grey'); F.beam((x, U(x, z)+.32, z), (x, U(x, z)+.72, z-.46), .09, .09, 'dark')
        for x, z, k in ((xc, zc, 1.0), (sg*3.4, 89.4, .66)):
            v = U(x, z); F.lathe([(a*k, b*k) for a, b in ((1.3, -.05), (1.3, .08), (1.1, .14), (.92, .3), (.68, .5), (.62, .95), (.74, 1.3), (.94, 1.42), (.96, 1.5), (.96, 1.82), (.86, 1.9), (0, 1.94))], x, v, z, 'y', 36, 'grey'); [F.box(.2*k, .16*k, .05, x+.96*k*math.sin(a), v+1.66*k, z+.96*k*math.cos(a), .01, 'black', RY(a)) for a in [2*pi*i/12 for i in range(12)]]
            for i in range(8): a = 2*pi*i/8; F.tube([(x+r_*k*math.sin(a), v+h_*k, z+r_*k*math.cos(a)) for r_, h_ in ((1.06, .2), (.8, .44), (.68, .8), (.74, 1.12), (.91, 1.38))], .055*k, 5, 'dark')
            F.bolts(16, 1.18*k, x, v+.08*k, z, r=.026)
        F.lathe([(.12, 0), (.1, .8), (0, .82)], sg*4.2, U(4.2, 93.4), 93.4, 'y', 12, 'grey'); F.handwheel(.3, sg*4.2, U(4.2, 93.4)+.9, 93.4, ax='y', mat='dark', knob=False)
        for x, z, r, h, w in ((1.1, 116.4, .28, .7, 0), (2.7, 104.0, .34, .8, 1), (4.4, 100.0, .34, .8, 0), (5.4, 94.2, .36, .85, 0), (6.4, 87.4, .38, .9, 1), (2.6, 86.2, .34, .8, 0), (8.4, 76.4, .38, .9, 0), (9.6, 69.0, .36, .85, 1), (10.8, 61.6, .38, .9, 0), (6.4, 60.4, .34, .8, 0), (12.0, 56.6, .36, .85, 0), (9.2, 43.2, .38, .9, 1), (12.6, 41.0, .36, .85, 0)): fungo(F, sg*x, U(x, z), z, r, h, bool(w))
        for x, z, w, l in ((5.2, 91.2, .9, 1.3), (7.4, 82.6, .95, 1.4), (9.4, 73.0, 1.0, 1.4), (10.6, 58.4, 1.0, 1.4), (11.6, 48.0, .95, 1.3)): hatch(F, sg*x, U(x, z), z, w, l)
        for x, z, a in ((6.0, 97.6, .3), (8.6, 80.6, .25), (11.8, 60.0, pi/2), (12.6, 45.6, pi/2)): hosereel(F, sg*x, U(x, z), z, sg*a, .44, .68)
        cable_drum(F, sg*8.0, U(8.0, 79.0), 78.8, 0, .62, 1.0); cable_drum(F, sg*11.2, U(11.2, 52.6), 52.6, 0, .6, .95); us.paravane(F, sg*10.6, U(10.6, 64.4)+.45, 65.4, pi); raft_flat(F, sg*11.0, U(11, 43.4)+.22, 43.6, 1.6, 2.8, .17); raft_flat(F, sg*11.0, U(11, 43.4)+.58, 43.6, 1.6, 2.8, .17)
        for q in ([(9.2, 77.8), (6.4, 80.6), (3.2, 83.0), (.02, 84.4)], [(12.4, 51.4), (9.9, 54.2), (7.4, 56.0)]):                                       # her breakwaters, their knees behind
            q = side(q, sg); hh = .82; F.wall(q, lambda a, b: U(a, b)-.05, lambda a, b: U(a, b)+hh, .06); F.tube([(a, U(a, b)+hh, b) for a, b in q], .05, 6, 'grey')
            for (a, b), (c, d) in zip(q, q[1:]):
                for t in (.14, .38, .62, .86): x, z = lerp(a, c, t), lerp(b, d, t); F.push(T(x, U(x, z), z-.03)); F.side([(0, 0), (0, hh-.05), (-.1, hh-.05), (-.72, .06), (-.72, 0)], .04, 0, mat='grey'); F.pop()
        F.locker(sg*3.9, U(3.9, 101), 102.0, 1.3, .85, .6, .3*sg, 'grey'); F.locker(sg*2.2, U(2.2, 57.6), 59.4, 1.4, .85, .6, 0, 'grey')
    for z, w, l in ((112.6, .8, 1.0), (102.0, .9, 1.2), (91.6, 1.0, 1.4), (86.8, 1.1, 1.4), (81.0, 1.2, 1.5)): hatch(F, 0, U(0, z), z, w, l)
    v = U(0, 105.8); F.lathe([(.76, 0), (.76, .1), (.52, .2), (.48, .48), (0, .48)], 0, v, 105.8, 'y', 24, 'grey'); F.box(.94, .7, .76, 0, v+.8, 105.8, .05, 'grey'); [F.cyl(.18, .16, q*.55, v+.82, 105.8, 'x', 16, .02, 'dark') for q in (-1, 1)]
    K_.lines(F, fr(122.6), fr(114.4), 1.5); K_.lines(F, fr(107.4), fr(40.6), 1.75); K_.gear(F, tuple(fr(z) for z in (118.4, 98.6, 84.8, 71.0, 53.8)), tuple(fr(z) for z in (93.0, 75.0, 57.4)), (), nets=(), rafts=())
    b = U(0, 122.8); F.tube([(.26, b, 122.8), (.26, b+6.4, 123.3)], .05, 8, 'grey'); F.lathe([(.08, 0), (.08, .09), (0, .14)], .26, b+6.4, 123.3, 'y', 10, 'grey'); [F.rod((.26+q*.6, b, 121.8), (.26, b+2.8, 122.98), .03, 5, 'grey') for q in (-1, 1)]


# ---- the rings under her guns ---------------------------------------------------------------------------------------------------------------------------------------
def ring_seat(A, x, z, r, y0, y1, n=68, beads=(), ribs=12, door=None, rungs=None, ports_=(), yaw=0.0):
    A.lathe([(r, y0-.35), (r, y1-.1), (r+.06, y1-.07), (r+.06, y1-.01), (r-.1, y1), (0, y1)], x, 0, z, 'y', n, 'grey'); A.ring(r+.02, .04, x, y0+.03, z, 'y', n, 5, 'grey'); [A.ring(r+.01, .028, x, b, z, 'y', n, 5, 'grey') for b in beads]
    [A.beam((x+(r+.004)*math.sin(a), y0+.04, z+(r+.004)*math.cos(a)), (x+(r+.004)*math.sin(a), y1-.12, z+(r+.004)*math.cos(a)), .16, .018, 'grey') for a in [2*pi*(k+.5)/ribs for k in range(ribs)]]
    with A.at(T(x, 0, z) @ RY(yaw)):
        for a in ports_:
            with A.at(RY(a)): A.port(0, y1-.62, r, 'z+', .15)
        if door is not None:
            with A.at(RY(door)): A.door(0, y0+.14, r, 'z+', .68, 1.55)
        if rungs is not None:
            with A.at(RY(rungs)): A.rungs(0, y0+.35, y1-.1, r, 'z+', .36, .33, .11)


def barbettes(out):
    A = P('Barbettes'); out.append(A)
    for i, (z, y1) in enumerate(TT):
        b = U(0, z)-.04; yaw = 0 if i < 2 else pi; ring_seat(A, 0, z, BR, b, y1-.5, 84, ((lerp(b, y1-.5, .5),) if i == 1 else ()), 16); A.lathe([(4.9, y1-.52), (4.9, y1-.3), (0, y1-.3)], 0, 0, z, 'y', 72, 'dark')
        if i != 1: continue
        with A.at(T(0, 0, z) @ RY(yaw)):
            for s in (1, -1):
                for a in (.35, 1.05, 1.75, 2.4):
                    with A.at(RY(s*a)): A.port(0, y1-1.25, BR, 'z+', .16)
                with A.at(RY(s*.72)): A.door(0, b+.14, BR, 'z+', .7, 1.6)
                with A.at(RY(s*1.4)): A.rungs(0, b+.4, y1-.6, BR, 'z+', .38, .33, .11)
                with A.at(RY(s*.16)): A.box(.7, .95, .24, .4, b+1.1, BR+.07, .03, 'grey')
                with A.at(RY(s*2.05)): A.tube([(-1.0, b+2.5, BR+.03), (0, b+2.46, BR+.24), (1.0, b+2.5, BR+.03)], .15, 9, 'canvas')


# ---- her quarterdeck -----------------------------------------------------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    A = P('Quarterdeck'); out.append(A)
    for s in (1, -1):
        for x, z, r, h in ((9.4, -60.0, .38, .9), (7.4, -80.4, .38, .9), (6.0, -85.6, .36, .85), (10.2, -56.0, .34, .8), (3.4, -90.4, .36, .85), (4.6, -96.4, .34, .8), (2.8, -103.0, .34, .8), (2.6, -112.4, .3, .7)): fungo(A, s*x, U(x, z), z, r, h)
        for x, z, w, l in ((9.0, -62.6, 1.0, 1.4), (7.0, -82.8, 1.0, 1.4), (4.6, -93.6, .95, 1.3), (3.0, -106.6, .9, 1.2)): hatch(A, s*x, U(x, z), z, w, l)
        hosereel(A, s*8.4, U(8.4, -78.0), -78.0, s*1.4, .42, .65); hosereel(A, s*5.4, U(5.4, -99.6), -99.6, s*1.3, .42, .65); cable_drum(A, s*2.4, U(2.4, -99.0), -99.0, 0, .62, 1.0); A.locker(s*5.6, U(5.6, -88.2), -88.2, 1.3, .85, .6, s*pi/2, 'grey'); raft_flat(A, s*4.8, U(4.8, -91)+.22, -90.4, 1.5, 2.6, .16)
        A.lathe([(a*.8, b*.8) for a, b in ((1.3, -.05), (1.3, .08), (1.0, .16), (.72, .4), (.64, .9), (.78, 1.25), (1.0, 1.38), (1.0, 1.7), (.85, 1.8), (0, 1.84))], s*1.9, U(1.9, -109.4), -109.4, 'y', 32, 'grey'); A.bolts(14, .95, s*1.9, U(1.9, -109.4)+.06, -109.4, r=.026)
        us.paravane(A, s*9.4, U(9.4, -67.6)+.45, -69.4, 0)
    for z, w, l in ((-84.0, 1.5, 2.0), (-95.0, 1.4, 1.9), (-105.6, 1.0, 1.4), (-114.6, .9, 1.2)): hatch(A, 0, U(0, z), z, w, l)
    cy = U(0, -101.4); A.box(1.9, 1.15, 2.6, 0, cy+.5, -101.4, .06, 'grey'); A.box(2.0, .08, 2.7, 0, cy+1.12, -101.4, .02, 'grey'); [A.box(.5, .06, 1.0, q*.45, cy+1.18, -101.4, .02, 'glass') for q in (-1, 1)]; A.door(0, cy+.02, -102.72, 'z-', .62, 1.0)                                     # a skylight and its companion
    K_.lines(A, fr(-63.8), fr(-119.6), 1.75); K_.gear(A, tuple(fr(z) for z in (-66.0, -86.8, -101.0, -115.6)), tuple(fr(z) for z in (-75.0, -96.0)), (), nets=(), rafts=())
    v = U(0, -121.6); A.tube([(1.1, v, -121.6), (1.1, v+6.2, -123.4)], .055, 8, 'wood'); A.lathe([(.09, 0), (.09, .1), (0, .15)], 1.1, v+6.2, -123.4, 'y', 10, 'brass'); [A.rod((1.1+q*.6, v, -120.6), (1.1, v+2.4, -122.3), .03, 5, 'grey') for q in (-1, 1)]


PARTS = [underwater, on_side, forecastle, barbettes, up.houses, up.conning_tower, up.director, up.tower, up.lattice_mast, up.funnels, up.waist, up.mainmast, up.after_control, quarterdeck, up.rigging]
