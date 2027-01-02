# Scharnhorst (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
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
import scharnhorst_up as up
from bismarck import fit, footband, knees, platform, shield, wall_at, arc_in, capstan

CAM = .018; K_ = Deck(L, CAM); MD, ME = K_.MD, K_.ME
def on(x, z): return MD(x, z)
up.MD = on; bk.on = on                                                                       # her sister in kit's helpers stand on this deck here
D1, D5, TB, FL, L2 = up.D1, up.D5, up.TB, up.FL, up.L2                              # the decks her light guns stand on

# ---- her mountings ------------------------------------------------------------------------------------------
KINDS = km.KINDS
TT = [(61.6, 6.55), (44.5, 9.8), (-67.7, 6.3)]
S15 = [(9.55, 16.8, 0), (8.98, -35.2, pi)]; S15Y = 6.3
S1M = [(13.45, 2.75, 0), (13.45, -8.15, pi)]
S10 = [(10.2, 7.7, 0), (13.3, -2.7, 0), (10.2, -13.4, pi)]; S10C = -55.2
S37 = [(8.1, 36.0, None, .5), (3.9, 16.6, D5, pi/2), (5.02, -44.8, D1, 2.2), (2.75, -41.3, L2, pi)]
S2 = [(6.3, 38.9, D1, .7), (3.35, 12.4, TB+.0, 1.2), (3.9, -8.0, FL, 1.8), (8.9, -57.6, None, 2.0), (7.8, -74.1, None, 2.7)]
S4 = [(6.8, -29.5, 10.15, pi/2), (10.1, -50.6, None, 2.1)]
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
LAMPS = up.LAMPS


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=46, camber=CAM, across=12, paint=lambda z: 'wood' if z < 103 else 'deck'); H.crease = 40; out.append(H)
    underwater(out); sides(out); forecastle(out); barbettes(out); up.deck_one(out, FORE, AFT, S15); up.house(out); up.tower_(out); up.funnel(out); up.boats(out); up.cranes(out); up.hangar(out, S4[0]); up.mainmast(out); up.after_house(out); up.deckgear(out)
    wells(out); waist(out); quarterdeck(out)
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
    "plain plate, as the owner's pictures have it: her scuttles in their two rows, her anchors in their bolsters at the deck's edge, the gangway stowed at it"
    F = P('Hull_Fittings'); out.append(F); F.tube([(0, y, L.z(L.stem((y+9.1)/FT))+.02) for y in [lerp(-8.4, 8.5, i/22) for i in range(23)]], .1, 8, 'hull'); zz = [lerp(-116.9, 116.5, i/130) for i in range(131)]
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.015), L.sheer(z)+.012, z) for z in zz], .06, 6, 'grey'); F.tube([(sg*(ME(z)-.32), MD(ME(z)-.32, z)+.05, z) for z in zz[2:-2]], 1, mat='grey', sq=(.06, .1))
        for z0, z1, n, v in ((-112, 98, 106, -1.05), (-106, -62, 13, -2.15), (-38, -18, 5, -2.0), (66, 102, 10, -2.3)): [side_port(F, L, sg, z, L.sheer(z)+v, .17) for z in [lerp(z0, z1, i/(n-1)) for i in range(n)]]
        for z in (39.0, -62.0): a = math.atan2(ME(z-1)-ME(z+1), 2.0); F.push(T(sg*(ME(z)-.5), on(ME(z)-.5, z)+.55, z) @ RY(-sg*a)); [F.beam((0, v, -3.2), (0, v, 3.2), .1, .1, 'grey') for v in (-.36, .36)]; [F.cube(.07, .72, .06, 0, 0, -3.1+.5*i, 'grey') for i in range(13)]; F.pop()
        z = 104.6; v = L.sheer(z)-.75; x = L.half(z, v); a = math.atan2(L.half(z-.6, v)-L.half(z+.6, v), 1.2); b = math.atan2(L.half(z, v+.5)-L.half(z, v-.8), 1.3)
        with F.at(T(sg*(x-.1), v, z) @ RY(sg*(pi/2-a)) @ RX(b)):
            F.lathe([(1.25, -.25), (1.2, .0), (1.02, .22), (.8, .34), (.62, .32), (.56, .2), (.56, -.2)], 0, .0, 0, 'z', 34, 'grey'); F.lathe([(.58, .1), (0, .1)], 0, 0, 0, 'z', 24, 'dark'); F.beam((0, .5, .3), (0, -.9, .42), .26, .24, 'grey'); F.box(1.7, .4, .34, 0, -.95, .42, .08, 'grey'); [F.side([(-.9, .28), (-.55, .28), (-.02, .4), (-.35, .62), (-.9, .62)], .28, q*.66, mat='grey') for q in (-1, 1)]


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
                A.ring(5.04, .03, 0, 7.6, 0, 'y', 64, 4, 'grey')
        A.lathe([(5.11, on(5.1, z)-.3), (5.11, on(5.1, z)+.3), (5.07, on(5.1, z)+.3)], 0, 0, z, 'y', 64, 'dark')
        [ready_box(A, s*4.4, on(4.4, z+fd*6.7), z+fd*6.7, 1.3, .8, .6, 0) for s in (1, -1)]


# ---- her superstructure deck's outline before and abaft her 10.5 cm's platforms (scharnhorst_up.py lays it, and all that stands on it) ----
A1 = arc_in(S15[0][0], S15[0][1], 4.0, 197, 325, 12)                                  # round the inboard side of each 15 cm twin
A2 = arc_in(S15[1][0], S15[1][1], 4.05, 212, 352, 12)
AFT = [(1.9, -58.6), (7.2, -51.8), (7.2, -42.4), (5.8, -39.5)]+A2+[(7.2, -30.9), (7.2, -17.2)]
FORE = [(7.9, 13.2)]+A1+[(6.35, 21.4), (6.35, 34.6), (6.6, 37.4), (7.3, 39.0), (6.5, 40.6), (4.6, 41.6)]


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
        F.locker(sg*7.8, on(7.8, 33.0), 32.8, 1.5, .95, .6, sg*pi/2, 'grey')
        # the pinnace on her upper deck abreast the bridge, canted in on her chocks under her davits
        x, z = sg*11.0, 29.4; F.whaleboat(x, on(11, z)+.75, z, 8.6, 2.3, 1.05, yaw=sg*-.32, cover=False, gripes=(-2.6, 2.6)); [(F.push(T(x, on(11, z), z) @ RY(sg*-.32)), F.side([(e-.1, 0), (e+.1, 0), (e+.08, .95), (e-.08, .95)], 1.8, 0, mat='grey'), F.pop()) for e in (-2.5, 2.5)]
        for e in (-3.4, 3.4): px, pz = sg*(ME(z+e)-.45), z+e; v = on(12.6, pz); F.lathe([(.2, 0), (.2, .08), (.12, .3), (.11, .9), (0, .9)], px, v, pz, 'y', 14, 'grey'); F.tube([(px, v+.2, pz), (px, v+2.4, pz), (px-sg*.3, v+2.95, pz), (px-sg*1.0, v+3.2, pz), (px-sg*1.7, v+3.15, pz)], .085, 9, 'grey')
        x, z = TUBES; F.lathe([(1.42, -.1), (1.42, .06), (1.3, .12), (0, .12)], sg*x, on(x, z), z, 'y', 44, 'grey'); F.bolts(24, 1.36, sg*x, on(x, z)+.08, z, r=.024)


# ---- her quarterdeck ------------------------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    "as bare as her picture has it: two capstans, a few ventilators and hatches abaft Caesar, her stern anchor in its pocket on the port side"
    F = P('Quarterdeck'); out.append(F)
    for sg in (1, -1):
        for x, z in ((6.4, -80.0), (4.2, -93.5)): mushroom(F, sg*x, on(x, z), z, .34, .7)
        for x, z, l in ((3.0, -81.5, 1.6), (1.9, -94.5, 1.5)): hatch(F, sg*x, on(x, z), z, 1.05, l)
        capstan(F, sg*2.3, -86.4, .72); ready_box(F, sg*3.6, on(3.6, -59.4), -60.6, 1.1, .85, .5, 0)
        for z in (-66.0, -84.0, -101.0): x = ME(z)-.2; F.tube([(sg*x, on(x, z)+.62+.33*math.sin(2*pi*k/18), z+.33*math.cos(2*pi*k/18)) for k in range(18)], .07, 7, 'red', closed=True)
    z, v = -111.2, L.sheer(-111.2)-1.5; x = L.half(z, v); a = math.atan2(L.half(z-.6, v)-L.half(z+.6, v), 1.2); b = math.atan2(L.half(z, v+.5)-L.half(z, v-.8), 1.3)
    with F.at(T(x-.02, v, z) @ RY(pi/2-a) @ RX(b)): F.lathe([(1.25, -.06), (1.25, .05), (1.1, .08), (1.06, -.02), (0, -.02)], 0, 0, 0, 'z', 32, 'grey'); F.beam((0, .8, .12), (0, -.9, .2), .24, .22, 'grey'); F.box(1.5, .36, .3, 0, -.85, .2, .08, 'grey'); [F.side([(-.8, .1), (-.5, .1), (.1, .2), (-.3, .36), (-.8, .36)], .24, q*.6, mat='grey') for q in (-1, 1)]
    K_.lines(F, FR(-52), FR(-110.4), 1.8); K_.gear(F, [FR(z) for z in (-60, -74, -88, -100, -108)], [FR(z) for z in (-66, -81, -104.6)]); o = [(ME(z)-.12, z) for z in (-110.4, -112.6, -114.4, -115.8, -116.7)]; lines_on(F, o+[(0, -117.2)]+[(-x, z) for x, z in o[::-1]], lambda x, z: on(x, z)-.01, every=1.6)
    a = -115.8; F.tube([(0, on(0, a), a), (0, on(0, a)+5.6, a-1.4)], .06, 9, 'grey'); [F.rod((q*.7, on(.7, a), a+1.2), (0, on(0, a)+2.0, a-.45), .03, 5, 'grey') for q in (-1, 1)]; F.lathe([(.1, 0), (.1, .1), (0, .15)], 0, on(0, a)+5.6, a-1.4, 'y', 10, 'grey')
