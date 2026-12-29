"""Steel Currents: Naval Battles. HMS Ajax, a Leander-class cruiser, as she was in the middle of the war: eight 6-inch in four
twins, eight 4-inch in four twins, two fourfold pom-poms, four twin Oerlikons and three singles, eight 21-inch tubes.

*From photographs* of her and her sisters Achilles, Leander and Orion, and pictures of older models of her: the one great funnel
her boilers were trunked into, pear-shaped in plan and spreading to its uptakes; the tall eight-sided bridge with a glazed shelter on
its front; the pole masts stepped between pairs of legs; the catapult abaft the funnel and the crane over it. *Worked out*:
her sections (ajax_lines.py) and what is on her walls. Her kit is her navy's (royalnavy.py, rncr.py, rnguns.py, rndd.py).
Metres: z from her middle, y from her water line."""
import types
from common import *
from hullform import FT
from ajax_lines import L, STATIONS, STERN, DR, BRK, f as FR
from parts import bilge_keel, rudder
from usn_cruiser import pole, yard_on, launch, lattice_crane
from usn_battleship import side
from decks import Deck
from kriegsmarine import *
from royalnavy import *
import random
import royalnavy as rn
import rnguns
import rndd
import rncr
import bismarck as bk
from bismarck import fit, footband, knees, wall_at, capstan, ov, shield
from kgv import starfish, ladder, raft_wall, raft_, panes, front, lobe, both, slab, X_, dct, hacs4
from rodney import lamp18
from fiji import aerial279, tear
import county as ct


class Decks(Deck):
    def MD(s, x, z): return s.L.deck(x, z)


ZB = L.zb; K_ = Decks(L, .02); MD, ME = K_.MD, K_.ME
UP = lambda x, z: L.deck(x, z, True)
def on(x, z): return MD(x, z)
bk.on = on
own = lambda f_: types.FunctionType(f_.__code__, globals(), f_.__name__, f_.__defaults__, f_.__closure__)
cutter, breakwater, tripod = own(ct.cutter), own(ct.breakwater), own(ct.tripod)
SD, CB, AH_, MDK, XD = 9.05, 13.95, 9.1, 7.95, 6.65         # her shelter deck, her bridge's floor, the roof of her after house, her pom-poms' deck, X's deck
KINDS = {**rn.KINDS, **rnguns.KINDS, **rndd.KINDS, **rncr.KINDS}
TT = [(53.14, 8.03), (43.085, 10.47), (-45.086, 7.8), (-56.391, 5.38)]
F4 = [(5.54, 11.59, 0), (5.54, 1.95, pi)]
TU = (6.29, -4.6); PM = (5.65, -28.4)
SEATS = [('bl6l', 'Turret_1', 0, TT[0][1], TT[0][0], 0), ('bl6l', 'Turret_2', 0, TT[1][1], TT[1][0], 0), ('bl6l', 'Turret_3', 0, TT[2][1], TT[2][0], pi), ('bl6l', 'Turret_4', 0, TT[3][1], TT[3][0], pi)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, a) in enumerate(F4): SEATS.append(('h102n', f'Four_{s}{i+1}', sg*x, on(x, z)+.1, z, a))
    SEATS += [('pom4', f'Pom_{s}', sg*PM[0], MDK+.03, PM[1], sg*pi/2), ('qr4', f'Tubes_{s}', sg*TU[0], UP(*TU)+.12, TU[1], pi), ('aa2n', f'Oer_{s}1', sg*6.85, on(6.85, 29.3)+.05, 29.3, sg*1.2), ('aa2n', f'Oer_{s}2', sg*3.36, AH_+.05, -32.4, sg*1.9), ('aa1n', f'Oer_{s}3', sg*1.95, on(1.95, -78.6)+.05, -78.6, pi-sg*.4)]
SEATS += [('vick05', 'MG_1', 0, 12.0, 38.6, 0), ('aa1n', 'Oer_X', 0, 11.35, -38.2, pi)]
SEATS.sort(key=lambda s: s[1])

SHEET = {'main': ['bl6l'], 'sec': ['h102n'], 'names': ['A', 'B', 'X', 'Y'], 'on': {}, 'aa': [
    ('pom4', '2-pdr Mk VIII', 40, .5, 3400, 'pom', (-.17, 1.40), ["Her two quadruple 2-pdr pom-poms, in their bandstands either side of her after house."]),
    ('vick05', '0.5 in Vickers Mk III', 13, .15, 1400, 'mg', (-.17, 1.40), ["Her fourfold 0.5 in, on its pedestal between B turret and her bridge."]),
    ('aa2n', '20mm Oerlikon twin', 20, .1, 1800, 'oer2', (-.1, 1.48), ["Her four twin Oerlikons: a pair on her forecastle deck abreast her bridge, and a pair", "on her after house."]),
    ('aa1n', '20mm Oerlikon', 20, .12, 1800, 'oer', (-.1, 1.48), ["And three singles: one in the tub over X turret, two at her stern."])]}
VIEWS = {'plan': ((-900, 14, -2), (0, 12, 0), 11.4), 'bow': ((76, 28, 142), (0, 7, 24), 32), 'quarter': ((-80, 32, -144), (0, 7, -22), 32), 'port': ((260, 16, 0), (0, 9, 0), 42), 'stbd': ((-260, 16, 0), (0, 9, 0), 42), 'top': ((0, 430, 0), (0, 0, .01), 24), 'bridge': ((28, 22, 58), (0, 13, 30), 36),
         'brsd': ((38, 18, 30), (0, 14, 28), 38), 'brbk': ((-24, 29, 2), (0, 14, 26), 42), 'brfr': ((5, 19, 66), (0, 14, 34), 26), 'mid': ((40, 25, 2), (0, 8, -6), 46), 'mid2': ((-34, 25, -32), (0, 8, -14), 46), 'after': ((28, 22, -58), (0, 9, -32), 44), 'fun': ((26, 24, 26), (0, 11, 6), 44), 'side': ((50, 9, 14), (8, 8, 12), 46),
         'under': ((34, -13, -116), (0, -3, -68), 34), 'fcsl': ((20, 21, 98), (0, 7, 66), 40), 'stern': ((24, 15, -112), (0, 4, -68), 34), 'top_': ((14, 28, 44), (0, 18, 28), 34), 'tub': ((26, 7, -14), (6, 5.2, -4), 40), 'cat': ((16, 20, -30), (0, 7, -10), 46)}
LAMPS = [(3.4, 10.75, 5.7, 1), (0, 12.35, -35.3, 0)]


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=40, up=9, across=12); H.crease = 40; out.append(H)
    dk(top, lambda z: 'wood' if z < 74 else 'deck'); dk(low, lambda z: 'wood')
    underwater(out); sides(out); break_(out); forecastle(out); barbettes(out); shelter(out); wings(out); bridge(out); tops(out); radar_house(out); foremast(out); uptakes(out); funnel(out); rafthouses(out); waist(out); catapult(out); crane_(out); boats(out); after(out); xhouse(out); control(out); mainmast(out); quarterdeck(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'bl6l': 28, 'h102n': 28, 'pom4': 30, 'qr4': 32})


# ---- below her waterline -------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); m = 1/FT; h = lambda y: (y+DR)*m
    K_.screws(K, [(4.0*m, FR(-44), h(-4.1), 4.95*m, FR(-60.3), h(-4.25), ((FR(-59.0), 3.4*m, 5.7*m),), 9.0), (1.9*m, FR(-55), h(-4.3), 2.7*m, FR(-71.4), h(-4.1), ((FR(-70.1), .7*m, 3.4*m),), 9.0)])
    q = [(-62, -5.75), (-68, -5.7), (-72.4, -5.4), (-73.0, -4.2), (-73.3, -2.0), (-68, -3.6), (-62, -5.4)]; K.loft([[(x, y, z) for z, y in q] for x in (-.18, .18)], 'hull')
    rudder(K, [(-5.7, -73.7), (-4.0, -73.6), (-1.75, -73.7)], [(-5.7, -78.6), (-4.4, -79.4), (-1.7, -79.5)], .56, x=0); K.lathe([(.33, -2.2), (.33, -.8)], 0, 0, -75.2, 'y', 20, 'hull')
    bilge_keel(K, L, -28, 27, y=lambda z: -4.65+.0012*abs(z)**1.65, d=.65)


# ---- on her side ---------------------------------------------------------------------------------------------------------
def sides(out):
    F = P('Hull_Fittings'); out.append(F); SH = L.sheer_at; F.tube([(0, y, L.z(L.stem((y-L.base)/FT))+.02) for y in [lerp(-5.0, 8.7, i/24) for i in range(25)]], .1, 8, 'hull'); up = [lerp(ZB, 83.4, i/110) for i in range(111)]; lo = [lerp(-80.4, ZB-.05, i/70) for i in range(71)]
    for sg in (1, -1):
        for zz in (up, lo): F.tube([(sg*(ME(z)+.012), SH(z)+.012, z) for z in zz], .05, 6, 'grey'); F.tube([(sg*(ME(z)-.26), MD(ME(z)-.26, z)+.045, z) for z in zz[2:-2]], 1, mat='grey', sq=(.05, .09))
        # her belt: three inches of it bolted on outside, its lips and butts
        a, b = -38.5, 17.6
        F.tube([(sg*(L.half(z, 2.2)+.03), 2.2, z) for z in [lerp(a, b, i/80) for i in range(81)]], 1, mat='grey', sq=(.09, .09)); [F.tube([(sg*(L.half(z, v)+.03), v, z) for v in [lerp(-1.0, 2.2, i/6) for i in range(7)]], 1, mat='grey', sq=(.09, .09)) for z in (a, b)]; [F.tube([(sg*(L.half(z, v)+.006), v, z) for v in (-.6, .8, 2.1)], .02, 4, 'grey') for z in range(-34, 17, 5)]
        for v, z0, z1 in ((4.5, 3, 80), (2.9, -78, 78)): F.tube([(sg*(L.half(z, v)+.004), v, z) for z in [lerp(z0, z1, i/80) for i in range(81)]], .016, 4, 'grey')
        for z0, z1, n, v in ((4, 78, 42, 5.05), (20, 74, 24, 2.85), (-76, -40, 16, 2.85), (-36, 0, 9, 3.0)): [side_port(F, L, sg, z, v+max(0, SH(z)-(6.3 if z > ZB else 3.85))*.75, .15) for z in [lerp(z0, z1, i/(n-1)) for i in range(n)]]
        for z in (73.6, 40, -12.4, -68):
            v = .7
            while v < SH(z)-.3: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.11), v, z-.2), (sg*(x+.11), v, z+.2), (sg*(x-.02), v, z+.2)], .016, 4, 'rail'); v += .34
        for z in (58, 47, 34, 14, 4, -9, -24, -41, -53, -65): h = SH(z)-.35; F.tube([(sg*(L.half(z, h)-.05), h, z), (sg*(L.half(z, h)+.09), h-.1, z), (sg*(L.half(z, 1.2)+.09), 1.2, z)], .042, 6, 'grey')
        for z in (31.2, -.6, -29.0): F.beam((sg*(L.half(z, 3.2)+.09), 3.3, z), (sg*(L.half(z, 1.0)+.1), .9, z), .22, .4, 'grey')
        F.tube([(sg*(L.half(z, 5.6)+.2), 5.6, z) for z in [lerp(46, 31, i/8) for i in range(9)]], .11, 10, 'wood'); [F.cube(.36, .1, .12, sg*(L.half(z, 5.6)+.08), 5.44, z, 'grey') for z in (44.5, 38.5, 32.5)]
        z0, z1 = -51.5, -57.6; v = SH(z0)-.1; F.stairs((sg*(L.half(z1, 1.0)+.55), .95, z1), (sg*(ME(z0)+.55), v, z0), .64); o = side([(ME(z0)-.02, z0-.1), (ME(z0)+1.0, z0-.1), (ME(z0)+1.0, z0+1.2), (ME(z0)-.02, z0+1.2)], sg); deck_plate(F, o, v+.03, .07); lines_on(F, [(sg*(ME(z0)+.95), z0-.1), (sg*(ME(z0)+.95), z0+1.15)], v+.03, h=.95, every=1.1)
        z = 48.6; v = SH(z); o = side([(ME(z)-.05, z-.6), (ME(z)+.9, z-.6), (ME(z)+.9, z+.6), (ME(z)-.05, z+.6)], sg); deck_plate(F, o, v-.02, .06); lines_on(F, [(sg*(ME(z)+.05), z-.55), (sg*(ME(z)+.85), z-.55), (sg*(ME(z)+.85), z+.55), (sg*(ME(z)+.05), z+.55)], v-.02, h=.95, every=.9)
        z = 79.4; v = SH(z)-1.5; x = L.half(z, v); a = math.atan2(L.half(z-.6, v)-L.half(z+.6, v), 1.2); b = math.atan2(L.half(z, v+.5)-L.half(z, v-.8), 1.3)
        with F.at(T(sg*(x+.08), v, z) @ RY(sg*(pi/2-a)) @ RX(b) @ Matrix.Scale(.72, 4)):
            F.lathe([(.74, -.28), (.9, -.1), (.9, .05), (.7, .15), (.6, .02), (.6, -.2)], 0, .1, 0, 'z', 26, 'grey'); F.lathe([(.6, 0), (0, 0)], 0, .1, 0, 'z', 20, 'black'); F.beam((0, .1, .12), (0, -1.75, .2), .3, .28, 'dark'); F.box(1.9, .42, .36, 0, -1.82, .22, .06, 'dark')
            for q in (-1, 1): F.side([(.06, -1.76), (.42, -1.76), (.37, -.85), (.24, -.5), (.09, -.85)], .3, q*.74, mat='dark')
    F.lathe([(.3, -.3), (.36, -.2), (.36, .2), (.3, .3), (.2, .24), (.2, -.24), (.3, -.3)], 0, SH(84)+.28, 83.95, 'z', 22, 'grey')


def break_(out):
    """The bulkhead across her at the end of her forecastle, its doors, the ladders up."""
    A = P('Break'); out.append(A); n = 14; X = [lerp(-1, 1, i/n) for i in range(n+1)]; e_ = L.half(ZB, L.upper_y(ZB))+.004; e0 = L.half(ZB, L.main_y(ZB))+.004
    V = [(x*e0, UP(x*e0, ZB)-.1, ZB-.02) for x in X]+[(x*e_, L.deck(x*e_, ZB, False)+.0, ZB-.02) for x in X]; A.add(V, [(i+1, i, i+n+1, i+n+2) for i in range(n)], 'grey')
    for sg in (1, -1):
        A.door(sg*3.0, UP(3, ZB)+.12, ZB-.03, 'z-', .66, 1.6); A.port(sg*4.6, UP(4.6, ZB)+1.45, ZB-.03, 'z-', .15); A.port(sg*7.3, UP(7.3, ZB)+1.45, ZB-.03, 'z-', .15); A.stairs((sg*4.1, UP(4, -2.0), -2.2), (sg*4.1, on(4, ZB+.1), ZB-.1), .62) if False else None; A.box(.5, .7, .24, sg*6.0, UP(6, ZB)+1.3, ZB-.16, .03, 'grey')
    A.beam((-e_, L.upper_y(ZB)-.02, ZB-.03), (e_, L.upper_y(ZB)-.02, ZB-.03), .06, .18, 'grey') if False else None


# ---- her forecastle ---------------------------------------------------------------------------------------------------------
def forecastle(out):
    F = P('Forecastle'); out.append(F)
    for sg in (1, -1):
        h, w = (sg*1.45, 78.2), (sg*1.35, 67.7); n = 28; F.cable([(lerp(h[0], w[0], i/n), on(1.4, lerp(h[1], w[1], i/n))+.12, lerp(h[1], w[1], i/n)) for i in range(n+1)], .08); capstan(F, sg*1.38, 66.7, .7)
        F.lathe([(.8, -.02), (.84, .08), (.68, .18), (.46, .18), (.42, .02), (0, .02)], sg*1.45, on(1.4, 78.8), 78.8, 'y', 26, 'grey'); F.lathe([(.46, 0), (.46, .13), (.33, .24), (.22, .24), (.22, .02), (0, .02)], sg*.9, on(1, 70.4), 70.4, 'y', 22, 'grey')
        for z in (75.6, 73.4): x = sg*1.42; F.box(.42, .28, .78, x, on(1.4, z)+.16, z, .03, 'grey'); F.beam((x, on(1.4, z)+.28, z), (x, on(1.4, z)+.6, z-.36), .07, .07, 'dark')
        o = [(sg*x, on(x, z)+.018, z) for x, z in ((.8, 65.6), (1.95, 65.6), (1.95, 71.6), (1.9, 77.9), (.95, 77.9), (.8, 71.6))]; F.add(o, [tuple(range(6)) if sg < 0 else tuple(range(6))[::-1]], 'deck')
        for x, z, r, hh in ((3.3, 65.2, .26, .72), (2.6, 63.2, .26, .7), (4.6, 57.6, .3, .8), (5.3, 50.2, .3, .8), (1.0, 81.2, .2, .55), (3.6, 71.4, .24, .7), (5.6, 54.6, .26, .75)): mushroom(F, sg*x, on(x, z), z, r*.85, hh)
        for x, z in ((3.7, 60.6), (2.0, 63.9)): hatch(F, sg*x, on(x, z), z, .85, 1.1)
        for x, z, a in ((4.7, 55.9, sg*.8), (4.3, 49.9, sg*.5)): ready_box(F, sg*x, on(x, z), z, .95, .8, .48, a)
        for x, z in ((5.0, 47.9), (5.8, 47.0)): cable_drum(F, sg*x, on(x, z), z, sg*.65, .42, .85)
        breakwater(F, [(5.95, 56.6), (2.0, 60.4), (0, 60.4)], .85, sg)
        x, z = sg*(ME(74.6)-.2), 74.6; F.box(.6, .46, .7, x, on(x, z)+.2, z, .05, 'grey', RY(-sg*.4)); F.beam((x, on(x, z)+.4, z), (x+sg*.8, on(x, z)+.68, z+.3), .14, .14, 'grey')
        paravane_(F, sg*6.3, on(6.3, 41)+.5, 40.8, 0.0); [F.box(.45, .4, .26, sg*6.3, on(6.3, z)+.16, z, .02, 'wood') for z in (41.8, 39.8)]
        for x, z, a in ((5.75, 34.4, sg*pi/2), (5.75, 26.2, sg*pi/2)): ready_box(F, sg*x, on(x, z), z, 1.0, .85, .45, a)
        for x, z in ((6.6, 36.4), (6.7, 14.6), (3.0, 13.9)): mushroom(F, sg*x, on(x, z), z, .22, .7)
        hosereel(F, sg*5.7, on(5.7, 32.6), 32.6, sg*pi/2, .32, .5)
    capstan(F, 0, 68.9, .55); hatch(F, 0, on(0, 64.6), 64.6, 1.0, 1.3); F.box(.8, .7, .8, 0, on(0, 59.2)+.35, 59.4, .05, 'grey'); F.box(.7, .5, .9, 0, on(0, 57.6)+.25, 57.7, .04, 'grey')
    a, b = 83.0, on(0, 83.0); F.tube([(.3, b, a), (.3, b+6.7, a+.1)], .05, 8, 'grey'); [F.rod((.3+q*.33, b, a-.85), (.3, b+2.3, a+.03), .024, 5, 'grey') for q in (1, -1)]; F.lathe([(.08, 0), (.11, .06), (0, .14)], .3, b+6.7, a+.1, 'y', 12, 'grey')
    K_.gear(F, [FR(z) for z in (80.8, 62.0, 50.2, 29.0)], [FR(z) for z in (70.6, 53.4, 9.4)])
    for sg in (1, -1): lines_on(F, [(sg*(ME(z)-.12), z) for z in [lerp(ZB+.2, 82.4, i/54) for i in range(55)]], lambda x, z: MD(x, z)-.01, every=1.7)
    lines_on(F, [(-7.9, ZB+.12), (7.9, ZB+.12)], lambda x, z: MD(x, z)-.01, every=1.6)


def barbettes(out):
    A = P('Barbettes'); out.append(A)
    for (z, y), b0 in zip(TT, (on(0, TT[0][0]), SD, XD, on(0, TT[3][0]))):
        A.lathe([(2.62, b0-.3), (2.62, y-.42), (2.71, y-.4), (2.71, y-.34), (0, y-.34)], 0, 0, z, 'y', 60, 'grey'); A.lathe([(2.72, b0-.08), (2.72, b0+.2), (2.62, b0+.22)], 0, 0, z, 'y', 60, 'dark')
        for i in range(12): a = 2*pi*(i+.5)/12; A.beam((2.63*math.cos(a), b0+.1, z+2.63*math.sin(a)), (2.63*math.cos(a), y-.44, z+2.63*math.sin(a)), .11, .02, 'grey')
        fd = 1 if z > 0 else -1; [ready_box(A, s*2.3, b0, z+fd*3.0, .75, .75, .45, s*fd*.6) for s in (1, -1)]


# ---- the shelter deck forward, with B's barbette rising through it ------------------------------------------------------------
W1 = [(5.1, 21.6), (5.1, 35.3), (4.2, 45.2), (3.6, 46.6), (2.4, 47.35), (.3, 47.45)]


def shelter(out):
    A = P('Forward_House'); out.append(A); A.crease = 27; o = both(W1); A.prism(o, lambda x, z: on(x, z)-.06, SD-.06, 'grey', bottom=False, top=False); footband(A, o, on); lip = [(5.2, 21.5), (5.2, 35.33), (4.3, 45.26), (3.68, 46.7), (2.45, 47.47), (.3, 47.57)]; deck_plate(A, both(lip), SD, .1, 'deck')
    fit(A, W1, on, SD-.1, [(0, .08, 'd'), (0, .2, 's'), (0, .33, 'g'), (0, .47, 's'), (0, .6, 'd'), (0, .74, 's'), (0, .9, 's'), (1, .12, 'd'), (1, .28, 's'), (1, .86, 's'), (2, .5, 's')]); [A.port(s*1.4, on(0, 47)+1.55, 47.42, 'z+', .15) for s in (1, -1)]; A.door(0, on(0, 47)+.1, 47.44, 'z+', .66, 1.5); [A.port(s*3.4, on(3, 21)+1.55, 21.58, 'z-', .15) for s in (1, -1)]; A.door(1.6, on(1.6, 21.6)+.1, 21.58, 'z-', .66, 1.55)
    rails(A, [(x*.985, z) for x, z in both(lip)], SD, closed=False, every=1.5, holes=[(0, 43.085, 2.9)])
    for sg in (1, -1):
        raft_wall(A, wall_at(A, 7.7, W1, 1, .56, sg), 1.45, 2.75, False)                                         # the big floats lashed along her side
        paravane_(A, sg*3.95, SD+.5, 38.9, sg*.08); [A.box(.42, .38, .24, sg*3.95, SD+.16, z, .02, 'wood') for z in (39.8, 38.0)]
        for x, z, a in ((3.3, 45.6, sg*.7), (3.9, 36.2, sg*pi/2), (4.3, 31.6, sg*pi/2)): ready_box(A, sg*x, SD, z, .95, .8, .45, a)
        for x, z in ((4.5, 34.4), (4.3, 27.4), (3.8, 41.2), (3.0, 46.4)): mushroom(A, sg*x, SD, z, .22, .65)
        for k in range(4): A.tube([(sg*(3.75-.0*k+(k % 2)*.17), SD+.12+.15*(k // 2), 45.6), (sg*(4.15+(k % 2)*.17), SD+.12+.15*(k // 2), 42.4)], .08, 8, 'canvas')
        cable_drum(A, sg*3.1, SD, 37.6, sg*.2, .4, .7); A.rungs(sg*4.64, on(5, 40)+.3, SD-.1, 40.3, X_(sg), .42, .33, .13)
        # the splinter plates curved round her fore Oerlikons
        arc = [(6.85+1.75*math.sin(t), 29.3+1.75*math.cos(t)) for t in [lerp(-1.5, 1.15, i/14) for i in range(15)]]; q = [(sg*x, z) for x, z in arc if x < ME(z)-.3]; b = on(6.85, 30); A.wall(q, lambda x, z: on(x, z)-.04, lambda x, z: b+1.3, .04); A.tube([(x, b+1.3, z) for x, z in q], .035, 5, 'grey'); A.lathe([(.55, -.03), (.55, .06), (0, .06)], sg*6.85, on(6.85, 29.3), 29.3, 'y', 26, 'grey'); ready_box(A, sg*5.7, on(5.7, 28.4), 28.3, .85, .75, .42, sg*pi/2)
        A.lathe([(.36, 0), (.4, .1), (.4, 1.35), (.22, 1.65), (0, 1.7)], sg*5.8, on(5.8, 22.6), 22.6, 'y', 20, 'grey')


def wings(out):
    """The two platforms out from her shelter deck over her side, each with a director on a post."""
    A = P('Director_Wings'); out.append(A); A.crease = 27; v = 9.95
    for sg in (1, -1):
        o = side([(4.6, 23.4), (7.9, 23.4), (7.9, 26.2), (4.6, 26.2)], sg); deck_plate(A, o, v, .1, 'deck'); shield(A, [(sg*x, z) for x, z in ((4.65, 23.45), (7.85, 23.45), (7.85, 26.15), (5.0, 26.15))], v-.55, v+.95, every=.95)
        for x, z in ((7.6, 23.6), (7.6, 26.0)): A.beam((sg*x, on(x, z), z), (sg*x, v-.1, z), .13, .13, 'grey')
        A.beam((sg*7.6, on(7, 24)+.1, 23.6), (sg*7.6, v-.6, 26.0), .07, .07, 'grey'); A.beam((sg*7.6, v-.6, 23.6), (sg*7.6, on(7, 24)+.1, 26.0), .07, .07, 'grey'); A.box(.05, .4, .4, sg*7.6, (on(7, 24)+v-.5)/2, 24.8, .02, 'grey'); A.beam((sg*5.1, SD-.3, 24.8), (sg*7.6, v-.2, 24.8), .1, .2, 'grey')
        A.lathe([(.42, v), (.42, v+1.35), (.6, v+1.5), (.6, v+1.58), (0, v+1.58)], sg*6.55, 0, 24.75, 'y', 28, 'grey'); A.push(T(sg*6.55, v+1.58, 24.75) @ Matrix.Scale(.72, 4)); hacs(A, 0, 0, 0, sg*pi/2); A.pop(); lamp18(A, sg*7.1, v, 26.0-.35, sg*1.4) if False else None
        A.box(1.3, 1.15, .9, sg*5.4, SD+.57, 22.6, .05, 'grey'); A.rungs(sg*6.0, on(6, 23)+.3, v-.1, 23.38, 'z-', .4, .33, .1); A.lathe([(.36+.075*math.cos(2*pi*k/8), .1+.075*math.sin(2*pi*k/8)) for k in range(9)], 0, 0, 0, 'z', 22, 'canvas', r=T(sg*7.9, v+.3, 24.8) @ RY(sg*pi/2))


# ---- her bridge: eight-sided, one flat-sided block from her shelter deck to the platform she was fought from ---------------------------
BR = [(1.6, 24.2), (3.75, 27.0), (3.75, 34.1), (1.95, 36.4), (.3, 36.4)]
TP = [(1.0, 24.15), (3.85, 26.9), (3.85, 34.4), (2.15, 37.35), (.3, 37.35)]


def bridge(out):
    B = P('Bridge'); out.append(B); B.crease = 27; o = both(BR); B.prism(o, SD-.02, CB-.06, 'grey', bottom=False, top=False); footband(B, o, SD); [B.tube([(x*1.003, v, z) for x, z in o], .028, 4, 'grey', closed=True) for v in (11.55,)]
    fit(B, BR, SD, 11.45, [(0, .5, 'd'), (1, .1, 's'), (1, .3, 'g'), (1, .5, 's'), (1, .7, 'd'), (1, .88, 's'), (2, .5, 's')]); fit(B, BR, 11.6, CB-.7, [(1, .72, 'p'), (1, .9, 'p')], base=None)
    # the dark band of windows round the back half of her wheelhouse, its forward ports under their brows
    panes(B, BR, 13.0, [(1, 9), (0, 2), (2, 3)], .52, .46); front(B, 36.41, 13.0, (-1.3, -.45, .45, 1.3), .56, .46)
    B.beam((3.82, SD+.9, 27.6), (3.82, 11.0, 30.6), .12, .5, 'grey'); B.beam((-3.82, SD+.9, 27.6), (-3.82, 11.0, 30.6), .12, .5, 'grey')          # the slanting trunks of cable up its sides
    deck_plate(B, both(TP), CB, .12, 'deck')
    for i in range(7): x = lerp(-1.8, 1.8, i/6); bracket(B, (x, 36.4), (x, 37.3), CB-.1, .9, .05)
    for sg in (1, -1):
        [bracket(B, (sg*x, z), (sg*(x+.55), z+.42), CB-.1, .8, .05) for x, z in ((3.3, 34.7), (2.6, 35.6))]
        q = [(sg*x, z) for x, z in TP[:4]]; shield(B, q, CB-.45, CB+1.2, every=.95); windscreen(B, [(sg*x, z) for x, z in TP[1:3]], CB+1.2)
        # what she is fought with: sights on their posts, lookouts in their chairs, a lamp
        with B.at(T(sg*2.95, CB, 32.6)): B.lathe([(.3, 0), (.3, .06), (.13, .12), (.11, 1.0), (0, 1.0)], ax='y', seg=18, mat='grey'); B.lathe([(.1, -1.25), (.14, -1.23), (.14, -1.0), (.1, -.95), (.1, .95), (.14, 1.0), (.14, 1.23), (.1, 1.25), (0, 1.25)], 0, 1.18, 0, 'z', 16, 'grey'); B.box(.3, .3, .34, 0, 1.15, 0, .04, 'dark')
        for z, a in ((27.6, 1.7), (30.4, 1.5)): lookout(B, sg*3.1, CB, z, sg*a)
        for x, z, a in ((3.0, 34.4, .8), (3.3, 29.0, 1.6)): target_post(B, sg*x, CB, z, sg*a)
        lamp18(B, sg*2.4, CB, 25.9, sg*2.3); phone(B, sg*3.68, CB+.75, 31.4, -sg*pi/2); voicepipes(B, sg*1.5, CB, 34.9, sg*.3, 3); duckboard(B, sg*2.6, CB, 33.6, .8, 1.4)
        # boxes for her spotting lamps let out of her side under the screen; a signal lamp's bracket
        B.box(.5, .8, .7, sg*3.98, 13.75, 31.2, .04, 'grey'); B.lathe([(.22, 0), (.22, .1), (0, .12)], 0, 0, 0, 'z', 18, 'glass', r=T(sg*4.24, 13.8, 31.2) @ RY(sg*pi/2)); B.box(.6, .06, .8, sg*4.0, 14.2, 31.2, .02, 'grey')
        B.rungs(sg*3.75, SD+.3, CB-.3, 28.2, X_(sg), .4, .33, .14); B.stairs((sg*4.35, SD, 25.2), (sg*3.3, SD+.0, 25.2), .5) if False else None
    # the glazed shelter across its front, roofed, its wings folded back along the sides
    pl = [(3.72, 33.2), (3.72, 34.45), (2.1, 37.22), (.3, 37.22)]; y0, y1 = CB+1.2, CB+2.05
    shield(B, [(2.15, 37.35), (0, 37.35), (-2.15, 37.35)], CB-.45, CB+1.2, every=.8)
    for (a, b), (c, d) in zip(both(pl[:3]), both(pl[:3])[1:]):
        l = math.dist((a, b), (c, d)); k = max(1, round(l/.62)); w = math.atan2(d-b, -(c-a))
        for i in range(k): t = i/k; B.beam((lerp(a, c, t), y0-.05, lerp(b, d, t)), (lerp(a, c, t), y1, lerp(b, d, t)), .05, .05, 'grey')
        for i in range(k): t = (i+.5)/k; B.push(T(lerp(a, c, t), (y0+y1)/2, lerp(b, d, t)) @ RY(w)); B.cube(l/k-.05, y1-y0-.06, .02, 0, 0, 0, 'glass'); B.pop()
        B.tube([(a, y1, b), (c, y1, d)], .035, 5, 'grey')
    r = [(3.9, 33.1), (3.9, 34.5), (2.2, 37.5), (.3, 37.5)]; inner = [(1.5, 35.0), (2.6, 34.0), (2.6, 33.1)]; ro = r[:1]+r[1:]+[(-x, z) for x, z in r[::-1]]+[(-x, z) for x, z in inner[::-1]]+inner; deck_plate(B, [(3.9, 33.1), (3.9, 34.5), (2.2, 37.5), (-2.2, 37.5), (-3.9, 34.5), (-3.9, 33.1), (-2.6, 33.1), (-2.6, 34.0), (-1.5, 35.0), (1.5, 35.0), (2.6, 34.0), (2.6, 33.1)], y1+.06, .06, 'grey')
    B.prism([(.95, 34.9), (.95, 36.6), (-.95, 36.6), (-.95, 34.9)], CB, CB+.1, 'wood'); us_ = lambda x, z: B.lathe([(.25, 0), (.25, .05), (.12, .12), (.1, .9), (.23, .95), (.25, 1.15), (.18, 1.32), (0, 1.36)], x, CB+.08, z, 'y', 20, 'dark'); us_(0, 36.2); us_(-.7, 35.2); us_(.7, 35.2)
    B.box(1.5, 1.0, .65, 0, CB+.5, 32.3, .04, 'grey'); B.box(1.6, .05, .75, 0, CB+1.02, 32.3, .02, 'wood'); B.box(.7, 1.9, 1.6, 0, CB+.95, 33.6, .04, 'grey') if False else None
    # her fourfold half-inch on its tall drum before the bridge, a ladder up to it
    x, z = 0, 38.6; B.lathe([(.42, SD-.02), (.42, 10.9), (1.12, 11.75), (1.12, 11.98), (0, 11.98)], x, 0, z, 'y', 32, 'grey'); shield(B, ring_of(x, z, 1.15, .9, 2*pi-.9, 22), 11.9, 12.75, every=.9); B.rungs(.0, SD+.3, 11.9, z+.44, 'z+', .38, .33, .1) if False else B.rungs(.42, SD+.3, 11.6, z, 'x+', .38, .33, .3); B.beam((0, 11.8, 37.5), (0, 11.8, 36.4), 1.0, .08, 'grey')


def tops(out):
    D = P('Directors'); out.append(D); D.crease = 28; z = 29.6; D.lathe([(1.2, CB-.02), (1.2, CB+1.25), (0, CB+1.25)], 0, 0, z, 'y', 44, 'grey'); D.lathe([(1.3, CB), (1.3, CB+.18), (1.2, CB+.2)], 0, 0, z, 'y', 44, 'dark'); D.push(T(0, CB+1.32, z-.1) @ Matrix.Diagonal((.78, .85, .8, 1.0))); dct(D, 0, 0, 1, True); D.pop(); D.rungs(1.2, CB+.2, CB+1.3, z, 'x+', .36, .3, .1)
    # behind it, a trunk through the back of her bridge that carries her high-angle director
    o = both([(1.0, 23.9), (1.55, 24.5), (1.35, 25.8), (.7, 26.2)]); D.prism(o, SD-.02, 15.75, 'grey', bottom=False); D.tube([(x, 15.75, zz) for x, zz in o], .03, 5, 'grey', closed=True); D.door(0, CB+.1, 26.2, 'z+', .56, 1.4); z = 25.0
    D.lathe([(.55, 15.7), (.55, 17.4), (.85, 17.75), (.85, 17.85), (0, 17.85)], 0, 0, z, 'y', 36, 'grey'); D.push(T(0, 17.85, z) @ Matrix.Scale(.8, 4)); hacs4(D, 0, 0, 0); D.pop(); D.rungs(0, 15.9, 17.8, z-.56, 'z-', .36, .3, .1)
    a = [(1.55*math.cos(t), z+1.55*math.sin(t)) for t in [2*pi*i/24 for i in range(24)]]; deck_plate(D, a, 17.4, .06, 'deck'); lines_on(D, a+[a[0]], 17.4, h=.9, every=.9)


def radar_house(out):
    """The panelled box abaft her bridge where her wireless and radar sets were kept, up on legs over the lobby below."""
    B = P('Radar_House'); out.append(B); B.crease = 27; h = [(1.9, 21.2), (1.9, 23.9)]; o = both(h); y0, y1 = 10.95, 13.55; B.prism(o, y0, y1, 'grey'); B.tube([(x, y1, z) for x, z in o], .035, 5, 'grey', closed=True); B.tube([(x, y0, z) for x, z in o], .035, 5, 'grey', closed=True)
    for s in (1, -1):
        for z in (21.9, 22.55, 23.2): B.beam((s*1.91, y0+.05, z), (s*1.91, y1-.05, z), .05, .06, 'grey')
        B.beam((s*1.92, 12.2, 21.25), (s*1.92, 12.2, 23.85), .05, .06, 'grey'); [B.beam((s*x, y0+.05, 21.17), (s*x, y1-.05, 21.17), .05, .06, 'grey') for x in (.05, .65, 1.25)]; B.beam((s*1.75, SD, 21.4), (s*1.75, y0, 21.4), .12, .12, 'grey'); B.beam((s*1.75, SD+.1, 21.4), (s*1.75, y0-.1, 23.7), .07, .07, 'grey')
        B.box(.7, .06, 1.1, s*.95, y1+.04, 22.0, .02, 'grey'); B.box(.7, .06, 1.1, s*.95, y1+.04, 23.2, .02, 'grey'); mushroom(B, s*1.5, y1, 21.6, .16, .5)
    o = both([(1.5, 22.6), (1.5, 24.2)]); B.prism(o, SD-.02, y0+.02, 'grey', bottom=False); B.door(1.5, SD+.1, 23.4, 'x+', .6, 1.5)


# ---- her foremast --------------------------------------------------------------------------------------------------------------------------
FM, MSF = 19.4, 25.6


def polemast(M_, y0, z, top, ys, legs, d, yard, yard2, r0=.3):
    """A pole mast between a pair of legs: its star platform, the topmast abaft it, its yards."""
    r = table([(y0, r0), (ys, r0*.86), (ys+1.2, r0*.8)]); pole(M_, (0, y0, z), (0, ys+1.3, z), r, 20); M_.lathe([(r0*1.8, 0), (r0*1.8, .1), (r0*1.2, .2), (0, .2)], 0, y0, z, 'y', 24, 'grey'); x1, y1, z1 = legs
    lg = lambda q, v: (q*lerp(x1, .16, (v-y1)/(ys-1.4-y1)), v, lerp(z1, z+d*.18, (v-y1)/(ys-1.4-y1)))
    for q in (1, -1): M_.tube([lg(q, y1), lg(q, ys-1.4)], r0*.62, 14, 'grey'); M_.lathe([(.36, 0), (.36, .1), (.22, .18), (0, .18)], *lg(q, y1), 'y', 18, 'grey')
    for v in (lerp(y1, ys, .36), lerp(y1, ys, .68)): M_.tube([lg(1, v), lg(-1, v)], .05, 7, 'grey'); [M_.tube([lg(q, v), (0, v, z)], .045, 7, 'grey') for q in (1, -1)]
    v = y1+.4
    while v < ys-1.8: x, y, zz = lg(1, v); M_.tube([(x+.1, y, zz-.16), (x+.24, y, zz-.16), (x+.24, y, zz+.16), (x+.1, y, zz+.16)], .013, 4, 'rail'); v += .36
    ladder(M_, lambda v: (0, z), y0+.6, ys-.2, r0*.9, -1); starfish(M_, z, ys, [(.55, z-1.25), (1.2, z-.7), (1.2, z+.7), (.55, z+1.25)])
    zt = z-.62; rt = table([(ys-1.3, .13), (ys+3, .1), (top, .04)]); pole(M_, (0, ys-1.4, zt), (0, top, zt), rt); [M_.box(.42, .26, .95, 0, v, z-.3, .04, 'grey') for v in (ys-1.1, ys+.95)]; ladder(M_, lambda v: (0, zt), ys+1.2, top-1.4, .12, -1)
    yard_on(M_, ys+.55, z+.4, yard, .065); yard_on(M_, yard2, zt-.14, yard*.4, .04); [lamp_(M_, q*.4, ys-.5, z+.28, 0) for q in (1, -1)]; aerial279(M_, top, zt)


def foremast(out): M_ = P('Foremast'); out.append(M_); M_.crease = 28; polemast(M_, on(0, FM), FM, 34.8, MSF, (2.65, on(2.6, 15.5), 15.5), -1, 5.0, 30.4)


# ---- her uptakes and her funnel -------------------------------------------------------------------------------------------------------------
UPT = [(2.35, -.3), (2.35, 13.2), (1.6, 14.4)]


def uptakes(out):
    A = P('Uptakes'); out.append(A); A.crease = 27; o = both(UPT[::1]); A.prism(o, lambda x, z: on(x, max(z, ZB+.01))-.06, 7.9, 'grey', bottom=False); footband(A, both([(2.35, ZB+.1), (2.35, 13.2), (1.6, 14.4)]), on); A.tube([(x, 7.9, z) for x, z in o], .035, 5, 'grey', closed=True)
    for s in (1, -1): [grille(A, s*2.36, 7.1, z, s*pi/2, 1.5, .9, lid=False) for z in (3.4, 6.6, 9.8)]; A.door(s*2.36, on(2.3, 12)+.1, 12.2, X_(s), .6, 1.35); A.port(s*2.36, 7.3, 1.6, X_(s), .14); mushroom(A, s*1.7, 7.9, 13.0, .22, .6); mushroom(A, s*1.7, 7.9, .5, .22, .6)
    A.box(3.4, .3, 1.6, 0, 7.98, 13.2, .05, 'grey'); [grille(A, s*.8, 7.0, 14.41, 0, 1.0, .8) for s in (1, -1)]


FU = 7.75                                                    # where she is broadest


def funnel(out):
    B = P('Funnel'); out.append(B); B.crease = 32; y0, v1 = 7.85, 18.2
    def ring(v, d=0.0):
        """Its outline at a height: pear-shaped, round before and drawn out aft; below, it spreads fore and aft to its uptakes."""
        t = min(1, max(0, (v-y0)/(12.95-y0))); t = t if t < 1 else 1; a, b = lerp(8.75, 6.7, t)+d, lerp(4.75, 1.75, t)+d; w = lerp(1.95, 1.62, t)+d; h = []
        for i in range(17): q = pi/2*i/16; h.append((w*math.sin(q)**.9, b*math.cos(q)))
        for i in range(1, 19): u = i/18; k = (1-u**1.9); h.append((w*(k*.86+.14*math.sqrt(max(0, 1-u*u))) if u < 1 else 0, -a*u))
        o = h+[(-x, z) for x, z in h[::-1][1:-1]]; return [(x, v, FU+z) for x, z in o]
    n = len(ring(y0)); B.loft([ring(y0-.02), ring(9.5), ring(11.2), ring(12.95), ring(13.1), ring(v1-.7), ring(v1-.6, .03), ring(v1-.42, .2), ring(v1-.12, .2), ring(v1, .04), ring(v1, -.08), ring(v1-2.4, -.1)], 'grey', caps=False)
    c = ring(v1-2.2, -.09); B.add(c, [tuple(range(n))[::-1]], 'black'); B.add(c, [tuple(range(n))], 'black'); B.tube(ring(v1-.27, .21), .035, 6, 'dark', closed=True); B.loft([ring(y0-.02, .1), ring(y0+.24, .1), ring(y0+.28, 0)], 'dark', caps=False)
    for v in (9.6, 11.3, 12.98, 14.6, 16.2): B.tube(ring(v, .014), 1, mat='grey', closed=True, sq=(.1, .045))
    for i in (4, 10, 15, 20, 25, 30): [B.tube([ring(v, .012)[j] for v in (y0+.4, 10.4, 12.95, v1-.8)], 1, mat='grey', sq=(.055, .03)) for j in (i, n-i)]
    B.tube(ring(v1-1.5, .3), .018, 5, 'rail', closed=True); a, b = ring(v1-1.5, 0), ring(v1-1.5, .3); [B.rod(a[i], b[i], .014, 4, 'rail') for i in range(0, n, 4)]
    # its cage, the divisions of its uptakes showing in its mouth
    r = ring(v1)
    for i in (6, 11, 16, 20, 24, 28): p, q = r[i], r[n-i]; B.tube([(lerp(p[0], q[0], t), v1+.55*math.sin(pi*t)*min(1, abs(p[0])/1.2+.2), p[2]) for t in [j/12 for j in range(13)]], .028, 5, 'dark')
    B.tube([(0, v1+.5*math.sin(pi*t)**.5*(1 if t < .6 else 1-(t-.6)*1.6), lerp(FU+1.75, FU-6.6, t)) for t in [j/18 for j in range(19)]], .028, 5, 'dark'); [B.box(2.3 if z > 5 else 1.5, .05, .06, 0, v1-1.2, z, .01, 'dark') for z in (6.2, 3.8)]
    # steam pipes up its front with the siren before them, a ladder and a gallery, pipes abaft
    F_ = lambda v: ring(v)[0][2]+.13
    for x in (-.5, -.17, .17, .5): top = v1-(.9 if abs(x) < .3 else 1.6); B.tube([(x, v, F_(v)-(.05 if abs(x) > .3 else 0)) for v in (y0+.1, 9.5, 11.2, 12.95, 13.4, top)], .085, 10, 'grey'); B.lathe([(.085, 0), (.125, .02), (.125, .1), (0, .12)], x, top, F_(top)-(.05 if abs(x) > .3 else 0), 'y', 12, 'grey')
    z = F_(15.6); B.box(1.2, .06, .85, 0, 15.3, z+.4, .01, 'grey'); lines_on(B, [(-.58, z), (-.58, z+.8), (.58, z+.8), (.58, z)], 15.3, h=.9, every=.7); B.lathe([(.07, 0), (.09, .3), (.24, .8), (.26, .85), (.2, .85), (.05, .3)], 0, 15.95, z+.1, 'z', 18, 'brass')
    for v in [13.2+.34*i for i in range(12)]: x = ring(v)[13][0]; zz = ring(v)[13][2]; B.tube([(x-.02, v, zz-.18), (x+.14, v, zz-.18), (x+.14, v, zz+.18), (x-.02, v, zz+.18)], .014, 4, 'rail')
    for x in (.0,): zb = lambda v: ring(v)[34 if False else 33][2]-.2; B.tube([(x, v, zb(v)-.12) for v in (y0+.1, 11.2, 12.95, 16.4)], .1, 10, 'grey')
    # the lamps' two platforms, out from its sides on their posts
    for sg in (1, -1):
        x, z, v = 3.4, 5.7, 10.75; B.lathe([(.4, on(3.4, z)), (.4, v-1.0), (1.28, v-.12), (1.28, v), (0, v)], sg*x, 0, z, 'y', 32, 'grey'); lines_on(B, [(sg*x+1.24*math.cos(t), z+1.24*math.sin(t)) for t in [2*pi*i/16 for i in range(17)]], v, h=.95, every=.8); B.beam((sg*1.7, v-.12, z), (sg*2.4, v-.12, z), .8, .1, 'grey'); B.rungs(sg*x, on(3.4, z)+.3, v-.2, z-.41, 'z-', .36, .33, .1)
        for p in ((sg*1.45, 17.0, FU+.6), (sg*1.2, 17.0, FU-3.4)): B.rod(p, (sg*7.6, on(7.6, p[2])+.1 if p[2] > ZB else UP(7.6, p[2])+.1, p[2]+(3.4 if p[2] > 6 else -1.8)), .012, 4, 'rail')


def rafthouses(out):
    """The round ready-use houses between her 4-inch guns, turned out at the head to carry a float each."""
    A = P('Ready_Houses'); out.append(A); A.crease = 27; z = 6.75
    for sg in (1, -1):
        c = 6.35; r = lambda q: [(sg*(c+q*math.cos(t)*.94), z+q*math.sin(t)) for t in [2*pi*(i+.5)/10 for i in range(10)]][::sg]; o, h = r(1.5), r(2.0); A.prism(o, lambda x, zz: on(x, zz)-.06, 9.2, 'grey', bottom=False, top=False); footband(A, o, on, .18); m = 10; V = [(x, 9.18, zz) for x, zz in o]+[(x, 9.62, zz) for x, zz in h]+[(x, 9.85, zz) for x, zz in h]; A.add(V, [(i+k, i+m+k, (i+1) % m+m+k, (i+1) % m+k) for k in (0, m) for i in range(m)], 'grey'); deck_plate(A, h, 9.66, .05, 'deck'); A.tube([(x, 9.85, zz) for x, zz in h], .032, 5, 'grey', closed=True)
        raft_(A, sg*c, 9.7, z, 1, 1.45, 2.7); A.push(T(sg*c, 0, z) @ RY(sg*pi/2)); A.port(0, 8.0, 1.42, 'z+', .15); A.pop(); A.push(T(sg*c, 0, z) @ RY(sg*2.2)); A.door(0, on(c, z)+.1, 1.46, 'z+', .58, 1.45); A.pop(); A.push(T(sg*c, 0, z) @ RY(sg*.95)); grille(A, 0, 7.9, 1.46, 0, .6, .6); A.pop()
        for x, zz, a in F4: A.lathe([(1.4, on(x, zz)-.05), (1.4, on(x, zz)+.1), (0, on(x, zz)+.1)], sg*x, 0, zz, 'y', 44, 'grey')
        for x, zz, a in ((3.4, 11.0, sg*pi/2), (3.4, 9.4, sg*pi/2), (3.4, 2.2, sg*pi/2), (7.5, 14.0, sg*pi/2)): ready_box(A, sg*x, on(x, zz), zz, 1.0, .8, .45, a)
        hosereel(A, sg*3.3, on(3.3, 15.3), 15.4, 0, .32, .5)


# ---- her waist: her tubes, the catapult, her crane -------------------------------------------------------------------------------------------
def waist(out):
    A = P('Waist'); out.append(A); A.crease = 27; w = [(2.2, -6.4), (2.2, ZB-.02)]; o = both(w); A.prism(o, lambda x, z: UP(x, z)-.06, 7.9, 'grey', bottom=False, top=False); footband(A, o, UP); deck_plate(A, both([(2.3, -6.5), (2.3, -.25)]), 7.95, .08, 'deck'); fit(A, w, UP, 6.4, [(0, .3, 'd'), (0, .7, 'g')]); fit(A, w, 6.2, 7.9, [(0, .5, 'p')])
    A.door(0, UP(0, -6.4)+.1, -6.4, 'z-', .66, 1.6); [A.port(s*1.4, UP(1, -6.4)+1.5, -6.4, 'z-', .15) for s in (1, -1)]; [rails(A, [(s*2.25, -5.2), (s*2.25, -.4)], 7.95, closed=False, every=1.4) for s in (1, -1)]
    for sg in (1, -1):
        raft_(A, sg*1.15, 7.97, -4.6, 2, 1.3, 2.4); x, z = TU; A.lathe([(1.35, UP(x, z)-.06), (1.35, UP(x, z)+.1), (0, UP(x, z)+.1)], sg*x, 0, z, 'y', 40, 'grey')
        for v in (.5, 1.15): A.lathe([(0, -3.3), (.12, -3.28), (.2, -3.1), (.262, -2.7), (.262, 1.6), (.2, 2.6), (.09, 3.2), (0, 3.22)], sg*2.55, UP(2.5, -10)+v, -13.2 if False else -3.6, 'z', 18, 'dark')
        for x, z, a in ((7.2, -9.2, sg*pi/2), (4.4, -18.4, 0), (7.2, -21.4, sg*pi/2), (3.6, -22.8, 0)): ready_box(A, sg*x, UP(x, z), z, 1.05, .85, .5, a)
        for x, z in ((3.6, -8.6), (6.9, -19.8), (4.6, -23.0), (7.4, -23.6)): mushroom(A, sg*x, UP(x, z), z, .24, .75)
        hatch(A, sg*5.4, UP(5.4, -20.0), -20.2, 1.0, 1.3)


def catapult(out):
    """The drum her catapult turns on, abaft her funnel."""
    C = P('Catapult'); out.append(C); C.crease = 28; z = -10.6; b = UP(0, z); C.lathe([(3.3, b-.1), (3.3, 6.3), (3.45, 6.36), (3.45, 6.5), (0, 6.5)], 0, 0, z, 'y', 14, 'grey'); C.lathe([(3.4, b-.05), (3.4, b+.2), (3.3, b+.22)], 0, 0, z, 'y', 14, 'dark'); C.lathe([(1.7, 6.5), (1.7, 6.7), (1.5, 6.8), (1.5, 8.3), (0, 8.3)], 0, 0, z, 'y', 40, 'grey'); C.bolts(28, 1.6, 0, 6.7, z, r=.03)
    # the girder itself, and the Walrus on it, are the game's own (seaplaneFits.js): it trains
    # the gallery either side of its beam, on the drum
    lines_on(C, [(3.3*math.cos(t), z+3.3*math.sin(t)) for t in [2*pi*i/14 for i in range(15)]], 6.5, h=.95, every=1.2) if False else None; C.rungs(3.24, b+.3, 6.4, z, 'x+', .4, .33, .12)


def crane_(out): C = P('Crane'); out.append(C); C.crease = 28; b = UP(0, -21.7); C.lathe([(1.15, b-.1), (1.15, b+1.4), (0, b+1.4)], 0, 0, -21.7, 'y', 36, 'grey'); lattice_crane(C, 0, b+1.4, -21.7, 0, 9.2, 6.0, 1.5, fall=(0.0, .6))  # her hooks hoisted clear of her scout


def boats(out):
    B = P('Boats'); out.append(B)
    for sg in (1, -1): cutter(B, sg, 6.75, 7.55, 20.0-.6, 8.23)
    for x, z, kind in ((6.75, -13.4, 'm'), (-6.75, -13.4, 'c'), (4.55, -13.2, 'w')):
        s = 1 if x > 0 else -1; b = UP(x, z); y = b+1.95
        if kind == 'm': launch(B, x, y, z, 9.4, 2.5, 1.25, 0, cover=False, cabin=True)
        else: B.whaleboat(x, y+.1, z, 9.0 if kind == 'c' else 7.9, 2.5 if kind == 'c' else 1.75, 1.1, cover=False)
        w = 1.0 if kind != 'w' else .7
        for e in (-2.7, 0, 2.7): B.box(2*w+.2, .2, .22, x, y-.12-(.0 if kind == 'm' else .25), z+e, .02, 'wood'); [B.beam((x+q*w, UP(x, z+e), z+e), (x+q*w, y-.1, z+e), .11, .11, 'grey') for q in (1, -1)]; B.beam((x-w, UP(x, z+e)+.1, z+e), (x+w, y-.35, z+e), .05, .05, 'grey')
        [B.beam((x+q*w, y-.35, z-2.7), (x+q*w, y-.35, z+2.7), .08, .14, 'grey') for q in (1, -1)]


# ---- abaft her crane: the house her pom-poms stand either side of ---------------------------------------------------------------------------
CH = [(2.0, -31.0), (2.0, -24.9)]
PH = [(3.4, -31.0), (7.7, -31.0), (7.85, -29.8), (7.85, -27.2), (6.9, -25.7), (4.3, -25.7)]
AH = [(2.1, -39.9), (4.75, -35.4), (3.8, -30.9)]


def after(out):
    A = P('After_House'); out.append(A); A.crease = 27; o = both(CH); A.prism(o, lambda x, z: UP(x, z)-.06, MDK-.05, 'grey', bottom=False, top=False); footband(A, o, UP); fit(A, CH, UP, MDK-.1, [(0, .55, 'd'), (0, .85, 'g')]); A.door(0, UP(0, -25)+.1, -24.9, 'z+', .66, 1.6); [A.port(s*1.3, UP(1, -25)+1.5, -24.9, 'z+', .15) for s in (1, -1)]
    deck_plate(A, both([(3.5, -31.0), (3.5, -24.8)]), MDK, .1, 'deck'); rails(A, [(3.4, -24.9), (-3.4, -24.9)], MDK, closed=False, every=1.3)
    for sg in (1, -1):
        # the pom-pom's bandstand: plated from deck to deck, its screen turned in at the back
        o = side(PH, sg); A.prism(o, lambda x, z: UP(x, z)-.06, MDK-.05, 'grey', bottom=False, top=False); deck_plate(A, o, MDK, .1, 'deck'); footband(A, o, UP); shield(A, [(sg*x, z) for x, z in PH[1:5]], MDK-.05, MDK+1.05, every=.9); shield(A, [(sg*x, z) for x, z in PH[:2]], MDK-.05, MDK+1.05, every=.9)
        fit(A, PH, UP, MDK-.1, [(0, .4, 'd'), (2, .5, 's'), (3, .5, 'g'), (4, .5, 'd')], sg=(sg,)); A.rungs(sg*7.85, UP(7.8, -28)+.3, MDK-.1, -29.2, X_(sg), .42, .33, .12); A.lathe([(1.5, MDK), (1.5, MDK+.03), (0, MDK+.03)], sg*PM[0], 0, PM[1], 'y', 40, 'grey')
        for x, z, a in ((3.0, -26.4, 0), (3.0, -30.2, 0), (4.6, -30.4, 0)): ready_box(A, sg*x, MDK, z, .85, .75, .42, a)
        A.lathe([(.5, MDK-.02), (.5, MDK+1.0), (0, MDK+1.0)], sg*2.9, 0, -25.4+.0, 'y', 26, 'grey') if False else None; A.lathe([(.4, UP(3.6, -23.7)), (.4, MDK+.1), (.55, MDK+.25), (0, MDK+.25)], sg*3.7, 0, -23.8, 'y', 26, 'grey'); pomdir(A, sg*3.7, MDK+.25, -23.8, sg*pi/2); A.beam((sg*3.4, MDK-.0, -24.8), (sg*3.6, MDK+.1, -24.1), .7, .07, 'grey')
        A.lathe([(.38, 0), (.42, .1), (.42, 1.5), (.26, 1.85), (0, 1.95)], sg*6.8, UP(6.8, -24.4), -24.5, 'y', 20, 'grey')
        raft_wall(A, T(sg*6.5, UP(6.5, -33.6)+1.75, -33.8) @ RY(sg*pi/2) @ RX(-.55), 1.35, 2.5, False); [A.beam((sg*6.0, UP(6, -34), -33.8+e), (sg*6.7, UP(6, -34)+1.4, -33.8+e), .08, .08, 'grey') for e in (-.7, .7)]; [A.beam((sg*7.0, UP(7, -34), -33.8+e), (sg*6.7, UP(6, -34)+1.4, -33.8+e), .08, .08, 'grey') for e in (-.7, .7)]
    # the taller house, six-sided, her second conning position on its roof
    o = both(AH); A.prism(o, lambda x, z: UP(x, z)-.06, AH_-.06, 'grey', bottom=False, top=False); footband(A, o, UP); lip = [(2.18, -40.04), (4.87, -35.42), (3.9, -30.76)]; deck_plate(A, both(lip), AH_, .1, 'deck'); fit(A, AH, UP, 6.5, [(0, .55, 's'), (0, .85, 'd'), (1, .15, 's'), (1, .4, 'd'), (1, .7, 's')]); fit(A, AH, 6.8, AH_-.1, [(0, .4, 'p'), (0, .75, 'p'), (1, .3, 'p'), (1, .6, 'g')])
    for sg in (1, -1):
        shield(A, [(sg*x, z) for x, z in ((3.9, -30.78), (4.55, -33.9))], AH_-.1, AH_+1.0, every=.9); rails(A, [(sg*x*.985, z) for x, z in ((2.18, -40.0), (4.87, -35.42), (4.55, -34.0))], AH_, closed=False, every=1.3); A.lathe([(.55, AH_), (.55, AH_+.05), (0, AH_+.05)], sg*3.36, 0, -32.4, 'y', 26, 'grey')
        ready_box(A, sg*2.2, AH_, -31.4, .8, .75, .42, 0); ready_box(A, sg*3.6, AH_, -35.9, .85, .75, .42, sg*2.0); mushroom(A, sg*1.6, AH_, -36.4, .2, .6); A.box(.8, .9, .8, sg*1.5, AH_+.45, -34.0, .05, 'grey')
    rails(A, [(3.8, -30.85), (-3.8, -30.85)], AH_, closed=False, every=1.3)


XH = [(1.3, -51.0), (2.9, -50.8), (4.9, -47.2), (5.3, -42.4), (4.7, -37.2), (3.9, -36.4)]


def xhouse(out):
    A = P('X_House'); out.append(A); A.crease = 27; o = both(XH); A.prism(o, lambda x, z: on(x, z)-.06, XD-.06, 'grey', bottom=False, top=False); footband(A, o, on); lip = [(1.33, -51.14), (2.97, -50.93), (5.02, -47.26), (5.42, -42.38), (4.8, -37.1), (3.95, -36.25)]; deck_plate(A, both(lip), XD, .1, 'deck')
    fit(A, XH, on, XD-.1, [(1, .3, 's'), (1, .7, 'd'), (2, .2, 's'), (2, .5, 'g'), (2, .8, 's'), (3, .2, 's'), (3, .45, 'd'), (3, .75, 's')]); A.door(0, on(0, -51)+.1, -51.0, 'z-', .66, 1.55); [A.port(s*.95, on(0, -51)+1.5, -51.0, 'z-', .14) for s in (1, -1)]
    for sg in (1, -1):
        rails(A, [(sg*x*.985, z) for x, z in lip], XD, closed=False, every=1.5)
        for x, z, a in ((4.0, -46.9, sg*2.6), (4.3, -40.2, sg*pi/2)): ready_box(A, sg*x, XD, z, .95, .8, .45, a)
        for x, z in ((4.4, -44.2), (2.2, -49.8), (3.3, -41.4)): mushroom(A, sg*x, XD, z, .22, .65)
        for k in range(4): A.tube([(sg*(4.75+(k % 2)*.16), XD+.11+.14*(k // 2), -46.4), (sg*(5.02+(k % 2)*.16), XD+.11+.14*(k // 2), -42.6)], .075, 8, 'canvas')
        cable_drum(A, sg*5.7, on(5.7, -38.6), -38.6, sg*pi/2, .42, .8); hosereel(A, sg*4.7, on(4.7, -52.0), -52.2, sg*.4, .32, .5)
        x = 4.0; A.stairs((sg*5.6, on(5.6, -35.0), -34.6), (sg*4.5, XD, -37.1), .6) if False else None


def control(out):
    """What stands on her after house: the tall post with her after lamp on it, the drum of an Oerlikon over X turret."""
    B = P('After_Control'); out.append(B); B.crease = 28; z = -35.3; B.lathe([(.55, AH_-.02), (.55, 11.6), (1.45, 12.2), (1.45, 12.35), (0, 12.35)], 0, 0, z, 'y', 32, 'grey'); lines_on(B, [(1.4*math.cos(t), z+1.4*math.sin(t)) for t in [2*pi*i/18 for i in range(19)]], 12.35, h=.95, every=.8); B.rungs(.55, AH_+.3, 12.2, z, 'x+', .36, .33, .1)
    for a in (.8, 2.4, 3.9, 5.5): B.beam((.55*math.cos(a), 11.2, z+.55*math.sin(a)), (1.3*math.cos(a), 12.2, z+1.3*math.sin(a)), .06, .08, 'grey')
    z = -38.2; o = [(1.05, -39.2), (1.05, -37.2)]; B.prism(both(o), AH_-.02, 10.4, 'grey', bottom=False); B.door(1.05, AH_+.08, -38.2, 'x+', .5, 1.15); B.lathe([(1.0, 10.35), (1.0, 10.8), (1.3, 11.2), (1.3, 11.32), (0, 11.32)], 0, 0, z, 'y', 32, 'grey'); shield(B, ring_of(0, z, 1.32, 0, 2*pi, 26), 11.25, 12.2, closed=True, every=.95) if False else shield(B, ring_of(0, z, 1.32, -2.5, 2.5, 26), 11.25, 12.2, every=.95)
    front(B, -37.19, 10.0, (-.6, 0, .6), .36, .26)


# ---- her mainmast ------------------------------------------------------------------------------------------------------------------------
MM, MSA = -32.9, 22.6
def mainmast(out): M_ = P('Mainmast'); out.append(M_); M_.crease = 28; polemast(M_, AH_, MM, 31.6, MSA, (2.45, MDK, -29.6), 1, 3.6, 27.4, .28); M_.tube([(0, 19.4, MM-.3), (0, 22.4, -37.2)], .075, 9, 'grey'); M_.rod((0, 22.3, -37.1), (0, 25.4, MM-.7), .012, 4, 'rail'); M_.tube([(.42, AH_, MM+.3), (.42, 14.6, MM+.3)], .12, 12, 'grey'); M_.lathe([(.12, 0), (.23, .08), (.23, .5), (.14, .57), (0, .57)], .42, 14.6, MM+.3, 'y', 16, 'dark')


# ---- her quarterdeck -----------------------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    Q = P('Quarterdeck'); out.append(Q)
    for sg in (1, -1):
        for x, z, r, h in ((5.9, -44.0, .26, .72), (5.4, -53.4, .28, .75), (4.7, -60.6, .28, .75), (4.1, -65.2, .28, .75), (3.0, -69.0, .26, .7), (2.7, -73.2, .24, .65)): mushroom(Q, sg*x, on(x, z), z, r*.85, h)
        for x, z, a in ((3.6, -61.8, sg*.4), (4.6, -50.8, sg*2.4)): ready_box(Q, sg*x, on(x, z), z, .95, .8, .48, a)
        hatch(Q, sg*2.6, on(2.6, -65.6), -65.6, .9, 1.2); cable_drum(Q, sg*2.6, on(2.6, -71.0), -71.2, 0, .42, .7); hosereel(Q, sg*4.8, on(4.8, -57.8), -57.8, sg*pi/2, .32, .5)
        x = 4.55; Q.push(T(sg*x, on(x, -62.4)+.2, -63.6) @ RY(sg*.17)); [Q.beam((e, 0, -2.8), (e, 0, 2.8), .08, .18, 'wood') for e in (-.36, .36)]; [Q.beam((-.36, .04, z), (.36, .04, z), .08, .05, 'wood') for z in [-2.6+.4*i for i in range(14)]]; Q.pop()
        # the tubs her two after Oerlikons stand in
        x, z = 1.95, -78.6; b = on(x, z); Q.lathe([(.55, b-.02), (.55, b+.05), (0, b+.05)], sg*x, 0, z, 'y', 24, 'grey'); shield(Q, ring_of(sg*x, z, 1.18, *((1.2, pi+2.2) if sg > 0 else (pi-2.2, 2*pi-1.2)), 22) if False else ring_of(sg*x, z, 1.18, *((-.9, pi+.3) if sg > 0 else (pi-.3, 2*pi+.9)), 22), b-.02, b+1.0, every=.95); ready_box(Q, sg*2.0, on(2, -76.6), -76.6, .75, .7, .4, 0)
        x, z = sg*(ME(-69)-.55), -69.0; v = on(4, z); Q.lathe([(.18, 0), (.18, .08), (.11, .26), (.1, .8), (0, .8)], x, v, z, 'y', 14, 'grey'); Q.tube([(x, v+.2, z), (x, v+2.2, z), (x+sg*.18, v+2.6, z), (x+sg*.75, v+2.8, z), (x+sg*1.2, v+2.7, z)], .07, 9, 'grey')
        with Q.at(T(sg*.75, on(.7, -81.4), -81.4)): Q.box(.7, .12, 1.7, 0, .06, 0, .02, 'grey'); [Q.cyl(.22, .7, 0, .34, e, 'x', 16, .03, 'grey') for e in (-.55, 0, .55)]; [Q.rod((s*.36, .1, e), (s*.36, .62, e), .025, 5, 'grey') for s in (1, -1) for e in (-.8, .8)]
    capstan(Q, 0, -67.4, .62); hatch(Q, 0, on(0, -72.6), -72.6, 1.0, 1.3); hatch(Q, 0, on(0, -63.0), -63.0, 1.1, 1.4); Q.box(1.1, .5, 1.4, 0, on(0, -75.6)+.25, -75.6, .04, 'grey')
    a, b = -82.2, on(0, -82.2); e = .0+.35; Q.tube([(e, b, a), (e, b+6.6, a-.75)], .05, 8, 'grey'); [Q.rod((x, b, a+z), (e, b+2.4, a-.2), .026, 5, 'grey') for x, z in ((.05, 1.0), (.65, 1.0))]; Q.lathe([(.08, 0), (.11, .06), (0, .14)], e, b+6.6, a-.75, 'y', 12, 'grey')
    K_.gear(Q, [FR(z) for z in (-77.0, -58.4, -34.0)], [FR(z) for z in (-73.8, -48.0)]); zz = [lerp(-80.6, ZB-.4, i/46) for i in range(47)]
    for sg in (1, -1): lines_on(Q, [(sg*(ME(z)-.12), z) for z in zz], lambda x, z: MD(x, z)-.01, every=1.7)
    lines_on(Q, both([(ME(-80.6)-.12, -80.6), (1.85, -82.0), (1.1, -83.0), (0, -83.4)]), lambda x, z: MD(x, z)-.01, every=1.4)


# ---- her aerials and halyards ----------------------------------------------------------------------------------------------------------------
def rigging(out):
    W = P('Rigging'); out.append(W); w = lambda a, b, r=.014, sag=0.0, n=8: [W.rod(tuple(lerp(a[k], b[k], i/n)-(sag*4*(i/n)*(1-i/n) if k == 1 else 0) for k in range(3)), tuple(lerp(a[k], b[k], (i+1)/n)-(sag*4*((i+1)/n)*(1-(i+1)/n) if k == 1 else 0) for k in range(3)), r, 3, 'rail') for i in range(n)]
    fz, mz = FM+.4, MM+.4
    for q in (1, -1):
        w((q*2.2, MSF+.6, fz), (q*1.7, MSA+.7, mz), sag=.6, n=12); w((q*4.0, MSF+.6, fz), (q*3.0, MSA+.7, mz), sag=.7, n=12); w((q*4.4, MSF+.55, fz), (q*4.6, SD+.4, 22.0), n=2); w((q*3.9, MSF+.55, fz), (q*4.2, SD+.4, 22.0), n=2); w((q*3.3, MSF+.55, fz), (q*3.8, SD+.4, 22.0), n=2)
        w((q*.1, MSF-.4, FM), (q*7.6, on(7.6, 13)+.1, 13.4), n=3); w((q*.1, 30.0, FM-.6), (q*7.7, on(7.7, 15)+.1, 15.2), n=3); w((q*.1, MSA-.3, MM), (q*4.9, XD+.1, -40.0), n=3); w((q*.1, 27.0, MM-.6), (q*5.0, XD+.1, -43.6), n=3)
    w((0, 34.2, FM-.6), (.3, on(0, 83)+6.5, 83.0), sag=.8, n=14); w((0, 31.0, MM-.6), (.35, on(0, -82)+6.3, -82.9), sag=.6, n=12)
