"""Steel Currents: Naval Battles. HMS Dido, name ship of the anti-aircraft cruisers, as her class was in 1942: ten 5.25-inch in
five twins, three stepped up forward and two aft, two fourfold pom-poms, four fourfold half-inch, three Oerlikons, six 21-inch tubes.

*From photographs* of her and her sisters Sirius, Euryalus and Naiad, and pictures of older models of her class: the flat-fronted block
of her bridge, wider aft than forward, with its open top; its two platforms swept back over her waist; the raking tripods and
the two raking funnels; the boats in her waist between the gun platforms. *Worked out*: her sections (dido_lines.py) and
what is on her walls. Her kit is her navy's (royalnavy.py, rnguns.py, rndd.py). Metres: z from her middle, y from her water line."""
import types
from common import *
from hullform import FT
from dido_lines import L, STATIONS, STERN, DR, BRK, f as FR
from parts import bilge_keel, rudder
from usn_cruiser import pole, yard_on, launch
from usn_battleship import side
from decks import Deck
from kriegsmarine import *
from royalnavy import *
import royalnavy as rn
import rnguns
import rndd
import bismarck as bk
from bismarck import fit, footband, knees, wall_at, capstan, shield
from kgv import starfish, ladder, raft_wall, raft_, panes, front, both, slab, X_, dct, hacs4
from rodney import lamp18
from fiji import aerial279
import county as ct


class Decks(Deck):
    def MD(s, x, z): return s.L.deck(x, z)


ZB = L.zb; K_ = Decks(L, .02); MD, ME = K_.MD, K_.ME
UP = lambda x, z: L.deck(x, z, True)
def on(x, z): return MD(x, z)
bk.on = on
own = lambda f_: types.FunctionType(f_.__code__, globals(), f_.__name__, f_.__defaults__, f_.__closure__)
cutter, breakwater, tripod = own(ct.cutter), own(ct.breakwater), own(ct.tripod)
SD, QD, CB, PD, AD, DD = 8.5, 10.7, 15.35, 6.05, 6.3, 8.85   # B's deck, Q's deck, her compass platform, the gun platforms in her waist, X's deck, the roof of her after control house
KINDS = {**rn.KINDS, **rnguns.KINDS, **rndd.KINDS}
TT = [(53.28, 7.08), (45.16, 8.92), (36.78, 11.16), (-42.47, 6.79), (-50.45, 4.55)]
TU = (5.91, -21.42); PM = (5.24, -13.54); V1 = (6.05, 2.5); V2 = (6.05, -28.2); O1 = (2.9, -5.76)
SEATS = [('qf525', f'Turret_{i+1}', 0, y, z, 0 if z > 0 else pi) for i, (z, y) in enumerate(TT)]
for sg, s in ((1, 'P'), (-1, 'S')):
    SEATS += [('pom4', f'Pom_{s}', sg*PM[0], PD+.03, PM[1], sg*pi/2), ('tt3b', f'Tubes_{s}', sg*TU[0], UP(*TU)+.1, TU[1], pi), ('vick05', f'MG_{s}1', sg*V1[0], PD+.02, V1[1], sg*pi/2), ('vick05', f'MG_{s}2', sg*V2[0], AD+.02, V2[1], sg*pi/2), ('aa1n', f'Oer_{s}1', sg*O1[0], 6.5, O1[1], sg*pi/2)]
SEATS += [('aa1n', 'Oer_X', 0, 9.0, -13.14, pi)]
SEATS.sort(key=lambda s: s[1])

SHEET = {'main': ['qf525'], 'sec': [], 'names': ['A', 'B', 'Q', 'X', 'Y'], 'on': {}, 'aa': [
    ('pom4', '2-pdr Mk VII quad', 40, .6, 3000, 'pom', (-.17, 1.40), ["Her two quadruple 2-pounders abreast her after funnel."]),
    ('vick05', '0.5-inch Vickers quad', 13, .1, 1500, 'mg', (-.17, 1.40), ["Her quadruple 0.5-inch Vickers abreast her fore funnel and aft."]),
    ('aa1n', '20mm Oerlikon', 20, .12, 1800, 'oer', (-.17, 1.48), ["And her single Oerlikons."])]}
VIEWS = {'plan': ((-900, 14, -2), (0, 12, 0), 10.6), 'bow': ((72, 28, 134), (0, 7, 22), 32), 'quarter': ((-76, 32, -136), (0, 7, -20), 32), 'port': ((250, 16, 0), (0, 9, 0), 40), 'stbd': ((-250, 16, 0), (0, 9, 0), 40), 'top': ((0, 410, 0), (0, 0, .01), 23), 'bridge': ((26, 22, 54), (0, 12, 26), 36),
         'brsd': ((38, 19, 20), (0, 13, 19), 38), 'brbk': ((-22, 28, -4), (0, 13, 18), 42), 'brfr': ((5, 21, 56), (0, 14, 26), 26), 'mid': ((36, 24, 8), (0, 7, -2), 46), 'mid2': ((-30, 24, -30), (0, 8, -14), 46), 'after': ((26, 20, -52), (0, 8, -32), 44), 'fun': ((26, 22, 20), (0, 10, 2), 44), 'side': ((44, 10, 20), (7, 7, 14), 46),
         'under': ((32, -12, -108), (0, -3, -63), 34), 'fcsl': ((20, 21, 94), (0, 7, 62), 40), 'stern': ((24, 15, -106), (0, 4, -64), 34), 'top_': ((13, 26, 36), (0, 17, 20), 34), 'tub': ((26, 8, -24), (5, 5.2, -15), 40), 'waist': ((18, 16, 14), (3, 5, -2), 46), 'step': ((22, 16, 62), (0, 8, 44), 40)}
LAMPS = [(2.2, 9.9, -21.9, 1)]


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=40, up=9, across=12); H.crease = 40; out.append(H)
    dk(top, lambda z: 'wood' if z < 70 else 'deck'); dk(low, lambda z: 'wood')
    underwater(out); sides(out); break_(out); forecastle(out); barbettes(out); shelter(out); wings(out); bridge(out); tops(out); foremast(out); uptakes(out); funnels(out); islands(out); midhouse(out); boats(out); pomhouses(out); casing(out); after(out); control(out); mainmast(out); quarterdeck(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'qf525': 28, 'pom4': 30, 'tt3b': 32})


# ---- below her waterline -------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); m = 1/FT; h = lambda y: (y+DR)*m
    K_.screws(K, [(3.6*m, FR(-41), h(-3.6), 5.17*m, FR(-58.0), h(-2.95), ((FR(-56.8), 4.4*m, 5.9*m),), 9.4), (1.7*m, FR(-52), h(-3.9), 2.9*m, FR(-66.7), h(-3.05), ((FR(-65.5), 1.1*m, 3.7*m),), 9.4)])
    q = [(-59, -5.08), (-64, -5.05), (-68.2, -4.7), (-68.9, -3.8), (-69.3, -1.9), (-65, -3.0), (-59, -4.8)]; K.loft([[(x, y, z) for z, y in q] for x in (-.17, .17)], 'hull')
    rudder(K, [(-5.05, -69.6), (-3.4, -69.5), (-1.3, -69.6)], [(-5.05, -74.2), (-3.8, -74.9), (-1.25, -75.0)], .52, x=0); K.lathe([(.3, -1.7), (.3, -.6)], 0, 0, -71.0, 'y', 20, 'hull')
    bilge_keel(K, L, -24, 25, y=lambda z: -4.15+.0013*abs(z)**1.65, d=.6)


# ---- on her side ---------------------------------------------------------------------------------------------------------
def sides(out):
    F = P('Hull_Fittings'); out.append(F); SH = L.sheer_at; F.tube([(0, y, L.z(L.stem((y-L.base)/FT))+.02) for y in [lerp(-4.4, 7.9, i/24) for i in range(25)]], .1, 8, 'hull'); up = [lerp(ZB, 77.4, i/90) for i in range(91)]; lo = [lerp(-75.4, ZB-.05, i/90) for i in range(91)]
    for sg in (1, -1):
        for zz in (up, lo): F.tube([(sg*(ME(z)+.012), SH(z)+.012, z) for z in zz], .05, 6, 'grey'); F.tube([(sg*(ME(z)-.26), MD(ME(z)-.26, z)+.045, z) for z in zz[2:-2]], 1, mat='grey', sq=(.05, .09))
        # her belt, three inches of it outside her plating, lower forward than aft of the break in it
        a, b = -36, 24
        F.tube([(sg*(L.half(z, 2.3)+.03), 2.3, z) for z in [lerp(a, b, i/80) for i in range(81)]], 1, mat='grey', sq=(.09, .09)); [F.tube([(sg*(L.half(z, v)+.03), v, z) for v in [lerp(-1.0, 2.3, i/6) for i in range(7)]], 1, mat='grey', sq=(.09, .09)) for z in (a, b)]; [F.tube([(sg*(L.half(z, v)+.006), v, z) for v in (-.6, .8, 2.2)], .02, 4, 'grey') for z in range(-31, 24, 5)]
        F.tube([(sg*(L.half(z, v)+.02), v, z) for z, v in [(lerp(24, 77.0, i/70), lerp(4.25, 5.6, (i/70)**1.3)) for i in range(71)]], .045, 6, 'grey')                                   # the knuckle along her bow
        for v, z0, z1 in ((3.2, -74, 72),): F.tube([(sg*(L.half(z, v)+.004), v, z) for z in [lerp(z0, z1, i/80) for i in range(81)]], .016, 4, 'grey')
        for z0, z1, n, v in ((17, 72, 32, 5.15), (27, 66, 20, 2.75), (-71, -38, 14, 2.75), (-34, 10, 12, 3.05)): [side_port(F, L, sg, z, v+max(0, SH(z)-(6.2 if z > ZB else 4.0))*.7, .15) for z in [lerp(z0, z1, i/(n-1)) for i in range(n)]]
        for z in (69.0, 38, -9.6, -63):
            v = .7
            while v < SH(z)-.3: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.11), v, z-.2), (sg*(x+.11), v, z+.2), (sg*(x-.02), v, z+.2)], .016, 4, 'rail'); v += .34
        for z in (55, 45, 33, 19, 9, -4, -19, -33, -45, -56): h = SH(z)-.35; F.tube([(sg*(L.half(z, h)-.05), h, z), (sg*(L.half(z, h)+.09), h-.1, z), (sg*(L.half(z, 1.2)+.09), 1.2, z)], .042, 6, 'grey')
        F.tube([(sg*(L.half(z, 5.0)+.2), 5.0, z) for z in [lerp(33, 21, i/8) for i in range(9)]], .11, 10, 'wood'); [F.cube(.36, .1, .12, sg*(L.half(z, 5.0)+.08), 4.84, z, 'grey') for z in (31.8, 27, 22.2)]                                # a boom stowed along her side
        # her bulwark round the waist
        zz = [lerp(-17.2, ZB-.02, i/30) for i in range(31)]; q = [(sg*(ME(z)-.02), z) for z in zz]; F.wall(q, lambda x, z: SH(z)-.06, lambda x, z: 4.95, .045); F.tube([(x, 4.95, z) for x, z in q], .045, 6, 'grey'); [F.beam((sg*(ME(z)-.05), 4.05, z), (sg*(ME(z)-.05), 4.9, z), .1, .05, 'grey') for z in zz[2:-1:2]]
        z0, z1 = -46.6, -52.4; v = SH(z0)-.1; F.stairs((sg*(L.half(z1, 1.0)+.55), .95, z1), (sg*(ME(z0)+.55), v, z0), .64); o = side([(ME(z0)-.02, z0-.1), (ME(z0)+1.0, z0-.1), (ME(z0)+1.0, z0+1.2), (ME(z0)-.02, z0+1.2)], sg); deck_plate(F, o, v+.03, .07); lines_on(F, [(sg*(ME(z0)+.95), z0-.1), (sg*(ME(z0)+.95), z0+1.15)], v+.03, h=.95, every=1.1)
        z = 43.0; v = SH(z); o = side([(ME(z)-.05, z-.6), (ME(z)+.8, z-.6), (ME(z)+.8, z+.6), (ME(z)-.05, z+.6)], sg); deck_plate(F, o, v-.02, .06); lines_on(F, [(sg*(ME(z)+.05), z-.55), (sg*(ME(z)+.75), z-.55), (sg*(ME(z)+.75), z+.55), (sg*(ME(z)+.05), z+.55)], v-.02, h=.95, every=.9)
        z = 73.2; v = SH(z)-1.45; x = L.half(z, v); a = math.atan2(L.half(z-.6, v)-L.half(z+.6, v), 1.2); b = math.atan2(L.half(z, v+.5)-L.half(z, v-.8), 1.3)
        with F.at(T(sg*(x+.08), v, z) @ RY(sg*(pi/2-a)) @ RX(b) @ Matrix.Scale(.68, 4)):
            F.lathe([(.74, -.28), (.9, -.1), (.9, .05), (.7, .15), (.6, .02), (.6, -.2)], 0, .1, 0, 'z', 26, 'grey'); F.lathe([(.6, 0), (0, 0)], 0, .1, 0, 'z', 20, 'black'); F.beam((0, .1, .12), (0, -1.75, .2), .3, .28, 'dark'); F.box(1.9, .42, .36, 0, -1.82, .22, .06, 'dark')
            for q in (-1, 1): F.side([(.06, -1.76), (.42, -1.76), (.37, -.85), (.24, -.5), (.09, -.85)], .3, q*.74, mat='dark')
    F.lathe([(.3, -.3), (.36, -.2), (.36, .2), (.3, .3), (.2, .24), (.2, -.24), (.3, -.3)], 0, SH(77.8)+.26, 77.95, 'z', 22, 'grey')


def break_(out):
    """The bulkhead across her at the end of her forecastle, abaft her bridge: its doors, the ladders up."""
    A = P('Break'); out.append(A); n = 14; X = [lerp(-1, 1, i/n) for i in range(n+1)]; e_ = L.half(ZB, L.upper_y(ZB))+.004; e0 = L.half(ZB, L.main_y(ZB))+.004
    V = [(x*e0, UP(x*e0, ZB)-.1, ZB-.02) for x in X]+[(x*e_, L.deck(x*e_, ZB, False), ZB-.02) for x in X]; A.add(V, [(i+1, i, i+n+1, i+n+2) for i in range(n)], 'grey')
    for sg in (1, -1): A.door(sg*1.6, UP(2, ZB)+.12, ZB-.03, 'z-', .66, 1.55); A.port(sg*2.8, UP(3, ZB)+1.4, ZB-.03, 'z-', .15); A.port(sg*6.6, UP(6.6, ZB)+1.4, ZB-.03, 'z-', .15); A.stairs((sg*5.4, UP(5, 12), 12.0), (sg*5.4, on(5.4, ZB+.1), ZB-.05), .66); A.box(.5, .7, .24, sg*3.7, UP(4, ZB)+1.25, ZB-.16, .03, 'grey')


# ---- her forecastle ---------------------------------------------------------------------------------------------------------
def forecastle(out):
    F = P('Forecastle'); out.append(F)
    for sg in (1, -1):
        h, w = (sg*1.35, 72.4), (sg*1.35, 64.2); n = 24; F.cable([(lerp(h[0], w[0], i/n), on(1.4, lerp(h[1], w[1], i/n))+.11, lerp(h[1], w[1], i/n)) for i in range(n+1)], .075); capstan(F, sg*1.38, 63.2, .64)
        F.lathe([(.74, -.02), (.78, .08), (.62, .18), (.44, .18), (.4, .02), (0, .02)], sg*1.35, on(1.4, 72.9), 72.9, 'y', 26, 'grey'); F.lathe([(.42, 0), (.42, .13), (.3, .24), (.2, .24), (.2, .02), (0, .02)], sg*.85, on(1, 66.4), 66.4, 'y', 22, 'grey')
        for z in (70.4, 68.6): x = sg*1.35; F.box(.4, .26, .7, x, on(1.4, z)+.15, z, .03, 'grey'); F.beam((x, on(1.4, z)+.26, z), (x, on(1.4, z)+.56, z-.34), .07, .07, 'dark')
        o = [(sg*x, on(x, z)+.018, z) for x, z in ((.75, 62.2), (1.9, 62.2), (1.9, 67.4), (1.8, 72.2), (.9, 72.2), (.75, 67.4))]; F.add(o, [tuple(range(6)) if sg < 0 else tuple(range(6))[::-1]], 'deck')
        for x, z, r, hh in ((3.2, 61.0, .26, .7), (2.5, 59.6, .24, .66), (.95, 75.4, .19, .5), (3.0, 67.2, .22, .6), (4.4, 55.6, .26, .72), (4.9, 50.4, .28, .75), (5.4, 46.2, .26, .7)): mushroom(F, sg*x, on(x, z), z, r*.85, hh)
        hatch(F, sg*3.5, on(3.5, 57.6), 57.4, .8, 1.0)
        for x, z, a in ((3.4, 50.0, sg*.7), (4.2, 54.4, sg*.8), (5.6, 31.0, sg*pi/2), (5.75, 24.4, sg*pi/2)): ready_box(F, sg*x, on(x, z), z, .95, .8, .46, a)
        cable_drum(F, sg*4.7, on(4.7, 47.6), 47.6, sg*.75, .42, .85); breakwater(F, [(5.3, 55.2), (1.9, 58.4), (0, 58.4)], .8, sg)
        x, z = sg*(ME(69.4)-.2), 69.4; F.box(.55, .44, .66, x, on(x, z)+.2, z, .05, 'grey', RY(-sg*.4)); F.beam((x, on(x, z)+.4, z), (x+sg*.75, on(x, z)+.66, z+.3), .13, .13, 'grey')
        for x, z in ((6.1, 36.8), (6.5, 19.4)): mushroom(F, sg*x, on(x, z), z, .22, .7)
        hosereel(F, sg*5.5, on(5.5, 34.2), 34.2, sg*pi/2, .32, .5); hosereel(F, sg*4.0, on(4, 15.2), 15.4, 0, .32, .5)
        for z in (29.2, 28.3): F.lathe([(.34, 0), (.38, .1), (.38, 1.3), (.22, 1.6), (0, 1.66)], sg*6.35, on(6.35, z), z, 'y', 20, 'grey')                                             # gas bottles for her smoke
    capstan(F, 0, 65.0, .52); hatch(F, 0, on(0, 60.6), 60.4, .95, 1.2); F.box(.8, .65, .8, 0, on(0, 57.2)+.32, 57.0, .05, 'grey')
    a, b = 76.4, on(0, 76.4); F.tube([(.3, b, a), (.3, b+6.4, a+.1)], .05, 8, 'grey'); [F.rod((.3+q*.33, b, a-.8), (.3, b+2.2, a+.03), .024, 5, 'grey') for q in (1, -1)]; F.lathe([(.08, 0), (.11, .06), (0, .14)], .3, b+6.4, a+.1, 'y', 12, 'grey')
    K_.gear(F, [FR(z) for z in (74.6, 59.4, 48.6, 26.2)], [FR(z) for z in (65.6, 52.4, 22.4)])
    for sg in (1, -1): lines_on(F, [(sg*(ME(z)-.12), z) for z in [lerp(ZB+.2, 76.0, i/50) for i in range(51)]], lambda x, z: MD(x, z)-.01, every=1.7)
    lines_on(F, [(-(ME(ZB+.1)-.12), ZB+.12), (-6.0, ZB+.12)], lambda x, z: MD(x, z)-.01, every=1.0); lines_on(F, [(6.0, ZB+.12), (ME(ZB+.1)-.12, ZB+.12)], lambda x, z: MD(x, z)-.01, every=1.0); [lines_on(F, [(s*3.3, ZB+.12), (s*4.8, ZB+.12)], lambda x, z: MD(x, z)-.01, every=.8) for s in (1, -1)]


def barbettes(out):
    A = P('Barbettes'); out.append(A)
    for (z, y), b0 in zip(TT, (on(0, TT[0][0]), SD, QD, AD, on(0, TT[4][0]))):
        A.lathe([(2.3, b0-.3), (2.3, y-.12), (2.42, y-.1), (2.42, y-.02), (0, y-.02)], 0, 0, z, 'y', 64, 'grey'); A.lathe([(2.4, b0-.08), (2.4, b0+.14), (2.3, b0+.16)], 0, 0, z, 'y', 64, 'dark')
        fd = 1 if z > 0 else -1; [ready_box(A, s*2.5, b0, z+fd*2.5, .75, .75, .45, s*fd*.75) for s in (1, -1)] if y < 11 else None


# ---- the two steps of deck-house under B turret and Q ------------------------------------------------------------------------------------
W1 = [(4.65, 38.2), (4.65, 42.4), (3.75, 46.3), (2.5, 48.0), (.3, 48.3)]
W2 = [(3.1, 14.3), (3.2, 18.4), (5.0, 18.6), (4.85, 26.0), (4.6, 36.2), (4.35, 39.0), (3.3, 40.4), (.3, 40.6)]


def shelter(out):
    A = P('Forward_House'); out.append(A); A.crease = 27; o = both(W1); A.prism(o, lambda x, z: on(x, z)-.06, SD-.06, 'grey', bottom=False, top=False); footband(A, o, on); lip = [(4.75, 38.1), (4.75, 42.42), (3.84, 46.38), (2.56, 48.12), (.3, 48.42)]; deck_plate(A, both(lip), SD, .1, 'deck')
    fit(A, W1, on, SD-.1, [(1, .2, 's'), (1, .5, 'g'), (1, .8, 's'), (2, .5, 'd')]); A.port(1.2, on(0, 48)+1.4, 48.28, 'z+', .15); A.port(-1.2, on(0, 48)+1.4, 48.28, 'z+', .15)
    rails(A, [(x*.985, z) for x, z in both(lip)], SD, closed=False, every=1.4, holes=[(0, 45.16, 2.6)])
    B = P('Shelter_House'); out.append(B); B.crease = 27; o = both(W2); B.prism(o, lambda x, z: on(x, z)-.06, QD-.06, 'grey', bottom=False, top=False); footband(B, o, on); lp = [(5.0, 18.5), (5.1, 18.5), (4.95, 26.02), (4.7, 36.24), (4.45, 39.06), (3.36, 40.52), (.3, 40.72)]; deck_plate(B, both(lp), QD, .1, 'deck')
    fit(B, W2, on, SD-.1, [(3, .1, 'd'), (3, .32, 's'), (3, .6, 's'), (3, .85, 's'), (4, .06, 's'), (4, .3, 'g'), (4, .46, 's'), (4, .62, 'd'), (4, .82, 's'), (0, .5, 'd')]); fit(B, W2, SD+.05, QD-.1, [(3, .2, 'p'), (3, .5, 'p'), (3, .8, 'p'), (4, .15, 'p'), (4, .3, 'p'), (4, .6, 'g'), (4, .8, 'p'), (0, .5, 'p')], base=None); [B.tube([(x*1.002, SD+.02, z) for x, z in W2[2:6]], .03, 5, 'grey'), B.tube([(-x*1.002, SD+.02, z) for x, z in W2[2:6]], .03, 5, 'grey')]
    B.door(1.6, SD+.08, 40.58, 'z+', .62, 1.5) if False else None; [B.port(s*2.2, SD+1.35, 40.46, 'z+', .15) for s in (1, -1)]
    rails(B, [(x*.985, z) for x, z in both(lp[2:])], QD, closed=False, every=1.4, holes=[(0, 36.78, 2.6)])
    for sg in (1, -1):
        # practice bombs and a paravane slung on her wall, floats lashed to it, reels of hose, lockers by the turrets
        for z, v in ((33.4, 8.0), (21.6, 8.0)): x = 5.05 if z < 26 else 4.85; paravane_(B, sg*(x+.42), v+.55, z, 0.0, 2.9); [B.beam((sg*(x-.25), v+.25, z+e), (sg*(x+.5), v+.12, z+e), .08, .1, 'grey') for e in (-.8, .8)]
        raft_wall(B, wall_at(B, 7.75, W2, 3, .42, sg), 1.35, 2.4, False)
        raft_(A, sg*4.0, SD, 41.2, 1, 1.2, 2.2) if False else None
        for k in range(4): B.tube([(sg*(4.2+(k % 2)*.17), QD+.12+.15*(k // 2), 38.6), (sg*(4.42+(k % 2)*.17), QD+.12+.15*(k // 2), 33.2)], .08, 8, 'canvas')
        for x, z, a in ((4.0, 31.6, sg*pi/2), (3.6, 39.2, sg*.6)): ready_box(B, sg*x, QD, z, .95, .8, .45, a)
        for x, z in ((4.3, 29.4), (3.6, 33.4), (4.1, 22.6)): mushroom(B, sg*x, QD, z, .22, .65)
        B.box(1.5, .3, 2.1, sg*1.7, QD+.15, 31.4, .04, 'grey'); B.box(1.6, .05, 2.2, sg*1.7, QD+.32, 31.4, .02, 'wood'); B.rungs(sg*4.62, on(5, 37)+.3, QD-.1, 37.0, X_(sg), .42, .33, .13); hosereel(B, sg*3.9, QD, 24.8, sg*pi/2, .3, .45)
        A.rungs(sg*4.67, on(5, 40)+.3, SD-.1, 41.0, X_(sg), .42, .33, .13); A.stairs((sg*3.9, SD, 41.6), (sg*3.8, QD, 39.7), .6)


# ---- the two platforms swept back from the foot of her bridge over her waist ---------------------------------------------------------
WG = [(4.9, 20.7), (6.5, 20.7), (6.95, 20.2), (6.95, 18.2), (6.7, 17.5), (2.9, 12.3), (.3, 12.3)]
SPN = (5.0, 19.4)


def wings(out):
    A = P('Bridge_Wings'); out.append(A); A.crease = 27; o = [(6.95, 18.2), (6.95, 20.2), (6.5, 20.7), (3.0, 20.7), (-3.0, 20.7), (-6.5, 20.7), (-6.95, 20.2), (-6.95, 18.2), (-6.7, 17.5), (-2.9, 12.3), (2.9, 12.3), (6.7, 17.5)][::-1]
    deck_plate(A, o, QD+.012, .12, 'deck'); [A.box(.5, .02, .5, 0, 0, 0, .0, 'grey') if False else None]
    for sg in (1, -1):
        q = [(sg*x, z) for x, z in WG[:6]]; shield(A, q, QD-.3, QD+1.15, every=.95); windscreen(A, q[3:6], QD+1.15) if False else None
        # the box of her flag deck built out over the screen, her signal lamps, the lookout's tub at the back corner
        x, z = 4.35, 14.05; A.push(T(sg*x, 0, z) @ RY(sg*(-.94)) if False else T(sg*x, 0, z) @ RY(sg*(pi-.94))); A.box(1.5, 1.2, .5, 0, QD+.62, .0, .04, 'grey'); [A.cube(1.36, .04, .02, 0, QD+v, .26, 'dark') for v in (.35, .62, .9)]; A.pop()
        x, z = 2.75, 12.75; A.lathe([(.62, QD-.5), (.9, QD-.1), (.9, QD+1.75), (.86, QD+1.79), (.82, QD+1.75), (.82, QD+.35), (0, QD+.35)], sg*x, 0, z, 'y', 30, 'grey'); lookout(A, sg*x, QD+.3, z, sg*2.4)
        lamp18(A, sg*5.9, QD, 18.0, sg*1.9); target_post(A, sg*6.2, QD, 19.7, sg*pi/2); cable_drum(A, sg*4.3, QD, 17.2, sg*pi/2, .34, .6); flagbag(A, sg*3.5, QD, 14.2-.2, 1.6) if False else None
        # its legs and knees: a great plate under it from her side, struts to her waist
        for z in (18.8, 20.2): A.side([(z-.05, 0), (z+.05, 0), (z+.05, .1), (z-.05, .1)], .02, 0, mat='grey') if False else None; bracket(A, (sg*5.0, z), (sg*6.85, z), QD-.1, 1.9, .06)
        for x, z in ((5.5, 16.2), (3.2, 12.8)): b = MD(x, z); A.tube([(sg*x, b, z), (sg*x, QD-.1, z)], .1, 12, 'grey'); A.lathe([(.22, 0), (.22, .04), (.1, .1)], sg*x, b, z, 'y', 14, 'grey')
        A.beam((sg*3.1, QD-1.6, 14.6), (sg*5.4, QD-.15, 16.1), .09, .12, 'grey'); A.beam((sg*3.0, QD-.18, 12.4), (sg*6.6, QD-.18, 17.4), .1, .22, 'grey'); A.beam((sg*3.1, QD-.18, 14.4), (sg*6.4, QD-.18, 19.0), .1, .18, 'grey')
        A.stairs((sg*4.0, on(4, 14.6), 14.9), (sg*4.0, QD, 17.9), .62) if False else A.rungs(sg*3.2, on(3, 17)+.3, QD-.1, 17.2, X_(sg), .42, .33, .13)
    shield(A, [(2.0, 12.3), (-2.0, 12.3)], QD-.3, QD+1.15, every=.95)


# ---- her bridge: one flat-fronted block, wider aft than forward, open at the top ------------------------------------------------------
BR = [(3.55, 16.2), (3.5, 19.8), (2.85, 27.55), (.3, 27.55)]
TP = [(3.6, 16.12), (3.55, 19.8), (3.0, 25.2), (3.02, 28.0), (.3, 28.0)]
WN = [(3.52, 18.6), (3.5, 19.8), (3.23, 23.1)]


def bridge(out):
    B = P('Bridge'); out.append(B); B.crease = 27; o = both(BR); B.prism(o, QD-.02, CB-.06, 'grey', bottom=False, top=False); footband(B, o, QD); [B.tube([(x*1.003, v, z) for x, z in o], .028, 4, 'grey', closed=True) for v in (13.0,)]
    fit(B, BR, QD, 12.9, [(0, .5, 'd'), (1, .16, 's'), (1, .3, 'd'), (1, .5, 's'), (1, .68, 'g'), (1, .88, 's')]); [B.port(s*x, QD+1.4, 27.56, 'z+', .16) for s in (1, -1) for x in (.8, 1.9)]
    # the long windows of her plotting room and wheelhouse, open framed, under one brow
    for sg in (1, -1):
        with B.at(wall_at(B, 14.15, BR, 1, .23, sg)):
            B.box(3.7, 1.25, .06, 0, 0, .0, .02, 'grey'); B.cube(3.5, 1.05, .03, 0, 0, .025, 'glass'); [B.cube(.07, 1.1, .07, x, 0, .045, 'grey') for x in (-1.75, -1.05, -.35, .35, 1.05, 1.75)]; B.cube(3.9, .05, .3, 0, .68, .14, 'grey'); B.cube(3.8, .06, .1, 0, -.6, .05, 'grey')
        fit(B, BR, 13.05, CB-.5, [(1, .55, 'p'), (1, .68, 'p'), (1, .82, 'p')], base=None) if sg > 0 else None
        # the slanting stay up her side, pipes from her wireless rooms, a ladder, the small house against her front quarter
        B.tube([(sg*3.0, QD+.35, 27.0), (sg*3.35, 13.1, 21.4)], .11, 10, 'grey'); [B.beam((sg*(2.9 if z > 24 else 3.1), v, z), (sg*(3.02 if z > 24 else 3.3), v, z), .1, .1, 'grey') for z, v in ((26, 11.4), (22.4, 12.8))]
        for z in (24.6, 24.95): x = lerp(3.5, 2.85, (z-19.8)/7.75); B.tube([(sg*(x+.07), QD+.2, z), (sg*(x+.07), CB+1.1, z)], .055, 8, 'grey')
        B.rungs(sg*3.06, QD+.3, CB+1.1, 25.75, X_(sg), .4, .33, .16); B.box(.8, 2.0, 1.1, sg*2.0, QD+1.0, 28.05, .05, 'grey'); B.box(.9, .06, 1.2, sg*2.0, QD+2.04, 28.05, .02, 'grey'); B.lathe([(.2, 0), (.2, .5), (.3, .55), (.3, .75), (.2, .85), (0, .88)], sg*2.0, QD+2.06, 28.05, 'y', 18, 'grey')
        # the sponson at her wheelhouse's side, one deck under her compass platform: its plated tub, the post under it
        x, z = SPN; v = 13.25; o = [(sg*(x+1.15*math.cos(t)), z+1.35*math.sin(t)) for t in [lerp(-pi/2, pi/2, i/10) for i in range(11)]]; o = [(sg*3.4, z-1.35)]+o+[(sg*3.4, z+1.35)]; deck_plate(B, o if sg > 0 else o[::-1], v, .1, 'deck'); shield(B, o, v-.4, v+1.05, every=.8); B.lathe([(.3, QD), (.3, v-.6), (.7, v-.1)], sg*4.6, 0, z, 'y', 24, 'grey'); target_post(B, sg*5.2, v, z+.3, sg*pi/2); lamp18(B, sg*4.6, v, z-.75, sg*1.8)
        [bracket(B, (sg*3.4, z+e), (sg*5.6, z+e), v-.05, 1.0, .05) for e in (-.9, .9)]
        # the eight-sided tower at the back corner that lifts her sky lookouts clear of the smoke
        c = (3.0, 15.35); r = lambda q: [(sg*(c[0]+q*math.cos(t)), c[1]+q*math.sin(t)) for t in [2*pi*(i+.5)/8 for i in range(8)]][::sg]; B.prism(r(.82), QD-.02, 14.3, 'grey', bottom=False); a, h = r(.82), r(1.12); V = [(x, 14.25, zz) for x, zz in a]+[(x, 14.75, zz) for x, zz in h]; B.add(V, [(i, i+8, (i+1) % 8+8, (i+1) % 8) for i in range(8)], 'grey'); deck_plate(B, h, 14.8, .06, 'deck'); shield(B, h+[h[0]], 14.75, 16.0, every=.8)
        B.rungs(sg*3.0, QD+.3, 14.7, c[1]-.8, 'z-', .38, .33, .2); [lookout(B, sg*(c[0]+.35), 14.83, c[1]+e, sg*w) for e, w in ((-.35, 2.0), (.4, 1.2))]; B.door(sg*3.0, QD+.1, c[1]-.79, 'z-', .5, 1.4) if False else None
    # the platform itself: her deck, the screen round it with its overhang on brackets forward, wood underfoot
    deck_plate(B, both(TP), CB, .12, 'deck'); q = both(TP[:4]); shield(B, q, CB-.1, CB+1.25, every=.95, ribs=True); windscreen(B, q[2:6], CB+1.25)
    for i in range(8): x = lerp(-2.6, 2.6, i/7); bracket(B, (x, 27.54), (x, 27.98), CB-.1, .85, .05)
    for sg in (1, -1):
        for z in (24.0, 26.2, 27.2): bracket(B, (sg*(lerp(3.5, 2.85, (z-19.8)/7.75)-.02), z), (sg*3.0, z), CB-.1, .6, .05)
        for x, z, a in ((2.35, 26.6, .7), (2.6, 23.4, 1.5)): target_post(B, sg*x, CB, z, sg*a)
        for z, a in ((25.3, 1.3), (22.1, 1.6)): lookout(B, sg*2.45, CB, z, sg*a)
        voicepipes(B, sg*1.4, CB, 27.3, sg*.2, 3); phone(B, sg*2.85, CB+.75, 24.4, -sg*pi/2); duckboard(B, sg*2.2, CB, 24.6, .8, 2.6); lamp18(B, sg*2.9, CB, 18.2, sg*1.9); B.box(.7, 1.0, .5, sg*2.95, CB+.5, 21.0, .04, 'grey'); target_post(B, sg*2.7, CB, 17.0, sg*2.3)
    B.prism([(.95, 25.0), (.95, 27.2), (-.95, 27.2), (-.95, 25.0)], CB, CB+.1, 'wood'); us_ = lambda x, z: B.lathe([(.25, 0), (.25, .05), (.12, .12), (.1, .9), (.23, .95), (.25, 1.15), (.18, 1.32), (0, 1.36)], x, CB+.08, z, 'y', 20, 'dark'); us_(0, 26.7); us_(-.75, 25.6); us_(.75, 25.6)
    # the chart house and the wind-break across the middle of it
    B.box(2.2, 1.15, 1.0, 0, CB+.57, 23.5, .04, 'grey'); B.box(2.3, .05, 1.1, 0, CB+1.17, 23.5, .02, 'wood'); shield(B, [(1.7, 22.7), (1.35, 23.0), (-1.35, 23.0), (-1.7, 22.7)], CB, CB+1.5, every=.7); front(B, 23.03, CB+1.25, (-.8, 0, .8), .5, .26) if False else None
    B.door(1.5, QD+.1, 16.18, 'z-', .62, 1.5); B.door(-1.5, 13.1, 16.18, 'z-', .62, 1.5); deck_plate(B, [(-.9, 15.0), (-2.1, 15.0), (-2.1, 16.2), (-.9, 16.2)], 13.05, .06, 'deck'); rails(B, [(-.9, 16.1), (-.9, 15.05), (-2.05, 15.05)], 13.05, closed=False, every=.9)


def tops(out):
    D = P('Directors'); out.append(D); D.crease = 28; z = 20.4; D.lathe([(1.35, CB-.02), (1.35, 17.35), (0, 17.35)], 0, 0, z, 'y', 44, 'grey'); D.lathe([(1.45, CB), (1.45, CB+.18), (1.35, CB+.2)], 0, 0, z, 'y', 44, 'dark'); D.push(T(0, 17.42, z-.1) @ Matrix.Diagonal((.82, .88, .84, 1.0))); dct(D, 0, 0, 1, True); D.pop(); D.rungs(1.35, CB+.2, 17.2, z, 'x+', .36, .3, .1)
    # her high-angle director on its tall post behind the bridge, a gallery round the post
    z = 15.6; D.lathe([(.62, QD-.02), (.62, 18.9), (.98, 19.35), (.98, 19.45), (0, 19.45)], 0, 0, z, 'y', 36, 'grey'); D.lathe([(.75, QD), (.75, QD+.15), (.62, QD+.18)], 0, 0, z, 'y', 36, 'dark'); [D.ring(.635, .025, 0, v, z, 'y', 36, 5, 'grey') for v in (13.2, 15.6, 17.6)]; D.push(T(0, 19.45, z) @ Matrix.Scale(.84, 4)); hacs4(D, 0, 0, 0); D.pop(); D.rungs(0, QD+.3, 19.0, z-.64, 'z-', .36, .32, .12)
    a = [(1.7*math.cos(t), z+1.7*math.sin(t)) for t in [2*pi*i/28 for i in range(28)]]; deck_plate(D, a, 17.65, .06, 'deck'); lines_on(D, a+[a[0]], 17.65, h=.9, every=.9); [D.beam((.62*math.cos(t), 16.9, z+.62*math.sin(t)), (1.6*math.cos(t), 17.6, z+1.6*math.sin(t)), .06, .07, 'grey') for t in [2*pi*i/8 for i in range(8)]]


# ---- her foremast: a raking tripod, stepped in her waist abaft the bridge ---------------------------------------------------------------
FM = lambda v: lerp(13.15, 10.35, (v-4.0)/(24.4-4.0))
MSF = 24.4


def foremast(out):
    M_ = P('Foremast'); out.append(M_); M_.crease = 28; tripod(M_, 4.0, 13.15, MSF+1.2, FM(MSF+1.2), (2.5, 4.0, 7.75, .86), .29); ladder(M_, lambda v: (0, FM(v)), 12.4, MSF-.2, .3, -1)
    starfish(M_, FM(MSF), MSF, [(.7, 8.8), (1.4, 9.5), (1.4, 10.8), (.6, 11.6)]); y1, z1 = lerp(4.0, MSF+1.2, .86), lerp(13.15, FM(MSF+1.2), .86); lf = lambda q, v: (q*lerp(2.5, .17, (v-4.0)/(y1-4.0)), v, lerp(7.75, z1, (v-4.0)/(y1-4.0)))
    for v in (12.6, 17.6): [M_.tube([lf(q, v), (0, v, FM(v))], .05, 7, 'grey') for q in (1, -1)]; M_.tube([lf(1, v), lf(-1, v)], .05, 7, 'grey')
    zt = lambda v: FM(MSF)-.7-(v-MSF)*.13; r = table([(MSF-1.6, .16), (28, .12), (33.6, .05)]); pole(M_, (0, MSF-1.7, zt(MSF-1.7)), (0, 33.6, zt(33.6)), r); [M_.box(.5, .3, 1.1, 0, v, FM(v)-.36, .04, 'grey') for v in (MSF-1.4, MSF+.95)]; ladder(M_, lambda v: (0, zt(v)), MSF+1.2, 32.0, .13, -1)
    yard_on(M_, MSF+.55, FM(MSF)+.5, 5.2, .07); yard_on(M_, 29.6, zt(29.6)-.16, 2.2, .045); [M_.rod((q*3.2, MSF+.55, FM(MSF)+.5), (q*.3, MSF-1.7, FM(MSF)), .03, 6, 'grey') for q in (1, -1)]; [lamp_(M_, q*.45, MSF-.6, FM(MSF)+.3, 0) for q in (1, -1)]; aerial279(M_, 33.6, zt(33.6))
    # the lantern of her surface set on a bracket before the mast, a small lookout's rail over it
    v = 22.4; z = FM(v)+1.25; M_.beam((0, v-.1, FM(v)), (0, v-.1, z+.3), .5, .14, 'grey'); M_.beam((0, v-1.3, FM(v-1.3)+.2), (0, v-.15, z+.2), .1, .1, 'grey'); M_.lathe([(.45, 0), (.78, .1), (.78, .2), (.72, .22), (.72, 1.35), (.78, 1.4), (.78, 1.5), (.5, 1.72), (0, 1.8)], 0, v, z, 'y', 26, 'grey'); [M_.beam((.74*math.cos(t), v+.22, z+.74*math.sin(t)), (.74*math.cos(t), v+1.38, z+.74*math.sin(t)), .05, .03, 'grey') for t in [2*pi*i/10 for i in range(10)]]


# ---- her fore funnel's uptakes, her two funnels -------------------------------------------------------------------------------------------
RK = .155
FN = [(4.95, 6.2, 1.36, 1.9, 3.15, 17.9), (-18.35, 7.25, 1.5, 2.25, 3.35, 17.1)]                     # its middle and foot, half breadth, before it, abaft it, its lip


def uptakes(out):
    A = P('Uptakes'); out.append(A); A.crease = 27; w = [(1.0, .4), (2.0, 1.4), (2.0, 7.4), (1.2, 8.2)]; o = both(w); A.prism(o, lambda x, z: UP(x, z)-.06, 6.25, 'grey', bottom=False); footband(A, o, UP); A.tube([(x, 6.25, z) for x, z in o], .035, 5, 'grey', closed=True); fit(A, w, UP, 6.1, [(1, .12, 'd'), (1, .45, 'g'), (1, .75, 'g')]); [mushroom(A, s*1.6, 6.25, 1.9, .2, .6) for s in (1, -1)]
    # the frame over it between her mast's legs: floats on their skids and the net baskets
    for sg in (1, -1):
        [A.beam((sg*2.75, UP(3, z), z), (sg*2.75, 7.7, z), .1, .1, 'grey') for z in (8.9, 11.2)]; A.beam((sg*2.75, 7.7, 8.8), (sg*2.75, 7.7, 11.3), .1, .14, 'grey'); raft_wall(A, T(sg*2.85, 7.0, 10.05) @ RY(sg*pi/2), 1.35, 2.5, False)
    A.box(3.6, .7, 1.9, 0, 6.9+.0, 10.05, .05, 'canvas'); [A.beam((-2.75, 6.5, z), (2.75, 6.5, z), .1, .14, 'grey') for z in (9.3, 10.8)]; [A.beam((x, 6.5, 8.95), (x, 6.5, 11.15), .06, .08, 'grey') for x in (-1.5, -.5, .5, 1.5)]


def funnels(out):
    for k, (FU, y0, w0, fa, ab, v1) in enumerate(FN):
        B = P(f'Funnel_{k+1}'); out.append(B); B.crease = 32
        def ring(v, d=0.0, lift=0.0):
            """Its outline: round before, drawn out to a blunt edge aft, the whole raked; the lip square to the rake."""
            t = 1-min(1, max(0, (v-y0)/2.6)); a, b, w = ab+.35*t+d, fa+.3*t+d, w0+.22*t+d; h = []
            for i in range(17): q = pi/2*i/16; h.append((w*math.sin(q)**.92, b*math.cos(q)))
            for i in range(1, 19): u = i/18; h.append((w*((1-u**1.8)*.84+.16*math.sqrt(max(0, 1-u*u))) if u < 1 else 0, -a*u))
            o = h+[(-x, z) for x, z in h[::-1][1:-1]]; return [(x, v+z*RK*lift, FU+z-(v-y0)*RK) for x, z in o]
        n = len(ring(y0)); lf = lambda v: min(1, max(0, (v-y0)/3)); R = lambda v, d=0.0: ring(v, d, lf(v))
        B.loft([R(y0-.02), R(y0+1.2), R(y0+2.6), R(y0+3.2), R(v1-.75), R(v1-.65, .03), R(v1-.45, .18), R(v1-.12, .18), R(v1, .03), R(v1, -.08), R(v1-2.2, -.1)], 'grey', caps=False); c = R(v1-2.0, -.09); B.add(c, [tuple(range(n))[::-1]], 'black'); B.add(c, [tuple(range(n))], 'black'); B.tube(R(v1-.28, .19), .032, 6, 'dark', closed=True); B.loft([R(y0-.02, .1), R(y0+.22, .1), R(y0+.26, 0)], 'dark', caps=False)
        for v in [lerp(y0+1.6, v1-1.6, i/4) for i in range(5)]: B.tube(R(v, .014), 1, mat='grey', closed=True, sq=(.1, .04))
        for i in (5, 11, 16, 22, 28): [B.tube([R(v, .012)[j] for v in (y0+.4, y0+2.6, v1-.9)], 1, mat='grey', sq=(.055, .03)) for j in (i, n-i)]
        a, b = R(v1-1.3), R(v1-1.3, .28); B.tube(b, .018, 5, 'rail', closed=True); [B.rod(a[i], b[i], .014, 4, 'rail') for i in range(0, n, 4)]
        r = R(v1)
        for i in (6, 11, 16, 20, 24, 28): p, q = r[i], r[n-i]; B.tube([(lerp(p[0], q[0], t), p[1]+.5*math.sin(pi*t)*min(1, abs(p[0])/1.1+.2), p[2]) for t in [j/12 for j in range(13)]], .026, 5, 'dark')
        B.tube([(0, lerp(r[0][1], r[34][1], t)+.46*math.sin(pi*t)**.5*(1 if t < .6 else 1-(t-.6)*1.6), lerp(r[0][2], r[34][2], t)) for t in [j/18 for j in range(19)]], .026, 5, 'dark'); [B.box(1.9, .05, .06, 0, v1-1.1, FU-(v1-y0)*RK+e, .01, 'dark') for e in (.7, -.9)]
        # the pipes up its front and back, the siren on its shelf, steps up its side
        for x in (-.42, -.14, .14, .42):
            tp = v1+.1-(.5 if abs(x) < .2 else 1.4); q = lambda v: (x, v, R(v)[0][2]+.12-(.05 if abs(x) > .3 else 0)); B.tube([q(v) for v in (y0+.1, y0+1.3, y0+2.6, y0+4, tp)], .08, 10, 'grey'); B.lathe([(.08, 0), (.12, .02), (.12, .1), (0, .12)], *q(tp), 'y', 12, 'grey')
        for x in (-.16, .16): B.tube([(x*.7, v, R(v)[33][2]-.12) for v in (y0+.1, y0+1.4, y0+2.6, v1-1.3)], .08, 10, 'grey')
        v = v1-3.2; z = R(v)[0][2]+.15; B.box(1.1, .06, .8, 0, v, z+.35, .01, 'grey'); lines_on(B, [(-.53, z), (-.53, z+.75), (.53, z+.75), (.53, z)], v, h=.9, every=.7); B.lathe([(.07, 0), (.09, .3), (.22, .74), (.24, .78), (.18, .78), (.05, .3)], 0, v+.6, z+.05, 'z', 18, 'brass') if k == 0 else None
        for i in range(int((v1-y0-2.4)/.34)): v = y0+1.0+.34*i; x, y, zz = R(v)[13]; B.tube([(x-.02, y, zz-.18), (x+.14, y, zz-.18), (x+.14, y, zz+.18), (x-.02, y, zz+.18)], .014, 4, 'rail')
        for sg in (1, -1):
            for v, i, xx, zz in ((v1-1.0, 9, 7.1, FU+(4.2 if k == 0 else 5.6)), (v1-1.0, 22, 7.1, FU-(5.0 if k == 0 else 3.6))): p = R(v)[i]; B.rod((sg*p[0], p[1], p[2]), (sg*xx, UP(xx, zz)+.1, zz), .012, 4, 'rail')


# ---- her waist: the half-inch guns' platforms, the house between her funnels ---------------------------------------------------------------
IS = [(4.3, .9), (7.42, .9), (7.42, 4.5), (4.3, 4.5)]


def islands(out):
    A = P('Gun_Platforms'); out.append(A); A.crease = 27
    for sg in (1, -1):
        o = side(IS, sg); A.prism(o, lambda x, z: UP(x, z)-.06, PD-.06, 'grey', bottom=False, top=False); footband(A, o, UP); deck_plate(A, o, PD, .1, 'deck'); shield(A, [(sg*x, z) for x, z in ((4.3, .9), (7.42, .9), (7.42, 4.5), (4.3, 4.5))], PD-.05, PD+.98, every=.9); fit(A, IS+IS[:1], UP, PD-.1, [(0, .5, 'd'), (2, .4, 's'), (3, .3, 'd'), (3, .75, 'g')], sg=(sg,)); A.port(sg*7.43, 5.2, 2.7, X_(sg), .15) if False else None
        A.lathe([(.7, PD), (.7, PD+.03), (0, PD+.03)], sg*V1[0], 0, V1[1], 'y', 30, 'grey'); ready_box(A, sg*4.75, PD, 3.9, .8, .75, .42, sg*pi/2); ready_box(A, sg*4.75, PD, 1.5, .8, .75, .42, sg*pi/2); A.rungs(sg*4.29, UP(4, 2)+.3, PD+.0, 2.6, X_(-sg), .42, .33, .12)
        for x, z in ((3.4, 3.4), (3.3, .2), (3.2, 13.2)): mushroom(A, sg*x, UP(x, z), z, .22, .7)
        deck_plate(A, side([(1.9, 2.9), (4.3, 2.9), (4.3, 3.7), (1.9, 3.7)], sg), PD, .07, 'deck'); [rails(A, [(sg*2.1, z), (sg*4.25, z)], PD, closed=False, every=1.0) for z in (3.67,)]
        hosereel(A, sg*6.9, UP(6.9, 12.6), 13.0, sg*pi/2, .32, .5) if False else None; ready_box(A, sg*3.0, UP(3, -10.0), -10.0, .9, .8, .45, 0) if False else None


MH = [(2.75, -14.9), (2.75, .1)]
RH = [(1.25, -14.9), (1.75, -14.4), (1.75, -11.5)]


def midhouse(out):
    A = P('Middle_House'); out.append(A); A.crease = 27; o = both(MH); A.prism(o, lambda x, z: UP(x, z)-.06, 6.14, 'grey', bottom=False, top=False); footband(A, o, UP); deck_plate(A, both([(2.85, -14.9), (2.85, .2)]), 6.2, .1, 'deck'); fit(A, MH, UP, 6.1, [(0, .35, 's'), (0, .45, 'd'), (0, .58, 's'), (0, .7, 'g'), (0, .82, 's'), (0, .93, 'd')]); A.door(.0, UP(0, .1)+.1, .1, 'z+', .62, 1.5) if False else None
    o = both(RH); A.prism(o, 6.18, 8.84, 'grey', bottom=False, top=False); footband(A, o, 6.2); deck_plate(A, both([(1.3, -15.0), (1.85, -14.45), (1.85, -11.4)]), 8.9, .1, 'deck'); fit(A, RH, 6.2, 8.8, [(1, .3, 'd'), (1, .75, 'g')]); A.port(0, 7.8, -11.5, 'z+', .16); z = -13.14; shield(A, ring_of(0, z, 1.35, 0, 2*pi, 28), 8.85, 9.95, closed=True, every=.95); A.lathe([(.55, 8.9), (.55, 8.99), (0, 8.99)], 0, 0, z, 'y', 24, 'grey'); A.rungs(.9, 6.4, 8.8, -11.48, 'z+', .38, .33, .12)
    for sg in (1, -1):
        rails(A, [(sg*2.8, .12), (sg*2.8, -4.2)], 6.2, closed=False, every=1.4); rails(A, [(sg*2.8, -7.4), (sg*2.8, -11.2)], 6.2, closed=False, every=1.4)
        x, z = O1; A.lathe([(.5, 6.0), (1.0, 6.36), (1.42, 6.4), (1.42, 6.48), (0, 6.48)], sg*x, 0, z, 'y', 32, 'grey'); shield(A, ring_of(sg*x, z, 1.42, *((-.55, pi+.55) if sg > 0 else (pi-.55, 2*pi+.55)), 24), 6.3, 7.45, every=.9)
        for e in (-.8, .8): A.tube([(sg*4.0, UP(4, z), z+e), (sg*4.0, 6.36, z+e)], .06, 9, 'grey')
        ready_box(A, sg*1.5, 6.2, -8.8, .85, .75, .42, 0); ready_box(A, sg*2.2, 6.2, -2.2, .85, .75, .42, sg*pi/2); cowl(A, sg*2.3, 6.2, -10.6, 0, .3, 1.7); mushroom(A, sg*1.2, 6.2, -.8, .22, .6); cowl(A, sg*3.4, UP(3.4, -10.0), -9.6, 0, .32, 3.3)
        for x, z in ((3.4, -1.4), (3.4, -8.0)): mushroom(A, sg*x, UP(x, z), z, .22, .65)
        A.stairs((sg*3.3, UP(3.3, -4.0), -4.1), (sg*3.0, 6.2, -2.6), .6) if False else A.rungs(sg*2.76, UP(3, -3)+.3, 6.15, -3.2, X_(sg), .42, .33, .12)
    [A.box(1.5, .5, 1.9, 0, 6.5, z, .05, 'grey') for z in (-3.2, -6.6)]; [grille(A, 0, 6.5, z+.96, 0, 1.2, .36, lid=False) for z in (-3.2, -6.6)]; A.lathe([(.05, 0), (.03, 4.6), (0, 4.62)], -2.4, 6.2, -.3, 'y', 8, 'rail')


def boats(out):
    B = P('Boats'); out.append(B)
    for sg in (1, -1): cutter(B, sg, 5.95, 5.75, 9.0, 7.6)
    for sg in (1, -1):
        x, y, z, l = 5.75, 5.35, -4.7, 9.2
        if sg > 0: launch(B, sg*x, y, z, l, 2.45, 1.2, 0, cover=False, cabin=False)
        else: launch(B, sg*x, y, z, l, 2.45, 1.2, 0, cover=False, cabin=True)
        for e in (-2.6, 0, 2.6): B.box(2.0, .2, .22, sg*x, y-.12, z+e, .02, 'wood'); [B.beam((sg*x+q*.85, UP(x, z+e), z+e), (sg*x+q*.85, y-.1, z+e), .11, .11, 'grey') for q in (1, -1)]
        for e in (-4.75, 4.6):
            a = sg*(ME(z+e)+.06); t = y+3.2; B.lathe([(.2, 2.0), (.24, 2.05), (.24, 2.25), (.13, 2.35), (.13, 4.3), (0, 4.3)], a, 0, z+e, 'y', 12, 'grey'); B.tube([(a, 2.3, z+e), (a, t-1.0, z+e), (a-sg*.16, t-.35, z+e*.99), (a-sg*.6, t-.02, z+e*.97), (sg*x, t+.02, z+e*.9)], .1, 10, 'grey'); B.cube(.14, .28, .14, sg*x, t-.16, z+e*.9, 'dark'); [B.rod((sg*x+q, t-.2, z+e*.9), (sg*x+q, y+.95, z+e*.84), .014, 4, 'rail') for q in (-.05, .05)]


# ---- the houses her pom-poms stand on, out to her sides, and the casing of her after funnel --------------------------------------------------
PH = [(2.8, -17.0), (6.1, -17.0), (6.95, -16.7), (7.4, -15.9), (7.45, -10.4), (2.8, -10.4)]


def pomhouses(out):
    A = P('Pom_Houses'); out.append(A); A.crease = 27
    for sg in (1, -1):
        o = side(PH, sg); A.prism(o, lambda x, z: UP(x, z)-.06, PD-.05, 'grey', bottom=False, top=False); footband(A, o, UP); deck_plate(A, o, PD, .1, 'deck'); shield(A, [(sg*x, z) for x, z in PH[:5]]+[(sg*6.6, -10.4)], PD-.05, PD+.98, every=.9); shield(A, [(sg*4.0, -10.4), (sg*2.85, -10.4)], PD-.05, PD+.98, every=.7)
        fit(A, PH, UP, PD-.1, [(4, .35, 'g'), (4, .75, 'd'), (3, .5, 's')], sg=(sg,)); A.port(sg*4.6, UP(5, -17)+1.2, -17.0, 'z-', .15); A.door(sg*3.5, UP(3.5, -17)+.1, -17.0, 'z-', .6, 1.5); A.lathe([(1.5, PD), (1.5, PD+.03), (0, PD+.03)], sg*PM[0], 0, PM[1], 'y', 40, 'grey')
        for x, z, a in ((3.3, -16.4, 0), (3.2, -11.1, 0), (6.7, -11.6, sg*pi/2)): ready_box(A, sg*x, PD, z, .85, .75, .42, a)
        A.rungs(sg*5.3, UP(5, -10)+.3, PD-.1, -10.38, 'z+', .42, .33, .12)


CS = [(1.7, -23.6), (2.35, -22.9), (2.35, -14.88)]


def casing(out):
    A = P('After_Casing'); out.append(A); A.crease = 27; o = both(CS); A.prism(o, lambda x, z: UP(x, z)-.06, 7.24, 'grey', bottom=False, top=False); footband(A, o, UP); deck_plate(A, both([(1.75, -23.7), (2.45, -22.95), (2.45, -14.88)]), 7.3, .1, 'deck'); fit(A, CS, UP, 7.2, [(1, .12, 'd'), (1, .35, 'g'), (1, .55, 'g')]); A.door(0, UP(0, -23.6)+.1, -23.6, 'z-', .62, 1.5)
    for sg in (1, -1):
        # the net baskets beside her funnel, floats over the ends of them
        a, b = -19.7, -15.6; x = 2.55; o_ = [(x, 7.35), (x+.85, 7.9), (x+.85, 9.0), (x, 9.0)]; [A.tube([(sg*u, v, z) for u, v in o_], .04, 6, 'grey', closed=True) for z in (a, (a+b)/2, b)]; [A.beam((sg*u, v, a), (sg*u, v, b), .07, .07, 'grey') for u, v in o_]; A.prism(side([(x+.08, a+.1), (x+.75, a+.1), (x+.75, b-.1), (x+.08, b-.1)], sg), 7.95, 8.85, 'canvas'); [A.beam((sg*(x+.86), 7.9, z), (sg*(x+.86), 9.0, z), .05, .04, 'grey') for z in (a+1.0, a+3.1)]
        raft_wall(A, T(sg*3.35, 8.2, -21.9) @ RY(sg*pi/2) @ RX(-.2), 1.25, 2.3, False); [A.beam((sg*2.3, 7.1, z), (sg*3.4, 7.75, z), .08, .1, 'grey') for z in (-21.2, -22.6)]
        # her searchlights abaft it, each in its tub up on a post
        x, z = 2.2, -21.9; v = 9.9; A.lathe([(.34, 7.28), (.34, v-.9), (1.2, v-.1), (1.2, v), (0, v)], sg*x, 0, z, 'y', 32, 'grey'); shield(A, ring_of(sg*x, z, 1.2, 0, 2*pi, 26), v-.15, v+.95, closed=True, every=.9); A.rungs(sg*x, 7.5, v+.8, z-1.2, 'z-', .36, .33, .1); ready_box(A, sg*.9, 7.3, -22.9, .7, .7, .4, 0)
        x, z = TU; A.lathe([(1.3, UP(x, z)-.06), (1.3, UP(x, z)+.08), (0, UP(x, z)+.08)], sg*x, 0, z, 'y', 40, 'grey'); lines_on(A, [(sg*(ME(q)-.12), q) for q in (-17.4, -26.4)], lambda x, z: MD(x, z)-.01, every=1.5) if False else None
        for x, z, a in ((3.1, -18.4, sg*pi/2), (3.2, -24.8, 0)): ready_box(A, sg*x, UP(x, z), z, .9, .8, .45, a)
    deck_plate(A, both([(.9, -22.7), (.9, -21.1)]), 9.88, .06, 'deck')


# ---- the house aft, X turret on it, her after conning position -----------------------------------------------------------------------------------
AH = [(1.7, -46.3), (2.7, -46.1), (5.05, -41.8), (5.35, -34.5), (5.4, -28.4), (4.5, -26.6)]
DH = [(1.6, -32.7), (2.15, -32.2), (2.15, -27.3)]


def after(out):
    A = P('After_House'); out.append(A); A.crease = 27; o = both(AH); A.prism(o, lambda x, z: on(x, z)-.06, AD-.06, 'grey', bottom=False, top=False); footband(A, o, on); lip = [(1.73, -46.42), (2.76, -46.2), (5.15, -41.84), (5.45, -34.5), (5.5, -28.35), (4.56, -26.5)]; deck_plate(A, both(lip), AD, .1, 'deck')
    fit(A, AH, on, AD-.1, [(1, .3, 's'), (1, .7, 'd'), (2, .2, 's'), (2, .5, 'g'), (2, .8, 's'), (3, .15, 'd'), (3, .4, 's'), (3, .65, 's'), (3, .88, 'g')]); [A.port(s*.9, on(0, -46)+1.4, -46.3, 'z-', .15) for s in (1, -1)]; [A.door(s*2.4, on(2.4, -26.6)+.1, -26.6, 'z+', .62, 1.5) for s in (1, -1)]; A.door(0, on(0, -46)+.1, -46.3, 'z-', .6, 1.5)
    for sg in (1, -1):
        rails(A, [(sg*x*.985, z) for x, z in lip[:4]]+[(sg*5.36, -30.0)], AD, closed=False, every=1.4)
        # the half-inch's stand, out over her side deck
        x, z = V2; r = ring_of(sg*x, z, 1.25, 0, 2*pi, 26); A.lathe([(.3, on(x, z)), (.3, AD-.7), (1.25, AD-.08), (1.25, AD), (0, AD)], sg*x, 0, z, 'y', 32, 'grey'); shield(A, ring_of(sg*x, z, 1.25, *((-.75, pi+.75) if sg > 0 else (pi-.75, 2*pi+.75)), 26), AD-.12, AD+1.0, every=.9)
        for z in (-36.9, -36.0): A.lathe([(.34, 0), (.38, .1), (.38, 1.3), (.22, 1.6), (0, 1.66)], sg*5.8, on(5.8, z), z, 'y', 20, 'grey')
        for x, z, a in ((4.2, -39.2, sg*pi/2), (4.4, -33.4, sg*pi/2), (3.7, -44.0+.6, sg*2.6)): ready_box(A, sg*x, AD, z, .95, .8, .45, a)
        for x, z in ((4.5, -36.6), (3.2, -34.2), (3.4, -27.6)): mushroom(A, sg*x, AD, z, .22, .65)
        for k in range(4): A.tube([(sg*(4.72+(k % 2)*.16), AD+.11+.14*(k // 2), -40.6), (sg*(4.92+(k % 2)*.16), AD+.11+.14*(k // 2), -35.4)], .075, 8, 'canvas')
        cable_drum(A, sg*5.9, on(5.9, -39.6), -39.6, sg*pi/2, .42, .75); A.stairs((sg*4.6, on(4.6, -47.0), -46.7), (sg*3.95, AD, -43.4), .62); hatch(A, sg*2.7, AD, -36.6, .85, 1.0)
        # floats stood on edge against her control house
        for i in range(4): A.push(T(sg*1.15, AD+.72, -33.15-.42*i) @ RX(.0)); A.tube([(x, y, 0) for x, y in rrect(-.98, -.62, .98, .62, .5, 5)], .17, 9, 'canvas', closed=True); A.beam((-.85, 0, 0), (.85, 0, 0), .1, .06, 'wood'); A.pop()


def control(out):
    B = P('After_Control'); out.append(B); B.crease = 27; o = both(DH); B.prism(o, AD-.02, DD-.05, 'grey', bottom=False, top=False); footband(B, o, AD); deck_plate(B, both([(1.65, -32.8), (2.25, -32.24), (2.25, -27.2)]), DD, .1, 'deck'); fit(B, DH, AD, DD-.1, [(1, .2, 's'), (1, .45, 'd'), (1, .75, 'g')]); front(B, -27.29, AD+1.75, (-1.2, 0, 1.2), .5, .36)
    rails(B, [(2.2, -27.25), (2.2, -32.2), (1.6, -32.75), (-1.6, -32.75), (-2.2, -32.2), (-2.2, -27.25), (2.2, -27.25)], DD, closed=False, every=1.2); [ready_box(B, s*1.5, DD, -28.1, .7, .7, .4, 0) for s in (1, -1)]; [pomdir(B, s*1.5, DD, -29.3, s*pi/2) if False else target_post(B, s*1.6, DD, -29.2, s*pi/2) for s in (1, -1)]
    z = -30.9; B.lathe([(.8, DD-.02), (.8, 10.5), (1.0, 10.75), (1.0, 10.85), (0, 10.85)], 0, 0, z, 'y', 36, 'grey'); B.lathe([(.92, DD), (.92, DD+.14), (.8, DD+.17)], 0, 0, z, 'y', 36, 'dark'); B.push(T(0, 10.85, z) @ Matrix.Scale(.8, 4)); hacs4(B, 0, 0, 0, pi); B.pop(); B.rungs(.8, DD+.2, 10.8, z, 'x+', .36, .33, .1); B.rungs(2.16, AD+.3, DD+.0, -31.4, 'x+', .4, .33, .12); B.rungs(-2.16, AD+.3, DD+.0, -31.4, 'x-', .4, .33, .12)


# ---- her mainmast ------------------------------------------------------------------------------------------------------------------------
MM = lambda v: lerp(-25.6, -28.0, (v-4.0)/(20.6-4.0))
MSA = 20.6


def mainmast(out):
    M_ = P('Mainmast'); out.append(M_); M_.crease = 28; tripod(M_, 4.0, MM(4), MSA+1.1, MM(MSA+1.1), (3.6, 4.0, -25.4+1.6, .84), .25) if False else tripod(M_, 4.0, MM(4), MSA+1.1, MM(MSA+1.1), (3.05, 4.0, -23.4, .84), .25); ladder(M_, lambda v: (0, MM(v)), 5.0, MSA-.2, .26, 1)
    starfish(M_, MM(MSA), MSA, [(.6, -29.4), (1.2, -28.8), (1.2, -27.7), (.55, -26.9)]); y1, z1 = lerp(4.0, MSA+1.1, .84), lerp(MM(4), MM(MSA+1.1), .84); lf = lambda q, v: (q*lerp(3.05, .15, (v-4)/(y1-4)), v, lerp(-23.4, z1, (v-4)/(y1-4))); v = 12.8; [M_.tube([lf(q, v), (0, v, MM(v))], .045, 7, 'grey') for q in (1, -1)]; M_.tube([lf(1, v), lf(-1, v)], .045, 7, 'grey')
    zt = lambda v: MM(MSA)-.62-(v-MSA)*.13; r = table([(MSA-1.4, .13), (24, .1), (28.6, .04)]); pole(M_, (0, MSA-1.5, zt(MSA-1.5)), (0, 28.6, zt(28.6)), r); [M_.box(.42, .28, 1.0, 0, v, MM(v)-.32, .04, 'grey') for v in (MSA-1.2, MSA+.85)]; ladder(M_, lambda v: (0, zt(v)), MSA+1.1, 27.2, .11, -1)
    yard_on(M_, MSA+.5, MM(MSA)+.42, 3.6, .055); yard_on(M_, 25.4, zt(25.4)-.13, 1.6, .035); aerial279(M_, 28.6, zt(28.6)); M_.tube([(0, 17.4, MM(17.4)-.2), (0, 20.0, -32.4)], .07, 9, 'grey'); M_.rod((0, 19.9, -32.3), (0, 23.4, zt(23.4)), .012, 4, 'rail')
    M_.box(.7, .06, .9, 0, 10.9, MM(10.9)-.55, .02, 'grey'); lamp_(M_, 0, 10.95, MM(10.9)-.75, pi)


# ---- her quarterdeck -----------------------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    Q = P('Quarterdeck'); out.append(Q)
    for sg in (1, -1):
        for x, z, r, h in ((4.9, -48.6, .26, .72), (4.4, -55.0, .28, .75), (3.7, -59.4, .28, .75), (3.0, -64.6, .26, .7), (2.0, -69.0, .24, .65)): mushroom(Q, sg*x, on(x, z), z, r*.85, h)
        for x, z, a in ((2.6, -55.4, sg*.4), (3.9, -47.6, sg*2.4)): ready_box(Q, sg*x, on(x, z), z, .9, .8, .46, a)
        hatch(Q, sg*2.2, on(2.2, -61.0), -61.0, .85, 1.1); cable_drum(Q, sg*2.0, on(2.0, -66.6), -66.8, 0, .4, .65); hosereel(Q, sg*4.2, on(4.2, -53.2), -53.2, sg*pi/2, .32, .5)
        raft_(Q, sg*3.0, on(3, -57.2), -57.8, 2, 1.15, 2.1)
        x, z = sg*(ME(-63.4)-.5), -63.4; v = on(4, z); Q.lathe([(.18, 0), (.18, .08), (.11, .26), (.1, .8), (0, .8)], x, v, z, 'y', 14, 'grey'); Q.tube([(x, v+.2, z), (x, v+2.2, z), (x+sg*.18, v+2.6, z), (x+sg*.75, v+2.8, z), (x+sg*1.2, v+2.7, z)], .07, 9, 'grey')
        with Q.at(T(sg*.75, on(.7, -75.6), -75.6)): Q.box(.7, .12, 1.7, 0, .06, 0, .02, 'grey'); [Q.cyl(.22, .7, 0, .34, e, 'x', 16, .03, 'grey') for e in (-.55, 0, .55)]; [Q.rod((s*.36, .1, e), (s*.36, .62, e), .025, 5, 'grey') for s in (1, -1) for e in (-.8, .8)]
    capstan(Q, 0, -63.6, .58); hatch(Q, 0, on(0, -68.4), -68.4, .95, 1.2); hatch(Q, 0, on(0, -58.4), -58.4, 1.0, 1.3); Q.box(1.0, .5, 1.3, 0, on(0, -71.4)+.25, -71.4, .04, 'grey')
    a, b = -76.4, on(0, -76.4); e = .0+.35; Q.tube([(e, b, a), (e, b+6.6, a-.75)], .05, 8, 'grey'); [Q.rod((x, b, a+z), (e, b+2.4, a-.2), .026, 5, 'grey') for x, z in ((.05, 1.0), (.65, 1.0))]; Q.lathe([(.08, 0), (.11, .06), (0, .14)], e, b+6.6, a-.75, 'y', 12, 'grey')
    K_.gear(Q, [FR(z) for z in (-71.8, -53.6, -33.0)], [FR(z) for z in (-68.0, -43.4)]); zz = [lerp(-75.2, -17.6, i/40) for i in range(41)]
    for sg in (1, -1): lines_on(Q, [(sg*(ME(z)-.12), z) for z in zz], lambda x, z: MD(x, z)-.01, every=1.7)
    lines_on(Q, both([(ME(-75.2)-.12, -75.2), (1.75, -76.4), (1.0, -77.2), (0, -77.45)]), lambda x, z: MD(x, z)-.01, every=1.4)


# ---- her aerials and halyards ----------------------------------------------------------------------------------------------------------------
def rigging(out):
    W = P('Rigging'); out.append(W); w = lambda a, b, r=.014, sag=0.0, n=8: [W.rod(tuple(lerp(a[k], b[k], i/n)-(sag*4*(i/n)*(1-i/n) if k == 1 else 0) for k in range(3)), tuple(lerp(a[k], b[k], (i+1)/n)-(sag*4*((i+1)/n)*(1-(i+1)/n) if k == 1 else 0) for k in range(3)), r, 3, 'rail') for i in range(n)]
    fz, mz = FM(MSF)+.5, MM(MSA)+.42
    for q in (1, -1):
        w((q*2.0, MSF+.6, fz), (q*1.5, MSA+.55, mz), sag=.5, n=10); w((q*4.0, MSF+.6, fz), (q*3.0, MSA+.55, mz), sag=.6, n=10); [w((q*(4.6-.5*i), MSF+.55, fz), (q*(5.0-.45*i), QD+1.2, 15.0-.6*i), n=2) for i in range(4)]
        w((q*.1, 28.0, FM(MSF)-1.2), (q*7.0, 5.0, 5.2), n=3); w((q*.1, MSF-.4, FM(MSF)), (q*7.0, 5.0, 7.2-.2), n=3); w((q*.1, MSA-.3, MM(MSA)), (q*5.2, AD+.1, -36.0), n=3); w((q*.1, 24.6, MM(MSA)-1.1), (q*5.1, AD+.1, -39.4), n=3)
    w((0, 33.0, FM(MSF)-1.8), (.3, on(0, 76)+6.2, 76.4), sag=.8, n=14); w((0, 28.0, MM(MSA)-1.5), (.35, on(0, -76)+6.3, -77.1), sag=.6, n=12)
