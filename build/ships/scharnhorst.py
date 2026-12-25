"""Steel Currents: Naval Battles. KMS Scharnhorst as she was in the autumn of 1943, the last of her:
nine 28 cm in three triples, twelve 15 cm in four twins and four singles, fourteen 10.5 cm in seven,
sixteen 3.7 cm in eight, two triple banks of 53.3 cm tubes, seven fourfold 2 cm and ten single.

*Measured* off Alexpl's three-view drawing of her in 1943 (Wikimedia Commons, CC BY 2.5): the places of
her guns, houses, directors, masts, cranes and boats, and the heights of her decks; set against the
American navy's recognition profile of 1942 (NH 42204, with its scale). *Off photographs*: her turrets
(NH 101571, NH 97538), her tower, cap and masts (NH 97504, NH 101558, NH 71392). *Worked out*: the
fittings of her walls, two of her fourfold 2 cm. Her kit is her navy's (kriegsmarine.py) and her walls
are fitted out as the Bismarck's are (bismarck.py). Everything in metres: z from her middle, y from
her waterline. Her big searchlights are the game's own (shared/lampSeats.js), and so is her catapult's girder."""
from common import *
from hullform import FT
from scharnhorst_lines import L, STATIONS, STERN, M as FEET, F as FR
from parts import bilge_keel, rudder
from usn_cruiser import pole, yard_on
from usn_battleship import side, light_shield
from decks import Deck, lockers
from kriegsmarine import *
import random
import kriegsmarine as km
import bismarck as bk
from bismarck import fit, footband, knees, platform, shield, wall_at, arc_in, capstan

CAM = .018; K_ = Deck(L, CAM); MD, ME = K_.MD, K_.ME
def on(x, z): return MD(x, z)
bk.on = on                                                                       # her sister in kit's helpers stand on this deck here
D1, D2, D3, D4 = 7.7, 10.0, 12.45, 14.1                                             # superstructure deck, first deck, the long gallery, her bridge's roof
D5, AB, FP, TB = 16.1, 20.3, 18.05, 26.4                                             # the 3.7 cm deck round her tower's foot, the admiral's bridge, the forward stage, the foretop
FL, HR, HT = 18.2, 12.5, 13.7                                                        # her funnel's platform, the hangar's shoulder, its roof
MA, MB_ = 17.1, 20.5                                                                 # the lamps' stage and the crow's nest on her mainmast

# ---- her mountings ------------------------------------------------------------------------------------------
KINDS = km.KINDS
TT = [(61.6, 6.55), (44.5, 9.8), (-67.7, 6.3)]
S15 = [(9.55, 16.8, 0), (8.75, -35.2, pi)]; S15Y = 6.3
S1M = [(13.45, 2.75, 0), (13.45, -8.15, pi)]
S10 = [(10.2, 7.7, 0), (13.3, -2.7, 0), (10.2, -13.4, pi)]; S10C = -55.2
S37 = [(8.1, 36.0, None, .5), (4.35, 16.6, D5, pi/2), (5.02, -44.8, D1, 2.2), (2.75, -41.3, 11.0, pi)]
S2 = [(6.3, 38.9, D1, .7), (3.35, 12.4, TB+.0, 1.2), (3.9, -8.0, FL, 1.8), (8.9, -57.6, None, 2.0), (7.8, -74.1, None, 2.7)]
S4 = [(6.3, -28.7, 11.15, pi/2), (10.1, -50.6, None, 2.1)]
TUBES = (13.2, -20.9)
SEATS = [('t28c34a', 'Turret_1', 0, TT[0][1], TT[0][0], 0), ('t28c34', 'Turret_2', 0, TT[1][1], TT[1][0], 0), ('t28c34', 'Turret_3', 0, TT[2][1], TT[2][0], pi)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, a) in enumerate(S15): SEATS.append(('s15c28', f'Six_{s}{i+1}', sg*x, S15Y, z, a))
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, a) in enumerate(S1M): SEATS.append(('s15m', f'SixS_{s}{i+1}', sg*x, on(x, z)+.02, z, a))
    for i, (x, z, a) in enumerate(S10): SEATS.append(('dp105', f'Ten_{s}{i+1}', sg*x, D1+.45, z, a))
    for i, (x, z, v, a) in enumerate(S37): SEATS.append(('aa37d', f'Flak37_{s}{i+1}', sg*x, (on(x, z) if v is None else v)+.06, z, sg*a))
    for i, (x, z, v, a) in enumerate(S2): SEATS.append(('aa20', f'Flak20_{s}{i+1}', sg*x, (on(x, z) if v is None else v)+.03, z, sg*a))
    for i, (x, z, v, a) in enumerate(S4): SEATS.append(('aa20q', f'Vierling_{s}{i+1}', sg*x, (on(x, z) if v is None else v)+.06, z, sg*a))
    SEATS.append(('aa20q', f'Vierling_{s}R', sg*S15[0][0], S15Y+2.98, S15[0][1]-.1, 0)); SEATS.append(('tt3g', f'Tubes_{s}', sg*TUBES[0], on(*TUBES)+.12, TUBES[1], 0))
SEATS += [('dp105', 'Ten_C', 0, D1+.45, S10C, pi), ('aa20q', 'Vierling_F', 0, FL+.06, -11.25, pi)]

SHEET = {'main': ['t28c34a', 't28c34'], 'sec': ['s15c28', 's15m'], 'names': ['Anton', 'Bruno', 'Caesar'], 'on': {'Vierling_PR': 'sec 0', 'Vierling_SR': 'sec 2'}, 'aa': [
    ('dp105', '10.5 cm SK C/33', 105, 4.2, 6400, 'dp', (-.14, 1.396), ['Her seven 10.5 cm twins: three a side on her superstructure deck, the middle pair out at', 'her side, and one on her centreline before Caesar.'], 'dp'),
    ('aa37d', '3.7 cm SK C/30', 37, .75, 3200, 'aa37', (-.157, 1.484), ['Eight 3.7 cm twins: before her bridge, at her tower\'s foot, and four round her after house.']),
    ('aa20q', '2 cm Flakvierling 38', 20, .1, 1900, 'aa20q', (-.17, 1.571), ['Seven fourfold 2 cm: on the roofs of her forward 15 cm turrets, which carry them round, beside', 'her catapult, on her funnel, and on her quarterdeck.']),
    ('aa20', '2 cm C/38', 20, .12, 1900, 'aa1', (-.192, 1.571), ['And ten single, from her superstructure deck to her quarterdeck.'])]}
VIEWS = {'plan': ((-900, 14, -4), (0, 21, -4), 6.6), 'bow': ((92, 34, 190), (0, 8, 34), 32), 'quarter': ((-96, 40, -196), (0, 8, -34), 32), 'port': ((340, 20, 0), (0, 12, 0), 42), 'stbd': ((-340, 20, 0), (0, 12, 0), 42), 'top': ((0, 350, 0), (0, 0, .01), 41), 'bridge': ((38, 30, 66), (0, 15, 16), 36),
         'mid': ((46, 26, 8), (0, 10, -8), 50), 'mid2': ((-46, 26, -40), (0, 10, -18), 46), 'after': ((34, 28, -78), (0, 11, -44), 40), 'side': ((62, 8, 2), (12, 6, -2), 46), 'towr': ((24, 34, 40), (0, 22, 13), 36), 'towr2': ((-24, 34, -10), (0, 22, 10), 40), 'under': ((44, -18, -150), (0, -6, -92), 32), 'fcsl': ((24, 22, 120), (0, 7, 84), 42), 'bow2': ((24, 8, 154), (0, 5, 104), 36), 'stern': ((30, 16, -156), (0, 5, -104), 34)}
LAMPS = []


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=46, camber=CAM, across=12, paint=lambda z: 'wood' if z < 103 else 'deck'); H.crease = 40; out.append(H)
    underwater(out); sides(out); forecastle(out); barbettes(out); deck_one(out); bridge(out); tower_(out); funnel(out); midships(out); cranes_(out); hangar(out); mainmast(out); after_house(out)
    wells(out); waist(out); quarterdeck(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t28c34': 28, 't28c34a': 28, 's15c28': 28, 's15m': 28, 'dp105': 30})


# ---- below her waterline -------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); m = FEET
    K_.screws(K, [(4.6*m, FR(-66.5), 2.6*m, 5.1*m, FR(-93.6), 3.0*m, ((FR(-91.6), 2.5*m, 5.0*m),), 10.0)])
    Y = -6.25; K.tube([Vector((0, Y, -77.0)), Vector((0, Y, -96.4))], .25, 18, 'hull'); K.lathe([(.86, 0), (.82, 3.0), (.66, 7.0), (.46, 10.0), (0, 10.0)], 0, Y, -78.0, '-z', 26, 'hull')
    for s in (1, -1): foil(K, Vector((0, Y, -94.6)), Vector((s*2.0, L.y(L.foot(FR(-94.6)))+.7, -94.4)), 1.0, .16)
    K.tube([(0, Y, -93.7), (0, Y, -93.9), (0, Y, -95.3), (0, Y, -95.5)], .45, 18, 'hull'); R = []
    for z in [lerp(-78, -92.6, i/14) for i in range(15)]: t = (z+78)/-14.6; w = .4*max(0, 1-t)**.6+.06; h = L.y(L.foot(FR(z)))+.25; R.append([(w, Y, z), (w*1.1, h, z), (-w*1.1, h, z), (-w, Y, z)])
    K.loft(R, 'hull')
    for s in (1, -1):
        with K.at(T(s*2.5, -3.3, 0) @ RZ(s*-.1) @ T(0, 3.3, 0)):
            rudder(K, [(-8.1, -101.0), (-6.0, -100.4), (-2.6, -100.2)], [(-8.1, -104.8), (-6.0, -105.3), (-2.5, -105.4)], .78, x=0); K.lathe([(.46, -3.1), (.46, -1.5)], 0, 0, -101.9, 'y', 20, 'hull')
    bilge_keel(K, L, -34, 34, y=lambda z: -8.05+.0011*abs(z)**1.7, d=.8)


# ---- on her side ---------------------------------------------------------------------------------------------------------
def sides(out):
    F = P('Hull_Fittings'); out.append(F)
    F.tube([(0, y, L.z(L.stem((y+9.1)/FT))+.02) for y in [lerp(-8.4, 8.5, i/22) for i in range(23)]], .1, 8, 'hull'); zz = [lerp(-116.9, 116.5, i/130) for i in range(131)]
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.015), L.sheer(z)+.012, z) for z in zz], .06, 6, 'grey'); F.tube([(sg*(ME(z)-.32), MD(ME(z)-.32, z)+.05, z) for z in zz[2:-2]], 1, mat='grey', sq=(.06, .1))
        q = [(sg*(L.half(z, 2.0)+.02), 2.0, z) for z in [lerp(-60, 60, i/60) for i in range(61)]]; F.tube(q, 1, mat='grey', sq=(.13, .1))                          # the head of her belt
        q = [(sg*(L.half(z, v)+.03), v, z) for z, v in [(lerp(62, 100, i/24), 2.0+1.9*(i/24)**1.6) for i in range(25)]]; F.tube(q, 1, mat='grey', sq=(.12, .12))
        for z0, z1, n, v in ((-112, 96, 78, 4.0), (-108, -72, 13, 2.35), (64, 102, 12, 2.7)): [side_port(F, L, sg, z, L.sheer(z)-5.2+v, .165) for z in [lerp(z0, z1, i/(n-1)) for i in range(n)]]
        for z in (88, 40, 24, -46, -88):
            v = .8
            while v < L.sheer(z)-.3: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.11), v, z-.2), (sg*(x+.11), v, z+.2), (sg*(x-.02), v, z+.2)], .017, 4, 'rail'); v += .36
        for z0, z1 in ((-90, -101), (52, 41)): v = 3.1 if z0 < 0 else 3.4; q = [(sg*(L.half(z, v)+.24), v, z) for z in [lerp(z0, z1, i/6) for i in range(7)]]; F.tube(q, .13, 10, 'wood'); [F.cube(.42, .12, .16, a-sg*.13, b-.17, c, 'grey') for a, b, c in q[::3]]
        for z in range(-98, 98, 12): F.tube([(sg*(L.half(z, 4.5)-.05), 4.5, z), (sg*(L.half(z, 4.5)+.1), 4.4, z), (sg*(L.half(z, 2.9)+.1), 2.9, z)], .05, 6, 'grey')
        z0, z1 = -33.0, -40.0; z = -36.5; x, v = sg*(ME(z)+.5), 4.9; F.stairs((x, v-.05, z0), (x, v+.03, z1), .85); [F.beam((sg*(ME(e)-.3), v-.18, e), (x+sg*.44, v-.14, e), .09, .11, 'grey') for e in (z0-.5, z, z1+.5)]              # accommodation ladder, triced up
        # her anchors in their clewed hawses at the deck's edge
        z = 105.6; v = L.sheer(z)-1.35; x = L.half(z, v); a = math.atan2(L.half(z-.6, v)-L.half(z+.6, v), 1.2); b = math.atan2(L.half(z, v+.5)-L.half(z, v-.8), 1.3)
        with F.at(T(sg*(x+.14), v, z) @ RY(sg*(pi/2-a)) @ RX(b)):
            F.lathe([(.62, -.22), (.72, -.1), (.72, .04), (.56, .12), (.5, .02), (.5, -.2)], 0, .1, 0, 'z', 26, 'grey'); F.lathe([(.5, .0), (0, .0)], 0, .1, 0, 'z', 20, 'black'); F.beam((0, .1, .1), (0, -1.5, .16), .24, .22, 'dark'); F.box(1.5, .34, .3, 0, -1.55, .18, .06, 'dark')
            for q in (-1, 1): F.side([(.06, -1.5), (.34, -1.5), (.3, -.75), (.2, -.45), (.08, -.75)], .24, q*.58, mat='dark')


# ---- her forecastle ---------------------------------------------------------------------------------------------------------
def forecastle(out):
    F = P('Forecastle'); out.append(F); X, Z = 2.75, 81.2
    for sg in (1, -1):
        h, w = (sg*2.9, 105.2), (sg*X, Z+1.4); n = 30; F.cable([(lerp(h[0], w[0], i/n), on(2.8, lerp(h[1], w[1], i/n))+.14, lerp(h[1], w[1], i/n)) for i in range(n+1)]+[(sg*(X-.4), on(2.7, Z-1.5)+.3, Z-1.5), (sg*2.0, on(2, Z-2.6)+.2, Z-3.0)], .1)
        F.cable([(lerp(sg*(ME(105.6)-.25), h[0], i/3), on(3, 105.4)+.16, 105.5-.1*i) for i in range(4)], .1); F.lathe([(.62, 0), (.62, .16), (.44, .3), (.28, .3), (.28, .02), (0, .02)], sg*2.0, on(2, Z-3.3), Z-3.3, 'y', 24, 'grey'); capstan(F, sg*X, Z, 1.0)
        for z in (103.0, 99.2, 93.0): xx = lerp(h[0], w[0], (h[1]-z)/(h[1]-w[1])); F.box(.5, .32, 1.0, xx, on(2.9, z)+.18, z, .04, 'grey'); F.beam((xx, on(2.9, z)+.3, z), (xx, on(2.9, z)+.66, z-.4), .08, .08, 'dark')
        for z, x in ((96.0, 1.2), (78.6, 5.2)): F.lathe([(.14, 0), (.11, .8), (0, .82)], sg*x, on(x, z), z, 'y', 12, 'grey'); F.handwheel(.3, sg*x, on(x, z)+.92, z, ax='y', mat='dark', knob=False)
        for z, x, r, hh in ((108.6, 1.3, .3, .9), (88.4, 4.6, .45, 1.1), (83.4, 6.0, .5, 1.15), (76.2, 7.2, .4, 1.0), (54.6, 8.9, .5, 1.15), (66.6, 8.2, .4, 1.0), (72.4, 5.0, .42, 1.05), (100.6, 1.0, .3, .85), (50.2, 9.4, .4, 1.0)): mushroom(F, sg*x, on(x, z), z, r*.72, hh*.66)
        hatch(F, sg*4.8, on(4.8, 77.0), 77.0, 1.1, 1.5); hatch(F, sg*7.4, on(7.4, 62.0), 62.0, 1.1, 1.5); paravane_(F, sg*8.4, on(8.4, 58.0)+.62, 58.0, 0.0); F.locker(sg*7.0, on(7, 69.4), 69.4, 1.6, .95, .6, sg*pi/2, 'grey')
        x, z = sg*(ME(97.6)-.7), 97.6; v = on(4.4, z); F.lathe([(.2, 0), (.2, .08), (.12, .3), (.11, .9), (0, .9)], x, v, z, 'y', 14, 'grey'); F.tube([(x, v+.2, z), (x, v+2.3, z), (x+sg*.2, v+2.75, z), (x+sg*.8, v+2.95, z), (x+sg*1.35, v+2.85, z)], .08, 9, 'grey')          # the cat davit
    # her breakwater, a wedge of plate before Anton, its knees behind it; the wings of a second abreast Bruno
    q = [(9.0, 74.6), (6.0, 76.0), (3.0, 77.3), (0, 78.6)]; q = q+[(-a, b) for a, b in q[:-1][::-1]]; top = lambda a, b: on(a, b)+1.35-.03*abs(a); F.wall(q, lambda a, b: on(a, b)-.05, top, .06); F.tube([(a, top(a, b), b) for a, b in q], .055, 6, 'grey')
    for (a, b), (c, d) in zip(q, q[1:]):
        for t in (.14, .38, .62, .86): x, z = lerp(a, c, t), lerp(b, d, t); F.push(T(x, on(x, z), z-.05)); F.side([(0, 0), (0, 1.0), (-.12, 1.0), (-.95, .06), (-.95, 0)], .05, 0, mat='grey'); F.pop()
    for sg in (1, -1):
        q = [(sg*12.9, 35.6), (sg*6.2, 41.0)]; F.wall(q if sg > 0 else q[::-1], lambda a, b: on(a, b)-.05, lambda a, b: on(a, b)+1.25, .06); F.tube([(a, on(a, b)+1.25, b) for a, b in q], .05, 6, 'grey')
        for t in [(i+.5)/7 for i in range(7)]: x, z = lerp(12.9, 6.2, t), lerp(35.6, 41.0, t); F.push(T(sg*x, on(x, z), z) @ RY(sg*.68)); F.side([(-.04, 0), (-.04, 1.0), (-.14, 1.0), (-.8, .06), (-.8, 0)], .05, 0, mat='grey'); F.pop()
        x, z = 11.6, 36.7; F.stairs((sg*x, on(x, z), z-1.7), (sg*x, on(x, z)+1.2, z-.1), .7) if False else None
    for x, z, w, l in ((0, 87.2, 1.5, 1.8), (0, 84.0, 1.5, 1.8), (0, 73.0, 1.1, 1.6)): F.loft([[(-w*.5, on(0, z)+.02, z-l*.5), (w*.5, on(0, z)+.02, z-l*.5), (w*.5, on(0, z)+.62, z-l*.5), (-w*.5, on(0, z)+.62, z-l*.5)], [(-w*.5, on(0, z)+.02, z+l*.3), (w*.5, on(0, z)+.02, z+l*.3), (w*.5, on(0, z)+.5, z+l*.3), (-w*.5, on(0, z)+.5, z+l*.3)], [(-.06, on(0, z)+.02, z+l*.9), (.06, on(0, z)+.02, z+l*.9), (.06, on(0, z)+.1, z+l*.9), (-.06, on(0, z)+.1, z+l*.9)]], 'grey'); [F.beam((e*w*.5, on(0, z)+.63, z-l*.48), (e*w*.5, on(0, z)+.51, z+l*.28), .05, .05, 'dark') for e in (-.8, -.4, 0, .4, .8)]
    F.lathe([(.5, -.4), (.57, -.25), (.57, .25), (.5, .4), (.36, .3), (.36, -.3), (.5, -.4)], 0, on(0, 115.6)+.4, 115.9, 'z', 24, 'grey'); a, b = 114.6, on(0, 114.6); F.tube([(0, b, a), (0, b+5.0, a+.2)], .05, 8, 'grey'); [F.rod((q*.45, b, a-.8), (0, b+2.2, a+.08), .025, 5, 'grey') for q in (-1, 1)]; F.lathe([(.08, 0), (.08, .08), (0, .12)], 0, b+5.0, a+.2, 'y', 10, 'grey')
    K_.lines(F, FR(45), FR(115.4), 1.8); K_.gear(F, [FR(z) for z in (111, 100, 86, 70, 52)], [FR(z) for z in (107.6, 89, 67, 48)])


# ---- the rings under her turrets ---------------------------------------------------------------------------------------------
def barbettes(out):
    A = P('Barbettes'); out.append(A)
    for i, (z, y1) in enumerate(TT):
        K_.barbette(A, FR(z), y1-.3, 5.0, 5.05); fd = 1 if z > 0 else -1
        with A.at(T(0, 0, z) @ RY(0 if fd > 0 else pi)):
            if i == 1:
                for s in (1, -1):
                    for a in (.42, .78, 1.1): trunk(A, 5.0, 5.6, 9.0, s*a)
                    for a in (.2, 1.35): A.push(RY(s*a)); A.port(0, 7.0, 5.0, 'z+', .17); A.pop()
                    A.push(RY(s*1.5)); A.rungs(0, 5.8, 9.3, 5.0, 'z+', .42, .33, .11); A.pop()
                A.ring(5.04, .03, 0, 7.6, 0, 'y', 64, 4, 'grey')
        A.lathe([(5.11, on(5.1, z)-.3), (5.11, on(5.1, z)+.3), (5.07, on(5.1, z)+.3)], 0, 0, z, 'y', 64, 'dark')
        [ready_box(A, s*4.4, on(4.4, z+fd*6.7), z+fd*6.7, 1.3, .8, .6, 0) for s in (1, -1)]


# ---- her superstructure deck, her 10.5 cm stands, the walls under them ------------------------------------------------------------
A1 = arc_in(S15[0][0], S15[0][1], 4.0, 197, 325, 12)                                  # round the inboard side of each 15 cm twin
A2 = arc_in(S15[1][0], S15[1][1], 4.05, 212, 352, 12)
def round_(c, r, a, b, n=10): return arc_in(c[0], c[1], r, a, b, n)
W0 = [(1.9, -58.6), (6.65, -50.6), (6.65, -42.4), (5.8, -39.5)]
D1O = W0+A2+[(6.3, -30.9), (6.6, -17.0)]+round_(S10[2][:2], 2.95, 232, 128, 12)[::1]
D1O = W0+A2+[(6.9, -30.9), (6.9, -17.0)]+round_(S10[2][:2], 2.95, 200, 28, 16)[0:0]                                        # (the stands are laid on it below)
D1O = W0+A2+[(6.9, -30.9), (6.9, -16.4), (9.9, -11.2), (9.9, 5.6), (8.4, 9.4), (8.4, 12.2), (7.9, 13.2)]+A1+[(6.35, 21.4), (6.35, 34.6), (6.6, 37.4), (7.3, 39.0), (6.5, 40.6), (4.6, 41.6)]
H1O = [(x*.985-.02, z+(.12 if z < -50 else 0)) for x, z in D1O]


def deck_one(out):
    A = P('Superstructure_Deck'); out.append(A); H = mirror(H1O); A.prism(H, lambda x, z: on(x, z)-.06, D1-.06, 'grey', bottom=False, top=False); A.tube([(x*1.002, on(x, z)+.05, z) for x, z in H], .05, 5, 'dark', closed=True); footband(A, H, on); deck_plate(A, mirror(D1O), D1, .1, 'wood')
    w = lambda z0, z1: next(i for i in range(len(H1O)-1) if abs(H1O[i][1]-z0) < .2 and abs(H1O[i+1][1]-z1) < .2)
    a, b, c, d, e, f = 0, w(-50.5, -42.4), w(-30.9, -16.4), w(-11.2, 5.6), w(9.4, 12.2), w(21.4, 34.6)
    fit(A, H1O, on, D1-.1, [(a, .15, 's'), (a, .3, 's'), (a, .5, 'd'), (a, .7, 's'), (a, .86, 'g'), (b, .12, 's'), (b, .3, 's'), (b, .5, 'd'), (b, .7, 's'), (b, .88, 'w'), (c, .06, 's'), (c, .16, 'g'), (c, .24, 'g'), (c, .36, 'd'), (c, .48, 's'), (c, .58, 'G'), (c, .72, 's'), (c, .82, 'd'), (c, .93, 's'),
        (d, .08, 's'), (d, .18, 'g'), (d, .28, 'd'), (d, .4, 's'), (d, .5, 'b'), (d, .62, 's'), (d, .72, 'g'), (d, .82, 'd'), (d, .92, 's'), (e, .5, 's'), (f, .06, 's'), (f, .15, 's'), (f, .24, 'g'), (f, .33, 'g'), (f, .44, 'd'), (f, .54, 's'), (f, .63, 's'), (f, .72, 'b'), (f, .82, 's'), (f, .92, 'w')])
    for sg in (1, -1):
        # the forward and after stands: a round deck on a drum that goes down to her upper deck
        for i in (0, 2):
            x, z, _ = S10[i]; A.lathe([(2.3, on(x, z)-.1), (2.3, D1-1.0), (2.8, D1-.2), (2.8, D1-.06)], sg*x, 0, z, 'y', 44, 'grey'); o = ring_of(sg*x, z, 2.95, n=44); deck_plate(A, o, D1+.004, .1, 'wood'); [(A.push(T(sg*x, 0, z) @ RY(sg*t)), A.port(0, on(x, z)+1.4, 2.3, 'z+', .15), A.pop()) for t in (.7, 1.6, 2.4)]
            r = [(sg*x+2.86*math.sin(t), z+2.86*math.cos(t)) for t in [sg*lerp(-.15 if i == 0 else .35, 2.75 if i == 0 else 3.3, k/14) for k in range(15)]]; lines_on(A, r, D1, h=.95, every=1.2)
            for t in [2*pi*k/12 for k in range(12)]: px, pz = sg*x+2.33*math.sin(t), z+2.33*math.cos(t); bracket(A, (px, pz), (sg*x+2.85*math.sin(t), z+2.85*math.cos(t)), D1-.1, .8, .05)
        # the middle stand, square, run out over her side on a box and knees
        x, z, _ = S10[1]; o = side([(9.8, -6.6), (11.3, -6.3), (12.4, -5.85), (15.2, -5.45), (16.2, -3.7), (16.2, -1.7), (15.2, .05), (12.4, .45), (11.3, .9), (9.8, 1.2)], sg); deck_plate(A, o, D1+.004, .1, 'wood'); h = side([(9.7, -5.1), (14.6, -4.7), (14.6, -.7), (9.7, -.3)], sg); A.prism(h, lambda a, b: on(a, b)-.05, D1-.06, 'grey', bottom=False, top=False); footband(A, h, on)
        for e in (-4.3, -2.7, -1.1): bracket(A, (sg*14.6, e), (sg*16.05, e), D1-.1, 1.5, .06)
        A.port(sg*14.6, 6.75, -3.6, 'x+' if sg > 0 else 'x-', .17); A.port(sg*14.6, 6.75, -1.8, 'x+' if sg > 0 else 'x-', .17); lines_on(A, side([(12.4, -5.77), (15.15, -5.38), (16.12, -3.7), (16.12, -1.7), (15.15, -.02), (12.4, .37)], sg), D1, every=1.2)
        for (x, z, _) in S10: A.lathe([(1.62, -.02), (1.62, .28), (1.5, .36), (1.5, .45), (0, .45)], sg*x, D1, z, 'y', 40, 'grey'); A.bolts(24, 1.56, sg*x, D1+.36, z, r=.025)
        A.lathe([(.95, -.02), (.95, .06), (0, .06)], sg*S37[2][0], D1, S37[2][1], 'y', 32, 'grey'); A.lathe([(.55, -.02), (.55, .03), (0, .03)], sg*S2[0][0], D1, S2[0][1], 'y', 28, 'grey')
        for x, z0, z1 in ((7.6, -33.4+3.6, -27.0), (9.1, 14.4-2.6, 9.2)): pass
        A.stairs((sg*7.7, on(7.7, -29.6), -29.6), (sg*7.7, D1, -27.4), .72); deck_plate(A, side([(6.6, -27.45), (8.15, -27.45), (8.15, -26.3), (6.6, -26.3)], sg), D1-.003, .09); lines_on(A, [(sg*8.05, -27.3), (sg*8.05, -26.4), (sg*6.9, -26.4)], D1, every=1.0)
        A.stairs((sg*7.15, on(7.1, 25.0), 25.0), (sg*7.15, D1, 27.2), .72); deck_plate(A, side([(6.2, 27.15), (7.6, 27.15), (7.6, 28.3), (6.2, 28.3)], sg), D1-.003, .09); lines_on(A, [(sg*7.5, 27.3), (sg*7.5, 28.2), (sg*6.4, 28.2)], D1, every=1.0)
        for x, z, r, hh in ((7.6, 1.4, .36, .95), (7.4, -9.6, .4, 1.0), (5.2, -19.0, .36, .9), (5.4, -24.6, .4, 1.0), (4.6, -49.4, .36, .95), (3.0, -56.6, .32, .85), (5.2, 37.0, .4, 1.0), (7.2, 11.2, .3, .85)): mushroom(A, sg*x, D1, z, r*.8, hh)
        for x, z, a in ((7.6, 4.8, 0), (8.6, -6.6, sg*pi/2), (7.9, -16.0, 0), (3.6, -52.4, 0), (5.6, -47.4, sg*pi/2), (5.5, 33.4, sg*pi/2)): ready_box(A, sg*x, D1, z, 1.1, .9, .52, a)
        for x, z, yw in ((5.6, -14.4, 2.2), (7.4, 9.8, .5), (5.5, -40.6, 1.6), (5.4, 35.6, .4)): cowl(A, sg*x, D1, z, sg*yw, .28, 1.55)
        for x, z in ((6.0, -21.4), (4.9, 38.0)): hosereel(A, sg*x, D1, z, sg*pi/2, .36, .56)
        hatch(A, sg*4.0, D1, -47.0, .95, 1.2); hatch(A, sg*3.9, D1, 38.6, .95, 1.2)
    A.lathe([(1.62, -.02), (1.62, .28), (1.5, .36), (1.5, .45), (0, .45)], 0, D1, S10C, 'y', 40, 'grey'); A.bolts(24, 1.56, 0, D1+.36, S10C, r=.025)
    holes = [(s*x, z, r) for s in (1, -1) for x, z, r in ((7.7, -26.9, 1.5), (7.15, 27.7, 1.5), *((a, b, 3.2) for a, b, _ in S10), (9.9, -2.7, 4.4))]+[(0, TT[1][0], 5.4)]
    rails(A, [(x*.985, z) for x, z in outset(mirror(D1O), -.12, True)], D1, holes=holes, every=1.8)


# ---- her bridge: the long house from Bruno to her tower ---------------------------------------------------------------------------
BO = [(5.05, 8.8), (5.05, 21.2), (5.9, 22.0), (5.9, 29.7), (2.35, 34.9), (0, 34.95)]
CT = [(2.7, 22.2), (3.25, 23.6), (3.25, 28.2), (2.55, 31.6), (2.45, 33.2), (0, 33.8)]


def bridge(out):
    B = P('Bridge'); out.append(B); B.crease = 24; o = mirror(BO); B.prism(o, D1-.01, D4-.06, 'grey', bottom=False, top=False); B.tube([(x*1.003, D1+.05, z) for x, z in o], .045, 5, 'dark', closed=True); footband(B, o, D1); [B.tube([(x*1.003, v, z) for x, z in o], .028, 4, 'grey', closed=True) for v in (D2, D3)]
    fit(B, BO, D1, D2-.05, [(0, .06, 'd'), (0, .22, 's'), (0, .4, 'g'), (0, .52, 'g'), (0, .7, 's'), (0, .86, 'd'), (2, .1, 's'), (2, .24, 's'), (2, .42, 'd'), (2, .6, 's'), (2, .78, 's'), (3, .16, 's'), (3, .3, 's'), (3, .5, 'd'), (3, .68, 's'), (3, .84, 's')])
    fit(B, BO, D2-.2, D3-.1, [(0, .2, 's'), (0, .34, 'g'), (0, .44, 'g'), (0, .6, 's'), (0, .8, 's'), (2, .12, 's'), (2, .3, 'G'), (2, .52, 'G'), (2, .7, 's'), (2, .86, 's'), (3, .14, 's'), (3, .28, 's'), (3, .5, 'g'), (3, .64, 'g'), (3, .84, 's')])
    for v, i, ts in ((D3+.75, 3, (.2, .36, .64, .8)),):
        for t in ts: [B.port(*(lambda m: (m[0], v, m[1], m[2]))((sg*wallspot(BO[i], BO[i+1], t)[0], wallspot(BO[i], BO[i+1], t)[1], sg*wallspot(BO[i], BO[i+1], t)[2])), .16) for sg in (1, -1)]
    # the long gallery at her sides, its screen of plate, the box of her side lights forward on it
    G = [(5.0, 6.4), (7.35, 6.4), (7.6, 6.8), (7.6, 24.0), (7.3, 24.4), (5.85, 24.4)]; Gi = [(5.0, 6.5), (5.0, 21.2)]
    for sg in (1, -1):
        g = side(G+[(5.85, 22.0), (5.0, 21.2)], sg); deck_plate(B, g, D3, .1); s = side(G[1:-1], sg); shield(B, s, D3-.2, D3+1.25, every=1.2); windscreen(B, side([(7.6, 18.6), (7.6, 24.0), (7.3, 24.4)], sg), D3+1.25, .16, .26)
        for z in (7.4, 9.4, 11.4, 13.4, 18.9, 20.6, 23.2): bracket(B, (sg*5.0 if z < 21 else sg*5.9, z), (sg*7.5, z), D3-.1, 1.2, .06)
        for z in (15.2, 17.1): bracket(B, (sg*5.05, z), (sg*7.5, z), D3-.1, .55, .06)
        for z, a in ((21.4, 1.4), (23.2, 1.0)): B.lathe([(.42, 0), (.42, .06), (.24, .12), (.2, .8), (.3, .86), (0, .88)], sg*6.75, D3, z, 'y', 20, 'grey'); target_post(B, sg*6.75, D3+.2, z, sg*a)
        B.box(1.5, .62, .7, sg*7.2, D3+.5, 19.7, .04, 'dark') if False else None; B.push(T(sg*7.66, D3+.8, 21.0) @ RY(sg*pi/2)); B.box(1.1, .5, .3, 0, 0, .1, .03, 'dark'); B.cube(.3, .24, .02, .3, 0, .26, 'glass'); B.pop()
        for z, f in ((8.0, 0), (10.2, 1), (12.6, 0), (15.0, 1), (17.4, 0)): (B.locker(sg*5.45, D3, z, 1.1, .85, .5, sg*pi/2, 'grey') if f else lookout(B, sg*6.8, D3, z, sg*pi/2))
        signal12(B, sg*6.9, D3, 18.6, sg*pi/2, 1.3); flagbag(B, sg*6.7, D3, 9.2, 1.4); voicepipes(B, sg*7.2, D3, 22.4, sg*-pi/2, 3); duckboard(B, sg*6.6, D3, 20.2, .9, 1.8); stand_box(B, sg*7.15, D3, 14.0, sg*-pi/2, 1); speaker(B, sg*6.2, D3+1.2, 23.9, sg*.8)
        B.stairs((sg*6.5, D1, 27.8-4.2), (sg*6.5, D2+.1, 25.4), .62) if False else B.rungs(sg*5.9, D1+.3, D3-.2, 24.9, 'x+' if sg > 0 else 'x-', .42, .33, .12)
        # the wing of her bridge, a narrow gangway right out to her side on two pierced webs
        z0, z1 = 27.2, 28.6; o_ = side([(5.8, z0), (12.1, z0), (12.4, z0+.3), (12.4, z1-.3), (12.1, z1), (5.8, z1)], sg); v = D4-.9; deck_plate(B, o_, v, .1); shield(B, side([(5.9, z0+.06), (12.05, z0+.06), (12.33, z0+.33), (12.33, z1-.33), (12.05, z1-.06), (5.9, z1-.06)], sg), v-.1, v+1.15, every=1.1)
        for z in (z0+.2, z1-.2):
            c = [(5.9, v-.1), (12.2, v-.1), (12.2, v-.26), (10.6, v-.4), (8.9, v-.72), (7.5, v-1.3), (6.8, v-2.0), (5.9, v-2.2)]; q = [(sg*a, b) for a, b in c]; hs = [[(sg*a+k*math.cos(t), b+k*math.sin(t)) for t in [2*pi*i/12 for i in range(12)]] for a, b, k in ((6.4, v-1.6, .18), (6.7, v-.85, .26), (7.7, v-.6, .22), (8.7, v-.46, .15))]; B.plate(q[::-1] if sg > 0 else q, .04, holes=hs, m=T(0, 0, z), c=0, mat='grey'); B.tube([(sg*a, b, z) for a, b in c[2:]], 1, mat='grey', sq=(.03, .18))
        for a, b in ((6.8, 1.5), (8.0, .9), (9.4, .56), (11.0, .34)): B.beam((sg*a, v-.16, z0+.2), (sg*a, v-.16, z1-.2), .07, .12, 'grey')
        target_post(B, sg*11.7, v, 27.9, sg*pi/2); pelorus(B, sg*10.2, v, 27.9); duckboard(B, sg*10.9, v, 27.9, 1.6, .8); B.push(T(sg*12.42, v+.5, 27.9) @ RY(sg*pi/2)); B.box(.5, .4, .24, 0, 0, .1, .03, 'dark'); B.cube(.3, .26, .02, 0, 0, .23, 'glass'); B.pop(); windscreen(B, side([(12.05, z0+.06), (12.33, z0+.33), (12.33, z1-.33), (12.05, z1-.06), (6.4, z1-.06)], sg), v+1.15, .14, .22, .8)
        for z in (z0+.35,): B.stairs((sg*5.35, v, 26.9), (sg*5.35, D4+.02, 25.3), .5) if False else None
    # the roof of the house: her open bridge, its screen with a deflector right round, the long conning tower in the middle of it
    R = [(5.9, 18.9), (6.15, 22.1), (6.15, 29.9), (2.45, 35.2), (0, 35.3)]; deck_plate(B, mirror([(5.0, 18.6)]+R[1:]), D4, .11); f = R[1:]; f = f+[(-a, b) for a, b in f[:-1][::-1]]; shield(B, f, D4-.12, D4+1.2, every=1.25); q = [(a, b) for a, b in f if b > 23]; windscreen(B, q, D4+1.2, .18, .3)
    r = lambda k, v: [(x*k, v, 27.6+(z-27.6)*k) for x, z in mirror(CT)]; B.loft([r(1, D4), r(.985, D4+1.35), r(.86, D4+1.5), r(.5, D4+1.56)], 'grey'); B.tube(r(.99, D4+1.33), .04, 5, 'grey', closed=True); B.tube(r(1.005, D4+.06), .05, 5, 'dark', closed=True); rr = lambda k, v: [(x*k, v, 27.0+(z-27.0)*k) for x, z in mirror([(1.6, 23.0), (2.1, 24.2), (2.1, 28.4), (1.4, 30.4), (0, 30.8)])]; B.loft([rr(1, D4+1.4), rr(.98, D4+1.95), rr(.8, D4+2.05)], 'grey'); B.tube(rr(.985, D4+1.94), .03, 5, 'grey', closed=True)
    for i, ts in ((1, (.2, .5, .8)), (2, (.3, .75)), (4, (.3, .75))):
        for t in ts:
            for sg in (1, -1):
                with B.at(wall_at(B, D4+.95, CT, i, t, sg)): B.box(.66, .2, .15, 0, 0, .02, .03, 'grey'); B.cube(.52, .09, .03, 0, 0, .095, 'black'); B.cube(.76, .05, .2, 0, .15, .06, 'grey')
    for x, z in ((.9, 31.6), (-.9, 31.6), (1.7, 28.8), (-1.7, 28.8)): B.lathe([(.32, -.12), (.32, .04), (.22, .08), (.18, .4), (.25, .46), (.25, .7), (.18, .78), (0, .8)], x, D4+(1.52 if z > 30 else 2.0), z, 'y', 18, 'grey'); B.cube(.28, .14, .04, x, D4+(2.1 if z > 30 else 2.58), z+.24, 'glass')
    B.lathe([(1.75, 0), (1.62, .12), (1.62, .5), (0, .5)], 0, D4+1.45, 23.7, 'y', 44, 'grey'); cupola(B, 0, D4+1.5, 23.7, 3.95, True)                                             # the forward main battery director
    for sg in (1, -1):
        for x, z, a in ((5.3, 23.6, 1.3), (5.3, 26.2, 1.4), (5.2, 29.4, .8), (3.0, 33.2, .5)): target_post(B, sg*x, D4, z, sg*a)
        lookout(B, sg*4.2, D4, 31.4, sg*.7); lookout(B, sg*1.5, D4, 34.4, sg*.2); voicepipes(B, sg*2.1, D4, 34.7, pi-sg*.3, 3); stand_box(B, sg*3.8, D4, 32.5, pi-sg*.9, 0); stand_box(B, sg*.7, D4, 34.9, pi, 1); duckboard(B, sg*4.7, D4, 28.0, .9, 2.4); duckboard(B, sg*1.6, D4, 34.0, 1.6, .7); B.locker(sg*5.5, D4, 21.6, 1.1, .8, .45, sg*pi/2, 'grey'); signal12(B, sg*5.4, D4, 24.9, sg*pi/2, 1.3); phone(B, sg*5.95, D4+.6, 27.0, sg*-pi/2); mushroom(B, sg*4.4, D4, 19.9, .26, .8); lines_on(B, [(sg*5.9, 22.1), (sg*5.0, 18.8)], D4, every=1.2)
    pelorus(B, 0, D4, 34.6); B.rungs(0, D1+.4, D4-.3, 34.95, 'z+', .42, .33, .12)


# ---- her tower ---------------------------------------------------------------------------------------------------------------------
TS = [(2.35, 9.9), (2.95, 10.6), (2.95, 14.7), (2.2, 16.1), (.9, 16.6), (0, 16.65)]
PA = [(2.0, 5.3), (4.6, 5.3), (5.6, 6.0), (5.6, 13.0), (4.4, 13.8), (3.0, 14.1)]
AH = [(3.0, 13.4), (3.65, 13.8), (3.65, 15.4), (2.6, 17.1), (0, 17.55)]
PF = [(2.6, 15.6), (2.6, 18.6), (2.1, 20.2), (1.1, 20.85), (0, 20.95)]
PT = [(3.5, 8.4), (4.3, 9.0), (4.45, 11.0), (4.3, 14.4), (3.4, 16.4), (1.9, 17.5), (0, 17.75)]


def tower_(out):
    B = P('Tower'); out.append(B); B.crease = 24; X = lambda s: 'x+' if s > 0 else 'x-'; rng = random.Random(43); L_ = lambda v, k=1.0: [(x*k, v, 13.0+(z-13.0)*k) for x, z in mirror(TS)]; TA = [(.05, 9.9)]+TS
    # the house at her foot, a 3.7 cm pair on its roof either side
    h = [(4.7, 9.0), (5.0, 9.3), (5.0, 17.6), (4.2, 18.1), (0, 18.1)]; B.prism(mirror(h), D4-1.7, D5-.1, 'grey', bottom=False, top=False); fit(B, h, D3, D5-.3, [(1, .08, 's'), (1, .22, 'd'), (1, .36, 's'), (1, .5, 'g'), (1, .62, 'g'), (1, .78, 'd'), (1, .92, 's'), (3, .3, 's'), (3, .6, 's')]); B.tube([(x*1.003, 14.3, z) for x, z in mirror(h)], .026, 4, 'grey', closed=True)
    o5 = [(4.7, 8.8), (5.9, 9.2), (5.9, 18.0), (5.3, 18.5), (0, 18.5)]; deck_plate(B, mirror(o5), D5, .11)
    for sg in (1, -1):
        s = side([(5.85, 13.2), (5.85, 18.0), (5.3, 18.45), (2.8, 18.45)], sg); shield(B, s, D5-.12, D5+1.05, every=1.1); lines_on(B, [(sg*5.8, 13.0), (sg*5.8, 9.3), (sg*4.7, 8.9), (sg*2.0, 8.9)], D5, every=1.3); B.lathe([(.95, -.02), (.95, .06), (0, .06)], sg*S37[1][0], D5, S37[1][1], 'y', 32, 'grey'); ready_box(B, sg*3.6, D5, 18.0, .9, .75, .42, 0); ready_box(B, sg*5.4, D5, 12.6, .9, .75, .42, sg*pi/2); B.locker(sg*3.5, D5, 9.7, 1.1, .8, .45, 0, 'grey')
        for z in (10.4, 12.6, 14.8, 17.0): bracket(B, (sg*5.0, z), (sg*5.85, z), D5-.1, .7, .05)
        B.stairs((sg*5.45, D3, 11.6), (sg*5.45, D5-.02, 9.5), .52) if False else B.rungs(sg*5.0, D3+.2, D5-.1, 10.0, X(sg), .42, .33, .12); mushroom(B, sg*3.9, D5, 11.0, .24, .7)
    # the shaft, plated flat
    B.loft([L_(D4-.2), L_(D5), L_(AB), L_(AB+2.4, .985), L_(TB, .97)], 'grey'); [B.tube(L_(v, 1.002 if v < 22 else .987), .024, 4, 'grey', closed=True) for v in (17.4, 19.2, 23.2, 24.6)]
    fit(B, TA, D5, AB-.2, [(0, .35, 'd'), (2, .12, 's'), (2, .4, 'd'), (2, .7, 's'), (2, .9, 'r'), (3, .5, 's'), (4, .5, 'p')]); fit(B, TA, AB+2.4, TB-.35, [(0, .4, 's'), (2, .2, 's'), (2, .55, 'g'), (2, .85, 's'), (3, .5, 's')]) if False else [B.port(sg*2.92, 24.0, z, X(sg), .16) for sg in (1, -1) for z in (11.4, 13.6)]
    # her admiral's bridge: a windowed house at the front, the long gallery aft of it at either side
    P_ = PA+[(-x, z) for x, z in PA[::-1]]; deck_plate(B, P_, AB, .11)
    for sg in (1, -1):
        s = side(PA[1:], sg); shield(B, s, AB-.35, AB+1.2, every=1.0); windscreen(B, side([(5.6, 9.0), (5.6, 13.0), (4.4, 13.8)], sg), AB+1.2, .16, .26); lines_on(B, [(sg*4.5, 5.4), (sg*2.0, 5.4)], AB, every=1.1)
        for z in (7.0, 8.8): bracket(B, (sg*2.2, z+1.2 if z < 8 else z+1.2), (sg*5.4, z), AB-.12, 1.3, .06)
        for z in (10.8, 12.6): bracket(B, (sg*2.8, z), (sg*5.5, z), AB-.12, 1.3, .06)
        B.tube([(sg*4.4, D5, 10.0), (sg*5.2, AB-.2, 7.2)], .09, 9, 'grey'); B.tube([(sg*4.4, D5, 12.4), (sg*5.3, AB-.2, 12.2)], .09, 9, 'grey')
        B.lathe([(.3, 0), (.3, .06), (.16, .12), (.14, .95), (.3, 1.0), (.3, 1.1), (0, 1.1)], sg*4.5, AB, 9.6, 'y', 20, 'grey'); B.push(T(sg*4.5, AB+1.36, 9.6) @ RY(sg*pi/2)); B.box(.5, .42, .5, 0, 0, 0, .05, 'grey'); B.lathe([(0, -1.5), (.19, -1.5), (.19, -1.3), (.15, -1.26), (.15, 1.26), (.19, 1.3), (.19, 1.5), (0, 1.5)], ax='x', seg=18, mat='smooth'); [B.cube(.13, .15, .02, e, 0, .195, 'glass') for e in (-1.4, 1.4)]; B.pop()          # its 3 m rangefinder
        for x, z, a in ((4.9, 12.4, 1.1), (4.9, 7.0, 2.2), (3.2, 5.9, 2.8)): target_post(B, sg*x, AB, z, sg*a)
        voicepipes(B, sg*5.3, AB, 11.4, sg*-pi/2, 3); signal12(B, sg*4.0, AB, 6.6, sg*2.0, 1.25); duckboard(B, sg*4.6, AB, 11.4, 1.0, 1.6); lookout(B, sg*3.9, AB, 13.2, sg*.7); phone(B, sg*2.97, AB+1.4, 12.2, sg*pi/2); speaker(B, sg*3.1, AB+1.9, 10.2, sg*pi/2); B.locker(sg*3.35, AB, 8.0, 1.0, .8, .45, 0, 'grey')
        B.push(wall_at(B, AB+.12, TS, 1, .3, sg)); B.door(0, 0, 0, 'z+', .66, 1.6); B.pop()
    W0_, W1 = AB-.75, AB+2.45; H_ = AH; B.prism(mirror(H_), W0_, W1, 'grey', top=False); deck_plate(B, mirror([(3.0, 13.2), (3.8, 13.6), (3.8, 15.5), (2.72, 17.28), (0, 17.75)]), W1+.05, .1); [B.tube([(x*1.003, v, z+.01) for x, z in mirror(H_)], .03, 5, 'grey', closed=True) for v in (W0_, AB+.95)]; B.loft([[(x*k, v, 15.0+(z-15.0)*k) for x, z in mirror(H_)] for v, k in ((W0_-.5, .72), (W0_, .97))], 'grey')
    for i, n in ((1, 2), (2, 3), (3, 3)):
        for k in range(n):
            for sg in (1, -1):
                t = (k+.5)/n if i != 3 else 1-(k+.5)/n*.97; m = wall_at(B, AB+1.58, H_, i, t, sg)
                with B.at(m): B.box(.6, .8, .05, 0, 0, .01, .02, 'grey'); B.cube(.45, .63, .03, 0, 0, .03, 'glass'); B.cube(.68, .04, .16, 0, .44, .08, 'grey'); B.cube(.45, .03, .03, 0, .0, .05, 'grey') if k % 2 else B.lathe([(.16, .046), (.14, .062), (0, .062)], 0, .04, 0, 'z', 16, 'glass')
    for sg in (1, -1): lines_on(B, [(sg*3.7, 13.7), (sg*3.7, 15.4), (sg*2.65, 17.15), (sg*.3, 17.6)], W1+.05, h=.8, wires=2, every=1.0); mushroom(B, sg*3.2, W1+.05, 14.4, .2, .5)
    for v, k in ((W1+.5, 1.08),):
        q = [(x*k, 15.0+(z-15.0)*k) for x, z in ((3.55, 14.6), (3.6, 15.5), (2.6, 17.2), (0, 17.6))]; q = q+[(-a, b) for a, b in q[:-1][::-1]]; i_ = [(x*.8, 15.0+(z-15.0)*.82) for x, z in q]; n = len(q)
        for d, fl in ((0, 0), (.035, 1)): B.add([(x, v-d, z) for x, z in q]+[(x, v+.12-d, z) for x, z in i_], [((n+i, n+i+1, i+1, i) if fl else (i, i+1, n+i+1, n+i)) for i in range(n-1)], 'grey')
        B.tube([(x, v-.015, z) for x, z in q], .03, 5, 'grey')
        for a, b in zip(q, i_): B.rod((a[0], v, a[1]), (b[0]*.9, W1+.05, b[1]-.1), .025, 5, 'grey')
    # the forward stage under it: a 6 m rangefinder's low hood on a narrow platform, propped off the roof of her bridge
    PQ = [(2.6, 15.2)]+PF[1:]; platform(B, PQ, FP, 1.05, 16.0)
    for sg in (1, -1): B.tube([(sg*1.5, D4+2.0, 20.4-1.8), (sg*1.3, FP-.2, 20.2)], .1, 9, 'grey'); B.tube([(sg*1.5, D4+2.0, 18.6), (sg*2.0, FP-.2, 17.0)], .07, 8, 'grey'); bracket(B, (sg*1.6, 16.2), (sg*1.6, 19.4), FP-.12, 1.4, .06); target_post(B, sg*2.0, FP, 17.6, sg*.9)
    B.lathe([(1.0, 0), (1.0, .1), (.85, .16), (.85, .5), (1.0, .6), (1.0, 1.5), (.85, 1.66), (0, 1.72)], 0, FP, 19.1, 'y', 32, 'grey'); [B.lathe([(.26, 0), (.26, .9), (.3, .94), (.3, 1.2), (0, 1.22)], q*.7, FP+1.1, 19.2, 'x' if q > 0 else '-x', 18, 'grey') for q in (-1, 1)]; B.cube(.6, .3, .04, 0, FP+1.15, 20.1, 'glass')
    # a small stage at the front of the shaft for her great lamp, her wind gauges' yards
    o = [(1.5, 16.0), (1.7, 17.4), (1.2, 18.8), (0, 19.2)]; v = 23.3; deck_plate(B, mirror(o), v, .1); lines_on(B, [(x*.97, z) for x, z in o]+[(-x*.97, z) for x, z in o[:-1][::-1]], v, h=1.0, every=1.0); LAMPS.append((0, v+.02, 18.0, 0)); [bracket(B, (sg*.9, 16.4), (sg*.9, 18.6), v-.1, 1.4, .06) for sg in (1, -1)]
    # the foretop, screened right round, her main rangefinder over it
    platform(B, PT, TB, 1.25, 12.0)
    for sg in (1, -1):
        for z in (10.6, 12.4, 14.2): bracket(B, (sg*2.85, z), (sg*4.2, z), TB-.12, 1.1, .06)
        bracket(B, (sg*1.4, 10.0), (sg*1.4, 8.7), TB-.12, .9, .06); bracket(B, (sg*1.0, 16.4), (sg*1.0, 17.4), TB-.12, .8, .06); B.lathe([(.55, -.02), (.55, .03), (0, .03)], sg*S2[1][0], TB, S2[1][1], 'y', 28, 'grey')
        target_post(B, sg*3.6, TB, 14.6, sg*1.0); target_post(B, sg*1.6, TB, 16.8, sg*.3); lookout(B, sg*3.8, TB, 9.6, sg*2.2); voicepipes(B, sg*2.9, TB, 16.1, pi-sg*.7, 2); phone(B, sg*4.35, TB+.6, 10.6, sg*-pi/2); ready_box(B, sg*3.6, TB, 10.7, .7, .6, .36, sg*pi/2)
        # the after stage out to her foremast, her signal yards out to either side
        q = side([(.5, 5.2), (2.3, 5.2), (2.3, 8.7), (.5, 8.7)], sg); deck_plate(B, q, TB-.75, .09, 'dark'); lines_on(B, [(sg*2.25, 8.6), (sg*2.25, 5.3), (sg*.5, 5.3)], TB-.75, h=.95, every=1.1)
        for v, z, x0, x1 in ((TB-.4, 9.4, 4.3, 9.0), (AB+.7, 8.4, 5.6, 7.6)):
            B.tube([(sg*x0, v, z), (sg*lerp(x0, x1, .5), v+.02, z), (sg*x1, v+.06, z)], .07, 8, 'grey'); B.rod((sg*lerp(x0, x1, .72), v, z), (sg*(x0-.05), v-.8, z), .035, 6, 'grey'); B.rod((sg*lerp(x0, x1, .8), v, z), (sg*(x0-.05), v+.1, z+1.0), .03, 5, 'grey'); [B.box(.05, .12, .05, sg*lerp(x0, x1, k), v-.12, z, .01, 'dark') for k in (.3, .45, .6, .75, .95)]; B.lathe([(.07, 0), (.07, .05), (.055, .06), (.055, .22), (.07, .23), (0, .29)], sg*(x1-.08), v+.09, z, 'y', 9, 'glass')
        for z, a in ((17.0, .5),): B.tube([(sg*1.8, TB+.6, z), (sg*(1.8+2.4*math.sin(a)), TB+.75, z+2.4*math.cos(a))], .035, 6, 'grey')
    T1 = TB+1.35; g = [(1.6, 10.2), (2.3, 11.0), (2.3, 14.0), (1.5, 15.2), (0, 15.4)]; ring = lambda k, v: [(x*k, v, 12.6+(z-12.6)*k) for x, z in mirror(g)]; B.loft([ring(1, TB), ring(1, T1-.25), ring(.92, T1), ring(.6, T1+.05)], 'grey'); B.tube(ring(1.004, T1-.25), .03, 5, 'grey', closed=True); footband(B, mirror(g), TB)
    for i, t in ((1, .3), (1, .75), (2, .5), (3, .4)):
        for sg in (1, -1):
            with B.at(wall_at(B, TB+.95, g, i, t, sg)): B.box(.42, .2, .12, 0, 0, .03, .02, 'grey'); B.cube(.33, .09, .02, 0, 0, .1, 'black')
    zc = 12.3; B.lathe([(1.75, 0), (1.62, .1), (1.62, .45), (0, .45)], 0, T1, zc, 'y', 44, 'grey'); cupola(B, 0, T1+.4, zc, 4.6, True)
    # the FuMO 27's cabin over the hood, tall and square, its own mattress, the rail round its roof
    y = T1+.4+2.5; o = [(1.35, zc-1.35), (1.35, zc+.85), (.95, zc+1.25)]; B.prism(mirror(o), y, y+3.3, 'smooth', bottom=False); deck_plate(B, mirror([(a*1.04, b) for a, b in o]), y+3.36, .08); [B.tube([(a*1.004, v, b) for a, b in mirror(o)], .026, 5, 'grey', closed=True) for v in (y+.15, y+1.15, y+2.2, y+3.2)]; mattress(B, 0, y+2.0, zc+1.62, 4.1, 2.1); [B.beam((q*1.1, y+v, zc+.9), (q*1.1, y+v, zc+1.6), .08, .1, 'grey') for q in (-1, 1) for v in (1.4, 2.6)]; B.push(T(0, y+.12, zc-1.35) @ RY(pi)); B.door(0, 0, 0, 'z+', .6, 1.35); B.pop()
    for q in (-1, 1): B.rungs(q*1.35, y+.2, y+3.3, zc-.6, X(q), .4, .3, .12); jbox(B, q*1.35, y+1.4, zc+.3, q*pi/2, .24, .32, .5, 2); B.port(q*1.35, y+2.6, zc-.1, X(q), .14); lines_on(B, [(q*1.25, zc+.75), (q*1.25, zc-1.25), (q*.1, zc-1.25)], y+3.36, h=.75, wires=2, every=.9)
    # the ball directors on their tall flared posts, either side of her
    for sg in (1, -1):
        x, z = sg*6.45, 11.4; B.lathe([(1.2, D2+.1), (1.2, 14.0), (1.45, 15.0), (1.85, 15.75), (1.85, 15.95), (0, 15.95)], x, 0, z, 'y', 40, 'grey'); B.lathe([(.35, D2-.9), (.9, D2-.3), (1.2, D2+.1)], x, 0, z, 'y', 40, 'grey'); [B.tube([(x+r*math.cos(q), v, z+r*math.sin(q)) for q in [2*pi*k/36 for k in range(36)]], r_, 4, 'grey', closed=True) for v, r_, r in ((D2+.12, .04, 1.21), (12.0, .02, 1.205), (13.6, .02, 1.205), (15.0, .025, 1.46))]; sphere(B, x, 15.93, z, 1.85, 0, 1.3, 1.1)
        tower_gear(B, x, z, 1.2, D3+.2, 14.0, (sg*.4, sg*2.6), rng); B.push(T(x, 0, z) @ RY(sg*pi/2)); B.rungs(0, D3+.3, 14.0, 1.2, 'z+', .4, .33, .13); B.pop(); [B.beam((sg*4.9, v, z), (x-sg*1.1, v, z), .3, .3, 'grey') for v in (D3-1.1, 14.6)]
    # her foremast, a pole abaft the tower
    zp = 5.8; pole(B, (0, 19.0, zp), (0, 40.2, zp), table([(19.0, .22), (28, .18), (34, .12), (40.2, .055)]), 14); B.lathe([(.4, -.1), (.4, .1), (.24, .2)], 0, TB-.75, zp, 'y', 20, 'grey'); yard_on(B, 33.6, zp-.1, 2.6, .06); yard_on(B, 37.6, zp-.1, 1.5, .045); B.rungs(0, 26.4, 33.0, zp-.18, 'z-', .36, .34, .1); [B.tube([(q*1.4, AB-.1, 9.6), (q*.14, AB-.3, zp+.1)], .07, 8, 'grey') for q in (-1, 1)]


# ---- her funnel ------------------------------------------------------------------------------------------------------------------------
FZ, FHL, FHW = -5.2, 4.35, 3.1


def funnel(out):
    A = P('Funnel'); out.append(A); n = 60; OV = [(FHW*math.copysign(abs(math.cos(t))**.92, math.cos(t))*(1-.12*max(0, -math.sin(t))**2), FHL*math.sin(t)) for t in [2*pi*(i+.5)/n for i in range(n)]]; ring = lambda k, v, tilt=0.0: [(x*k, v+tilt*(q/FHL), FZ+q*(1+(k-1)*FHW/FHL)) for x, q in OV]
    # the house her uptakes come up through, then the casing and her raked cap
    h = [(3.6, -12.3), (4.2, -11.6), (4.2, 3.2), (3.4, 5.4), (0, 5.6)]; A.prism(mirror(h), D1-.01, D2+.2, 'grey', bottom=False, top=False); deck_plate(A, mirror([(x*1.03, z*1.01) for x, z in h]), D2+.28, .1); footband(A, mirror(h), D1); fit(A, h, D1, D2, [(1, .06, 's'), (1, .18, 'g'), (1, .28, 'g'), (1, .42, 'd'), (1, .56, 's'), (1, .7, 'G'), (1, .88, 'd'), (2, .5, 's')])
    A.loft([ring(1.12, D2+.2), ring(1.06, D2+.9), ring(1.0, D2+1.4), ring(1.0, 16.0), ring(1.0, 20.6)], 'grey', caps=False)
    A.loft([ring(1.0, 20.2), ring(1.035, 20.3), ring(1.035, 20.75), ring(1.02, 22.45, 1.15), ring(1.0, 22.56, 1.15), ring(.965, 22.56, 1.15), ring(.945, 22.3, 1.15), ring(.94, 21.0, .3)], 'black', caps=False); inn = ring(.945, 21.1, .3); A.add(inn, [tuple(range(n))], 'black'); A.tube(ring(1.03, 21.5, .5), .03, 5, 'dark', closed=True); A.tube(ring(1.045, 20.3), .035, 6, 'dark', closed=True); A.tube(ring(.99, 22.57, 1.15), .045, 6, 'black', closed=True)
    for k in range(0, n, 2):                                                          # the vents right round under the cap
        x, q = OV[k]; W = math.atan2(OV[(k-1) % n][1]-OV[(k+1) % n][1], -(OV[(k-1) % n][0]-OV[(k+1) % n][0]))+pi; W = W if x*math.sin(W)+q*math.cos(W) > 0 else W+pi
        with A.at(T(x, 19.8, FZ+q) @ RY(W)): A.lathe([(.19, 0), (.19, .06), (.14, .06), (.14, .02), (0, .02)], ax='z', seg=12, mat='grey'); A.lathe([(.14, .03), (0, .03)], ax='z', seg=12, mat='black')
    for q in (-.6, -.2, .2, .6): v = 22.3+1.15*q; k = math.sqrt(1-q*q); A.beam((-FHW*.93*k, v, FZ+q*FHL), (FHW*.93*k, v, FZ+q*FHL), .06, .2, 'dark')
    for x in (-1.4, 0, 1.4): k = .9*math.sqrt(1-(x/FHW)**2); A.beam((x, 22.3-1.15*k, FZ-FHL*k), (x, 22.3+1.15*k, FZ+FHL*k), .06, .2, 'dark')
    [A.tube([(q*2.6, 22.4+.6*q_, FZ+q_*FHL*.45), (q*1.3, 23.2+.6*q_, FZ+q_*FHL*.45), (0, 23.45+.6*q_, FZ+q_*FHL*.45)], .04, 6, 'dark') for q in (-1, 1) for q_ in (-1, 0, 1)]
    for v in (12.6, 14.6, 16.6, 19.2): A.tube(ring(1.004, v), .028, 5, 'grey', closed=True)
    # her platform: a bay aft for the fourfold 2 cm, one either side for her lamps
    o = [(0, -13.15), (1.3, -12.9), (2.15, -11.9), (2.4, -10.0), (4.3, -8.8), (6.0, -7.1), (6.5, -6.2), (6.5, -4.4), (5.6, -3.4), (4.3, -2.2), (3.6, -.7), (1.8, .1), (0, .25)]; m = o+[(-x, z) for x, z in o[1:-1][::-1]]; deck_plate(A, m, FL, .12, 'dark'); shield(A, m, FL-.12, FL+.95, closed=True, every=1.2)
    fx = lambda z: FHW*math.sqrt(max(.02, 1-((z-FZ)/FHL)**2))
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'; LAMPS.append((sg*5.05, FL+.02, -5.3, sg))
        for z in (-8.2, -6.6, -4.2, -2.6): bracket(A, (sg*(fx(z)-.1), z), (sg*(4.6 if z < -8 else 6.3 if z < -4 else 4.4), z), FL-.12, 1.9, .05)
        bracket(A, (sg*.8, -9.3), (sg*.9, -12.4), FL-.12, 2.0, .05); A.lathe([(.55, -.02), (.55, .03), (0, .03)], sg*S2[2][0], FL, S2[2][1], 'y', 28, 'grey')
        for z, r, top in ((-7.6, .13, 22.2), (-6.9, .1, 21.9), (-2.2, .11, 23.4)): A.tube([(sg*(fx(z)+.02+r), D2+1.4, z), (sg*(fx(z)+.02+r), 19.4, z), (sg*(fx(z)+.3+r), 20.2, z), (sg*(fx(z)+.28+r), top, z)], r, 9, 'grey'); [A.cube(.18, .07, r*2+.14, sg*(fx(z)+r*.5), v, z, 'grey') for v in (12.2, 14.4, 16.4)]
        A.rungs(sg*3.09, D2+.6, FL-.2, -5.0, X, .42, .33, .14); A.rungs(sg*3.09, FL+.3, 20.0, -5.0, X, .42, .33, .14)
        for z in (-6.2, -3.8): grille(A, sg*(fx(z)+.005), 12.6, z, sg*(pi/2), 1.3, .9, lid=False)
        for x, z, yw, rr, hh in ((3.6, 4.0, .4, .28, 1.5), (3.6, 1.4, .8, .26, 1.4), (2.6, -11.6, 2.6, .28, 1.5)): cowl(A, sg*x, D2+.3, z, sg*yw, rr, hh) if z < 0 else None
        for z in (-4.0, -6.0): A.push(T(sg*(fx(z)+.02), 15.6, z) @ RY(sg*pi/2)); A.lathe([(.36+.07*math.cos(2*pi*k/8), .06+.07*math.sin(2*pi*k/8)) for k in range(9)], ax='z', seg=20, mat='canvas'); A.pop()
        jbox(A, sg*fx(-3.4), FL+1.1, -3.4, sg*1.3, .28, .4, .5, 2); valve(A, sg*fx(-6.4), 12.6, -6.9, sg*1.7, .15, 1.6, .85); lookout(A, sg*3.9, FL, -9.6+.7, sg*2.0) if False else None
        lines_on(A, [(sg*4.1, -11.5), (sg*4.1, 3.0), (sg*3.3, 5.2)], D2+.28, every=1.6)
    A.lathe([(.95, -.02), (.95, .06), (0, .06)], 0, FL, -11.25, 'y', 32, 'grey'); siren = lambda x, z: (A.lathe([(.1, 0), (.1, .25), (.18, .35), (.18, .9), (.12, 1.05), (0, 1.07)], x, FL+1.0, z, 'y', 16, 'brass'), A.box(.5, .06, .5, x, FL+.98, z, .01, 'grey'), A.beam((x*.7, FL+.96, z-.6), (x, FL+.96, z), .08, .08, 'grey')); siren(1.2, -.5); siren(-1.2, -.5)
    g = [(x*1.2, FZ+z*1.12) for x, z in OV]; deck_plate(A, g, 19.0, .06, 'dark') if False else None
    A.rungs(0, D2+1.0, 17.6, FZ-FHL, 'z-', .42, .33, .12); [A.tube([(q*.6, D2+1.0, FZ-FHL*.985-.1), (q*.6, 21.0, FZ-FHL*.985-.12)], .12, 9, 'grey') for q in (-1, 1)]
    for k in range(0, n, 5):
        x, q = OV[k]; W = math.atan2(x/FHW**2, q/FHL**2)
        with A.at(T(x*1.001, 0, FZ+q*1.001) @ RY(W)): A.cube(.09, 7.6, .02, 0, 15.6, 0, 'grey') if k % 10 == 0 else [A.lathe([(.014, 0), (0, .016)], 0, v, 0, 'z', 4, 'grey') for v in [12.0+.42*i for i in range(18)]]


# ---- round her funnel: the after ball directors, her boats --------------------------------------------------------------
def midships(out):
    A = P('Boats'); out.append(A); rng = random.Random(19)
    for sg in (1, -1):
        x, z = sg*7.75, -8.4; A.lathe([(1.25, D1), (1.25, 10.3), (1.5, 11.2), (1.9, 11.9), (1.9, 12.1), (0, 12.1)], x, 0, z, 'y', 40, 'grey'); [A.tube([(x+r*math.cos(q), v, z+r*math.sin(q)) for q in [2*pi*k/36 for k in range(36)]], r_, 4, 'grey', closed=True) for v, r_, r in ((D1+.05, .04, 1.26), (9.4, .02, 1.255), (11.2, .025, 1.51))]; sphere(A, x, 12.08, z, 1.85, 0, 1.3, 1.1); tower_gear(A, x, z, 1.25, D1, 10.3, (sg*.5, sg*2.4), rng); A.push(T(x, D1+.15, z) @ RY(sg*pi/2)); A.door(0, 0, 1.24, 'z+', .62, 1.5); A.pop(); A.push(T(x, 0, z) @ RY(sg*2.6)); A.rungs(0, D1+.3, 10.3, 1.25, 'z+', .4, .33, .13); A.pop()
        # her big boat outboard on tall trestles abreast the funnel's foot
        x, z = sg*6.35, .5; v = 10.2; seabee(A, x, v+.5, z, 10.6, 2.6, 1.4); cradle(A, x, v, z, 10.6, .55)
        for e in (-2.9, 2.9):
            A.beam((x-1.25, v-.02, z+e), (x+1.25, v-.02, z+e), .2, .2, 'grey')
            for q in (-1.1, 1.1): A.beam((x+q, D1, z+e), (x+q, v-.1, z+e), .15, .15, 'grey')
            A.rod((x-1.1, D1+.1, z+e), (x+1.1, v-.2, z+e), .04, 6, 'grey')
        for q in (-1.1, 1.1): A.beam((x+q, v-.02, z-2.9), (x+q, v-.02, z+2.9), .12, .16, 'grey')
    ZB, B_ = 3.55, D2+.28; A.push(T(0, 0, ZB) @ RY(pi/2)); seabee(A, 0, B_+.75, 0, 9.4, 2.3, 1.3); A.pop(); [A.beam((q*2.5, B_+.1, ZB-1.0), (q*2.5, B_+.1, ZB+1.0), .22, .2, 'grey') for q in (-1, 1)]; [A.side([(ZB+e*1.0, B_+.1), (ZB+e*.5, B_+.1), (ZB+e*.72, B_+1.1), (ZB+e*1.05, B_+1.1)][::e], .14, q*2.5, mat='wood') for q in (-1, 1) for e in (-1, 1)]


# ---- her cranes ------------------------------------------------------------------------------------------------
def bent_crane(p, y, sg):
    """Her big aircraft crane: a post on its pedestal with the winch house, a stayed frame over it, and
    a plated box jib that climbs to a bend and runs out level from there to its head."""
    with p.at(T(0, y, 0)):
        p.lathe([(1.05, 0), (1.05, .12), (.86, .2), (.8, 1.0), (.92, 1.08), (.92, 1.24), (0, 1.24)], ax='y', seg=36, mat='grey'); p.bolts(20, .98, 0, .12, 0, r=.028); p.box(1.5, 1.1, 1.5, 0, 1.75, -.5, .06, 'grey'); p.cyl(.38, 1.05, 0, 2.35, -1.2, 'x', 20, .02, 'dark'); [p.cyl(.46, .05, q*.52, 2.35, -1.2, 'x', 20, .01, 'grey') for q in (-1, 0, 1)]; p.box(.8, .6, .7, 0, 1.6, -1.6, .05, 'grey')
        top = Vector((0, 5.9, -1.1))
        for q in (-1, 1): p.side([(-1.2, 1.24), (.95, 1.24), (.8, 2.0), (.3, 2.4), (-.8, 2.3)], .1, q*.82, mat='grey'); p.beam((q*.82, 1.3, .55), (q*.3, 5.9, -1.1), .17, .19, 'grey'); p.beam((q*.82, 1.3, -1.15), (q*.3, 5.9, -1.1), .17, .19, 'grey'); p.cyl(.2, .14, q*.93, 1.9, .55, 'x', 18, .015, 'dark')
        for t in (.35, .68): p.beam((-lerp(.82, .3, t), lerp(1.3, 5.9, t), lerp(.55, -1.1, t)), (lerp(.82, .3, t), lerp(1.3, 5.9, t), lerp(.55, -1.1, t)), .1, .12, 'grey'); p.beam((-lerp(.82, .3, t), lerp(1.3, 5.9, t), -1.13), (lerp(.82, .3, t), lerp(1.3, 5.9, t), -1.13), .1, .12, 'grey')
        p.beam((-.45, 5.9, -1.1), (.45, 5.9, -1.1), .22, .26, 'grey'); [p.lathe([(.26, -.03), (.26, .03), (.2, .025), (.2, -.025), (.26, -.03)], q*.16, 6.1, -1.1, 'x', 18, 'dark') for q in (-1, 1)]
        J = [(.55, 1.9), (5.0, 4.3), (9.4, 6.65), (12.2, 8.05), (13.6, 8.6), (15.0, 8.95), (16.6, 9.0), (18.6, 8.72)]; n = len(J)
        dirs = []
        for i in range(n): a, b = J[max(0, i-1)], J[min(n-1, i+1)]; l = math.hypot(b[0]-a[0], b[1]-a[1]); dirs.append(((b[0]-a[0])/l, (b[1]-a[1])/l))
        d = [.26, .42, .46, .44, .42, .38, .32, .22]; w = [.62, .5, .42, .38, .36, .33, .29, .24]; R = []
        for (z, v), (dz, dv), h, k in zip(J, dirs, d, w): R.append([(-k, v-dz*h, z+dv*h), (k, v-dz*h, z+dv*h), (k, v+dz*h, z-dv*h), (-k, v+dz*h, z-dv*h)])
        p.loft([[r[0], r[3], r[2], r[1]] for r in R], 'grey')
        for e in range(4): p.tube([r[e] for r in R], .045, 5, 'grey')
        for i in range(n-1):                                                        # its frames, and the rivets along each plate
            for t in ((0, .5) if i < 3 else (0,)):
                r = [tuple(lerp(a, b, t) for a, b in zip(R[i][e], R[i+1][e])) for e in range(4)]; p.tube([r[0], r[1], r[2], r[3]], .035, 4, 'grey', closed=True)
        for q in (-1, 1):
            for i in range(36): t = (i+.5)/36*(n-1); m = min(n-2, int(t)); f = t-m; a = lerp(R[m][1][0], R[m+1][1][0], f); [p.lathe([(.02, 0), (0, .022)], q*a, lerp(lerp(R[m][1][1], R[m+1][1][1], f), lerp(R[m][2][1], R[m+1][2][1], f), u), lerp(lerp(R[m][1][2], R[m+1][1][2], f), lerp(R[m][2][2], R[m+1][2][2], f), u), 'x' if q > 0 else '-x', 5, 'grey') for u in (.14, .86)]
        for q in (-.16, .16): p.lathe([(.3, -.035), (.3, .035), (.24, .03), (.24, -.03), (.3, -.035)], q, 8.85, 18.75, 'x', 20, 'dark'); p.rod((q, 6.3, -1.0), (q, 9.45, 15.0), .018, 4, 'rail'); p.rod((q*1.6, 6.2, -1.0), (q*1.6, 7.3, 9.4), .018, 4, 'rail'); p.rod((q, 2.6, -1.1), (q, 6.2, -1.25), .016, 4, 'rail'); p.rod((q*.8, 8.8, 19.05), (q*.4, 7.3, 19.05), .014, 4, 'rail')
        for z, v in ((15.0, 9.33), (9.4, 7.05)): p.box(.5, .26, .3, 0, v+.08, z, .03, 'grey')
        p.box(.24, .4, .2, 0, 7.1, 19.05, .04, 'dark'); p.tube([(0, 6.9, 19.05), (.09, 6.76, 19.05), (0, 6.64, 19.05), (-.1, 6.74, 19.05)], .03, 6, 'dark')


def cranes_(out):
    for sg, nm in ((1, 'Crane_P'), (-1, 'Crane_S')):
        # the big pair, foot on her upper deck abaft the tubes, the head laid in on her hangar's shoulder
        C = P(nm); out.append(C); x, z = 10.7, -28.3; a = math.atan2(6.0, 18.2); C.push(T(sg*x, 0, z) @ RY(-sg*a)); bent_crane(C, on(x, z)+.05, sg); C.pop()
        hx, hz = sg*(x-math.sin(a)*14.0), z+math.cos(a)*14.0; C.beam((hx-.8, 14.05, hz), (hx+.8, 14.05, hz), .18, .2, 'grey'); [C.beam((hx+e, D1, hz), (hx+e, 14.0, hz), .13, .13, 'grey') for e in (-.7, .7)]; C.rod((hx-.7, D1+.2, hz), (hx+.7, 13.8, hz), .04, 6, 'grey'); C.rod((hx+.7, D1+.2, hz), (hx-.7, 13.8, hz), .04, 6, 'grey')
        # the small one at the corner of her bridge, topped up
        x, z = sg*6.35, 7.35; C.lathe([(.55, D3), (.55, D3+.1), (.42, D3+.2), (.36, D3+1.9), (.55, D3+2.0), (.55, D3+2.2), (0, D3+2.2)], x, 0, z, 'y', 26, 'grey'); C.box(1.3, .9, 1.2, x, D3+2.65, z+.1, .05, 'grey'); [C.cyl(.32, .3, x+e, D3+2.7, z-.55, 'x', 18, .02, 'dark') for e in (-.35, .35)]
        F_, H_ = Vector((x-sg*.1, D3+.6, z-.75)), Vector((sg*4.0, 24.6, .3)); C.beam((x-.6, D3+.55, z-.5), (x+.6, D3+.55, z-.5), .14, .2, 'grey'); u = H_-F_
        for q in (-1, 1): C.tube([F_+Vector((q*.45, 0, 0)), F_+u*.5+Vector((q*.28, .0, 0)), H_+Vector((q*.08, 0, 0))], .085, 8, 'grey')
        for i in range(9): t0, t1 = i/9.5, (i+1)/9.5; w = lambda t: lerp(.45, .1, t); C.rod(F_+u*t0+Vector((-w(t0), 0, 0)), F_+u*t1+Vector((w(t1), 0, 0)), .03, 5, 'grey'); C.rod(F_+u*t1+Vector((-w(t1), 0, 0)), F_+u*t1+Vector((w(t1), 0, 0)), .035, 5, 'grey')
        C.box(.4, .4, .5, *H_, .05, 'grey'); [C.rod((x+e, D3+3.0, z-.4), (H_.x+e*.4, H_.y+.15, H_.z), .018, 4, 'rail') for e in (-.35, .35)]; C.rod((H_.x, H_.y, H_.z-.2), (H_.x, H_.y-2.6, H_.z-.2), .016, 4, 'rail'); C.box(.2, .34, .18, H_.x, H_.y-2.8, H_.z-.2, .03, 'dark'); C.tube([(H_.x, H_.y-2.95, H_.z-.2), (H_.x+.09, H_.y-3.1, H_.z-.2), (H_.x, H_.y-3.22, H_.z-.2), (H_.x-.1, H_.y-3.12, H_.z-.2)], .03, 6, 'dark')


# ---- the hangar abaft her funnel, the catapult on its roof ------------------------------------------------------------------------------
def hangar(out):
    A = P('Hangar'); out.append(A); A.crease = 24; o = [(3.3, -37.4), (3.75, -36.9), (3.75, -12.6), (3.3, -12.3)]; A.prism(mirror(o), D1-.01, HR-.06, 'grey', bottom=False, top=False); A.tube([(x*1.002, D1+.05, z) for x, z in mirror(o)], .045, 5, 'dark', closed=True); footband(A, mirror(o), D1); w = [(3.4, -37.6), (4.75, -36.8), (4.75, -12.6), (3.4, -12.3)]; deck_plate(A, mirror(w), HR, .1)
    i_ = [(2.6, -36.2), (3.0, -35.7), (3.0, -12.9), (2.6, -12.6)]; A.prism(mirror(i_), HR, HT-.08, 'grey', bottom=False, top=False); deck_plate(A, mirror([(x*1.03, z) for x, z in i_]), HT, .1); knees(A, [(3.75, -36.6), (3.75, -13.0)], HR-.1, .95, 1.75, .7)
    fit(A, o, D1, HR-.7, [(1, .04, 's'), (1, .1, 'd'), (1, .17, 'g'), (1, .23, 'g'), (1, .33, 's'), (1, .4, 'r'), (1, .47, 'G'), (1, .55, 'G'), (1, .63, 'G'), (1, .71, 's'), (1, .77, 'd'), (1, .84, 's'), (1, .9, 'g'), (1, .96, 's')]); [A.tube([(x*1.003, D2+.1, z) for x, z in mirror(o)], .026, 4, 'grey', closed=True)]
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'
        # the row of big oval intakes along her roof's side, each with its louvres
        for k in range(8):
            z = -25.6+1.72*k; m = T(sg*3.0, HR+.62, z) @ RY(sg*pi/2)
            with A.at(m): oo = [(.74*math.copysign(abs(math.cos(t))**.6, math.cos(t)), .42*math.sin(t)) for t in [2*pi*i/28 for i in range(28)]]; A.tube([(a, b, .06) for a, b in oo], .055, 6, 'grey', closed=True); A.plate(oo, .02, m=T(0, 0, .02), c=0, mat='black'); [A.cube(1.3 if abs(b) < .3 else .95, .025, .07, 0, b, .05, 'grey') for b in (-.3, -.2, -.1, 0, .1, .2, .3)]
        lines_on(A, [(sg*4.65, z) for z in (-31.0, -36.7)]+[(sg*3.4, -37.45), (sg*.2, -37.45)], HR, every=1.6); lines_on(A, [(sg*4.65, -26.3), (sg*4.65, -12.8)], HR, every=1.7)
        # the 2 cm's round tub beside the catapult, on a bracketed stage
        x, z = sg*S4[0][0], S4[0][1]; v = S4[0][2]; ob = ring_of(x, z, 1.85, n=32); A.lathe([(.5, D1), (.5, v-1.5), (1.0, v-.7), (1.8, v-.12)], x, 0, z, 'y', 36, 'grey'); deck_plate(A, ob, v, .1); A.lathe([(.95, -.02), (.95, .06), (0, .06)], x, v, z, 'y', 32, 'grey'); r = [(x+1.8*math.sin(t), z+1.8*math.cos(t)) for t in [sg*lerp(-.55, 3.7, k/22) for k in range(23)]]; shield(A, r, v-.1, v+.95, every=1.1); lockers(A, x, v, z, 1.45, 3, 1.1 if sg > 0 else 4.2, 2.0 if sg > 0 else 5.1, .35, .4) if False else None; ready_box(A, sg*4.35, HR, z-1.6 if False else -32.6, .9, .7, .42, sg*pi/2)
        A.rungs(sg*3.75, D1+.3, HR-.1, -33.6, X, .42, .33, .12); A.rungs(sg*3.0, HR+.1, HT-.05, -33.6, X, .42, .33, .1)
        # a cutter in crutches on the shoulder's edge abreast the funnel, the long steam pipe
        x, z = 6.0, -21.6; F_ = D1; A.whaleboat(sg*x, F_+1.0, z, 8.2, 2.2, 1.0, yaw=0, cover=sg < 0, gripes=(-2.4, 2.4)); [A.side([(z+e-.1, F_), (z+e+.1, F_), (z+e+.08, F_+1.15), (z+e-.08, F_+1.15)], 1.7, sg*x, mat='grey') for e in (-2.3, 2.3)]
        A.tube([(sg*3.55, HR+.2, -36.0), (sg*3.55, HR+.2, -13.2)], .16, 10, 'grey'); [A.cube(.44, .12, .16, sg*3.55, HR+.1, z_, 'grey') for z_ in range(-35, -13, 3)]
        mushroom(A, sg*1.7, HT, -14.2, .3, .8); mushroom(A, sg*1.5, HT, -18.6, .26, .7); mushroom(A, sg*4.3, HR, -15.6, .24, .7); hosereel(A, sg*4.3, HR, -34.6, sg*pi/2, .32, .5); lines_on(A, [(sg*2.95, -12.8), (sg*2.95, -24.4)], HT, h=.95, every=1.7)
    [A.box(1.0, .1, 1.2, x, HT+.05, z, .03, 'grey') for x in (-1.4, 1.4) for z in (-16.4, -21.0)]
    # the doors at her after end, folding; the roof slides back over the catapult
    A.cube(6.0, 3.9, .1, 0, D1+2.0, -37.42, 'grey'); [A.cube(.07, 3.8, .06, -2.8+.8*i, D1+2.0, -37.5, 'grey') for i in range(8)]; [A.cube(5.9, .08, .06, 0, D1+v, -37.5, 'grey') for v in (.4, 1.5, 2.7, 3.7)]; [A.cube(.5, .36, .03, x, D1+3.2, -37.49, 'glass') for x in (-2.4, -.8, .8, 2.4)]
    # the turntable of her catapult; the girder on it trains, and is the game's own
    z = -28.5; A.lathe([(2.05, HT), (2.05, HT+.2), (1.85, HT+.3), (1.7, HT+.62), (0, HT+.62)], 0, 0, z, 'y', 48, 'grey'); A.bolts(32, 1.97, 0, HT+.2, z, r=.028); [(A.push(T(0, 0, z) @ RY(t)), A.beam((0, HT+.22, 1.8), (0, HT+.6, 1.72), .08, .1, 'grey'), A.pop()) for t in [2*pi*k/16 for k in range(16)]]


# ---- her mainmast -----------------------------------------------------------------------------------------------------
def mainmast(out):
    N = P('Mainmast'); out.append(N); zm = -38.6; pole(N, (0, D1, zm), (0, 26.6, zm), table([(D1, .5), (18, .44), (26.6, .32)]), 22); N.lathe([(.8, 0), (.8, .1), (.55, .2), (.5, .5), (0, .5)], 0, D1, zm, 'y', 28, 'grey')
    # her three legs: two forward outside the hangar's end, two short struts aft
    for q in (-1, 1):
        N.tube([(q*4.75, D1, -33.7), (q*.28, 26.0, zm+.25)], .23, 14, 'grey'); N.lathe([(.45, 0), (.45, .08), (.3, .16), (.28, .4)], q*4.75, D1, -33.7, 'y', 20, 'grey'); [N.lathe([(.27, -.05), (.3, 0), (.27, .05)], q*lerp(4.75, .28, t), lerp(D1, 26.0, t), lerp(-33.7, zm+.25, t), 'y', 14, 'grey') for t in (.2, .45, .7, .9)]
    # the lamps' stage, spread out to wings
    o = [(0, -42.6), (1.5, -42.4), (2.6, -41.4), (5.6, -39.4), (5.6, -38.6), (3.4, -36.6), (1.8, -36.0), (0, -35.9)]; m = o+[(-x, z) for x, z in o[1:-1][::-1]]; deck_plate(N, m, MA, .11, 'dark'); shield(N, m, MA-.1, MA+1.1, closed=True, every=1.1); [LAMPS.append((s*2.7, MA+.02, -39.4, s)) for s in (1, -1)]
    for q in (-1, 1): N.rod((q*.3, MA-2.0, zm), (q*3.6, MA-.1, -39.2), .08, 8, 'grey'); N.rod((q*.3, MA-1.6, zm), (q*1.4, MA-.1, -42.0), .07, 8, 'grey'); N.rod((q*.3, MA-1.6, zm), (q*1.6, MA-.1, -36.4), .07, 8, 'grey'); target_post(N, q*4.7, MA, -38.9, q*pi/2); speaker(N, q*1.0, MA+1.0, -36.4, q*.4); N.box(.4, .5, .3, q*1.0, MA+.27, -41.8, .03, 'grey')
    # the crow's nest over them, a round of plate, a smaller stage and a lamp above
    c = [(0, -41.0), (1.4, -40.8), (2.2, -39.8), (2.2, -37.6), (1.5, -36.9), (0, -36.7)]; m = c+[(-x, z) for x, z in c[1:-1][::-1]]; deck_plate(N, m, MB_, .1, 'dark'); shield(N, m, MB_-.1, MB_+1.25, closed=True, every=1.0); N.loft([[(x*k, v, zm+(z-zm)*k) for x, z in m] for v, k in ((MB_-.9, .3), (MB_-.1, .97))], 'grey')
    o = [(-.9, -40.6), (.9, -40.6), (.9, -39.0), (-.9, -39.0)]; deck_plate(N, o, 23.9, .08, 'dark'); lines_on(N, [(-.85, -39.0), (-.85, -40.55), (.85, -40.55), (.85, -39.0)], 23.9, h=.95, every=.8); N.lathe([(.22, 0), (.22, .06), (.14, .1), (.13, .9), (.3, .95), (.3, 1.5), (0, 1.55)], 0, 23.9, -40.1, 'y', 18, 'grey')
    tower_gear(N, 0, zm, .46, D1+.6, 16.8, (pi-.5, pi+.5), random.Random(5)); [N.lathe([(.44, -.06), (.52, -.05), (.52, .05), (.44, .06)], 0, v, zm, 'y', 22, 'grey') for v in (10.5, 13.6, 18.6, 22.6, 26.0)]; N.rungs(0, D1+.6, 26.0, zm-.38, 'z-', .4, .34, .14)
    pole(N, (0, 26.0, zm-.42), (0, 51.4, zm-.42), table([(26.0, .27), (38, .2), (46, .12), (51.4, .05)]), 14); [N.cube(.34, .14, .6, 0, v, zm-.2, 'grey') for v in (26.2,)]; yard_on(N, 38.1, zm-.2, 5.5, .08); yard_on(N, 47.6, zm-.3, 1.9, .05); N.tube([(0, 37.9, zm-.7), (0, 38.3, zm-6.0)], .07, 8, 'grey'); N.rod((0, 34.4, zm-.6), (0, 38.1, zm-3.6), .045, 6, 'grey'); [N.rod((q*2.8, 38.1, zm-.2), (0, 36.2, zm-.4), .04, 6, 'grey') for q in (-1, 1)]


# ---- her after house ------------------------------------------------------------------------------------------------------------------------
def after_house(out):
    A = P('After_House'); out.append(A); A.crease = 24; L2 = 11.0; a = [(2.1, -50.4), (3.45, -49.2), (3.45, -40.0), (3.1, -39.5)]; A.prism(mirror(a), D1-.01, L2-.08, 'grey', bottom=False, top=False); A.tube([(x*1.003, D1+.05, z) for x, z in mirror(a)], .045, 5, 'dark', closed=True); footband(A, mirror(a), D1); fit(A, a, D1, L2-.35, [(0, .5, 'p'), (1, .1, 's'), (1, .24, 'g'), (1, .36, 'g'), (1, .52, 'd'), (1, .68, 's'), (1, .84, 's')]); A.push(T(0, D1+.1, -50.42) @ RY(pi)); A.door(0, 0, 0, 'z+', .72, 1.62); A.pop()
    d = [(2.4, -51.6), (4.9, -49.6), (4.9, -39.6), (4.3, -38.9)]; deck_plate(A, mirror(d), L2, .11); knees(A, [(3.45, -48.9), (3.45, -40.4)], L2-.11, 1.35, 1.8, .7); q = [(4.85, -44.6), (4.85, -49.55), (2.38, -51.53)]; s = [(x, z) for x, z in q]+[(-x, z) for x, z in q[::-1]]; shield(A, s, L2-.11, L2+1.05, every=1.15); [lines_on(A, [(sg*4.8, -44.4), (sg*4.8, -39.8), (sg*4.3, -39.0)], L2, every=1.4) for sg in (1, -1)]
    c = [(1.4, -48.3), (2.5, -47.4), (2.8, -45.6), (2.8, -43.8), (2.0, -42.9), (0, -42.8)]; r_ = lambda v, k: [(x*k, v, -45.2+(z+45.2)*k) for x, z in mirror(c)]; A.loft([r_(L2, 1), r_(L2+.55, .985), r_(L2+.85, .84), r_(L2+.9, .5)], 'grey'); A.tube(r_(L2+.55, .99), .04, 5, 'grey', closed=True); A.tube(r_(L2+.08, 1.01), .05, 5, 'dark', closed=True)
    A.lathe([(1.75, 0), (1.62, .1), (1.62, .4), (0, .4)], 0, L2+.8, -44.9, 'y', 44, 'grey'); cupola(A, 0, L2+1.15, -44.9, 4.0, True, -1); y = L2+1.15+2.5; zc = -44.9; o = [(1.3, zc-.85), (1.3, zc+1.3)]; o = [(.95, zc-1.2)]+o; A.prism(mirror(o), y, y+1.9, 'smooth', bottom=False); deck_plate(A, mirror([(x*1.04, z) for x, z in o]), y+1.96, .08); [A.tube([(x*1.004, v, z) for x, z in mirror(o)], .026, 5, 'grey', closed=True) for v in (y+.15, y+1.0, y+1.8)]; mattress(A, 0, y+.95, zc-1.55, 3.4, 1.7, pi); [A.beam((s*1.0, y+v, zc-.9), (s*1.0, y+v, zc-1.5), .08, .1, 'grey') for s in (-1, 1) for v in (.4, 1.5)]
    for sg in (1, -1):
        x, z = sg*S37[3][0], S37[3][1]; A.lathe([(.95, -.02), (.95, .06), (0, .06)], x, L2, z, 'y', 32, 'grey'); target_post(A, sg*3.9, L2, -47.6, sg*2.2); target_post(A, sg*1.4, L2, -50.6, sg*2.9); lookout(A, sg*4.2, L2, -45.6, sg*pi/2); voicepipes(A, sg*3.4, L2, -50.2, sg*.7, 3); ready_box(A, sg*4.4, L2, -42.6, .9, .75, .42, sg*pi/2); stand_box(A, sg*4.6, L2, -46.6, sg*-pi/2, 1); phone(A, sg*4.75, L2+.6, -48.6, sg*-pi/2); duckboard(A, sg*3.7, L2, -48.6, 1.0, 1.4); signal12(A, sg*3.7, L2, -40.0, sg*1.2, 1.25); lines_on(A, [(sg*(1.25), zc-.7), (sg*1.25, zc+1.2), (sg*.1, zc+1.2)], y+1.96, h=.75, wires=2, every=.9)
        A.rungs(sg*3.45, D1+.3, L2-.1, -47.4, 'x+' if sg > 0 else 'x-', .42, .33, .12); cable_drum(A, sg*4.7, D1, -51.6, .3*sg, .5, .8)


# ---- the 15 cm guns' rings, the 3.7 cm and 2 cm stands on her upper deck ----------------------------------------------------------------------------------
def wells(out):
    A = P('Gun_Rings'); out.append(A)
    for sg in (1, -1):
        for x, z, _ in S15: A.lathe([(2.05, on(x, z)-.1), (2.05, S15Y-.3), (2.18, S15Y-.18), (2.18, S15Y-.1), (0, S15Y-.1)], sg*x, 0, z, 'y', 48, 'grey'); A.tube([(sg*x+2.07*math.sin(t), on(x+sg*2.07*math.sin(t), z)+.03, z+2.07*math.cos(t)) for t in [2*pi*k/44 for k in range(44)]], .045, 5, 'grey', closed=True)
        for x, z, _ in S1M: A.lathe([(1.32, -.1), (1.32, .0), (1.24, .03), (0, .03)], sg*x, on(x, z), z, 'y', 40, 'grey')
        x, z = S37[0][:2]; A.lathe([(.95, -.02), (.95, .06), (0, .06)], sg*x, on(x, z), z, 'y', 32, 'grey'); light_shield(A, side([(x-1.7, z-2.0), (x+1.0, z-2.0), (x+1.95, z-1.0), (x+1.95, z+.8), (x+.9, z+1.9)], sg), on, 1.05); ready_box(A, sg*(x-.2), on(x, z-2.7), z-2.7, 1.0, .8, .45, 0)
        x, z = S4[1][:2]; A.lathe([(.95, -.02), (.95, .06), (0, .06)], sg*x, on(x, z), z, 'y', 32, 'grey'); light_shield(A, side([(x-1.0, z-2.0), (x+.9, z-2.0), (x+1.9, z-1.0), (x+1.9, z+.8), (x+1.0, z+1.9)], sg), on, 1.05); ready_box(A, sg*(x-2.4), on(x, z), z-.4, 1.0, .8, .45, sg*pi/2)
        for x, z, v, _ in S2:
            if v is None: A.lathe([(.55, -.08), (.55, .03), (0, .03)], sg*x, on(x, z), z, 'y', 28, 'grey'); ready_box(A, sg*(x-1.4), on(x, z), z, .9, .75, .42, sg*pi/2)
        # the fourfold 2 cm's tub on the 15 cm's roof is the turret's own round of plate


# ---- along her waist ---------------------------------------------------------------------------------------------------------------------------------
def waist(out):
    F = P('Lifelines'); out.append(F)
    for a, b in ((44, 5.2), (-11.2, -13.6), (-26.5, -52)): K_.lines(F, FR(a), FR(b), 1.8)
    K_.gear(F, [FR(z) for z in (31.0, 11.4, -30, -46)], [FR(z) for z in (39.6, 22.4, -31.8, -52.6)])
    for sg in (1, -1):
        for x, z, r, hh in ((10.8, 32.6, .45, 1.05), (11.6, 24.6, .4, 1.0), (12.4, -27.0 if False else -31.0, .45, 1.05), (10.6, -40.4, .45, 1.1), (8.6, -46.4, .4, 1.0)): mushroom(F, sg*x, on(x, z), z, r*.72, hh*.66)
        for x, z in ((9.0, 25.4), (9.6, -43.4), (8.4, 30.6)): hatch(F, sg*x, on(x, z), z, 1.05, 1.5)
        F.locker(sg*7.8, on(7.8, 33.0), 32.8, 1.5, .95, .6, sg*pi/2, 'grey'); cable_drum(F, sg*8.0, on(8, -43.6), -47.8, 0.0, .72, 1.1)
        # the pinnace on her upper deck abreast the bridge, canted in on her chocks under her davits
        x, z = sg*11.0, 29.4; F.whaleboat(x, on(11, z)+.75, z, 8.6, 2.3, 1.05, yaw=sg*-.32, cover=False, gripes=(-2.6, 2.6)); [(F.push(T(x, on(11, z), z) @ RY(sg*-.32)), F.side([(e-.1, 0), (e+.1, 0), (e+.08, .95), (e-.08, .95)], 1.8, 0, mat='grey'), F.pop()) for e in (-2.5, 2.5)]
        for e in (-3.4, 3.4): px, pz = sg*(ME(z+e)-.45), z+e; v = on(12.6, pz); F.lathe([(.2, 0), (.2, .08), (.12, .3), (.11, .9), (0, .9)], px, v, pz, 'y', 14, 'grey'); F.tube([(px, v+.2, pz), (px, v+2.4, pz), (px-sg*.3, v+2.95, pz), (px-sg*1.0, v+3.2, pz), (px-sg*1.7, v+3.15, pz)], .085, 9, 'grey')
        x, z = TUBES; F.lathe([(1.42, -.1), (1.42, .06), (1.3, .12), (0, .12)], sg*x, on(x, z), z, 'y', 44, 'grey'); F.bolts(24, 1.36, sg*x, on(x, z)+.08, z, r=.024)


# ---- her quarterdeck ------------------------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F)
    for sg in (1, -1):
        for x, z, r, hh in ((8.8, -63.4, .5, 1.15), (6.2, -78.6, .45, 1.05), (3.9, -88.8, .4, 1.0), (4.6, -95.4, .45, 1.05), (2.2, -103.6, .36, .95), (8.6, -69.6, .4, 1.0)): mushroom(F, sg*x, on(x, z), z, r*.72, hh*.66)
        for x, z, l in ((2.0, -80.6, 1.6), (4.8, -84.4, 1.4), (2.8, -98.2, 1.5)): hatch(F, sg*x, on(x, z), z, 1.05, l)
        capstan(F, sg*2.4, -87.4, .72); F.locker(sg*6.2, on(6, -82.6), -82.6, 1.6, .95, .6, sg*pi/2, 'grey'); cable_drum(F, sg*4.6, on(4.6, -91.6), -91.6, 0.0, .72, 1.1); ready_box(F, sg*3.6, on(3.6, -58.0-1.4), -60.6, 1.1, .85, .5, 0)
        F.lathe([(.14, 0), (.11, .8), (0, .82)], sg*5.6, on(5.6, -88.0), -88.0, 'y', 12, 'grey'); F.handwheel(.3, sg*5.6, on(5.6, -88.0)+.92, -88.0, ax='y', mat='dark', knob=False)
    F.cable([(1.4+i*.3, on(2, -104)+.14, -100.2-i*.62) for i in range(10)], .085); F.lathe([(.5, 0), (.5, .14), (.34, .26), (.22, .26), (.22, .02), (0, .02)], 1.4, on(1.4, -99.8), -99.8, 'y', 22, 'grey')
    z = -93.6; v = on(0, z); F.loft([[(-.75, v, z-1.3), (.75, v, z-1.3), (.75, v+.5, z-1.3), (0, v+.92, z-1.3), (-.75, v+.5, z-1.3)], [(-.75, v, z+1.3), (.75, v, z+1.3), (.75, v+.5, z+1.3), (0, v+.92, z+1.3), (-.75, v+.5, z+1.3)]], 'wood')
    for q in (-1, 1):
        for e in (-.85, -.28, .28, .85): F.push(T(q*.375, v+.715, z+e) @ RZ(q*-.51)); F.cube(.5, .03, .46, 0, .0, 0, 'wood'); F.cube(.38, .03, .34, 0, .02, 0, 'glass'); F.pop()
    K_.lines(F, FR(-52), FR(-110.4), 1.8); K_.gear(F, [FR(z) for z in (-60, -74, -88, -100, -108)], [FR(z) for z in (-66, -81, -104.6)]); o = [(ME(z)-.12, z) for z in (-110.4, -112.6, -114.4, -115.8, -116.7)]; lines_on(F, o+[(0, -117.2)]+[(-x, z) for x, z in o[::-1]], lambda x, z: on(x, z)-.01, every=1.6)
    a = -115.8; F.tube([(0, on(0, a), a), (0, on(0, a)+5.6, a-1.4)], .06, 9, 'grey'); [F.rod((q*.7, on(.7, a), a+1.2), (0, on(0, a)+2.0, a-.45), .03, 5, 'grey') for q in (-1, 1)]; F.lathe([(.1, 0), (.1, .1), (0, .15)], 0, on(0, a)+5.6, a-1.4, 'y', 10, 'grey')


def rigging(out):
    w = P('Rigging'); out.append(w); zm, zp = -39.02, 5.8
    def span(A, B, sag=.5, r=.012, n=10):
        A, B = Vector(A), Vector(B); w.tube([A+(B-A)*(i/n)-Vector((0, 4*sag*(i/n)*(1-i/n), 0)) for i in range(n+1)], r, 4, 'rail')
        for t in (.06, .94): c = A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.26), (.05, -.2), (.03, -.1), (.05, 0), (.03, .1), (.05, .2), (0, .26)], ax='y', seg=7, mat='dark'); w.pop()
    span((0, 51.3, zm), (0, 40.1, zp), .6)
    for q in (-1, 1):
        span((q*1.8, 47.6, zm+.1), (q*1.4, 37.6, zp-.1), .7); span((q*5.2, 38.1, zm+.2), (q*2.5, 33.65, zp-.1), .8); span((q*3.6, 38.1, zm+.2), (q*1.6, 33.65, zp-.1), .8)
        w.rod((q*.2, 36.0, zm), (q*5.4, MA+1.1, -39.0), .016, 4, 'rail'); w.rod((q*.1, 47.4, zm), (q*5.4, 38.15, zm+.2), .012, 3, 'rail'); w.rod((q*.15, 26.0, zm-.2), (q*4.8, L_2, -49.4), .016, 4, 'rail')
        for t in (.45, .6, .75, .9): w.rod((q*9.0*t, TB-.4, 9.4), (q*(4.0+1.4*(t-.45)), AB+1.2, 7.2), .008, 3, 'rail')
        for t in (.4, .65, .9): w.rod((q*5.5*t, 38.0, zm+.2), (q*(1.6+3.6*(t-.4)), MA+1.1, -41.0), .008, 3, 'rail')
    span((0, 38.2, zm-5.8), (0, 13.0, -50.0), .3) if False else None


L_2 = 12.05
