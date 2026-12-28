"""Steel Currents: Naval Battles. KMS Hagen, an O-class battlecruiser: the raiders Plan Z called for in 1939, three of
them ordered and none laid down. Nine 30.5 cm in three triples, fourteen 12.8 cm in seven twins, two banks of four
tubes, 5.5 cm twins on two of her turrets and in her waist.

She has no photographs. What the game has always given her is kept: her length, where her guns stand and the shape she
shows against the sky, a stepped bridge under a tall tower, two funnels each on a long house with floats laid up its
shoulders, a waist between them with her catapult across it and her boats on a grid of beams over that. Her tower is
the Bismarck's (bismarck.py), set on this hull; the waist she shares with the Hildebrand (raiders.py). *Worked out*:
her decks, stands and tubs, and what is on them. Metres: z from her middle, y from her waterline. Her big searchlights
are the game's own (shared/lampSeats.js), and so is her catapult's car."""
from common import *
from hullform import FT
from hagen_lines import L, STATIONS, STERN, M as FEET, F as FR
from parts import bilge_keel, rudder
from usn_cruiser import pole, yard_on
from usn_battleship import side, light_shield
from decks import Deck
from kriegsmarine import *
import random
import kriegsmarine as km
import bismarck as bk
from bismarck import fit, footband, knees, platform, shield, wall_at, arc_in, capstan
import kurfurst as kf, beowulf as bw, frithjof as fj, scharnhorst as sh, hipper
from hipper import raft, X_, nightsight, siren_
from raiders import *
from beowulf import tub, lifebuoy_

CAM = .018; K_ = Deck(L, CAM); MD, ME = K_.MD, K_.ME
def on(x, z): return MD(x, z)
LAMPS = []; D1, D2, D3, D4 = 8.9, 11.7, 13.2, 16.5                                     # superstructure deck, the after house's roof, the long houses' roofs and her bridge's floor, the deck over it
SH = 11.1                                                                              # where a long house's shoulders begin to slope
FP, FA_ = 17.4, 15.4                                                                   # her funnels' platforms
CZ, CY = -17.9, 6.9                                                                    # her catapult, the top of its rails
TWZ, TWY = -2.0, .5                                                                    # the Bismarck's tower, set back and up

# ---- her mountings ------------------------------------------------------------------------------------------
KINDS = km.KINDS
TT = [(58.4, 8.35), (40.26, 11.75), (-71.02, 7.55)]
S12 = [(11.9, 13.1, None, 0), (11.9, 4.2, D1, 0), (9.7, -41.0, None, pi)]; S12C = (-55.57, D1)
S55 = [(8.15, 11.2, D3), (6.4, -32.4, D3)]
S30 = [(9.94, 38.9, None, .6), (5.75, 31.7, D1, .8), (3.35, 20.9, 18.9, .5), (4.35, 18.0, bk.MB+TWY, pi/2), (2.9, -40.0, D2, 2.2), (5.6, 7.6, D3, 1.9)]
S20 = [(2.6, -3.6, FP, 2.4), (3.9, -91.6, None, 2.6)]
TUBES = (13.0, -5.6)
SEATS = [('t305t', 'Turret_1', 0, TT[0][1], TT[0][0], 0), ('t305tf', 'Turret_2', 0, TT[1][1], TT[1][0], 0), ('t305tf', 'Turret_3', 0, TT[2][1], TT[2][0], pi)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, v, a) in enumerate(S12): SEATS.append(('dp128', f'Five_{s}{i+1}', sg*x, (on(x, z) if v is None else v)+.4, z, a))
    for i, (x, z, v) in enumerate(S55): SEATS.append(('aa55', f'Flak55_{s}{i+1}', sg*x, v+.06, z, sg*pi/2))
    for i, (x, z, v, a) in enumerate(S30): SEATS.append(('aa30q', f'Flak30_{s}{i+1}', sg*x, (on(x, z) if v is None else v)+.06, z, sg*a))
    for i, (x, z, v, a) in enumerate(S20): SEATS.append(('aa20q', f'Vierling_{s}{i+1}', sg*x, (on(x, z) if v is None else v)+.06, z, sg*a))
    SEATS.append(('tt4h', f'Tubes_{s}', sg*TUBES[0], on(*TUBES)+.12, TUBES[1], 0))
SEATS.append(('dp128', 'Five_C', 0, S12C[1]+.4, S12C[0], pi))
SHEET = {'main': ['t305t', 't305tf'], 'sec': ['dp128'], 'names': ['Anton', 'Bruno', 'Caesar'], 'aa': [
    ('aa55', '5.5 cm Gerät 58', 55, 1.0, 6000, 'dp', (-.17, 1.57), ['Her 5.5 cm twins: one a side on her long houses, fore and aft. (Two more ride on the roofs of Bruno and Caesar', 'and are drawn with them.)'], 'dp'),
    ('aa30q', '3 cm Flak 103/38', 30, .25, 3000, 'aa', (-.17, 1.57), ['Twelve fourfold 3 cm: abreast Bruno, before her bridge, up her tower, by her fore funnel and on her after house.']),
    ('aa20q', '2 cm Flakvierling 38', 20, .1, 2000, 'quad', (-.17, 1.57), ['And four fourfold 2 cm, abaft her fore funnel and on her quarterdeck.'])]}
VIEWS = {'plan': ((-900, 14, -4), (0, 21, -4), 6.6), 'bow': ((92, 34, 200), (0, 8, 34), 32), 'quarter': ((-96, 40, -206), (0, 8, -34), 32), 'port': ((360, 20, 0), (0, 12, 0), 42), 'top': ((0, 370, 0), (0, 0, .01), 41),
         'bridge': ((40, 30, 66), (0, 15, 16), 38), 'low': ((36, 16, 52), (0, 12, 18), 40), 'towr': ((26, 38, 46), (0, 25, 16), 34), 'towr2': ((-28, 38, -14), (0, 24, 12), 38), 'mid': ((52, 30, 20), (0, 11, -6), 46), 'fun': ((34, 34, -30), (0, 14, 0), 42), 'waist': ((40, 24, -16), (0, 9, -18), 48),
         'after': ((36, 30, -84), (0, 11, -44), 40), 'aft2': ((-40, 26, -20), (0, 12, -40), 42), 'gun': ((18, 18, 68), (0, 11, 42), 42), 'step': ((30, 22, -102), (0, 8, -62), 44), 'fcsl': ((28, 26, 140), (0, 8, 100), 40), 'stern': ((34, 18, -176), (0, 6, -110), 32), 'under': ((46, -26, -150), (0, -3, -104), 30), 'side': ((70, 12, 0), (12, 8, -4), 46)}


def hers(): bk.on = hipper.on = on; [setattr(m, k, v) for m in (bw, fj, sh) for k, v in (('L', L), ('K_', K_), ('MD', MD), ('ME', ME), ('on', on), ('FR', FR), ('FEET', FEET), ('LAMPS', LAMPS))]
def back():
    import importlib
    for m in (sh, bw, kf, fj): importlib.reload(m)


def build():
    hers(); LAMPS.clear(); out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=46, camber=CAM, across=12, paint=lambda z: 'wood' if z < 111 else 'deck'); H.crease = 40; out.append(H)
    underwater(out); bw.sides(out); shifted(out, (bw, bk), bw.forecastle, L, CAM, 8.4); barbettes(out); deck_one(out); bridge(out); bridge_top(out)
    LAMPS.extend(q for q in shifted(out, (bk,), bk.tower_, L, CAM, TWZ, TWY, cut=[(.7, 2.4, 19.4, 21.9, 4.9, 11.6)]) if q[0] == 0)
    houses(out); funnels(out); waist_(out); cranes_(out); after_house(out); mainmast(out); stands(out); waist(out); shifted(out, (fj, bk), fj.quarterdeck, L, CAM, -8.3); after_deck(out); rigging(out); back()
    return out, stand(out, SEATS, KINDS, crease_by={'t305tf': 28, 't305t': 28, 'dp128': 28})


# ---- below her waterline -------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); m = FEET
    K_.screws(K, [(5.89*m, FR(-72), 2.6*m, 5.89*m, FR(-96.2), 2.36*m, ((FR(-94.0), 2.6*m, 6.0*m),), 10.0)])
    Y = -5.87; K.tube([Vector((0, Y, -88.0)), Vector((0, Y, -107.6))], .27, 18, 'hull'); K.lathe([(.95, 0), (.92, 4.0), (.78, 8.0), (.52, 11.4), (0, 11.4)], 0, Y, -93.4, '-z', 26, 'hull'); R = []
    for z in [lerp(-88, -104.4, i/16) for i in range(17)]:                                  # the web of plate her middle shaft runs out through
        t = (z+88)/-16.4; w = .5*max(0, 1-t)**.6+.07; h = L.y(L.foot(FR(z)))+.3; b = min(Y, h-.05); R.append([(w, b, z), (w*1.2, h, z), (-w*1.2, h, z), (-w, b, z)])
    K.loft(R, 'hull')
    rudder(K, [(-6.5, -110.7), (-4.4, -110.3), (-2.0, -110.0)], [(-6.5, -114.2), (-4.4, -114.9), (-2.0, -115.2)], 1.0, x=0); K.lathe([(.5, -2.6), (.5, -1.2)], 0, 0, -111.6, 'y', 20, 'hull')
    for s in (1, -1): rudder(K, [(-5.9, -100.2), (-4.0, -99.9), (-2.1, -99.7)], [(-5.9, -103.2), (-4.0, -103.7), (-2.1, -103.9)], .8, x=s*4.91); K.lathe([(.44, -2.9), (.44, -1.0)], s*4.91, 0, -101.4, 'y', 20, 'hull')
    bilge_keel(K, L, -38, 36, y=lambda z: -7.1+.0011*abs(z)**1.7, d=.8)


def barbettes(out):
    A = P('Barbettes'); out.append(A)
    for i, (z, y1) in enumerate(TT):
        K_.barbette(A, FR(z), y1-.3, 5.3, 5.36); fd = 1 if z > 0 else -1
        with A.at(T(0, 0, z) @ RY(0 if fd > 0 else pi)):
            if i == 1:
                for s in (1, -1):
                    for a in (.36, .74, 1.12): trunk(A, 5.3, D1-.1, 11.2, s*a, 1.0, .45)
                    A.push(RY(s*1.5)); A.rungs(0, D1+.3, 11.3, 5.3, 'z+', .42, .33, .11); A.pop(); A.push(RY(s*2.2)); A.port(0, 10.1, 5.3, 'z+', .17); A.pop()
                A.ring(5.34, .03, 0, 10.6, 0, 'y', 64, 4, 'grey')
        if i != 1: A.lathe([(5.42, on(5.4, z)-.3), (5.42, on(5.4, z)+.3), (5.37, on(5.4, z)+.3)], 0, 0, z, 'y', 64, 'dark'); [ready_box(A, s*4.6, on(4.6, z+fd*7.2), z+fd*7.2, 1.3, .8, .6, 0) for s in (1, -1)]


# ---- the low deck round Bruno and her bridge, the low deck aft ------------------------------------------------------------
F1 = [(6.85, 2.4), (6.85, 44.3), (4.9, 46.0), (3.9, 47.9), (0, 48.4)]
A1 = [(2.3, -60.4), (4.4, -59.0), (5.95, -55.6), (5.95, -44.0), (5.25, -42.2), (5.25, -36.5)]
def deck_one(out):
    A = P('Superstructure_Deck'); out.append(A); rl = lambda sg, q, v, **k: lines_on(A, [(sg*x, z) for x, z in q], v, **k)
    H = mirror(F1); A.prism(H, lambda x, z: on(x, z)-.06, D1-.06, 'grey', bottom=False, top=False); A.tube([(x*1.002, on(x, z)+.05, z) for x, z in H], .05, 5, 'dark', closed=True); footband(A, H, on); deck_plate(A, mirror([(7.05, 24.6), (7.05, 44.4), (5.05, 46.15), (4.0, 48.1), (0, 48.6)]), D1, .1, 'wood')
    fit(A, F1, on, D1-.1, [(0, .06, 's'), (0, .12, 'd'), (0, .19, 's'), (0, .25, 's'), (0, .31, 'g'), (0, .37, 's'), (0, .43, 'd'), (0, .49, 's'), (0, .55, 's'), (0, .6, 'g'), (0, .66, 's'), (0, .72, 'w'), (0, .78, 's'), (0, .84, 'd'), (0, .9, 's'), (0, .96, 'h'), (1, .5, 's'), (2, .5, 's'), (3, .25, 'g'), (3, .7, 's')])
    H = mirror(A1); A.prism(H, lambda x, z: on(x, z)-.06, D1-.06, 'grey', bottom=False, top=False); A.tube([(x*1.002, on(x, z)+.05, z) for x, z in H], .05, 5, 'dark', closed=True); footband(A, H, on); deck_plate(A, mirror([(2.4, -60.6), (4.55, -59.15), (6.15, -55.6), (6.15, -44.0), (5.45, -42.2), (5.45, -36.5)]), D1, .1, 'wood')
    fit(A, A1, on, D1-.1, [(0, .5, 's'), (1, .3, 's'), (1, .7, 'g'), (2, .06, 's'), (2, .16, 'd'), (2, .26, 's'), (2, .38, 'g'), (2, .5, 's'), (2, .6, 'b'), (2, .7, 's'), (2, .82, 'd'), (2, .93, 's'), (4, .3, 's'), (4, .7, 's')]); A.push(T(0, on(0, -60.4)+.1, -60.42) @ RY(pi)); A.door(0, 0, 0, 'z+', .75, 1.65); A.pop()
    for sg in (1, -1):
        rl(sg, [(6.95, 24.9), (6.95, 34.6)], D1, every=1.7); light_shield(A, side([(6.95, 34.8), (6.95, 44.2), (5.0, 46.0), (3.95, 47.95), (.03, 48.45)], sg), lambda a, b: D1, .62); rl(sg, [(5.4, -36.7), (5.4, -42.2), (6.08, -44.1), (6.08, -51.4)], D1, every=1.7)
        A.stairs((sg*7.5, on(7.5, 36.4), 36.4), (sg*7.5, D1, 33.9), .72); deck_plate(A, side([(6.8, 32.8), (7.95, 32.8), (7.95, 33.95), (6.8, 33.95)], sg), D1-.003, .09); rl(sg, [(7.9, 33.8), (7.9, 32.85), (7.0, 32.85)], D1, every=1.0)
        A.stairs((sg*6.6, on(6.6, -50.4), -50.4), (sg*6.6, D1, -47.9), .72); deck_plate(A, side([(5.9, -47.95), (7.05, -47.95), (7.05, -46.8), (5.9, -46.8)], sg), D1-.003, .09); rl(sg, [(6.98, -47.9), (6.98, -46.85), (6.1, -46.85)], D1, every=1.0)
        for x, z, r, h in ((6.2, 28.4, .36, .95), (5.9, 40.6, .34, .9), (4.4, 46.2, .3, .8), (4.7, -52.4, .36, .95), (5.3, -46.0, .32, .85), (3.0, -58.8, .32, .85)): mushroom(A, sg*x, D1, z, r*.8, h)
        for x, z, a in ((6.3, 36.9, sg*pi/2), (6.3, 38.6, sg*pi/2), (2.4, 47.0, 0), (5.3, -53.8, sg*pi/2), (4.75, -38.4, sg*pi/2)): ready_box(A, sg*x, D1, z, 1.15, .85, .52, a)
        cowl(A, sg*6.2, D1, 30.0, sg*1.2, .28, 1.55); cowl(A, sg*5.0, D1, -50.6, sg*2.2, .28, 1.55); hosereel(A, sg*6.3, D1, 26.6, sg*pi/2, .36, .56); cable_drum(A, sg*4.7, D1, -42.9, 0.0, .5, .8)
        light_shield(A, side([(2.35, -60.45), (4.5, -59.05), (6.05, -55.6), (6.05, -52.2)], sg), lambda a, b: D1, .62)
    ring_seat(A, 0, S12C[0], D1, D1+.4); lines_on(A, [(-2.3, -60.5), (2.3, -60.5)], D1, every=1.2)


# ---- her bridge: a flat-pointed block, its glazed bridge right round the front, an open one on its roof -----------------------
BL = [(6.85, 9.6), (6.85, 24.8), (3.55, 30.2), (1.2, 30.7), (0, 30.72)]
BU = [(6.0, 9.8), (6.05, 21.4), (5.45, 24.4), (3.35, 27.9), (1.25, 29.0), (0, 29.05)]
OB = [(4.9, 9.4), (4.9, 12.0), (6.7, 13.4), (6.7, 21.6), (6.0, 25.0), (3.65, 28.9), (1.35, 30.05), (0, 30.1)]
def bridge(out):
    B = P('Bridge'); out.append(B); B.crease = 24; m = mirror(BL); B.prism(m, D1-.01, D3-.06, 'grey', bottom=False, top=False); footband(B, m, D1); B.tube([(x*1.003, D1+.05, z) for x, z in m], .045, 5, 'dark', closed=True); [B.tube([(x*1.003, v, z) for x, z in m], .035, 4, 'grey', closed=True) for v in (11.05,)]
    fit(B, BL, D1, 11.0, [(0, .55, 's'), (0, .64, 'g'), (0, .72, 's'), (0, .8, 'd'), (0, .88, 's'), (0, .95, 'l'), (1, .1, 's'), (1, .28, 'd'), (1, .48, 's'), (1, .66, 'g'), (1, .86, 's'), (2, .3, 's'), (2, .75, 's')]); fit(B, BL, 11.05, D3-.1, [(0, .12, 's'), (0, .3, 's'), (0, .5, 's'), (0, .6, 'g'), (0, .7, 's'), (0, .82, 'G'), (0, .94, 's'), (1, .1, 's'), (1, .3, 's'), (1, .5, 'G'), (1, .7, 's'), (1, .9, 's'), (2, .25, 's'), (2, .7, 's')])
    g = [(7.2, 9.6), (7.2, 24.95), (3.75, 30.45), (1.25, 31.0), (0, 31.02)]; deck_plate(B, mirror(g), D3, .1, 'wood')
    u = mirror(BU); B.prism(u, D3-.01, D4-.08, 'grey', bottom=False, top=False); footband(B, u, D3); B.tube([(x*1.003, D3+.05, z) for x, z in u], .04, 5, 'dark', closed=True); [B.tube([(x*1.004, v, z) for x, z in u], 1, mat='grey', sq=(.05, .13), closed=True) for v in (D3+1.05, D3+2.3)]
    fit(B, BU, D3, D4-.15, [(0, .1, 's'), (0, .22, 'd'), (0, .36, 's'), (0, .5, 'g'), (0, .64, 's'), (0, .78, 'd')])
    for i, n in ((0, 0), (1, 3), (2, 4), (3, 2), (4, 1)):                                                 # the lights of her bridge, each in its frame under a lip, a clear-view disc in every other one
        for k in range(n):
            for sg in (1, -1):
                t = (k+.5)/n if i != 4 else .52
                with B.at(wall_at(B, D3+1.68, BU, i, t, sg)):
                    B.box(.8, .92, .06, 0, 0, .01, .02, 'grey'); B.cube(.64, .74, .03, 0, 0, .035, 'glass'); B.cube(.9, .045, .24, 0, .52, .12, 'grey'); [B.lathe([(.022, 0), (0, .024)], e*.36, c*.42, .04, 'z', 5, 'grey') for e in (-1, 1) for c in (-1, 1)]
                    B.cube(.64, .03, .03, 0, .02, .055, 'grey') if k % 2 else B.lathe([(.2, .05), (.175, .068), (0, .068)], 0, .02, 0, 'z', 18, 'glass')
    for sg in (1, -1):
        for z in (20.2, 18.6): B.push(T(sg*6.05, D3+1.68, z) @ RY(sg*pi/2)); B.box(.66, .8, .06, 0, 0, .01, .02, 'grey'); B.cube(.5, .62, .03, 0, 0, .035, 'glass'); B.cube(.74, .045, .2, 0, .45, .1, 'grey'); B.pop()
        # the gallery before the lights: a low screen on knees, sights and pelorus on it
        s = side([(7.12, 14.6), (7.12, 24.9), (3.7, 30.38), (1.22, 30.92), (.03, 30.94)], sg); shield(B, s, D3-.12, D3+.72, every=1.15); lines_on(B, [(sg*7.1, 9.8), (sg*7.1, 14.5)], D3, every=1.5)
        for x, z, a in ((6.6, 23.4, 1.4), (5.0, 27.6, .9), (2.4, 30.2, .4)): target_post(B, sg*x, D3, z, sg*a)
        for x, z in ((6.55, 19.0), (6.55, 15.4)): ready_box(B, sg*x, D3, z, .8, .7, .4, sg*pi/2)
        for z in [lerp(11.4, 23.8, k/6) for k in range(7)]: B.push(T(sg*6.85, 0, z)); B.side([(-.035, D3-.1), (.035, D3-.1), (.035, D3-.75), (-.035, D3-.75)], .3, sg*.1, mat='grey') if False else None; B.pop(); bracket(B, (sg*6.85, z), (sg*7.15, z), D3-.1, .5, .05)
        # the wing of her bridge, run out on pierced webs over her side
        a0, a1, v = 20.6, 22.5, D3-.02; q = [(7.0, a0), (11.3, a0), (11.65, a0+.35), (11.65, a1-.35), (11.3, a1), (7.0, a1)]; deck_plate(B, side(q, sg), v, .1); shield(B, side([(7.2, a0+.06), (11.25, a0+.06), (11.58, a0+.38), (11.58, a1-.38), (11.25, a1-.06), (7.2, a1-.06)], sg), v-.1, v+1.15, every=1.1)
        for z in (a0+.2, a1-.2):
            c = [(6.85, v-.1), (11.4, v-.1), (11.4, v-.26), (10.2, v-.42), (8.9, v-.9), (7.9, v-1.7), (6.85, v-2.3)]; w = [(sg*a, b) for a, b in c]; hs = [[(sg*a+k*math.cos(t), b+k*math.sin(t)) for t in [2*pi*i/12 for i in range(12)]] for a, b, k in ((7.35, v-1.55, .24), (7.7, v-.8, .3), (8.8, v-.56, .22), (9.8, v-.4, .13))]
            B.push(T(0, 0, z)); B.plate(w if sg > 0 else w[::-1], .05, holes=[h if sg > 0 else h[::-1] for h in hs], c=0, mat='grey'); B.pop()
        nightsight(B, sg*10.4, v, 21.55, sg); target_post(B, sg*11.1, v, 21.9, sg*pi/2); duckboard(B, sg*9.0, v, 21.55, 1.6, .9); B.box(.5, .4, .28, sg*11.74, v+.6, 21.55, .04, 'dark'); B.cube(.02, .28, .2, sg*11.9, v+.6, 21.55, 'glass'); lifebuoy_(B, sg*9.6, v+.55, a1-.02, sg) if False else None
        B.stairs((sg*7.6, D1+.0, 28.2), (sg*7.6, D3, 25.0), .7) if False else B.rungs(sg*6.85, D1+.3, D3+.2, 17.4, X_(sg), .42, .33, .13); tub(B, sg*S30[1][0], S30[1][1], 1.95, D1, 1.0, open_=sg*-pi/2); B.lathe([(1.1, -.02), (1.1, .06), (0, .06)], sg*S30[1][0], D1, S30[1][1], 'y', 32, 'grey')
    B.rungs(0, D1+.4, D3-.1, 30.72, 'z+', .42, .33, .12)


CT = [(1.35, 22.9), (1.95, 23.6), (2.0, 25.4), (1.5, 26.6), (.8, 27.1), (0, 27.15)]
def bridge_top(out):
    B = P('Bridge_Top'); out.append(B); B.crease = 24; deck_plate(B, mirror(OB), D4, .11, 'wood'); f = OB[2:]+[(-a, b) for a, b in OB[2:-1][::-1]]; shield(B, f, D4-.14, D4+1.2, every=1.1); windscreen(B, [(a, b) for a, b in f if b > 21], D4+1.2, .18, .3); knees(B, [(6.05, 13.6), (6.05, 21.4)], D4-.11, .62, 1.6, .7)
    for i in (2, 3):                                                                                        # knees under the lip of the roof's front
        for t in (.2, .5, .8):
            for sg in (1, -1): (a, b, w) = wallspot(BU[i-1], BU[i], t); bracket(B, (sg*a, b), (sg*(a+.72*math.sin(w)), b+.72*math.cos(w)), D4-.12, .5, .05)
    top = D4+1.75; r = lambda k, v: [(x*k, v, 25.0+(z-25.0)*k) for x, z in mirror(CT)]; B.loft([r(1, D4), r(1, top-.16), r(.95, top), r(.6, top+.05)], 'grey'); B.tube(r(1.004, top-.16), .035, 5, 'grey', closed=True); footband(B, mirror(CT), D4)
    for i, ts in ((1, (.3, .75)), (2, (.5,)), (3, (.5,)), (4, (.6,))):
        for t in ts:
            for sg in (1, -1):
                with B.at(wall_at(B, D4+1.28, CT, i, t, sg)): B.box(.56, .22, .14, 0, 0, .02, .03, 'grey'); B.cube(.42, .09, .03, 0, 0, .09, 'black'); B.cube(.66, .045, .18, 0, .16, .06, 'grey')
    B.lathe([(1.15, 0), (1.05, .1), (1.05, .32), (1.2, .4), (1.2, 1.25), (1.02, 1.55), (.5, 1.68), (0, 1.7)], 0, top, 24.7, 'y', 36, 'grey'); [B.lathe([(.3, 0), (.3, .95), (.36, 1.0), (.36, 1.4), (0, 1.44)], sg*1.05, top+.82, 24.7, 'x' if sg > 0 else '-x', 18, 'grey') for sg in (1, -1)]; [B.cube(.03, .36, .4, sg*2.51, top+.82, 24.7, 'glass') for sg in (1, -1)]; B.box(.5, .3, .3, 0, top+.95, 25.95, .04, 'grey'); B.cube(.36, .16, .02, 0, top+.95, 26.11, 'glass')
    for sg in (1, -1):
        for x, z, a in ((6.1, 20.4, 1.5), (5.2, 25.2, 1.0), (2.6, 28.6, .5)): target_post(B, sg*x, D4, z, sg*a)
        lines_on(B, [(sg*4.85, 9.5), (sg*4.85, 12.0), (sg*6.6, 13.4)], D4, every=1.2); pelorus(B, sg*4.3, D4, 26.6); lookout(B, sg*5.6, D4, 23.0, sg*1.2); voicepipes(B, sg*1.1, D4, 29.6, pi-sg*.3, 3); stand_box(B, sg*3.4, D4, 28.0, pi-sg*.6, 0); stand_box(B, sg*6.35, D4, 18.4, sg*-pi/2, 1); duckboard(B, sg*1.6, D4, 28.4, 1.8, .8); duckboard(B, sg*5.7, D4, 21.6, 1.0, 1.4); phone(B, sg*2.02, D4+1.1, 24.4, sg*pi/2); speaker(B, sg*4.9, D4+1.2, 26.7, sg*.6); ready_box(B, sg*6.0, D4, 14.6, .9, .75, .42, sg*pi/2); mushroom(B, sg*5.5, D4, 16.4, .26, .75)


# ---- the long houses her funnels stand on ------------------------------------------------------------------------------------------
HF = [(8.2, -10.1), (8.7, -9.6), (8.7, 1.2), (6.9, 2.6), (6.9, 9.8)]
HA = [(8.7, -36.4), (8.7, -26.5), (8.1, -25.5), (4.0, -25.3), (0, -25.25)]
def houses(out):
    A = P('Long_Houses'); out.append(A); A.crease = 24
    house(A, HF, None, SH, D3, 7.0, on, [(1, .07, 's'), (1, .18, 'd'), (1, .3, 'g'), (1, .4, 's'), (1, .52, 'G'), (1, .64, 's'), (1, .76, 'd'), (1, .9, 's'), (2, .5, 's')]); house(A, HA, None, SH, D3, 7.0, on, [(0, .08, 's'), (0, .2, 'd'), (0, .33, 'g'), (0, .45, 's'), (0, .56, 'G'), (0, .68, 's'), (0, .8, 'd'), (0, .92, 's'), (2, .3, 's'), (2, .7, 'd'), (3, .5, 'g')])
    for z, a in ((-10.12, pi), (-36.42, pi)):                                                                 # the after walls: a wide roller door for her planes' spares, a door and shutters either side
        A.push(T(0, on(0, z), z) @ RY(a)); A.box(5.0, 3.6, .12, 0, 2.0, .02, .03, 'grey'); [A.cube(4.7, .035, .05, 0, .5+.3*k, .09, 'grey') for k in range(11)]; [A.beam((s*2.62, .1, .06), (s*2.62, 4.0, .06), .14, .16, 'grey') for s in (-1, 1)]; A.lathe([(.26, -2.6), (.26, 2.6)], 0, 4.0, .2, 'x', 18, 'grey')
        for s in (1, -1): A.door(s*4.4, .1, .0, 'z+', .72, 1.65); grille(A, s*6.0, 2.3, .01, 0, 1.4, 1.0); A.port(s*7.2, 1.9, 0, 'z+', .17); A.port(s*5.2, 3.9, 0, 'z+', .17)
        A.pop()
    for sg in (1, -1):
        float_racks(A, 8.72, SH+.02, 7.05, D3-.02, (-8.6, -6.2, -3.8, -1.4), sg); float_racks(A, 8.72, SH+.02, 7.05, D3-.02, (-35.0, -29.6), sg) if False else float_racks(A, 8.72, SH+.02, 7.05, D3-.02, (-35.0, -29.4, -27.2), sg)
        for z in (-8.4, -6.2, -34.6): [raft(A, sg*5.9, D3+.02+.42*k, z, 1.5, 1.95) for k in range(2)]
        lines_on(A, [(sg*6.85, 9.4), (sg*6.85, 1.0)], D3, every=1.6) if False else None; lines_on(A, [(sg*6.9, -4.6), (sg*6.9, -10.0), (sg*.5, -10.0)], D3, every=1.6); lines_on(A, [(sg*.4, -36.3), (sg*6.9, -36.3), (sg*6.9, -34.9)], D3, every=1.6); lines_on(A, [(sg*6.9, -29.9), (sg*6.9, -25.6)], D3, every=1.6)
        for x, z, r, h in ((6.1, .2, .34, .9), (5.5, -1.7, .28, .75), (6.2, -26.9, .32, .85), (4.6, -35.4, .28, .75)): mushroom(A, sg*x, D3, z, r*.8, h)
        cowl(A, sg*5.9, D3, -2.9, sg*1.4, .3, 1.6); cowl(A, sg*5.2, D3, -25.9, sg*.6, .3, 1.6); ready_box(A, sg*4.9, D3, 9.0, 1.1, .85, .5, 0); ready_box(A, sg*4.2, D3, -35.6, 1.1, .85, .5, 0); hosereel(A, sg*6.3, D3, -4.3, sg*pi/2, .34, .52)
        A.stairs((sg*9.35, on(9.3, -30.9), -30.9), (sg*9.35, 9.6, -27.6), .7) if False else None; A.rungs(sg*8.7, on(8.7, -.6)+.3, SH, -.6, X_(sg), .42, .33, .13); A.rungs(sg*8.7, on(8.7, -30.9)+.3, SH, -30.9, X_(sg), .42, .33, .13)
        for z0, z1 in ((-9.0, .6), (-35.8, -27.2)): [A.tube([(sg*8.8, v, z0), (sg*8.8, v, z1)], .06, 8, 'grey') for v in (10.5, 10.72)]; [A.cube(.14, .36, .08, sg*8.77, 10.6, lerp(z0, z1, k/5), 'grey') for k in range(6)]
        # the after flak directors' balls, on straight towers let into the fore corners of the after house
        x, z = sg*9.1, -27.2; A.lathe([(1.5, on(9, z)-.1), (1.5, 14.0), (1.72, 14.4), (1.72, 14.6), (0, 14.6)], x, 0, z, 'y', 44, 'grey'); sphere(A, x, 14.58, z, 1.75, sg*pi/2, 1.35, 1.2); [A.ring(1.51, .024, x, v, z, 'y', 40, 4, 'grey') for v in (8.6, 10.8, 13.0)]; A.push(T(x, on(9, z)+.15, z) @ RY(sg*pi/2)); A.door(0, 0, 1.49, 'z+', .66, 1.55); A.pop(); A.push(T(x, 0, z) @ RY(sg*2.4)); A.rungs(0, 7.0, 14.2, 1.5, 'z+', .4, .33, .13); A.pop(); tower_gear(A, x, z, 1.5, 6.6, 13.9, (sg*.4,), random.Random(3+sg))


def funnels(out):
    kf.LAMPS = LAMPS; A = P('Funnel_Fore'); out.append(A); A.crease = 24; b = [(3.95, -4.7), (3.95, 4.4), (3.3, 7.3), (1.9, 8.9), (0, 9.5)]                       # her uptakes' casing: a tall house, its sides all shutters
    m = mirror(b); A.prism(m, D3-.01, FP-.1, 'grey', bottom=False, top=False); footband(A, m, D3); [A.tube([(x*1.003, v, z) for x, z in m], .03, 5, 'grey', closed=True) for v in (D3+.06, D3+2.1, FP-.35)]
    for sg in (1, -1): louvres(A, 3.96, D3+.45, D3+2.0, -4.3, .4, sg, 5, 4); louvres(A, 3.96, D3+2.3, FP-.5, -4.3, 4.2, sg, 5, 7); A.push(T(sg*3.96, D3+.1, 1.6) @ RY(sg*pi/2)); A.door(0, 0, 0, 'z+', .7, 1.62); A.pop(); A.port(sg*3.96, D3+1.45, 3.4, X_(sg), .17)
    A.push(T(0, 0, -4.72) @ RY(pi)); A.door(-1.6, D3+.1, 0, 'z+', .7, 1.62); A.pop(); A.push(T(0, 0, -4.7) @ RY(pi)); [grille(A, x, D3+2.9, .01, 0, 1.5, 1.1) for x in (-2.0, 0, 2.0)]; A.pop()
    pl = [(0, -5.6), (3.6, -5.6), (4.75, -4.6), (4.95, -3.4), (4.95, -1.2), (4.6, .2), (4.6, 5.0), (3.8, 7.9), (2.2, 9.7), (0, 10.3)]; kf.funnel(A, 3.6, 5.1, 3.55, FP-2.6, 19.7, 22.2, FP, pl, (), 1)
    knees(A, [(3.95, -4.4), (3.95, 4.2)], FP-.12, .62, 1.7, .6)
    for sg in (1, -1): A.lathe([(.95, -.02), (.95, .06), (0, .06)], sg*S20[0][0], FP, S20[0][1], 'y', 32, 'grey'); bracket(A, (sg*1.6, -4.7), (sg*1.6, -5.5), FP-.12, .9, .06); ready_box(A, sg*4.2, FP, .9, .8, .7, .4, sg*pi/2); siren_(A, sg*.8, FP+1.6, 8.9)
    A = P('Funnel_After'); out.append(A); A.crease = 24; bay = lambda z: kf.bay(z, 3.5, 7.1, 1.3); pl = [(0, -35.6), (2.6, -35.6), (3.4, -34.6), (3.7, -31.0)]+bay(-28.6)+[(3.0, -25.6), (1.4, -24.6), (0, -24.4)]
    kf.funnel(A, -30.0, 4.95, 3.3, D3-.05, 19.0, 21.7, FA_, pl, (-28.6,), 2, lx=5.8); kf.LAMPS = []
    for sg in (1, -1): ready_box(A, sg*1.5, FA_, -35.0, .8, .7, .4, 0)


# ---- the waist between her funnels ------------------------------------------------------------------------------------------------
GY = 12.1
def waist_(out):
    C = P('Catapult'); out.append(C); bollard_rail(C, CZ, .645, 12.4, CY, on); [turntable(C, s*9.2, CZ-3.4, 1.55, on) for s in (1, -1)]
    A = P('Boat_Grid'); out.append(A); boat_grid(A, -25.3, -10.1, [-4.6, -3.35, -2.0, -.65, .65, 2.0, 3.35, 4.6], GY, (-3.35, 0, 3.35)); deck_plate(A, mirror([(4.7, -12.5), (4.7, -10.1)]), GY+.03, .05, 'dark')
    for s in (1, -1): lines_on(A, [(s*4.72, -25.2), (s*4.72, -10.3)], GY, every=1.9); [A.tube([(s*4.55, GY-.3, z), (s*5.9, 9.4, z+d)], .09, 8, 'grey') for z, d in ((-24.9, -.35), (-10.5, .35))]
    F = P('Boats'); out.append(F)
    for x, cov in ((-3.35, 0), (3.35, 0)): launch(F, x, GY+.05, -13.4, 10.4, 2.5)
    launch(F, 0, GY+.05, -13.0, 9.4, 2.2); [pinnace(F, x, GY+.05, -22.0, 7.4, 1.9, c) for x, c in ((-3.4, False), (-1.15, True), (1.15, True), (3.4, False))]
    for s in (1, -1):                                                                                                # what stands on the deck under the grid
        for z in (-12.0, -14.2, -22.8): F.locker(s*2.6, on(2.6, z), z, 1.7, 1.1, .8, 0, 'grey')
        cable_drum(F, s*1.0, on(1, -23.9), -23.9, 0.0, .7, 1.0); mushroom(F, s*5.4, on(5.4, -12.4), -12.4, .3, .85); hatch(F, s*5.2, on(5.2, -22.9), -22.9, 1.05, 1.4); F.stairs((s*4.0, on(4, -13.4), -13.4), (s*4.0, on(4, -13.4)+.05, -13.3), .7) if False else None
    # a plane's trolley on the port turntable's track
    x, z = -9.2, CZ-3.4; v = on(9.2, z)+.12; F.box(1.5, .16, 1.9, x, v+.34, z, .03, 'grey'); [F.cyl(.17, .14, x+a*.62, v+.17, z+b*.7, 'x', 14, .02, 'dark') for a in (-1, 1) for b in (-1, 1)]; [F.side([(z+b*.6-.08, v+.42), (z+b*.6+.08, v+.42), (z+b*.6+.06, v+1.05), (z+b*.6-.06, v+1.05)], 1.1, x, mat='grey') for b in (-1, 1)]


def cranes_(out):
    for sg, nm in ((1, 'Crane_P'), (-1, 'Crane_S')):
        C = P(nm); out.append(C); x, z = sg*10.0, -12.9; v = on(10, z); C.lathe([(.95, -.05), (.95, .15), (.72, .3), (.66, 2.6), (.6, 6.4), (.82, 6.8), (.95, 6.9), (.95, 7.1), (0, 7.1)], x, v, z, 'y', 36, 'grey'); C.bolts(20, .86, x, v+.15, z, r=.03); [C.ring(r, .03, x, v+q, z, 'y', 32, 4, 'grey') for r, q in ((.67, 2.6), (.63, 4.6))]
        C.push(T(x, 0, z) @ RY(sg*pi/2)); C.rungs(0, v+.4, v+6.6, .66, 'z+', .4, .33, .14); C.pop(); C.push(T(x, 0, z) @ RY(pi+sg*.33)); hipper.jib_(C, v+7.1) if False else crane(C, 0, v+7.1, 0, 10.6, 2.6, sg); C.pop()


# ---- her after house, the director on it, her mast ------------------------------------------------------------------------------------
H2 = [(2.2, -50.6), (3.6, -49.9), (4.0, -48.8), (4.0, -36.5)]
def after_house(out):
    A = P('After_House'); out.append(A); A.crease = 24; m = mirror(H2); A.prism(m, D1-.01, D2-.08, 'grey', bottom=False, top=False); footband(A, m, D1); A.tube([(x*1.003, D1+.05, z) for x, z in m], .045, 5, 'dark', closed=True); fit(A, H2, D1, D2-.15, [(0, .5, 's'), (2, .06, 's'), (2, .17, 'd'), (2, .28, 's'), (2, .4, 'g'), (2, .52, 's'), (2, .62, 'G'), (2, .74, 's'), (2, .86, 'd'), (2, .95, 's')])
    A.push(T(0, D1+.1, -50.62) @ RY(pi)); A.door(0, 0, 0, 'z+', .75, 1.65); A.pop(); d = [(0, -52.4), (1.6, -52.2), (3.4, -51.2), (4.7, -49.2), (5.0, -47.2), (5.0, -36.6)]; deck_plate(A, mirror(d[1:]), D2, .11, 'dark'); knees(A, [(4.0, -48.6), (4.0, -37.0)], D2-.11, .95, 1.7, .7)
    s = [(4.95, -42.4), (4.95, -47.2), (4.65, -49.15), (3.36, -51.13), (1.58, -52.12)]; shield(A, s+[(-x, z) for x, z in s[::-1]], D2-.11, D2+1.1, every=1.15); [bracket(A, (q*.9, -50.6), (q*1.0, -52.1), D2-.12, 1.2, .06) for q in (-1, 1)]
    c = [(1.2, -47.9), (1.95, -47.1), (2.15, -45.4), (1.9, -43.6), (1.2, -42.7), (0, -42.5)]; r = lambda v, k: [(x*k, v, -45.2+(z+45.2)*k) for x, z in mirror(c)]; A.loft([r(D2, 1), r(D2+1.5, .97), r(D2+1.75, .85), r(D2+1.8, .5)], 'grey'); A.tube(r(D2+1.5, .975), .035, 5, 'grey', closed=True); footband(A, mirror(c), D2)
    for i, t in ((1, .5), (2, .5), (3, .5)):
        for sg in (1, -1):
            with A.at(wall_at(A, D2+1.08, c, i, t, sg)): A.box(.52, .2, .13, 0, 0, .02, .03, 'grey'); A.cube(.4, .09, .03, 0, 0, .085, 'black')
    A.lathe([(1.75, 0), (1.62, .1), (1.62, .4), (0, .4)], 0, D2+1.72, -45.2, 'y', 44, 'grey'); cupola(A, 0, D2+2.05, -45.2, 4.0, True, -1)
    for sg in (1, -1):
        lines_on(A, [(sg*4.9, -42.2), (sg*4.9, -36.8)], D2, every=1.5); x, z = S30[4][:2]; A.lathe([(1.1, -.02), (1.1, .06), (0, .06)], sg*x, D2, z, 'y', 32, 'grey'); ready_box(A, sg*4.4, D2, -43.6, .95, .8, .45, sg*pi/2); target_post(A, sg*3.7, D2, -49.6, sg*2.5); lookout(A, sg*4.2, D2, -47.0, sg*2.0); voicepipes(A, sg*1.3, D2, -51.8, sg*.2, 3); mushroom(A, sg*3.6, D2, -37.6, .26, .7); stand_box(A, sg*3.0, D2, -51.0, sg*.5, 0); lifebuoy_(A, sg*5.02, D2+.55, -45.6, sg)
        A.rungs(sg*4.0, D1+.3, D2, -44.6, X_(sg), .42, .33, .12); [raft(A, sg*4.75, D1+.02+.42*k, -40.6, 1.1, 1.9) for k in range(2)]


MZ, MA = -37.7, 16.4
def mainmast(out):
    N = P('Mainmast'); out.append(N); pole(N, (0, D2, MZ), (0, 27.4, MZ), table([(D2, .5), (20, .44), (27.4, .33)]), 22); N.lathe([(.8, 0), (.8, .1), (.55, .2), (.5, .5), (0, .5)], 0, D2, MZ, 'y', 28, 'grey')
    for q in (-1, 1): N.tube([(q*3.2, D2, -41.6 if False else -34.9+.0), (q*.28, 26.4, MZ+.2)], .2, 14, 'grey') if False else N.tube([(q*3.6, D2, -41.9), (q*.28, 25.6, MZ-.2)], .2, 14, 'grey'); N.lathe([(.42, 0), (.42, .08), (.28, .16), (.25, .4)], q*3.6, D2, -41.9, 'y', 20, 'grey'); [N.lathe([(.24, -.05), (.27, 0), (.24, .05)], q*lerp(3.6, .28, t), lerp(D2, 25.6, t), lerp(-41.9, MZ-.2, t), 'y', 14, 'grey') for t in (.25, .5, .75)]
    o = [(0, -40.4), (1.6, -40.2), (3.0, -39.0), (3.0, -37.0), (1.9, -35.9), (0, -35.7)]; m = o+[(-x, z) for x, z in o[1:-1][::-1]]; deck_plate(N, m, MA, .11, 'dark'); shield(N, m, MA-.1, MA+1.1, closed=True, every=1.1)
    for q in (-1, 1): [N.rod((q*.3, MA-1.8, MZ), (q*a, MA-.1, b), .07, 8, 'grey') for a, b in ((2.8, -38.6), (1.4, -36.1), (1.4, -40.0))]; target_post(N, q*2.4, MA, -37.4, q*1.8); target_post(N, q*1.4, MA, -39.6, q*2.7); speaker(N, q*1.0, MA+1.0, -36.0, q*.4)
    c = [(0, -39.6), (1.2, -39.4), (1.8, -38.6), (1.8, -36.9), (1.2, -36.2), (0, -36.0)]; m = c+[(-x, z) for x, z in c[1:-1][::-1]]; deck_plate(N, m, 21.8, .1, 'dark'); shield(N, m, 21.7, 23.0, closed=True, every=1.0); N.loft([[(x*k, v, MZ+(z-MZ)*k) for x, z in m] for v, k in ((20.9, .3), (21.7, .97))], 'grey')
    tower_gear(N, 0, MZ, .46, D2+.6, 20.6, (pi-.5, pi+.5), random.Random(5)); [N.lathe([(.44, -.06), (.52, -.05), (.52, .05), (.44, .06)], 0, v, MZ, 'y', 22, 'grey') for v in (14.4, 19.4, 24.6, 27.2)]; N.rungs(0, D2+.6, 27.0, MZ+.4, 'z+', .4, .34, .14)
    pole(N, (0, 26.2, MZ-.42), (0, 47.6, MZ-.42), table([(26.2, .27), (36, .2), (43, .12), (47.6, .05)]), 14); [N.cube(.34, .14, .6, 0, v, MZ-.2, 'grey') for v in (26.5, 27.2)]; yard_on(N, 36.6, MZ-.2, 5.5, .08); yard_on(N, 44.6, MZ-.3, 1.9, .05); N.tube([(0, 36.4, MZ-.7), (0, 36.8, MZ-5.6)], .07, 8, 'grey'); N.rod((0, 33.4, MZ-.6), (0, 36.6, MZ-3.4), .045, 6, 'grey'); [N.rod((q*2.8, 36.6, MZ-.2), (0, 34.8, MZ-.4), .04, 6, 'grey') for q in (-1, 1)]


# ---- the stands of her lighter guns, what lies along her decks -------------------------------------------------------------------
def stands(out):
    A = P('Gun_Stands'); out.append(A)
    for sg in (1, -1):
        for i, (x, z, v, a) in enumerate(S12): drum_stand(A, sg*x, z, 2.35, v, on, v+.4, 1.0) if v else (A.lathe([(2.42, on(x+2.3, z)-.1), (2.42, on(x, z)+.22), (2.3, on(x, z)+.28), (0, on(x, z)+.28)], sg*x, 0, z, 'y', 48, 'grey'), A.bolts(32, 2.36, sg*x, on(x, z)+.25, z, r=.026))
        x, z, v = S55[0]; o = ring_of(sg*x, z, 1.98, n=32); deck_plate(A, o, v+.004, .1); A.lathe([(.5, v-2.1), (1.0, v-1.5), (1.9, v-.12), (1.9, v-.08)], sg*x, 0, z, 'y', 36, 'grey'); tub(A, sg*x, z, 1.95, v, 1.1, open_=sg*-pi/2)
        x, z, v = S55[1]; tub(A, sg*x, z, 1.95, v, 1.1, open_=sg*-pi/2)
        for x, z, v in S55: A.lathe([(1.4, -.02), (1.4, .04), (1.32, .06), (0, .06)], sg*x, v, z, 'y', 36, 'grey')
        x, z = S30[0][:2]; v = on(x, z); A.lathe([(1.1, -.06), (1.1, .06), (0, .06)], sg*x, v, z, 'y', 32, 'grey'); tub(A, sg*x, z, 2.0, v, 1.05, open_=sg*-pi/2); ready_box(A, sg*x, on(x, z-2.8), z-2.8, 1.0, .8, .45, 0); ready_box(A, sg*x, on(x, z+2.8), z+2.8, 1.0, .8, .45, 0)
        x, z = S30[5][:2]; A.lathe([(1.1, -.02), (1.1, .06), (0, .06)], sg*x, D3, z, 'y', 32, 'grey')
        x, z = S20[1][:2]; v = on(x, z); A.lathe([(1.0, -.06), (1.0, .06), (0, .06)], sg*x, v, z, 'y', 32, 'grey'); tub(A, sg*x, z, 1.8, v, 1.0, open_=sg*-pi/2)
        x, z = TUBES; A.lathe([(1.42, -.1), (1.42, .06), (1.3, .12), (0, .12)], sg*x, on(x, z), z, 'y', 44, 'grey'); A.bolts(24, 1.36, sg*x, on(x, z)+.08, z, r=.024)


def waist(out):
    F = P('Lifelines'); out.append(F)
    for a, b in ((55, 8.4), (-11.4, -16.6), (-19.3, -60)): K_.lines(F, FR(a), FR(b), 1.8)
    K_.gear(F, [FR(z) for z in (46.0, 27.0, -26.0, -50.0)], [FR(z) for z in (43.0, 24.0, -29.0, -53.0)])
    for sg in (1, -1):
        for x, z, r, hh in ((10.8, 34.0, .45, 1.05), (11.4, 27.6, .4, 1.0), (12.4, -31.0, .45, 1.05), (12.0, 19.8, .4, 1.0), (11.8, -23.6, .45, 1.1), (8.0, -50.4, .4, 1.0), (9.6, 50.2, .42, 1.0)): mushroom(F, sg*x, on(x, z), z, r*.72, hh*.66)
        for x, z in ((9.2, 26.6), (9.0, -46.6), (9.6, 44.6), (11.0, -34.0)): hatch(F, sg*x, on(x, z), z, 1.05, 1.5)
        F.locker(sg*7.7, on(7.7, 21.0), 21.0, 1.6, .95, .6, sg*pi/2, 'grey'); cable_drum(F, sg*8.2, on(8, -48.9), -48.9, 0.0, .72, 1.1); cable_drum(F, sg*8.6, on(8, 42.4), 42.4, 0.0, .72, 1.1)
        x, z = sg*10.9, 31.0; F.whaleboat(x, on(11, z)+.75, z, 8.6, 2.3, 1.05, yaw=sg*-.2, cover=False, gripes=(-2.6, 2.6)); [(F.push(T(x, on(11, z), z) @ RY(sg*-.2)), F.side([(e-.1, 0), (e+.1, 0), (e+.08, .95), (e-.08, .95)], 1.8, 0, mat='grey'), F.pop()) for e in (-2.5, 2.5)]
        for e in (-3.4, 3.4): px, pz = sg*(ME(z+e)-.45), z+e; v = on(12.6, pz); F.lathe([(.2, 0), (.2, .08), (.12, .3), (.11, .9), (0, .9)], px, v, pz, 'y', 14, 'grey'); F.tube([(px, v+.2, pz), (px, v+2.4, pz), (px-sg*.3, v+2.95, pz), (px-sg*.9, v+3.2, pz), (px-sg*1.4, v+3.15, pz)], .085, 9, 'grey')
        for x, z in ((8.6, 24.6), (7.6, -53.6)): [raft(F, sg*x, on(x, z)+.05+.42*k, z, 1.5, 2.0) for k in range(3)]


def after_deck(out):
    F = P('After_Deck'); out.append(F)
    for sg in (1, -1):
        for x, z in ((8.6, -63.6), (8.2, -79.8), (6.4, -84.6)): mushroom(F, sg*x, on(x, z), z, .3, .7)
        for x, z in ((5.6, -64.8), (3.0, -82.2)): hatch(F, sg*x, on(x, z), z, 1.05, 1.5)
    K_.lines(F, FR(-60), FR(-62), 1.8)


def rigging(out):
    w = P('Rigging'); out.append(w); zp, zm = 12.0+TWZ+4.0, MZ-.42
    def span(a, b, sag=.4, r=.02, n=9):
        A, B = Vector(a), Vector(b); w.tube([A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)) for t in [i/n for i in range(n+1)]], r, 4, 'rail')
        for t in (.06, .94): c = A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.26), (.05, -.2), (.03, -.1), (.05, 0), (.03, .1), (.05, .2), (0, .26)], ax='y', seg=7, mat='dark'); w.pop()
    for q in (-1, 1):
        span((q*5.2, 36.6, zm+.2), (q*4.6, bk.TB+TWY+1.35, 10.4), .9); span((q*3.6, 36.6, zm+.2), (q*2.6, bk.TB+TWY+1.35, 9.95), .9); span((q*1.8, 44.6, zm+.1), (q*1.0, bk.TB+TWY+1.35, 9.95), .8)
        w.rod((q*.1, 44.4, zm), (q*5.4, 36.65, zm+.2), .012, 3, 'rail'); w.rod((q*.15, 26.0, zm-.2), (q*4.8, D2+1.1, -48.9), .016, 4, 'rail'); w.rod((q*.15, 27.0, zm+.3), (q*2.9, 21.2, -33.6), .016, 4, 'rail')
        for t in (.4, .65, .9): w.rod((q*5.5*t, 36.5, zm+.2), (q*(1.4+3.0*(t-.4)), MA+1.1, -39.6), .008, 3, 'rail')
