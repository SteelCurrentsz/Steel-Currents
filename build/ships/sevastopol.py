"""Steel Currents: Naval Battles. The heavy cruiser Sevastopol of Project 69 as she was designed in 1939: nine
305 mm in three triples, eight 152 mm in four twins stepped abreast her tower, twelve 100 mm in six, four round houses of
four 37 mm, a tapering round tower in three stages with her main director on its head, a second one aft, two hooded
funnels and her catapult between them.

She was laid down at Nikolayev and never launched. What stands where along her and how high was read by eye off a small
published copy of the design's own side view and plan; how such things were built is off photographs of the Soviet
cruisers of those years; what neither shows is the game's. Metres: x to port, z ahead of her middle, y over her
waterline. Her searchlights are the game's own (shared/lampSeats.js)."""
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

P.port_seg = 12; P.door_seg = 2; tube_ = P.tube
P.tube = lambda s, pts, r, seg=8, *a, **k: tube_(s, pts, r, 4 if r <= .052 and seg == 5 else seg, *a, **k)
CAM = .018; K_ = Deck(L, CAM); MD, ME = K_.MD, K_.ME; sh = L.sheer
fr = lambda z: F0-z; hf = lambda v: (v+T0)/FT
def U(x, z): return MD(x, z)
FC = sh
def FM(z): return L.y(table_mid(L.f(z)))
from sevastopol_lines import MID
from kitship import table
table_mid = table([(f, h/FT) for f, h in MID])
bind = lambda f: types.FunctionType(f.__code__, globals(), f.__name__, f.__defaults__)
scuttle, strake, one_anchor, solid, round_, sight, storey = map(bind, (ro.scuttle, ro.strake, ro.one_anchor, ro.solid, ro.round_, ro.sight, do.storey))
S1, S2, S3 = 7.4, 10.1, 12.8                                                          # the roofs of the three storeys under her tower; aft, of two
P1, R1, P2, R2, P3, HT = 14.6, 17.6, 19.0, 21.9, 22.7, 25.3                             # her pilothouse's floor and roof, her upper bridge's, the lookouts', her director's foot
TZ = 24.4; CZ, CT = 34.4, 13.3                                                        # the middle of her tower; her conning tower, its roof
FZ, AZ, MZ = 8.3, -28.9, -23.3; KZ, KV = -10.9, 10.7                                    # her funnels, her mainmast; her catapult's middle, its turntable's top
AD, AH = -42.6, 12.9                                                                  # her after director, its foot
TT = [(69.3, 5.65), (49.3, 9.0), (-71.6, 5.55)]; BR = 5.05
S152 = [(8.5, 10.2, 16.0, .0), (10.8, 6.4, -3.8, .0)]
D100 = [(9.3, 6.5, -26.0, 2.75), (7.2, 7.7, -42.2, 2.9)]; C100 = [(10.9, -52.4), (8.25, -58.6)]
Q37 = [(5.9, 10.25, 3.3, 1.75), (5.65, 10.25, -35.0, 1.9)]; MG = (4.35, P2+.02, 21.7)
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
FIT = dict(seed=69, dense=1.3, bridges=('Bridge', 'Tower', 'After_House'))
VIEWS = {'port': ((342, 18, 0), (0, 11, 0), 43), 'top': ((0, 356, 0), (0, 0, .01), 42), 'bow': ((-84, 32, 194), (0, 8, 38), 32), 'quarter': ((92, 40, -206), (0, 6, -40), 32), 'bridge': ((-30, 23, 60), (0, 15, 28), 38), 'bridgeaft': ((33, 31, -14), (0, 14, 16), 44), 'tower': ((-19, 28, 50), (0, 20, 24), 38), 'ahead': ((0, 19, 92), (0, 15, 24), 28),
         'waist': ((38, 25, -34), (2, 9, -10), 44), 'funnel': ((27, 26, 34), (0, 14, 8), 42), 'after': ((-32, 24, -70), (0, 10, -42), 42), 'mast': ((27, 27, -4), (0, 14, -26), 44), 'fcsl': ((26, 21, 132), (0, 6, 92), 42), 'stern': ((-32, 15, -158), (0, 3, -106), 40), 'under': ((-40, -17, -148), (0, -5, -96), 34), 'side': ((44, 18, 40), (8, 8, 18), 46), 'guns': ((27, 20, 88), (0, 9, 56), 36), 'aft': ((24, 17, -98), (0, 7, -62), 42)}
LAMPS = [('sl_eu120', sg*3.4, 16.3, FZ-3.0, sg) for sg in (1, -1)]+[('sl_eu120', sg*3.2, 15.7, AZ-.4, sg) for sg in (1, -1)]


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
        F.tube([(sg*(ME(z)+.014), sh(z)+.018, z) for z in [lerp(-123.6, 124.7, i/170) for i in range(171)]], .06, 6, 'grey'); strake(F, sg, -121, 124, lambda z: sh(z)-.4, .034, 150)
        strake(F, sg, b0, b1, bt, .052, 120); strake(F, sg, b0, b1, .3, .036, 120); strake(F, sg, b1, 119, lambda z: lerp(bt, 2.9, (z-b1)/27), .026, 30); strake(F, sg, -116, b0, bt, .026, 30)
        for e in (b0, b1): F.tube([(sg*L.half(e, v), v, e) for v in [lerp(.1, bt, i/6) for i in range(7)]], .045, 6, 'grey')
        for i in range(58):
            z = -118+4.15*i
            if z > 118: break
            for a, b in ((sh(z)-.42, bt+.05), (bt-.05, .35 if b0 < z < b1 else .2)): z_ = z+(2.07 if b < 1 else 0); F.tube([(sg*(L.half(z_, v)+.004), v, z_) for v in [lerp(a, b, k/4) for k in range(5)]], .017, 5, 'grey')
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
    G = P('Gun_Seats'); out.append(G)
    for s in (1, -1):
        for i, (x, v, z, _) in enumerate(S152):
            b = U(x, z)-.04; ring_seat(G, s*x, z, 2.5, b, v-.1, 60, ((S1+.05, S2-.1) if i == 0 else ()), 12, door=s*2.6, rungs=s*1.2, ports_=(s*.4, s*1.9) if i == 0 else (), yaw=0)
        for i, (x, v, z, _) in enumerate(D100): b = U(x, z)-.04; ring_seat(G, s*x, z, 2.0, b, v-.1, 52, ((lerp(b, v, .5),) if i else ()), 10, door=s*.9, rungs=s*2.2 if i else None)
        for x, v, z, _ in Q37: o = S2 if z > 0 else S1; ring_seat(G, s*x, z, 1.5, o, v-.04, 44, (), 8) if v-o > 1 else G.lathe([(1.95, v-.14), (1.95, v-.05), (0, v-.05)], s*x, 0, z, 'y', 44, 'grey'); (G.lathe([(1.5, v-.7), (2.0, v-.12), (2.0, v-.04), (0, v-.04)], s*x, 0, z, 'y', 44, 'grey') if v-o > 1 else None)
        G.lathe([(.42, P2), (.42, P2+.02), (0, P2+.02)], s*MG[0], 0, MG[2], 'y', 22, 'grey')
        for x, y, z, a in ((6.2, S1, 7.6, s*pi/2), (6.2, S1, 25.0, s*pi/2), (4.9, S2, 25.6, s*pi/2), (3.9, S2, 1.9, pi), (4.5, S1, -31.6, 0), (4.6, S1, -38.8, s*pi/2)): ready_box(G, s*x, y, z, 1.1, .85, .5, a)
        for x, z, a in ((12.9, -26.0, s*pi/2), (12.9, -28.0, s*pi/2), (11.2, -40.2, s*pi/2), (13.4, 1.2, s*pi/2)): ready_box(G, s*x, U(x, z), z, 1.2, .9, .5, a)
    for i, (v, z) in enumerate(C100): ring_seat(G, 0, z, 2.0, S2 if i == 0 else S1, v-.1, 52, (), 10); [ready_box(G, s*(1.6 if i == 0 else 3.4), S2 if i == 0 else S1, z+(3.0 if i == 0 else 3.4), .95, .8, .46, 0) for s in (1, -1)] if i else None


# ---- the storeys under her tower, her conning tower ----------------------------------------------------------------------------------------------------------------------
H1 = [(4.6, .6), (6.9, 2.0), (7.2, 5.0), (7.2, 11.6), (7.2, 20.4), (7.2, 28.0), (6.6, 34.0), (5.0, 38.6), (2.6, 41.2)]
H2 = [(4.2, 1.2), (5.4, 2.2), (5.5, 6.0), (5.5, 12.4), (5.5, 19.6), (5.5, 28.0), (5.2, 32.6), (4.2, 36.8), (2.0, 39.0)]
H3 = [(2.2, 2.6), (3.3, 3.4), (3.6, 8.0), (3.6, 19.2), (4.5, 20.8), (4.5, 27.4), (3.6, 29.4), (1.6, 30.4)]
def house_(out):
    A = P('Deckhouse'); out.append(A); rng = random.Random(39)
    storey(A, H1, 4.6, S1, {1: (.5,), 2: (.35, .85), 4: (.5,), 5: (.3, .75), 6: (.6,)}, 6.55, rng, 1.7, .1, foot=lambda x, z: U(x, z)); storey(A, H2, S1, S2, {2: (.4,), 4: (.25, .8), 5: (.35, .8), 6: (.5,)}, 9.0, rng, 1.6, .1); storey(A, H3, S2, S3, {2: (.55,), 4: (.5,)}, 11.6, rng, 1.5, .1)
    r = 2.85; A.lathe([(r+.06, S2-.02), (r+.06, S2+.12), (r, S2+.18), (r, CT-.34), (r-.16, CT-.18), (r-.16, CT), (0, CT)], 0, 0, CZ, 'y', 60, 'grey'); A.ring(r+.012, .03, 0, S2+1.5, CZ, 'y', 60, 5, 'grey'); A.ring(r+.012, .03, 0, CT-.9, CZ, 'y', 60, 5, 'grey')              # her conning tower, its sight slits
    for a in (0, .5, -.5, 1.0, -1.0, 1.55, -1.55, 2.1, -2.1):
        with A.at(T(0, CT-.62, CZ) @ RY(a)): A.box(.62, .22, .14, 0, 0, r+.01, .03, 'grey'); A.cube(.46, .08, .03, 0, 0, r+.09, 'black')
    with A.at(T(0, 0, CZ) @ RY(pi)): A.door(0, S2+.14, r, 'z+', .72, 1.7); A.rungs(1.0, S2+.3, CT+.1, r-.14, 'z+', .36, .33, .14)
    director_ball(A, 0, CT, CZ, 0); q = [((r-.3)*math.sin(a), CZ+(r-.3)*math.cos(a)) for a in [2*pi*k/28 for k in range(28)]]; lines_on(A, q+q[:1], CT, h=.95, every=1.1)
    for s in (1, -1):
        for z, w in ((7.6, 1.6), (24.0, 1.7), (30.8, 1.6)): louvre(A, s, 7.22 if z < 28.5 else 6.94, 6.1, z, w)
        for z, w in ((9.6, 1.6), (22.0, 1.5)): louvre(A, s, 5.52, S1+1.3, z, w, 1.0)
        lines_on(A, side([(4.5, .75), (6.75, 2.1), (7.05, 5.0), (7.05, 12.9)], s), S1, every=1.6); lines_on(A, side([(7.05, 19.2), (7.05, 28.0), (6.45, 34.0), (4.9, 38.5), (2.5, 41.05)], s), S1, every=1.6)
        lines_on(A, side([(5.35, 19.8), (5.35, 28.0), (5.05, 32.5), (4.1, 36.7), (1.95, 38.85)], s), S2, every=1.5); lines_on(A, side([(5.4, 6.0), (5.4, 12.6)], s), S2, every=1.5); lines_on(A, side([(3.25, 3.6), (3.5, 8.0), (3.5, 19.2), (4.4, 20.8), (4.4, 27.4), (3.5, 29.3), (1.5, 30.25)], s), S3, every=1.5)
        for x, z, y0, y1 in ((7.22, 10.0, 4.75, S1), (7.22, 26.8, 4.75, S1), (5.52, 7.6, S1, S2), (5.52, 27.0, S1, S2), (3.62, 14.6, S2, S3)): A.rungs(s*x, y0+.2, y1-.1, z, 'x+' if s > 0 else 'x-', .4, .33, .11)
        for x, z, y, r_, h in ((6.3, 5.4, S1, .36, .85), (6.4, 21.6, S1, .36, .85), (6.4, 30.6, S1, .34, .8), (5.0, 36.0, S1, .34, .8), (4.7, 29.4, S2, .34, .8), (2.4, 14.6, S3, .36, .9), (1.2, 17.6, S3, .36, .9), (2.6, 18.0, S3, .32, .8)): fungo(A, s*x, y, z, r_, h)
        cowl(A, s*2.6, S3, 15.9, 0, .34, 1.9); hosereel(A, s*4.6, S2, 22.6, s*pi/2, .4, .6); hosereel(A, s*6.3, S1, 33.0, s*1.4, .4, .6); A.locker(s*3.9, S1, 39.2, 1.2, .8, .5, s*.7, 'grey'); raft_flat(A, s*3.4, S2+.2, 32.0, 1.3, 2.2, .15)
        # the hundred-millimetre guns' director each side, on a column abreast her funnel
        x, z = 5.2, 9.5; round_(A, s*x, z, [(1.3, S2), (1.3, S2+.18), (1.0, S2+.4), (.95, 13.2), (1.3, 13.95), (1.36, 14.05), (1.36, 14.2), (0, 14.2)], 42, beads=((.985, 11.6), (1.36, 14.06))); director_ball(A, s*x, 14.2, z, s*1.2)
        with A.at(T(s*x, 0, z) @ RY(s*2.4)): A.door(0, S2+.22, 1.0, 'z+', .56, 1.45)
        with A.at(T(s*x, 0, z) @ RY(s*.5)): A.rungs(0, S2+.5, 14.1, .97, 'z+', .34, .33, .12)
        A.beam((s*3.6, S3-.08, z), (s*4.4, S3-.08, z), .9, .08, 'grey'); [A.rod((s*x+.9*math.sin(a), 13.3, z+.9*math.cos(a)), (s*x+1.3*math.sin(a), 13.98, z+1.3*math.cos(a)), .04, 5, 'grey') for a in [2*pi*k/10 for k in range(10)]]
    lines_on(A, [(-2.4, 41.05), (2.4, 41.05)], S1, every=1.5); lines_on(A, [(-1.9, 38.85), (1.9, 38.85)], S2, every=1.4); lines_on(A, [(-4.4, .75), (4.4, .75)], S1, every=1.7)


# ---- her tower ----------------------------------------------------------------------------------------------------------------------------------------------------------
W1 = smooth([(2.8, 19.2), (5.0, 19.8), (6.7, 21.8), (7.0, 24.2), (6.6, 26.6), (5.4, 28.7), (3.6, 30.1), (1.8, 30.8), (.6, 31.0)], 2)
W2 = smooth([(2.2, 20.4), (4.2, 20.9), (5.4, 22.6), (5.6, 24.6), (5.2, 26.5), (4.1, 28.1), (2.6, 29.1), (1.2, 29.5), (.4, 29.6)], 2)
RA, RB, RC = 3.85, 3.15, 2.45                                                              # how thick she is at her pilothouse, her upper bridge, her head
arc = lambda R, a, b, m, c=TZ: [(R*math.sin(t), c+R*math.cos(t)) for t in [lerp(a, b, i/m) for i in range(m+1)]]
def bridge(out):
    B = P('Bridge'); out.append(B); B.crease = 32; c = TZ; n = 64
    B.lathe([(4.35, S3-.02), (4.35, S3+.12), (4.2, S3+.2), (3.95, P1-.12)], 0, 0, c, 'y', n, 'grey'); B.ring(4.1, .03, 0, S3+.9, c, 'y', n, 5, 'grey')
    for a in (.4, -.4, 1.1, -1.1, 1.9, -1.9):
        with B.at(T(0, 0, c) @ RY(a)): B.port(0, S3+1.05, 4.07, 'z+', .16)
    with B.at(T(0, 0, c) @ RY(2.6)): B.door(0, S3+.16, 4.2, 'z+', .64, 1.45)
    for W, y, R, rf, h in ((W1, P1, RA, R1, 1.15), (W2, P2, RB, R2, 1.12)):
        f = whole(W); deck_plate(B, mirror(W), y, .12); shield(B, f, y-.12, y+h, every=1.05); plated(B, f, y-.08, y+h-.05, 1.3); windscreen(B, [q for q in f if q[1] > c+1.5], y+h); lines_on(B, [(-W[0][0], W[0][1]+.05), (W[0][0], W[0][1]+.05)], y, every=1.1)
        B.lathe([(R+.05, y-.02), (R+.05, y+.1), (R, y+.14), (R, rf-.3), (R+.2, rf-.18), (R+.26, rf-.1), (R+.26, rf), (0, rf)], 0, 0, c, 'y', n, 'grey'); [B.ring(R+.012, .026, 0, y+t, c, 'y', n, 5, 'grey') for t in (.5, 1.98)]
        windows(B, arc(R, 1.75, -1.75, 26 if R > 3.5 else 22), y+1.13, .52 if R > 3.5 else .48, .4, .74, .15)
        for s in (1, -1):
            with B.at(T(0, 0, c) @ RY(s*2.2)): B.door(0, y+.12, R, 'z+', .64, 1.55)
            for a in (1.95, 2.62):
                with B.at(T(0, 0, c) @ RY(s*a)): B.port(0, y+1.6, R, 'z+', .15)
        with B.at(T(0, 0, c) @ RY(pi)): B.rungs(0, y+.3, rf, R, 'z+', .38, .33, .13)
        q = arc(R+.18, 0, 2*pi, 34)[:-1]; lines_on(B, q+q[:1], rf, h=.95, every=1.0)
        for s in (1, -1):
            for a in (.5, 1.05, 1.6, 2.15):                                                                                                    # the knees under her wings
                d = Vector((s*math.sin(a), math.cos(a))); w = next(k for k in [R+.05*i for i in range(120)] if not inside(f, s*0+d.x*k, c+d.y*k)); bracket(B, (d.x*(R+.06), c+d.y*(R+.06)), (d.x*(w-.25), c+d.y*(w-.25)), y-.12, .95, .05)
    for s in (1, -1):
        for y, X in ((P1, ((5.9, 24.6), (6.0, 22.4), (5.4, 27.6), (3.6, 29.4), (5.0, 21.0), (4.9, 26.0), (2.2, 30.1))), (P2, ((4.7, 25.0), None, (4.0, 27.3), (2.6, 28.5), (3.6, 21.5), (4.1, 25.9), (1.3, 29.0)))):
            pelorus(B, s*X[0][0], y, X[0][1]); signal12(B, s*X[1][0], y, X[1][1], s*pi/2) if X[1] else None; glasses(B, s*X[2][0], y, X[2][1], s*1.0); glasses(B, s*X[3][0], y, X[3][1], s*.5); sight(B, s*X[4][0], y, X[4][1], s*2.0); voicepipes(B, s*X[5][0], y, X[5][1], s*pi/2, 3); stand_box(B, s*X[6][0], y, X[6][1], s*.35, 1)
        x = s*7.1; B.box(.2, .32, .56, x, P1+.7, 24.2, .02, 'dark'); B.lathe([(.08, 0), (.08, .16), (0, .2)], x+s*.03, P1+.62, 24.4, 'y', 12, 'glass'); B.locker(s*3.8, P1, 20.0, 1.1, .8, .45, 0, 'grey')
        for z in (21.6, 27.0): B.rod((s*4.4, S3, z), (s*5.8, P1-.14, z), .07, 8, 'grey')


def inside(o, x, z):
    r = False
    for (a, b), (c, d) in zip(o, o[1:]+o[:1]):
        if (b > z) != (d > z) and x < (c-a)*(z-b)/(d-b)+a: r = not r
    return r


def tower(out):
    B = P('Tower'); out.append(B); B.crease = 30; n = 60; c = TZ; r3 = 3.75
    B.lathe([(3.4, R1-.02), (3.4, R1+.1), (3.3, R1+.18), (3.2, P2-.12)], 0, 0, c, 'y', n, 'grey'); B.lathe([(2.75, R2-.02), (2.75, R2+.1), (2.62, R2+.18), (2.6, P3-.1)], 0, 0, c, 'y', n, 'grey')
    B.lathe([(2.6, P3-.62), (r3-.08, P3-.12), (r3, P3-.1), (r3, P3), (0, P3)], 0, 0, c, 'y', n, 'grey'); q = arc(r3-.02, 0, 2*pi, 40)[:-1]; shield(B, q, P3-.1, P3+1.05, closed=True, every=1.0); plated(B, q+q[:1], P3-.06, P3+1.0, 1.3); windscreen(B, arc(r3-.02, -1.2, 1.2, 18), P3+1.05)
    B.lathe([(RC+.05, P3-.01), (RC+.05, P3+.1), (RC, P3+.14), (RC-.05, HT-.5), (2.85, HT-.12), (2.9, HT-.1), (2.9, HT), (0, HT)], 0, 0, c, 'y', n, 'grey'); B.ring(RC+.0, .028, 0, P3+1.5, c, 'y', n, 5, 'grey')
    for a in (0, .5, -.5, 1.0, -1.0, 1.6, -1.6, 2.2, -2.2):
        with B.at(T(0, P3+1.85, c) @ RY(a)): (B.box(.6, .36, .2, 0, 0, RC-.0, .03, 'grey'), B.cube(.44, .2, .03, 0, 0, RC+.11, 'glass'), B.cube(.7, .04, .28, 0, .22, RC+.06, 'grey')) if abs(a) < 1.2 else B.port(0, 0, RC-.03, 'z+', .15)
    for s in (1, -1):
        for a in (.55, 1.2, 1.9): glasses(B, s*3.15*math.sin(a), P3, c+3.15*math.cos(a), s*a)
        for a in (.8, 1.5): B.box(.34, .5, .3, s*2.95*math.sin(a+.1), P3+.26, c+2.95*math.cos(a+.1), .03, 'grey', RY(s*a))
        with B.at(T(0, 0, c) @ RY(s*2.5)): B.port(0, R1+.85, 3.26, 'z+', .15)
        with B.at(T(0, 0, c) @ RY(s*1.1)): B.port(0, R1+.85, 3.26, 'z+', .15)
        # the yards out of her head, their whips and their lamps
        for v, l, z in ((HT-.3, 4.3, c-1.2), (P3+1.55, 3.4, c-1.3)): B.tube([(s*2.3, v, z), (s*(2.6+l), v+.3, z-.5)], .07, 7, 'grey'); B.rod((s*2.2, v-1.0, z), (s*(2.6+l*.6), v+.12, z-.3), .04, 5, 'grey'); [B.lathe([(.04, 0), (.03, .5), (.08, .52), (.08, .68), (0, .72)], s*(2.6+l*t), v+.3*t+.02, z-.5*t, 'y', 8, 'dark') for t in (.5, .96)]
        whip9(B, s*2.4, HT, c-1.5, 6.2)
    with B.at(T(0, 0, c) @ RY(pi)): B.door(0, P3+.14, RC, 'z+', .58, 1.42); B.rungs(.9, P3+.3, HT+.05, RC-.12, 'z+', .34, .33, .3)
    q = arc(2.8, 0, 2*pi, 32)[:-1]; lines_on(B, q+q[:1], HT, h=.95, every=1.05); director_kdp(B, 0, HT, c)
    # her signal mast, stepped behind her tower
    M = P('Foremast'); out.append(M); m = 18.6; pole(M, (0, S3, m), (0, 27.0, m), lambda y: lerp(.32, .22, (y-S3)/14.2)); pole(M, (0, 26.9, m), (0, 31.2, m), lambda y: lerp(.14, .06, (y-26.9)/4.3)); M.lathe([(.6, S3), (.6, S3+.1), (.38, S3+.3)], 0, 0, m, 'y', 22, 'grey'); M.rungs(0, S3+.3, 26.6, m-.3, 'z-', .36, .33, .11); [M.ring(.33, .026, 0, y, m, 'y', 18, 5, 'grey') for y in (15.8, 19.0, 22.4)]
    [M.rod((s*.2, y, m+.1), (s*1.3, y, c-2.6), .06, 6, 'grey') for s in (1, -1) for y in (17.0, P2+1.4, P3-.3)]; yard_on(M, 25.4, m, 5.2, .07); yard_on(M, 29.0, m, 2.6, .05, drops=(.5, .9)); M.lathe([(.05, 0), (.14, .1), (.14, .26), (.07, .36), (0, .38)], 0, 31.2, m, 'y', 12, 'dark')
    for s in (1, -1): flagbox(M, s*2.6, S3, 19.6)


def flagbox(p, x, y, z):
    """A flag locker: an open rack of pigeonholes, the rolled bunting in them."""
    p.box(1.3, 1.0, .5, x, y+.55, z, .03, 'grey'); [p.cube(.17, .15, .05, x-.5+.2*i, y+.25+.2*j, z-.25, ('red', 'white', 'blue', 'yellow', 'canvas')[(i*2+j) % 5]) for i in range(6) for j in range(4)]


# ---- her funnels, the lamps' stages on them -----------------------------------------------------------------------------------------------------------------------------------
def funnels(out):
    A = P('Funnels'); out.append(A); capped_funnel(A, FZ, (2.35, 2.2), (4.4, 4.15), S3, 18.9, 21.7, 1.98, 3.82, hoops=5, bars=(-1.1, -.35, .35, 1.1)); capped_funnel(A, AZ, (2.05, 1.92), (3.4, 3.2), 9.6, 17.2, 19.9, 1.72, 2.9, hoops=6)
    B = P('Lamp_Stages'); out.append(B)
    for s in (1, -1):
        for y, z, xo, rr, w in ((16.25, FZ-3.0, 3.4, 1.25, 1.75), (15.65, AZ-.4, 3.2, 1.25, 1.95)):
            o = ring_of(s*xo, z, rr, 0, 2*pi, 26)[:26]; B.prism(o, y-.1, y, 'grey', top=False); B.prism(o, y-.001, y+.001, 'deck', bottom=False); shield(B, o, y-.1, y+.45, closed=True, every=1.0); lines_on(B, [q for q in o if s*q[0] > xo-.2], y+.42, h=.55, wires=2, every=1.0); [B.rod((s*(xo+.4*rr), y-.1, z+e*rr*.6), (s*w, y-1.7, z+e*.5), .055, 6, 'grey') for e in (-1, 1)]; B.beam((s*w*.9, y-.06, z), (s*(xo-.3), y-.06, z), 1.1, .08, 'grey')


# ---- between her funnels: the seat of her catapult (the game draws the girder and the scout), her boats and their cranes --------------------------------------------------------------------------------------------------------
HE = [(3.0, -21.6), (3.4, -20.8), (3.4, -12.0), (3.4, -2.0), (3.2, .45)]
def waist(out):
    A = P('Waist'); out.append(A); rng = random.Random(10); storey(A, HE, 4.6, S1, {1: (.3, .8), 2: (.4, .75)}, 6.55, rng, 1.6, .1, foot=lambda x, z: U(x, z)); W = P('Lifelines'); out.append(W)
    z = KZ; A.lathe([(2.3, S1), (2.3, S1+.14), (2.05, S1+.24), (1.75, S1+.36), (1.7, KV-.34), (1.95, KV-.2), (1.95, KV), (0, KV)], 0, 0, z, 'y', 52, 'grey'); A.ring(1.97, .035, 0, KV-.06, z, 'y', 52, 5, 'grey'); A.bolts(28, 2.17, 0, S1+.14, z, r=.03)
    for k in range(10):
        with A.at(T(0, 0, z) @ RY(2*pi*(k+.5)/10)): A.side([(1.7, S1+.3), (2.2, S1+.17), (1.7, KV-.35)], .05, 0, mat='grey')
    B = P('Boats'); out.append(B)
    for s in (1, -1):
        X = 'x+' if s > 0 else 'x-'; lines_on(W, side([(3.3, -20.7), (3.3, .3)], s), S1, every=1.6); A.rungs(s*3.42, 4.9, S1-.1, -4.6, X, .4, .33, .11); A.rungs(s*3.42, 4.9, S1-.1, -17.4, X, .4, .33, .11)
        for z, w_ in ((-7.6, 1.6), (-14.6, 1.7)): louvre(A, s, 3.42, 6.1, z, w_)
        for x, z, y, r, h_ in ((2.6, -5.0, S1, .36, .9), (2.6, -16.6, S1, .36, .9), (2.5, -2.4, S1, .34, .8), (5.6, -9.4, None, .4, 1.0), (5.6, -16.2, None, .4, 1.0), (14.0, -9.4, None, .34, .8), (14.0, -20.4, None, .34, .8)): fungo(A, s*x, y or U(x, z), z, r, h_)
        hatch(A, s*5.8, U(5.8, -12.6), -12.6, 1.0, 1.5); hosereel(A, s*4.2, U(4.2, -10.6), -10.6, s*pi/2, .42, .65)
        b = U(9.0, -15.2); cradle(B, s*9.0, b, -15.2, 10.0, .6); us.launch(B, s*9.0, b+.55, -15.2, 11.2, 3.0, 1.6, cover=s < 0, cabin=s > 0); b = U(12.2, -14.6); cradle(B, s*12.2, b, -14.6, 7.0, .5); B.whaleboat(s*12.2, b+.45, -14.6, 7.8, 2.1, 1.0, cover=s > 0)
        b = U(10.8, 24.6); cradle(B, s*10.8, b, 24.6, 8.4, .55); us.launch(B, s*10.8, b+.5, 24.6, 9.6, 2.7, 1.5, cover=s > 0, cabin=s < 0); b = U(10.6, 34.8); cradle(B, s*10.6, b, 34.8, 6.6, .5); B.whaleboat(s*10.6, b+.45, 34.8, 7.4, 2.05, 1.0, cover=s < 0)
        # the crane that works them: a post, a long boom stowed ahead over her boats
        x, z = 6.3, -21.3; b = U(x, z); B.lathe([(.8, b-.1), (.8, b+.12), (.52, b+.3), (.42, b+1.4), (.36, b+5.6), (.26, b+9.0), (.32, b+9.1), (.32, b+9.35), (0, b+9.4)], s*x, 0, z, 'y', 26, 'grey'); B.box(1.0, .9, .8, s*x, b+1.6, z-.35, .06, 'grey'); [B.lathe([(.26, -.35), (.26, .35), (0, .35)], s*x, b+1.7+q*.0, z-.95, 'x', 18, 'dark') for q in (1,)]
        a, e = Vector((s*x, b+2.3, z+.45)), Vector((s*9.6, b+4.9, -8.6))
        w_ = lambda t: .11+.09*math.sin(pi*min(1, .12+t*.88)); [B.tube([tuple(a+(e-a)*(t/6)), tuple(a+(e-a)*((t+1)/6))], (w_(t/6)+w_((t+1)/6))/2, 12, 'grey') for t in range(6)]; [B.tube([tuple(a+(e-a)*(t-.004)), tuple(a+(e-a)*(t+.004))], w_(t)+.035, 12, 'grey') for t in (.02, 1/6, 2/6, 3/6, 4/6, 5/6, .985)]
        B.lathe([(.24, -.07), (.24, .07), (0, .07)], *e, 'x', 16, 'dark'); [B.rod(m, n, .018, 4, 'rail') for q in (-1, 1) for m, n in (((s*x+q*.12, b+9.2, z+.1), tuple(a+Vector((q*.12, .5, .15)))), (tuple(a+Vector((q*.12, .5, .15))), tuple(e+Vector((q*.12, .1, 0)))))]; B.rod(tuple(e), (e.x, e.y-1.3, e.z), .015, 4, 'rail'); B.lathe([(0, 0), (.13, -.05), (.2, -.28), (.13, -.5), (.05, -.56), (.05, -.74), (0, -.74)], e.x, e.y-1.25, e.z, 'y', 14, 'dark')
    K_.lines(W, fr(39.4), fr(20.2), 1.75); K_.lines(W, fr(12.4), fr(-56.4), 1.75)


# ---- her after house, her second director on it --------------------------------------------------------------------------------------------------------------------------------------
G1 = [(1.8, -62.2), (3.6, -61.0), (4.6, -56.4), (6.2, -52.2), (6.7, -48.0), (6.7, -38.0), (6.7, -34.0), (5.8, -30.0), (4.6, -23.4), (3.4, -21.65)]
G2 = [(1.6, -55.4), (2.6, -54.4), (3.7, -50.4), (3.7, -43.0), (3.7, -37.2), (3.6, -33.4), (2.6, -32.5)]
GC = [(1.8, -32.45), (2.8, -31.8), (2.8, -25.0), (1.8, -22.0)]
def after_house(out):
    B = P('After_House'); out.append(B); rng = random.Random(41); storey(B, G1, 4.6, S1, {2: (.5,), 4: (.6,), 5: (.5,), 7: (.4,), 8: (.6,)}, 6.55, rng, 1.6, .1, foot=lambda x, z: U(x, z)); storey(B, GC, S1, 9.6, {1: (.7,)}, 8.95, rng, 1.6, .1); storey(B, G2, S1, S2, {2: (.4,), 3: (.3,), 4: (.6,)}, 9.0, rng, 1.5, .1)
    for s in (1, -1):
        X = 'x+' if s > 0 else 'x-'; lines_on(B, side([(1.7, -62.05), (3.5, -60.9), (4.45, -56.4), (6.05, -52.2), (6.55, -48.0), (6.55, -46.0)], s), S1, every=1.5); lines_on(B, side([(6.55, -38.6), (6.55, -34.0), (5.65, -30.0), (4.45, -23.5)], s), S1, every=1.5); lines_on(B, side([(1.5, -55.25), (2.5, -54.3), (3.55, -50.4), (3.55, -43.0), (3.55, -37.4)], s), S2, every=1.4)
        for z, w in ((-46.6, 1.5), (-36.4, 1.6)): louvre(B, s, 6.72, 6.1, z, w)
        louvre(B, s, 2.82, S1+1.15, -28.4, 2.0); louvre(B, s, 3.72, S1+1.3, -46.4, 1.5)
        B.rungs(s*6.72, 4.9, S1-.1, -35.0, X, .4, .33, .11); B.rungs(s*3.72, S1+.2, S2-.1, -48.8, X, .4, .33, .11)
        for x, z, y, r, h in ((5.4, -30.6, S1, .36, .9), (4.6, -27.2, S1, .34, .85), (5.2, -46.6, S1, .36, .85), (5.2, -49.4, S1, .34, .8), (2.8, -47.2, S2, .34, .8), (2.8, -36.4, S2, .34, .8)): fungo(B, s*x, y, z, r, h)
        cowl(B, s*2.0, S2, -34.2, pi, .32, 1.8); hosereel(B, s*4.9, S1, -51.0, s*1.2, .4, .6); hosereel(B, s*2.9, S2, -38.6, s*pi/2, .38, .56); raft_flat(B, s*2.6, S2+.2, -49.0, 1.2, 2.2, .15); glasses(B, s*2.9, S2, -45.4, s*2.0); whip9(B, s*3.2, S2+.1, -48.0, 6.4)
    lines_on(B, [(-1.7, -62.05), (1.7, -62.05)], S1, every=1.2); lines_on(B, [(-1.4, -55.25), (1.4, -55.25)], S2, every=1.2)
    c = AD; r = 1.95; round_(B, 0, c, [(r+.2, S2-.02), (r+.2, S2+.12), (r, S2+.25), (r-.08, AH-.75), (2.5, AH-.14), (2.55, AH-.1), (2.55, AH), (0, AH)], 52, beads=((r+.0, S2+1.2), (2.56, AH-.05))); q = arc(2.45, 0, 2*pi, 30, c)[:-1]; lines_on(B, q+q[:1], AH, h=.95, every=1.05); director_kdp(B, 0, AH, c, pi)
    for a in (.7, -.7, 1.5, -1.5, 2.3, -2.3):
        with B.at(T(0, 0, c) @ RY(a)): B.port(0, S2+1.55, r-.06, 'z+', .15)
    with B.at(T(0, 0, c)): B.door(0, S2+.16, r-.02, 'z+', .62, 1.5)
    with B.at(T(0, 0, c) @ RY(pi)): B.rungs(0, S2+.4, AH+.05, r+.1, 'z+', .36, .33, .4)


# ---- her mainmast -------------------------------------------------------------------------------------------------------------------------------------------------------------------
def mainmast(out):
    M = P('Mainmast'); out.append(M); z = MZ; j = 21.0; y0 = 9.6
    pole(M, (0, y0, z), (0, 29.4, z), lambda y: lerp(.42, .27, (y-y0)/20)); pole(M, (0, 29.3, z), (0, 37.8, z), lambda y: lerp(.17, .06, (y-29.3)/8.5)); M.lathe([(.8, y0), (.8, y0+.12), (.5, y0+.4)], 0, 0, z, 'y', 26, 'grey'); M.rungs(0, y0+.4, 29.0, z+.42, 'z+', .36, .33, .1)
    for s in (1, -1): M.tube([(s*4.9, S1, -26.6), (s*.12, j, z-.18)], .27, 14, 'grey'); M.lathe([(.6, 0), (.6, .1), (.36, .3)], s*4.9, S1, -26.6, 'y', 20, 'grey')
    M.lathe([(.44, j-.7), (.55, j-.5), (.55, j+.4), (.4, j+.6)], 0, 0, z-.05, 'y', 20, 'grey')
    o = mirror([(.6, z-1.6), (1.5, z-1.0), (1.6, z+.4), (1.0, z+1.6)]); deck_plate(M, o, 22.8, .09, 'dark'); lines_on(M, o+o[:1], 22.8, h=.95, wires=2, every=1.0); [M.rod((q*.2, 21.6, z), (q*1.3, 22.7, z+e), .045, 5, 'grey') for q in (-1, 1) for e in (-.9, .5)]; [glasses(M, q*1.05, 22.8, z+.5, q*.8) for q in (-1, 1)]
    yard_on(M, 27.4, z, 6.0, .08); yard_on(M, 33.0, z, 3.0, .05, drops=(.45, .85)); M.lathe([(.06, 0), (.15, .1), (.15, .28), (.08, .4), (0, .42)], 0, 37.8, z, 'y', 12, 'dark'); [M.box(.22, .3, .22, q*.28, y, z, .03, 'dark') for q in (-1, 1) for y in (31.2, 35.0)]; M.tube([(0, 25.6, z-.3), (0, 28.4, z-3.4)], .055, 6, 'wood')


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


def rigging(out):
    w = P('Rigging'); out.append(w); f, m = 18.6, MZ
    for s in (1, -1):
        for a, b in (((s*4.4, 25.5, f), (s*5.2, 27.5, m)), ((s*2.0, 29.1, f), (s*2.5, 33.1, m)), ((s*5.6, 27.5, m), (s*2.2, S2+1.4, -53.6))):
            A, B = Vector(a), Vector(b); n = 12; w.tube([A+(B-A)*(i/n)-Vector((0, 4*.34*(i/n)*(1-i/n), 0)) for i in range(n+1)], .012, 4, 'rail')
            for t in (.05, .95): c = A+(B-A)*t-Vector((0, 4*.34*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.28), (.05, -.22), (.03, -.12), (.05, -.03), (.03, .05), (.05, .14), (0, .28)], ax='y', seg=8, mat='dark'); w.pop()
        for t in (.45, .6, .75, .9): w.rod((s*5.2*t, 25.4, f), (s*(1.9+1.5*t), S3+.9, 19.4), .008, 3, 'rail')


PARTS = [underwater, on_side, forecastle, barbettes, house_, bridge, tower, funnels, waist, after_house, mainmast, quarterdeck, rigging]
