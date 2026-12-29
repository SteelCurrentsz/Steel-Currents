"""Steel Currents: Naval Battles. HMS Sussex, a County-class cruiser of the London group, as she was in 1943: eight 8-inch in
four twins, eight 4-inch in four twins round her torpedo tubes, four eight-barrelled pom-poms, ten Oerlikons and more, her
aircraft and catapult landed to make room for them.

*From photographs* of her and the London, the Devonshire and the Shropshire, and pictures of older models of her: her three
raking funnels, the tall bridge on its lattice legs with the admiral's bridge standing out before it, the deck her 4-inch stand
on over the tubes, the box of a house abaft her crane, the raking tripods. *Worked out*: her sections (county_lines.py) and
what is on her walls. Her kit is her navy's (royalnavy.py, rncr.py, rnguns.py) and some of it the King George V's and the
Fiji's. Metres: z from her middle, y from her water line."""
from common import *
from hullform import FT
from county_lines import L, STATIONS, STERN, DR, f as FR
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
from fiji import breakwater as _bw, aerial279, tear

K_ = Deck(L, .02); MD, ME = K_.MD, K_.ME
def on(x, z): return MD(x, z)
bk.on = on
SD, GD, HD = 10.45, 10.3, 13.18                           # her superstructure deck, the deck her 4-inch stand on, the gallery under her bridge
WD, CB, TB = 15.5, 15.85, 20.4                            # her bridge's wings, the admiral's bridge before it, the platform round her directors
KINDS = {**rn.KINDS, **rnguns.KINDS, **rndd.KINDS, **rncr.KINDS}
TT = [(64.96, 9.16), (50.98, 11.88), (-50.98, 11.88), (-65.15, 9.2)]
F4 = [(7.29, -1.28, 0), (7.29, -13.04, pi)]
SEATS = [('bl8t', 'Turret_1', 0, TT[0][1], TT[0][0], 0), ('bl8t', 'Turret_2', 0, TT[1][1], TT[1][0], 0), ('bl8t', 'Turret_3', 0, TT[2][1], TT[2][0], pi), ('bl8t', 'Turret_4', 0, TT[3][1], TT[3][0], pi)]
PA, PF = 11.05, 11.05; UZ = [-7.0, -11.6]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, a) in enumerate(F4): SEATS.append(('h102n', f'Four_{s}{i+1}', sg*x, GD+.03, z, a))
    SEATS += [('pom8', f'Pom_{s}1', sg*7.3, PF, 16.48, 0), ('pom8', f'Pom_{s}2', sg*6.85, PA, -30.6, pi), ('qr4', f'Tubes_{s}', sg*7.72, on(7.7, -7.2)+.12, -7.2, pi), ('vick05', f'MG_{s}', sg*6.93, 13.62, 35.0, sg*1.2)]
    SEATS += [('aa2n', f'Oer_{s}1', sg*2.95, HD+.03, 39.3, sg*.3), ('aa2n', f'Oer_{s}2', sg*4.55, 11.75, 20.7, sg*1.3), ('aa2n', f'Oer_{s}3', sg*4.15, 12.5, 8.6, sg*1.4), ('aa2n', f'Oer_{s}4', sg*3.2, 13.45, UZ[0], sg*1.3), ('aa2n', f'Oer_{s}5', sg*3.2, 13.45, UZ[1], sg*1.8), ('aa1n', f'Oer_{s}6', sg*2.75, 16.05, -24.8, sg*1.4)]
SEATS.sort(key=lambda s: s[1])

SHEET = {'main': ['bl8t'], 'sec': ['h102n'], 'names': ['A', 'B', 'X', 'Y'], 'on': {}, 'aa': [
    ('pom8', '2-pdr Mk VIII octuple', 40, .35, 3600, 'pompom', (-.17, 1.40), ["Her four eight-barrelled pom-poms: two abreast her fore funnel, two abreast her after house."]),
    ('vick05', '0.5 in Vickers Mk III', 13, .15, 1400, 'mg', (-.17, 1.40), ["Her two fourfold half-inch, in tubs off the wings of her bridge."]),
    ('aa2n', '20mm Oerlikon twin', 20, .1, 1800, 'oer2', (-.1, 1.48), ["Her ten twin Oerlikons: two before her bridge, two and two between her funnels, four on the platform", "abaft her third funnel."]),
    ('aa1n', '20mm Oerlikon', 20, .12, 1800, 'oer', (-.1, 1.48), ["And two singles on the roof of her after house."])]}
VIEWS = {'plan': ((-900, 14, -2), (0, 12, 0), 12.8), 'bow': ((84, 30, 156), (0, 8, 26), 32), 'quarter': ((-88, 34, -158), (0, 8, -26), 32), 'port': ((290, 16, 0), (0, 10, 0), 42), 'stbd': ((-290, 16, 0), (0, 10, 0), 42), 'top': ((0, 470, 0), (0, 0, .01), 24), 'bridge': ((30, 26, 66), (0, 15, 32), 36),
         'brsd': ((40, 20, 32), (0, 16, 30), 38), 'brbk': ((-26, 33, 2), (0, 17, 28), 42), 'brfr': ((4, 21, 74), (0, 16, 36), 26), 'mid': ((42, 28, 2), (0, 10, -6), 46), 'mid2': ((-38, 27, -40), (0, 11, -16), 46), 'after': ((32, 26, -66), (0, 13, -34), 42), 'side': ((54, 11, 18), (8, 9, 14), 46), 'funs': ((32, 28, 26), (0, 14, 6), 46),
         'under': ((38, -14, -132), (0, -3, -78), 34), 'fcsl': ((22, 23, 112), (0, 8, 76), 40), 'stern': ((28, 17, -128), (0, 5, -78), 34), 'top_': ((14, 32, 46), (0, 23, 29), 34), 'tub': ((28, 9, -20), (6, 8.4, -8), 40), 'stb': ((-34, 26, -8), (0, 13, -24), 46), 'gun4': ((26, 18, 14), (6, 11, -4), 34)}
LAMPS = [(3.35, 15.2, -3.4, 1), (0, 13.75, -35.2, 0)]


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=44, camber=.02, across=12, paint=lambda z: 'wood' if z < 86 else 'deck'); H.crease = 40; out.append(H)
    underwater(out); sides(out); forecastle(out); barbettes(out); shelter(out); wells(out); pomfore(out); bridge(out); upper(out); tops(out); trunkhouse(out); foremast(out); funnels(out); amid(out); gundeck(out); platform20(out); after(out); boats(out); crane_(out); xhouse(out); mainmast(out); quarterdeck(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'bl8t': 28, 'h102n': 28, 'pom8': 30, 'qr4': 32})


# ---- below her waterline -------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); m = 1/FT; h = lambda y: (y+DR)*m
    K_.screws(K, [(5.0*m, FR(-47), h(-4.2), 6.1*m, FR(-64.55), h(-4.1), ((FR(-63.2), 4.4*m, 6.9*m),), 9.0), (2.2*m, FR(-62), h(-4.5), 2.9*m, FR(-80.55), h(-4.1), ((FR(-79.2), .8*m, 3.7*m),), 9.0)])
    q = [(-76, -6.15), (-81, -6.05), (-83.6, -5.7), (-84.1, -4.4), (-84.3, -2.2), (-80, -3.0), (-76, -5.6)]; K.loft([[(x, y, z) for z, y in q] for x in (-.2, .2)], 'hull')
    rudder(K, [(-6.05, -84.5), (-4.2, -84.4), (-2.2, -84.5)], [(-6.05, -89.6), (-4.6, -90.3), (-2.0, -90.4)], .62, x=0); K.lathe([(.36, -2.5), (.36, -1.0)], 0, 0, -86.1, 'y', 20, 'hull')
    bilge_keel(K, L, -34, 32, y=lambda z: -5.0+.0011*abs(z)**1.65, d=.7)


# ---- on her side ---------------------------------------------------------------------------------------------------------
def sides(out):
    F = P('Hull_Fittings'); out.append(F); SH = L.sheer; F.tube([(0, y, L.z(L.stem((y-L.base)/FT))+.02) for y in [lerp(-5.4, 9.1, i/24) for i in range(25)]], .1, 8, 'hull'); zz = [lerp(-91, 94.6, i/160) for i in range(161)]
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.012), SH(z)+.012, z) for z in zz], .05, 6, 'grey'); F.tube([(sg*(ME(z)-.26), MD(ME(z)-.26, z)+.045, z) for z in zz[2:-2]], 1, mat='grey', sq=(.05, .09))
        # the armour that was bolted on her side over her machinery: its lip, its ends, its butts
        a, b = -40.0, 37.0
        for v in (1.15, -.75): F.tube([(sg*(L.half(z, v)+.03), v, z) for z in [lerp(a, b, i/80) for i in range(81)]], 1, mat='grey', sq=(.1, .1))
        [F.tube([(sg*(L.half(z, v)+.03), v, z) for v in [lerp(-.75, 1.15, i/5) for i in range(6)]], 1, mat='grey', sq=(.1, .1)) for z in (a, b)]; [F.tube([(sg*(L.half(z, v)+.006), v, z) for v in (-.6, .2, 1.0)], .02, 4, 'grey') for z in range(-35, 37, 6)]
        # the lands of her plating forward, her scuttles in two rows
        for v, z0, z1 in ((4.3, -84, 88), (1.9, -84, 86)): F.tube([(sg*(L.half(z, v)+.004), v, z) for z in [lerp(z0, z1, i/90) for i in range(91)]], .016, 4, 'grey')
        for z0, z1, n, v in ((-80, 88, 66, 5.95), (40, 84, 17, 3.35), (-78, -40, 15, 3.35)): [side_port(F, L, sg, z, v+max(0, SH(z)-7.5)*.75, .16) for z in [lerp(z0, z1, i/(n-1)) for i in range(n)]]
        for z in (82, 44, -72, -20):
            v = .9
            while v < SH(z)-.3: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.11), v, z-.2), (sg*(x+.11), v, z+.2), (sg*(x-.02), v, z+.2)], .016, 4, 'rail'); v += .34
        for z in (62, 54, 30, 22, 12.6, 3, -20.5, -37, -46, -62): h = SH(z)-.4; F.tube([(sg*(L.half(z, h)-.05), h, z), (sg*(L.half(z, h)+.09), h-.1, z), (sg*(L.half(z, 1.7)+.09), 1.7, z)], .045, 6, 'grey')
        for z in (13.3, 38.5, -34.6): F.beam((sg*(L.half(z, 6)+.1), 7.0, z), (sg*(L.half(z, 1.6)+.1), 1.6, z), .24, .44, 'grey')          # the shoots of her heads and galleys
        F.tube([(sg*(L.half(z, 7.0)+.22), 7.0, z) for z in [lerp(56, 36.4, i/10) for i in range(11)]], .12, 10, 'wood'); [F.cube(.4, .1, .14, sg*(L.half(z, 7.0)+.09), 6.82, z, 'grey') for z in (54.5, 48.5, 42.5, 37.5)]           # her lower boom along her side
        for z0, z1 in ((-56.5, -64.0),):
            v = SH(z0)-.1; F.stairs((sg*(L.half(z1, 1.1)+.55), 1.05, z1), (sg*(ME(z0)+.55), v, z0), .66); o = side([(ME(z0)-.02, z0-.1), (ME(z0)+1.0, z0-.1), (ME(z0)+1.0, z0+1.2), (ME(z0)-.02, z0+1.2)], sg); deck_plate(F, o, v+.03, .07); lines_on(F, [(sg*(ME(z0)+.95), z0-.1), (sg*(ME(z0)+.95), z0+1.15)], v+.03, h=.95, every=1.1)
        z = 59.0; v = SH(z); o = side([(ME(z)-.05, z-.6), (ME(z)+.95, z-.6), (ME(z)+.95, z+.6), (ME(z)-.05, z+.6)], sg); deck_plate(F, o, v-.02, .06); lines_on(F, [(sg*(ME(z)+.05), z-.55), (sg*(ME(z)+.9), z-.55), (sg*(ME(z)+.9), z+.55), (sg*(ME(z)+.05), z+.55)], v-.02, h=.95, every=.9)
        # her anchor in its hawse
        z = 91.2; v = SH(z)-1.6; x = L.half(z, v); a = math.atan2(L.half(z-.6, v)-L.half(z+.6, v), 1.2); b = math.atan2(L.half(z, v+.5)-L.half(z, v-.8), 1.3)
        with F.at(T(sg*(x+.1), v, z) @ RY(sg*(pi/2-a)) @ RX(b) @ Matrix.Scale(.8, 4)):
            F.lathe([(.74, -.3), (.9, -.12), (.9, .05), (.7, .15), (.6, .02), (.6, -.2)], 0, .1, 0, 'z', 26, 'grey'); F.lathe([(.6, 0), (0, 0)], 0, .1, 0, 'z', 20, 'black'); F.beam((0, .1, .12), (0, -1.75, .2), .3, .28, 'dark'); F.box(1.9, .42, .36, 0, -1.82, .22, .06, 'dark')
            for q in (-1, 1): F.side([(.06, -1.76), (.42, -1.76), (.37, -.85), (.24, -.5), (.09, -.85)], .3, q*.74, mat='dark')
    F.lathe([(.34, -.3), (.4, -.2), (.4, .2), (.34, .3), (.22, .24), (.22, -.24), (.34, -.3)], 0, SH(96)+.3, 95.9, 'z', 22, 'grey')


# ---- her forecastle ---------------------------------------------------------------------------------------------------------
def breakwater(F, q, hh, sg, lean=.7):
    q = [(sg*a, b) for a, b in q]; top = lambda a, b: on(a, b)+hh; F.wall(q, lambda a, b: on(a, b)-.05, top, .045); F.tube([(a, top(a, b), b) for a, b in q], .05, 6, 'grey')
    for (a, b), (c, d) in zip(q, q[1:]):
        l = math.dist((a, b), (c, d)); nx, nz = (d-b)/l, -(c-a)/l; s_ = -1 if nz > 0 else 1; k_ = max(1, int(l/1.2))
        for i in range(k_): t = (i+.5)/k_; x, z = lerp(a, c, t), lerp(b, d, t); F.beam((x, on(x, z)+hh*.92, z), (x+nx*s_*lean, on(x, z)+.02, z+nz*s_*lean), .045, .09, 'grey')


def forecastle(out):
    F = P('Forecastle'); out.append(F)
    for sg in (1, -1):
        h, w = (sg*1.62, 90.0), (sg*1.45, 78.6); n = 30; F.cable([(lerp(h[0], w[0], i/n), on(1.5, lerp(h[1], w[1], i/n))+.13, lerp(h[1], w[1], i/n)) for i in range(n+1)], .09); capstan(F, sg*1.48, 77.6, .8)
        F.lathe([(.85, -.02), (.9, .08), (.72, .2), (.5, .2), (.45, .02), (0, .02)], sg*1.62, on(1.6, 90.6), 90.6, 'y', 26, 'grey'); F.lathe([(.5, 0), (.5, .14), (.36, .26), (.24, .26), (.24, .02), (0, .02)], sg*.95, on(1, 81.6), 81.6, 'y', 22, 'grey')
        for z in (87.0, 84.6): x = sg*1.55; F.box(.46, .3, .85, x, on(1.5, z)+.17, z, .03, 'grey'); F.beam((x, on(1.5, z)+.3, z), (x, on(1.5, z)+.64, z-.38), .07, .07, 'dark')
        o = [(sg*x, on(x, z)+.018, z) for x, z in ((.9, 76.2), (2.1, 76.2), (2.1, 83.0), (2.1, 89.8), (1.05, 89.8), (.9, 83.0))]; F.add(o, [tuple(range(6)) if sg < 0 else tuple(range(6))[::-1]], 'deck')
        for x, z, r, hh in ((3.6, 76.0, .28, .75), (2.9, 74.4, .26, .7), (4.6, 71.6, .3, .8), (6.2, 60.6, .32, .85), (5.0, 58.6, .3, .8), (1.0, 93.4, .2, .6), (3.4, 82.4, .24, .7), (6.6, 66.0, .28, .8)): mushroom(F, sg*x, on(x, z), z, r*.85, hh)
        for x, z in ((4.3, 73.8), (4.4, 59.2)): hatch(F, sg*x, on(x, z), z, .9, 1.2)
        for x, z, a in ((5.5, 63.4, sg*pi/2), (4.4, 68.6, sg*.8)): ready_box(F, sg*x, on(x, z), z, 1.0, .85, .5, a)
        cable_drum(F, sg*5.35, on(5.3, 57.9), 57.7, sg*.75, .55, 1.25); hosereel(F, sg*4.9, on(4.9, 70.6), 70.6, sg*.5, .32, .5)
        breakwater(F, [(6.5, 67.0), (2.4, 71.9), (0, 71.9)], .95, sg)
        x, z = sg*(ME(86.4)-.2), 86.4; F.box(.7, .5, .8, x, on(x, z)+.22, z, .05, 'grey', RY(-sg*.4)); F.beam((x, on(x, z)+.45, z), (x+sg*.9, on(x, z)+.75, z+.3), .16, .16, 'grey')
        for x, z in ((4.0, 78.8), (5.3, 74.9)): F.lathe([(.36+.07*math.cos(2*pi*k/8), .1+.07*math.sin(2*pi*k/8)) for k in range(9)], sg*x, on(x, z)+.05, z, 'y', 20, 'canvas') if False else None
    capstan(F, 0, 80.0, .62); hatch(F, 0, on(0, 74.4), 74.4, 1.1, 1.4); hatch(F, 0, on(0, 85.6), 85.6, .8, 1.0); F.box(.9, .8, .9, 0, on(0, 69.6)+.4, 69.8, .05, 'grey'); breakless = None
    a, b = 95.2, on(0, 95.2); F.tube([(.35, b, a), (.35, b+7.2, a+.1)], .05, 8, 'grey'); [F.rod((.35+q*.35, b, a-.9), (.35, b+2.4, a+.03), .024, 5, 'grey') for q in (1, -1)]; F.lathe([(.08, 0), (.11, .06), (0, .14)], .35, b+7.2, a+.1, 'y', 12, 'grey')
    K_.gear(F, [FR(z) for z in (92.6, 70.0, 55.6, 33.0)], [FR(z) for z in (79.8, 62.2, 8.6)])
    for z0, z1, n in ((14.4, 94.2, 48), (1.6, 13.6, 7)):
        for sg in (1, -1): lines_on(F, [(sg*(ME(z)-.12), z) for z in [lerp(z0, z1, i/n) for i in range(n+1)]], lambda x, z: MD(x, z)-.01, every=1.7) if z0 > 10 or True else None


def barbettes(out):
    A = P('Barbettes'); out.append(A)
    for (z, y), b0 in zip(TT, (on(0, TT[0][0]), SD, SD, on(0, TT[3][0]))):
        A.lathe([(3.0, b0-.3), (3.0, y-.42), (3.08, y-.4), (3.08, y-.34), (0, y-.34)], 0, 0, z, 'y', 64, 'grey'); A.lathe([(3.1, b0-.08), (3.1, b0+.2), (3.0, b0+.22)], 0, 0, z, 'y', 64, 'dark')
        for i in range(12): a = 2*pi*(i+.5)/12; A.beam((3.01*math.cos(a), b0+.1, z+3.01*math.sin(a)), (3.01*math.cos(a), y-.44, z+3.01*math.sin(a)), .12, .02, 'grey')
        fd = 1 if z > 0 else -1; [ready_box(A, s*2.5, b0, z+fd*3.6, .8, .8, .5, s*fd*.6) for s in (1, -1)]
        for s in (1, -1): A.push(T(s*3.02, b0+.65, z-fd*.6) @ RY(s*pi/2)); A.lathe([(.36+.075*math.cos(2*pi*k/8), .1+.075*math.sin(2*pi*k/8)) for k in range(9)], ax='z', seg=22, mat='canvas'); A.pop()


# ---- the house on her deck forward: B's deck -------------------------------------------------------------------------------
W1 = [(9.05, 33.6), (8.75, 42.0), (8.1, 49.0), (7.0, 52.2), (3.4, 57.2), (.3, 57.35)]
SK = [(6.35, -15.2), (6.35, 13.4), (6.35, 33.2)]                       # the edge of her superstructure deck over her boats


def shelter(out):
    A = P('Forward_House'); out.append(A); A.crease = 27; o = both([(9.05, 33.5)]+W1[1:]); A.prism(o, lambda x, z: on(x, z)-.06, SD-.06, 'grey', bottom=False, top=False); footband(A, o, on)
    lip = [(9.14, 33.4), (8.85, 42.05), (8.2, 49.1), (7.08, 52.32), (3.5, 57.36), (.3, 57.5)]; deck_plate(A, both(lip), SD, .1, 'deck')
    fit(A, W1, on, SD-.1, [(0, .1, 's'), (0, .26, 's'), (0, .42, 'g'), (0, .58, 's'), (0, .72, 'd'), (0, .88, 's'), (1, .15, 's'), (1, .38, 'l'), (1, .62, 's'), (1, .86, 's'), (2, .5, 's'), (3, .18, 's'), (3, .42, 'd'), (3, .62, 'h'), (3, .84, 's')]); [A.port(s*1.5, on(0, 57)+1.6, 57.35, 'z+', .16) for s in (1, -1)]; A.door(0, on(0, 57.3)+.12, 57.36, 'z+', .7, 1.6)
    A.box(2.2, .06, 1.2, 0, SD-.35, 57.9, .02, 'grey'); [bracket(A, (s*.9, 57.3), (s*.9, 58.4), SD-.38, .7, .05) for s in (1, -1)]
    rails(A, [(x*.985, z) for x, z in both(lip[1:])], SD, closed=False, every=1.5, holes=[(0, 50.98, 3.4)])
    for sg in (1, -1):
        paravane_(A, sg*6.6, SD+.55, 48.0, 0.0); paravane_(A, sg*6.9, SD+.55, 44.0, 0.0); [A.box(.5, .4, .3, sg*x, SD+.2, z, .02, 'wood') for x, z in ((6.6, 49.0), (6.6, 47.0), (6.9, 45.0), (6.9, 43.0))]
        for x, z, a in ((5.6, 42.6, sg*pi/2), (5.4, 54.0, sg*.6), (3.6, 42.6, 0)): ready_box(A, sg*x, SD, z, 1.05, .9, .5, a)
        for x, z, r, hh in ((7.4, 40.9, .26, .75), (4.6, 45.8, .28, .8), (6.0, 51.4, .24, .7), (7.7, 37.6, .24, .7)): mushroom(A, sg*x, SD, z, r, hh)
        cable_drum(A, sg*4.7, SD, 43.6, sg*.3, .5, .9); A.tube([(sg*7.95, SD+.34, 49.4), (sg*8.35, SD+.34, 41.0)], .1, 9, 'grey'); [A.box(.3, .3, .16, sg*x, SD+.17, z, .02, 'grey') for x, z in ((8.0, 48.4), (8.3, 42.0))]      # an ammunition derrick stowed along the edge
        A.rungs(sg*7.2, on(7, 52)+.3, SD-.1, 52.0, 'z+', .42, .33, .15) if False else None
        # the slanting wall that shuts the house in at its after end, a door in it, over the well her first boat lies in
        A.box(.5, .9, .9, sg*8.2, SD+.45, 34.3, .04, 'grey')
    # her superstructure deck, aft of that, narrower than she is: beams under it, pillars at its edge
    B = P('Superstructure_Deck'); out.append(B); B.crease = 27; e = [(6.35, -.9)]+[(6.35, 12.6), (6.35, 33.2), (9.14, 33.45)]; deck_plate(B, both(e), SD, .1, 'deck')
    for z in [i*1.9 for i in range(0, 18)]:
        B.beam((-6.3, SD-.2, z+.2), (6.3, SD-.2, z+.2), .09, .2, 'grey')
        if z > 1 and not 12 < z < 21: [pillar(B, s*6.15, on(6, z), SD-.1, z+.2, .075) for s in (1, -1)]
    for sg in (1, -1): rails(B, [(sg*6.27, z) for z in (.4, 12.9)], SD, closed=False, every=1.6); rails(B, [(sg*6.27, z) for z in (20.0, 33.0)], SD, closed=False, every=1.6); rails(B, [(sg*6.35, 33.3), (sg*9.0, 33.55)], SD, closed=False, every=1.4)
    # what is under it: her boiler rooms' casings and the galleys, a long house with a bay at each funnel
    w = [(3.9, -1.0), (3.9, 11.6), (4.7, 12.4), (4.7, 20.6), (3.9, 21.4), (3.9, 33.6)]; o = both(w); B.prism(o, lambda x, z: on(x, z)-.06, SD-.08, 'grey', bottom=False, top=False); footband(B, o, on)
    fit(B, w, on, SD-.1, [(0, .06, 'd'), (0, .18, 's'), (0, .3, 'G'), (0, .45, 's'), (0, .58, 'd'), (0, .72, 'g'), (0, .86, 's'), (2, .15, 's'), (2, .5, 'G'), (2, .85, 's'), (4, .08, 'g'), (4, .2, 's'), (4, .32, 'd'), (4, .46, 's'), (4, .6, 'G'), (4, .76, 's'), (4, .9, 'd')])


def wells(out):
    """The wells her cutters lie in, down on her upper deck outside the houses: chocks, davits, benches, reels."""
    W = P('Boat_Wells'); out.append(W)
    for sg in (1, -1):
        for x, z, a in ((5.3, 23.0, sg*pi/2), (5.3, 6.0, sg*pi/2), (5.3, 31.6, sg*pi/2)): ready_box(W, sg*x, on(x, z), z, 1.2, .9, .5, a)
        hosereel(W, sg*5.4, on(5.4, 28.6), 28.6, sg*pi/2, .34, .55); W.lathe([(.34, 0), (.36, .1), (.36, 1.2), (.2, 1.5), (0, 1.55)], sg*8.9, on(8.9, 20.6), 20.4, 'y', 20, 'grey')
        for z in (30.4, 9.6): mushroom(W, sg*5.6, on(5.6, z), z, .24, .7)


def cutter(B, sg, x, y, z, L=9.75, cover=False):
    """A cutter at its pair of davits, griped in."""
    B.whaleboat(sg*x, y, z, L, 2.6, 1.15, cover=cover, gripes=(-L*.3, L*.3))
    for e in (-L*.38, L*.38):
        a = sg*(ME(z+e)+.06); v = on(9, z+e); top = y+3.0
        B.lathe([(.2, v-2.2), (.24, v-2.15), (.24, v-1.95), (.13, v-1.85), (.13, v+.1), (0, v+.1)], a, 0, z+e, 'y', 12, 'grey'); B.box(.3, .24, .4, a-sg*.06, v-.05, z+e, .03, 'grey')
        B.tube([(a, v-1.9, z+e), (a, top-1.0, z+e), (a-sg*.16, top-.35, z+e), (a-sg*.6, top-.02, z+e), (sg*x, top+.02, z+e*.96)], .1, 10, 'grey'); B.cube(.14, .28, .14, sg*x, top-.16, z+e*.96, 'dark'); [B.rod((sg*x+q, top-.2, z+e*.96), (sg*x+q, y+.35, z+e*.9), .014, 4, 'rail') for q in (-.05, .05)]; B.cube(.12, .22, .12, sg*x, y+.46, z+e*.9, 'dark')
        B.beam((sg*(x-.9), v, z+e*.62), (sg*(x-.15), y-.1, z+e*.62), .12, .14, 'wood'); B.beam((sg*(x+.7), v, z+e*.62), (sg*(x+.15), y-.1, z+e*.62), .12, .14, 'wood'); B.box(1.7, .12, .2, sg*(x-.1), v+.07, z+e*.62, .02, 'wood')


# ---- the towers her fore pom-poms stand on --------------------------------------------------------------------------------------
def pomfore(out):
    A = P('Pom_Pom_Towers'); out.append(A); A.crease = 27; z = 16.48; o_ = [(5.9, 12.7), (9.85, 14.4), (9.9, 18.6), (5.9, 20.3)]
    for sg in (1, -1):
        o = side([(4.6, 12.7)]+o_+[(4.6, 20.3)], sg); A.prism(o, lambda x, z: on(x, z)-.05, PF-.05, 'grey', bottom=False, top=False); deck_plate(A, o, PF, .09, 'deck'); footband(A, side(o_+[(4.0, 20.3), (4.0, 12.7)], sg), on)
        shield(A, side([(4.7, 12.75)]+[(x, z) for x, z in o_]+[(4.7, 20.25)], sg), PF-.08, PF+1.1, every=1.0); A.lathe([(1.9, PF), (1.9, PF+.06), (0, PF+.06)], sg*7.3, 0, z, 'y', 48, 'grey')
        q = o_ if sg > 0 else o_; fit(A, o_, on, PF-.1, [(0, .4, 's'), (1, .14, 's'), (1, .36, 'd'), (1, .62, 's'), (1, .86, 'g'), (2, .5, 's')], sg=(sg,))
        for a in (.5, 1.6, 2.7): x, zz = 7.3+2.25*math.sin(a), z+2.25*math.cos(a); ready_box(A, sg*x*.98, PF, zz, .8, .75, .4, sg*a) if abs(x) < 9.2 else None
        A.rungs(sg*9.9, on(9.8, 16)+.3, PF-.1, 17.6, X_(sg), .42, .33, .12)
        # the drum before it that carries a pair of Oerlikons, floats lashed round it
        x, zz = 4.55, 20.7; A.lathe([(1.15, SD-.02), (1.15, 11.55), (1.28, 11.62), (1.28, 11.72), (0, 11.72)], sg*x, 0, zz, 'y', 40, 'grey'); shield(A, ring_of(sg*x, zz, 1.3, .3, 2*pi-.6, 24), 11.68, 12.45, every=1.0)
        for a in (1.9, .5): raft_wall(A, T(sg*x+sg*1.24*math.sin(a), 11.55, zz+1.24*math.cos(a)) @ RY(sg*a), 1.2, 2.1, True)
        pomdir(A, sg*4.1, SD+1.2, 17.3, sg*pi/2); A.lathe([(.62, SD), (.62, SD+1.2), (0, SD+1.2)], sg*4.1, 0, 17.3, 'y', 28, 'grey')


# ---- her bridge ---------------------------------------------------------------------------------------------------------------------------
B0 = [(2.6, 28.4), (2.6, 33.4), (4.05, 33.9), (4.05, 37.1), (1.6, 37.1), (.3, 37.1)]
GAL = [(2.75, 27.4), (5.95, 29.6), (5.95, 36.9), (4.35, 36.95), (4.35, 38.6), (3.9, 40.3), (.3, 40.3)]
WG = [(3.2, 26.3), (6.05, 31.6), (6.05, 36.9), (4.3, 37.0), (4.3, 37.9), (3.0, 37.95)]
AB = [(2.85, 34.7), (2.85, 38.2), (2.55, 38.25), (2.55, 39.75), (.3, 39.75)]


def bridge(out):
    B = P('Bridge'); out.append(B); B.crease = 27; o = both(B0); B.prism(o, SD-.02, WD-.05, 'grey', bottom=False, top=False); footband(B, o, SD); B.tube([(x*1.003, HD-.05, z) for x, z in o], .03, 4, 'grey', closed=True)
    fit(B, B0, SD, HD-.1, [(0, .2, 'd'), (0, .5, 's'), (0, .8, 's'), (2, .3, 's'), (2, .72, 'd'), (3, .35, 's')]); fit(B, B0, HD, WD-.05, [(0, .3, 'd'), (0, .7, 'p'), (2, .5, 'd'), (3, .3, 'p'), (3, .75, 'p')])
    for x in (.35, 1.0, 1.9, -.45, -1.2, -1.9): B.tube([(x, SD+.1, 37.2), (x, HD-.15, 37.2)], .055, 7, 'grey'); B.tube([(x, HD+.1, 37.2), (x, WD-.1, 37.2)], .055, 7, 'grey')       # pipes and voice tubes up its face
    B.tube([(-1.9, WD-.3, 37.24), (1.9, WD-.3, 37.24)], .07, 7, 'grey'); B.box(.5, .5, .24, .7, HD+1.3, 37.24, .03, 'grey')
    # the gallery round it, on lattice legs: guns' floor before, ladders and lamps either side
    deck_plate(B, both(GAL), HD, .09, 'deck'); legs = [(5.8, 29.9), (5.8, 33.3), (5.8, 36.7), (4.2, 38.4), (3.75, 40.1)]
    for sg in (1, -1):
        rails(B, [(sg*x*.985, z) for x, z in GAL[1:]], HD, closed=False, every=1.2)
        for x, z in legs: B.beam((sg*x, SD, z), (sg*x, HD-.08, z), .13, .13, 'grey'); B.box(.3, .05, .3, sg*x, SD+.03, z, .01, 'grey')
        for x, z in legs[:3]: B.beam((sg*x, HD, z), (sg*x, WD-.1, z), .12, .12, 'grey')
        for (a, b), (c, d) in zip(legs, legs[1:]):
            m = (SD+HD)/2; B.beam((sg*a, SD+.15, b), (sg*c, HD-.15, d), .07, .07, 'grey'); B.beam((sg*c, SD+.15, d), (sg*a, HD-.15, b), .07, .07, 'grey'); B.box(.05, .42, .42, sg*(a+c)/2, m, (b+d)/2, .02, 'grey', RY(sg*math.atan2(a-c, d-b)*-1))
        a, b = legs[0], legs[1]; B.beam((sg*a[0], HD+.12, a[1]), (sg*b[0], WD-.15, b[1]), .07, .07, 'grey'); B.beam((sg*a[0], WD-.15, a[1]), (sg*b[0], HD+.12, b[1]), .07, .07, 'grey')
        for z in (30.0, 33.3, 36.6): B.beam((sg*2.6 if z < 33.6 else sg*4.05, HD-.16, z), (sg*5.9, HD-.16, z), .09, .18, 'grey'); B.beam((sg*2.6 if z < 33.6 else sg*4.05, WD-.18, z), (sg*6.0, WD-.18, z), .09, .22, 'grey')
        [B.beam((sg*x, HD-.16, 37.1), (sg*x, HD-.16, 40.25), .09, .18, 'grey') for x in (1.2, 3.6)]
        B.stairs((sg*5.0, SD, 29.4), (sg*5.0, HD, 32.4), .62); B.stairs((sg*4.9, HD, 33.1), (sg*4.9, WD-.0, 30.6), .62)
        # the tub for her half-inch out on a bracket, the ten-inch lamp and the lookout's seat behind it
        x, z = 6.93, 35.0; B.lathe([(.5, 12.4), (1.18, 13.05), (1.18, 13.6), (0, 13.6)], sg*x, 0, z, 'y', 36, 'grey'); shield(B, ring_of(sg*x, z, 1.2, *((.2, pi+.6) if sg > 0 else (pi-.6, 2*pi-.2)), 22), 13.52, 14.4, every=.9); B.beam((sg*5.8, SD+.9, z), (sg*6.7, 12.6, z), .12, .12, 'grey')
        o = side([(5.9, 30.6), (7.1, 30.6), (7.1, 33.0), (5.9, 33.0)], sg); deck_plate(B, o, HD+.75, .07, 'deck'); rails(B, [(sg*7.05, 30.65), (sg*7.05, 32.95)], HD+.75, closed=False, every=1.0); [bracket(B, (sg*5.85, z), (sg*7.0, z), HD+.68, .9, .05) for z in (30.9, 32.7)]; lamp18(B, sg*6.5, HD+.75, 31.8, sg*1.55)
        for x, z, a in ((3.3, 37.7, 0), (4.9, 35.6, sg*pi/2), (1.0, 39.9, 0), (3.6, 38.4, sg*pi/2)): ready_box(B, sg*x, HD, z, .9, .85, .42, a)
        grille(B, sg*2.62, 12.2, 31.2, X_(sg) if False else sg*pi/2, .8, .7)
    # her bridge's wings: a floor, its fringe of brackets, the screens turned out along the top
    deck_plate(B, both(WG), WD, .12, 'deck'); H = 1.08
    for sg in (1, -1):
        q = [(sg*x, z) for x, z in WG[:4]]; shield(B, q, WD-.45, WD+H, every=.95); B.tube([(x*1.012, WD+H-.28, z) for x, z in q], .03, 4, 'grey'); windscreen(B, [(sg*x, z) for x, z in WG[1:4]], WD+H)
        knees(B, [(5.0, 27.6), (5.95, 31.2)], WD-.12, .5, 1.2, .5) if sg > 0 else None; B.box(.95, .5, .12, sg*6.12, WD+.35, 33.2, .02, 'grey')
        for z, a in ((32.6, 1.5), (35.2, 1.4)): lookout(B, sg*5.35, WD, z, sg*a)
        lamp18(B, sg*5.4, WD, 30.6, sg*1.9); target_post(B, sg*4.9, WD, 36.2, sg*1.0); flagbag(B, sg*3.6, WD, 29.2, 1.5); B.lathe([(.12, 0), (.14, .3), (.32, .62), (.34, .66), (.28, .66), (.1, .3)], sg*3.6, WD-.6, 37.2, 'z', 18, 'dark'); duckboard(B, sg*5.2, WD, 34.0, .8, 1.6)
    # the admiral's bridge standing out before: its floor, the deep screen splayed round it on ribs, the baffle over that throws the wind up
    o = both(AB); B.prism(both([(2.7, 34.6), (2.7, 39.0), (2.4, 39.35), (.3, 39.35)]), WD-.2, CB, 'grey'); deck_plate(B, o, CB, .1, 'deck'); lo = both([(2.45, 34.7), (2.45, 37.9), (2.15, 38.0), (2.15, 39.1), (.3, 39.1)])
    hi = both([(3.05, 34.7), (3.05, 38.35), (2.75, 38.42), (2.75, 40.0), (.3, 40.0)]); V = [(x, WD-.12, z) for x, z in lo]+[(x, CB+.35, z) for x, z in hi]; n = len(lo); B.add(V, [(i, i+1, n+i+1, n+i) for i in range(n-1)], 'grey'); B.add(V, [(n+i, n+i+1, i+1, i) for i in range(n-1)], 'grey')
    B.prism(both([(2.3, 34.8), (2.3, 38.9), (.3, 38.9)]), WD-.16, WD-.1, 'grey')
    for (a, b), (c, d), (a2, b2), (c2, d2) in zip(lo, lo[1:], hi, hi[1:]):
        k = max(1, int(math.dist((a, b), (c, d))/.55))
        for i in range(k): t = (i+.5)/k; p, q, r, s = lerp(a, c, t), lerp(b, d, t), lerp(a2, c2, t), lerp(b2, d2, t); l = math.dist((a, b), (c, d)) or 1; nx, nz = (d-b)/l, -(c-a)/l; B.beam((p+nx*.03, WD-.1, q+nz*.03), (r+nx*.05, CB+.34, s+nz*.05), .03, .1, 'grey')
    shield(B, hi, CB+.3, CB+1.4, every=.8); windscreen(B, hi, CB+1.4)
    # inside it: the compasses, chart tables, sights, voicepipes; the gyro repeater amid
    B.prism([(1.0, 36.6), (1.0, 38.7), (-1.0, 38.7), (-1.0, 36.6)], CB, CB+.1, 'wood'); us_ = lambda x, z: B.lathe([(.26, 0), (.26, .05), (.13, .12), (.11, .95), (.24, 1.0), (.26, 1.22), (.2, 1.4), (0, 1.46)], x, CB+.08, z, 'y', 20, 'dark'); us_(0, 38.1); us_(.75, 37.2)
    for sg in (1, -1): target_post(B, sg*1.9, CB, 38.9, sg*.6); voicepipes(B, sg*1.2, CB, 39.4, 0, 3); B.box(.9, .95, .6, sg*2.1, CB+.48, 36.2, .03, 'grey'); lookout(B, sg*2.3, CB, 37.4, sg*1.2); phone(B, sg*2.9, CB+.95, 35.6, -sg*pi/2)
    B.box(1.4, 1.0, .7, 0, CB+.5, 35.4, .04, 'grey'); B.tube([(1.35, CB, 35.2), (1.35, CB+2.3, 35.2)], .04, 6, 'grey'); [B.rod((1.35, CB+2.2, 35.2), (1.35+.7*math.cos(a), CB+1.6, 35.2+.7*math.sin(a)), .03, 5, 'grey') for a in (.5, 2.6, 4.7)]


# ---- the tower over it: wheelhouse, offices, the platform round her directors ------------------------------------------------------------------
TW = [(2.6, 26.8), (2.6, 33.0), (1.9, 34.1), (.3, 34.1)]
TU = [(1.5, 25.2), (3.25, 27.3), (3.25, 33.6), (2.4, 34.85), (.3, 34.85)]


def upper(out):
    B = P('Tower'); out.append(B); B.crease = 27; o = both(TW); B.prism(o, WD-.02, TB-.08, 'grey', bottom=False, top=False); footband(B, o, WD, .16); [B.tube([(x*1.003, v, z) for x, z in o], .028, 4, 'grey', closed=True) for v in (17.95, 19.35)]
    fit(B, TW, WD, 17.95, [(0, .12, 'd'), (0, .36, 'p'), (0, .56, 'g'), (0, .78, 'p'), (0, .92, 'p')]); fit(B, TW, 17.95, 19.4, [(0, .2, 'p'), (0, .45, 'p'), (0, .7, 'p')], base=None) if False else None
    # its wheelhouse windows in a band right round under the platform, each under a brow
    panes(B, TW, 18.75, [(0, 7), (1, 2)], .56, .5); front(B, 34.11, 18.75, (-1.35, -.45, .45, 1.35), .6, .5); panes(B, TW, 17.2, [(1, 1)], .4, .4)
    B.box(1.2, .5, .12, 0, 16.9, 34.18, .03, 'grey')
    slab(B, TU, TB); q = [(x, z) for x, z in TU]
    for sg in (1, -1):
        shield(B, [(sg*x, z) for x, z in TU[1:4]], TB-.5, TB+1.32, every=.8); windscreen(B, [(sg*x, z) for x, z in TU[1:4]], TB+1.32); knees(B, [(2.6, 27.2), (2.6, 33.0)], TB-.12, .62, 1.0, .75) if sg > 0 else None
        rails(B, [(sg*x, z) for x, z in TU[:2]], TB, closed=False, every=1.0); B.tube([(sg*x*1.01, TB+.9, z) for x, z in TU[1:4]], .025, 4, 'grey')
        for z, a in ((28.2, 1.6), (32.7, 1.1)): lookout(B, sg*2.6, TB, z, sg*a)
        for x, z, a in ((2.55, 30.4, 1.5), (1.9, 34.0, .5)): target_post(B, sg*x, TB, z, sg*a)
        signal12(B, sg*3.0, TB+.0, 29.3, sg*1.5, 1.2) if False else None; phone(B, sg*3.1, TB+.9, 31.6, -sg*pi/2); B.rungs(sg*2.6, WD+.2, TB-.1, 27.6, X_(sg), .4, .33, .12)
        # a gallery each side half way up, on knees, a searchlight sight on it
        o = side([(2.55, 28.4), (3.5, 28.6), (3.5, 31.4), (2.55, 31.6)], sg); deck_plate(B, o, 17.95, .07, 'deck'); rails(B, [(sg*x, z) for x, z in ((3.45, 28.6), (3.45, 31.4))], 17.95, closed=False, every=1.0); [bracket(B, (sg*2.6, z), (sg*3.45, z), 17.88, .7, .05) for z in (28.8, 30.0, 31.2)]; signal12(B, sg*3.1, 17.95, 30.0, sg*pi/2, 1.1)
    shield(B, [(TU[3][0], TU[3][1]), (0, TU[3][1]), (-TU[3][0], TU[3][1])], TB-.5, TB+1.32, every=.8); windscreen(B, [(TU[3][0], TU[3][1]), (0, TU[3][1]), (-TU[3][0], TU[3][1])], TB+1.32); rails(B, [(1.45, 25.3), (-1.45, 25.3)], TB, closed=False, every=1.0)
    B.box(1.0, 1.0, .5, 0, TB+.5, 33.6, .03, 'grey'); B.box(1.1, .05, .6, 0, TB+1.02, 33.6, .02, 'wood'); voicepipes(B, -.9, TB, 34.3, 0, 3)


def tops(out):
    D = P('Directors'); out.append(D); D.crease = 28; D.lathe([(1.35, TB-.02), (1.35, TB+1.55), (0, TB+1.55)], 0, 0, 31.6, 'y', 44, 'grey'); D.lathe([(1.45, TB), (1.45, TB+.18), (1.35, TB+.2)], 0, 0, 31.6, 'y', 44, 'dark'); D.push(T(0, TB+1.62, 31.5) @ Matrix.Diagonal((.86, .82, .86, 1.0))); dct(D, 0, 0, 1, True); D.pop()
    # the high-angle director behind it, higher, on its trunk
    D.lathe([(.95, TB-.02), (.95, 23.55), (1.1, 23.7), (1.1, 23.8), (0, 23.8)], 0, 0, 27.6, 'y', 40, 'grey'); [D.ring(.96, .02, 0, v, 27.6, 'y', 40, 4, 'grey') for v in (21.8, 22.9)]; D.push(T(0, 23.8, 27.6) @ Matrix.Scale(.86, 4)); hacs4(D, 0, 0, 0); D.pop(); D.rungs(0, TB+.3, 23.7, 26.62, 'z-', .36, .3, .1)
    o = [(1.9*math.cos(t), 27.6+1.9*math.sin(t)) for t in [2*pi*i/28 for i in range(28)]]; deck_plate(D, o, 23.55, .07, 'deck'); lines_on(D, o+[o[0]], 23.55, h=.95, every=1.0); [D.beam((.95*math.cos(a), 22.7, 27.6+.95*math.sin(a)), (1.8*math.cos(a), 23.5, 27.6+1.8*math.sin(a)), .06, .08, 'grey') for a in [2*pi*(i+.5)/8 for i in range(8)]]


# ---- the houses between her bridge and her fore funnel -----------------------------------------------------------------------------------
def trunkhouse(out):
    B = P('Fan_House'); out.append(B); B.crease = 27; h = [(2.5, 21.9), (2.5, 26.9)]; o = both(h); B.prism(o, SD-.02, 13.45, 'grey', bottom=False, top=False); footband(B, o, SD); deck_plate(B, both([(2.62, 21.8), (2.62, 27.0)]), 13.5, .08, 'deck'); fit(B, h, SD, 13.4, [(0, .15, 'G'), (0, .5, 'd'), (0, .82, 'g')]); [grille(B, s*1.3, 12.3, 21.88, pi, 1.0, .8) for s in (1, -1)]
    # over it a tall narrow house with a round lamp stand grown out of its after end, screens on both sides
    h = [(1.35, 23.0), (1.35, 26.3)]; o = both(h); B.prism(o, 13.48, 16.9, 'grey', bottom=False); B.tube([(x, 16.9, z) for x, z in o], .03, 5, 'grey', closed=True); fit(B, h, 13.5, 16.9, [(0, .5, 'd'), (0, .85, 'p')]); B.lathe([(.35, 14.9), (1.0, 15.8), (1.0, 16.9), (0, 16.9)], 0, 0, 22.7, 'y', 32, 'grey'); lines_on(B, [(1.0*math.cos(t), 22.7+1.0*math.sin(t)) for t in [lerp(-pi, 0, i/8) for i in range(9)]], 16.9, h=.95, every=.8); lamp18(B, 0, 16.9, 22.7, pi)
    for sg in (1, -1): rails(B, [(sg*2.55, 21.9), (sg*2.55, 26.9)], 13.5, closed=False, every=1.3); B.wall([(sg*1.9, 23.0), (sg*1.9, 25.4)], 13.5, 15.2, .04); B.tube([(sg*1.9, 15.2, 23.0), (sg*1.9, 15.2, 25.4)], .035, 5, 'grey'); mushroom(B, sg*2.1, 13.5, 26.3, .2, .6); lines_on(B, [(sg*1.3, 23.1), (sg*1.3, 26.2)], 16.9, h=.95, every=1.0); B.box(.9, .7, .6, sg*.6, 17.25, 25.2, .03, 'grey'); ready_box(B, sg*3.5, SD, 25.6, 1.0, .85, .5, sg*pi/2); cable_drum(B, sg*3.6, SD, 23.4, 0, .42, .7)


# ---- her foremast --------------------------------------------------------------------------------------------------------------------------
def tripod(M_, y0, z0, y1, z1, legs, r, seg=20):
    M_.tube([(0, y0, z0), (0, y1, z1)], r, seg, 'grey'); M_.lathe([(r*1.8, 0), (r*1.8, .1), (r*1.2, .2), (0, .2)], 0, y0, z0, 'y', 24, 'grey')
    for q in (1, -1): x, y, z, t = legs; M_.tube([(q*x, y, z), (q*r*.6, lerp(y0, y1, t), lerp(z0, z1, t))], r*.76, 16, 'grey'); M_.lathe([(r*1.5, 0), (r*1.5, .1), (r, .18), (0, .18)], q*x, y, z, 'y', 18, 'grey')
FM = lambda v: lerp(24.6, 23.0, (v-SD)/(27.4-SD))
MSF = 27.4


def foremast(out):
    M_ = P('Foremast'); out.append(M_); M_.crease = 28; tripod(M_, 13.5, FM(13.5), MSF+1.2, FM(MSF+1.2), (2.95, SD, 27.7, .8), .3); ladder(M_, lambda v: (0, FM(v)), 17.2, MSF-.2, .3, -1)
    starfish(M_, FM(MSF), MSF, [(.7, 21.6), (1.4, 22.3), (1.4, 23.6), (.6, 24.5)]); lf = lambda q, v: (q*lerp(2.95, .2, (v-SD)/(25.2-SD)), v, lerp(27.7, FM(25.2), (v-SD)/(25.2-SD)))
    for v in (19.2, 22.8): [M_.tube([lf(q, v), (0, v, FM(v))], .05, 7, 'grey') for q in (1, -1)]; M_.tube([lf(1, v), lf(-1, v)], .05, 7, 'grey')
    zt = lambda v: FM(MSF)-.75-(v-MSF)*.09; r = table([(MSF-1.6, .17), (31, .13), (36.4, .05)]); pole(M_, (0, MSF-1.7, zt(MSF-1.7)), (0, 36.4, zt(36.4)), r); [M_.box(.52, .3, 1.15, 0, v, FM(v)-.38, .04, 'grey') for v in (MSF-1.4, MSF+.95)]; ladder(M_, lambda v: (0, zt(v)), MSF+1.2, 34.6, .14, -1)
    yard_on(M_, MSF+.55, FM(MSF)+.5, 6.0, .08); yard_on(M_, 32.0, zt(32)-.16, 2.4, .05); [M_.rod((q*3.7, MSF+.55, FM(MSF)+.5), (q*.3, MSF-1.8, FM(MSF)), .03, 6, 'grey') for q in (1, -1)]; [lamp_(M_, q*.45, MSF-.6, FM(MSF)+.3, 0) for q in (1, -1)]; aerial279(M_, 36.4, zt(36.4))
    # the surface set's lantern on a bracket before the mast
    M_.beam((0, 25.0, FM(25)), (0, 25.0, FM(25)+1.0), .3, .12, 'grey'); M_.lathe([(.3, 0), (.62, .08), (.62, .16), (.6, .18), (.6, 1.1), (.4, 1.42), (0, 1.5)], 0, 25.05, FM(25)+1.0, 'y', 24, 'grey') if False else None


# ---- her three funnels ------------------------------------------------------------------------------------------------------------------------
FU = [(18.55, 1.62, 1.62, 23.4), (7.75, 1.66, 2.42, 23.4), (-2.45, 1.55, 1.62, 23.4)]; RAKE = .135                        # its middle at her superstructure deck, half breadth, half length, lip


def funnels(out):
    B = P('Funnels'); out.append(B); B.crease = 32
    for k, (z, w, l, v1) in enumerate(FU):
        n = 44; s_ = l-w; o = [(w*math.cos(t), w*math.sin(t)+(s_ if math.sin(t) > 1e-9 else -s_ if math.sin(t) < -1e-9 else 0)) for t in [2*pi*(i+.5)/n for i in range(n)]]
        O = lambda d, v: [(x*(1+d/w), v, z-(v-SD)*RAKE+zz*(1+d/((w+l)/2))) for x, zz in o]; y0 = SD
        B.loft([O(0, y0-.02), O(0, v1-.7), O(.03, v1-.6), O(.22, v1-.42), O(.22, v1-.12), O(.05, v1), O(-.08, v1), O(-.1, v1-2.6)], 'grey', caps=False); c = O(-.09, v1-2.4); B.add(c, [tuple(range(n))[::-1]], 'black'); B.add(c, [tuple(range(n))], 'black'); B.tube(O(.23, v1-.27), .035, 6, 'dark', closed=True)
        B.loft([O(.34, y0-.02), O(.34, y0+.16), O(.1, y0+.34), O(.0, y0+.36)], 'dark', caps=False)
        for v in (y0+2.6, y0+5.2, y0+7.8, y0+10.2): B.tube(O(.015, v), 1, mat='grey', closed=True, sq=(.1, .045))
        for v, d in ((v1-1.35, .28),): B.tube(O(d, v), .018, 5, 'rail', closed=True); [B.rod(O(0, v)[i], O(d, v)[i], .014, 4, 'rail') for i in range(0, n, 4)]
        for i in range(2, n, 5): B.beam(O(.004, y0+.4)[i], O(.004, v1-.8)[i], .07, .02, 'grey')
        # the cage of bars over its mouth
        zc = z-(v1-SD)*RAKE
        for e in (-.7, -.36, 0, .36, .7): zz = zc+l*e; ww = w*math.sqrt(max(0, 1-(max(0, abs(l*e)-s_)/w)**2)); hh = .7*(1-abs(e)*.5); B.tube([(ww*math.cos(t), v1-.02+hh*math.sin(t), zz) for t in [pi*j/12 for j in range(13)]], .028, 5, 'dark')
        B.tube([(0, v1+.68*math.sqrt(max(0, 1-(e*.97)**2)), zc+l*e) for e in [lerp(-1, 1, i/18) for i in range(19)]], .028, 5, 'dark')
        P_ = lambda x, dz, v: (x, v, z-(v-SD)*RAKE+dz)
        for dz, xs, top in ((l+.17, (-.3, .3), v1-1.6), (-l-.17, (-.42, 0, .42), v1-2.2)):
            for x in xs: B.tube([P_(x, dz, y0+.2), P_(x, dz, lerp(y0, top, .5)), P_(x, dz, top)], .09, 10, 'grey'); B.lathe([(.09, 0), (.13, .02), (.13, .1), (0, .12)], x, top, P_(x, dz, top)[2], 'y', 12, 'grey'); [B.box(.3, .07, .14, x, v, P_(x, dz, v)[2]-math.copysign(.05, dz), .01, 'grey') for v in (y0+3.4, y0+6.4, y0+9.4)]
        for v in [y0+.5+.34*i for i in range(int((v1-y0-1.6)/.34))]: a = P_(w, 0, v); B.tube([(w-.02, v, a[2]-.18), (w+.13, v, a[2]-.18), (w+.13, v, a[2]+.18), (w-.02, v, a[2]+.18)], .014, 4, 'rail')
        if k == 0: zz = P_(0, l+.3, 19.4)[2]; B.lathe([(.07, 0), (.09, .3), (.24, .8), (.26, .85), (.2, .85), (.05, .3)], 0, 20.2, zz, 'z', 18, 'brass'); B.box(.7, .06, .6, 0, 19.7, zz+.25, .01, 'grey'); [B.rod((s*.33, 19.7, zz+.5), (s*.33, 20.6, zz+.5), .014, 4, 'rail') for s in (1, -1)]                 # her siren on its little shelf
        for a, b in ((4.2, 4.0), (4.0, -4.6)): [B.rod((s*w*.96, v1-2.6, zc+(.3 if b > 0 else -.3)*l), (s*a, SD+.06, z+b*(1 if k != 1 else 1.1)), .012, 4, 'rail') for s in (1, -1)]             # its stays
    # the lamps' platform round her third funnel, on splayed legs
    z = -3.4; v = 15.2; pl = [(1.75, z+1.5), (2.6, z+1.75)]+[(3.35+1.35*math.cos(t), z+1.35*math.sin(t)) for t in [lerp(pi/2, -pi/2, i/14) for i in range(15)]]+[(2.6, z-1.75), (1.4, z-2.2)]
    for sg in (1, -1):
        q = side(pl[::-1], sg); deck_plate(B, q, v, .09); B.lathe([(1.35, v-.09), (1.1, v-.5), (.3, v-1.2), (0, v-1.2)], sg*3.35, 0, z, 'y', 32, 'grey'); lines_on(B, [(sg*x, zz) for x, zz in pl], v, h=1.05, every=.9)
        for x, zz in ((2.0, z+1.3), (2.0, z-1.6), (4.1, z+.7), (4.1, z-.7)): B.tube([(sg*(x+.2), GD if zz < -1 else SD, zz), (sg*x, v-.1, zz)], .07, 9, 'grey')
        B.beam((sg*2.2, SD+.1, z+1.3), (sg*4.05, v-1.4, z+.7), .06, .06, 'grey'); B.beam((sg*4.25, SD+.1, z-.7), (sg*2.05, v-1.0, z-1.6), .06, .06, 'grey'); B.rungs(sg*4.35, GD+.3, v-.1, z, X_(sg), .4, .33, .06)


# ---- between her funnels ----------------------------------------------------------------------------------------------------------------------
def amid(out):
    A = P('Funnel_Houses'); out.append(A); A.crease = 27
    for z0, z1, w, h in ((11.6, 14.9, 1.75, 12.55), (.9, 4.2, 1.7, 12.55)):                                    # her fans' houses on her middle line, louvred
        o = both([(w, z0), (w, z1)]); A.prism(o, SD-.02, h, 'grey', bottom=False); A.tube([(x, h, z) for x, z in o], .035, 5, 'grey', closed=True); footband(A, o, SD, .16)
        for s in (1, -1): grille(A, s*(w+.01), SD+1.2, (z0+z1)/2, s*pi/2, 2.2, 1.3, lid=False); [grille(A, s*.85, SD+1.2, z, a, 1.1, 1.1, lid=False) for z, a in ((z1+.01, 0), (z0-.01, pi))]; mushroom(A, s*.9, h, (z0+z1)/2+.7, .26, .6); A.lathe([(.1, 0), (.1, .1), (0, .14)], s*1.2, h, z0+.5, 'y', 12, 'grey')
    for sg in (1, -1):
        # the shelters her float gear hangs on: a box each side, floats on their ends against it and one flat on its roof
        z0, z1 = 11.5, 14.6; o = side([(2.75, z0), (5.2, z0), (5.2, z1), (2.75, z1)], sg); A.prism(o, SD-.02, 12.7, 'grey', bottom=False); A.tube([(x, 12.7, z) for x, z in o], .03, 5, 'grey', closed=True); footband(A, o, SD, .16); A.door(sg*3.8, SD+.1, z0, 'z-', .62, 1.5)
        raft_wall(A, T(sg*5.24, 11.6, 13.0) @ RY(sg*pi/2), 1.3, 2.2, False); raft_wall(A, T(sg*4.0, 11.55, z1+.05), 1.2, 2.05, True); raft_(A, sg*3.95, 12.72, 13.05, 1, 1.35, 2.4)
        # the platform for her Oerlikons on four posts
        x, z = 4.15, 8.6; o = side([(2.95, 7.0), (5.5, 7.0), (5.5, 10.2), (2.95, 10.2)], sg); deck_plate(A, o, 12.47, .09, 'deck'); shield(A, [(sg*3.0, 7.05), (sg*5.45, 7.05), (sg*5.45, 10.15), (sg*3.0, 10.15)] if sg > 0 else [(-3.0, 7.05), (-5.45, 7.05), (-5.45, 10.15), (-3.0, 10.15)], 12.4, 13.3, every=1.0)
        for a, b in ((3.1, 7.2), (5.35, 7.2), (5.35, 10.0), (3.1, 10.0)): A.beam((sg*a, SD, b), (sg*a, 12.4, b), .11, .11, 'grey')
        A.beam((sg*5.35, SD+.1, 7.2), (sg*5.35, 12.3, 10.0), .06, .06, 'grey'); A.beam((sg*5.35, 12.3, 7.2), (sg*5.35, SD+.1, 10.0), .06, .06, 'grey'); A.rungs(sg*4.2, SD+.2, 12.4, 6.95, 'z-', .4, .33, .06); [raft_wall(A, T(sg*5.62, 11.45, b) @ RY(sg*pi/2), 1.2, 1.95, True) for b in (8.0, 9.35)]
        ready_box(A, sg*3.5, 12.47, 9.8, .75, .7, .4, 0); ready_box(A, sg*3.5, 12.47, 7.4, .75, .7, .4, 0)
        for x, z, a in ((5.4, 2.0, sg*pi/2), (5.4, 3.6, sg*pi/2), (3.2, 5.2, 0), (5.5, 24.6, sg*pi/2), (5.3, 31.0, sg*pi/2)): ready_box(A, sg*x, SD, z, 1.2, 1.0, .7, a)
        for x, z in ((3.0, 16.0), (5.6, 28.0), (2.9, 3.0), (5.7, 5.8)): mushroom(A, sg*x, SD, z, .24, .75)
        hosereel(A, sg*2.6, SD, 5.4, 0, .32, .5); cable_drum(A, sg*4.9, SD, 26.6, sg*pi/2, .42, .7)


# ---- the deck her 4-inch guns stand on, over her torpedo tubes ------------------------------------------------------------------------------------
def gundeck(out):
    A = P('Gun_Deck'); out.append(A); A.crease = 27; z0, z1 = -15.9, 1.0; e = lambda z: ME(z)-.12
    for sg in (1, -1):
        zz = [lerp(z0, z1, i/10) for i in range(11)]; o = side([(4.4, z0)]+[(e(z), z) for z in zz]+[(4.4, z1)], sg); deck_plate(A, o, GD, .1, 'deck')
        # its side girder: deep at its ends, arched up over the tubes, holes to lighten it
        n = 40; Z = [lerp(z0, z1, i/n) for i in range(n+1)]; low = lambda z: GD-.42-.75*min(1, max(0, abs(z+7.2)-3.6)/3.4)**1.3; V = [(sg*(e(z)+.02), v, z) for z in Z for v in (low(z), GD+.02)]; F_ = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(n)]; A.add(V, F_, 'grey'); A.add([(x-sg*.05, y, z) for x, y, z in V], F_, 'grey')
        A.tube([(sg*e(z), low(z), z) for z in Z], .05, 5, 'grey'); [A.lathe([(.1, .035), (.1, .05), (0, .05)], 0, 0, 0, 'z', 10, 'black', r=T(sg*(e(z)-.0), (low(z)+GD)/2-.05, z) @ RY(sg*pi/2)) for z in Z[2:-2:2]]
        for z in (z0+.15, -11.9, -2.4, z1-.15):                                  # lattice legs under the guns
            for x in (e(z)-.1, 5.3): A.beam((sg*x, on(x, z), z), (sg*x, GD-.1, z), .15, .15, 'grey')
            A.beam((sg*(e(z)-.1), on(9, z)+.1, z), (sg*5.3, GD-.2, z), .08, .08, 'grey')
        for a, b in ((z0+.15, -11.9), (-2.4, z1-.15)): x = e(a)-.1; A.beam((sg*x, on(x, a)+.1, a), (sg*x, GD-.6, b), .09, .09, 'grey'); A.beam((sg*x, GD-.6, a), (sg*x, on(x, a)+.1, b), .09, .09, 'grey'); A.box(.06, .5, .5, sg*x, (on(x, a)+GD-.5)/2, (a+b)/2, .02, 'grey')
        for z in [z0+1.4*i for i in range(1, 12)]: A.beam((sg*4.3, GD-.2, z), (sg*(e(z)-.05), GD-.2, z), .08, .2, 'grey')
        # the ammunition house between the guns, its sides turned out along the top for the floats laid there
        lo = [(5.35, -10.4), (8.7, -10.4), (9.35, -9.3), (9.35, -5.1), (8.7, -4.0), (5.35, -4.0)]; hi = [(4.95, -10.9), (8.95, -10.9), (9.85, -9.5), (9.85, -4.9), (8.95, -3.5), (4.95, -3.5)]; a, b = side(lo, sg), side(hi, sg); A.prism(a, GD-.02, 12.0, 'grey', bottom=False, top=False); footband(A, a, GD, .16)
        m = len(a); V = [(x, 11.98, z) for x, z in a]+[(x, 12.45, z) for x, z in b]+[(x, 12.7, z) for x, z in b]; A.add(V, [(i+k, i+m+k, (i+1) % m+m+k, (i+1) % m+k) for k in (0, m) for i in range(m)], 'grey'); deck_plate(A, b, 12.5, .05, 'deck'); A.tube([(x, 12.7, z) for x, z in b], .035, 5, 'grey', closed=True)
        for z in (-9.0, -7.2, -5.4): raft_(A, sg*7.3, 12.52, z, 1, 2.6, 1.4)
        fit(A, lo[1:5], GD, 11.95, [(1, .2, 's'), (1, .5, 'g'), (1, .8, 's'), (0, .5, 'p'), (2, .5, 'p')], sg=(sg,)); A.door(sg*6.2, GD+.1, -4.0, 'z+', .66, 1.5); A.door(sg*6.2, GD+.1, -10.4, 'z-', .66, 1.5)
        for x, z, a in F4: A.lathe([(1.45, GD), (1.45, GD+.05), (0, GD+.05)], sg*x, 0, z, 'y', 44, 'grey'); [ready_box(A, sg*xx, GD, zz, .95, .8, .45, aa) for xx, zz, aa in ((4.95, z-.7, sg*pi/2), (4.95, z+.7, sg*pi/2))]
        lines_on(A, [(sg*(e(z)-.1), z) for z in (z0+.1, -11.0)], GD, every=1.5); lines_on(A, [(sg*(e(z)-.1), z) for z in (-3.4, z1-.1)], GD, every=1.5); lines_on(A, [(sg*(e(z0)-.1), z0+.08), (sg*4.6, z0+.08)], GD, every=1.5)
        A.stairs((sg*5.0, on(5, -18.2), -18.6), (sg*5.0, GD, -16.0), .66); A.stairs((sg*5.1, GD, 1.2), (sg*5.1, SD, 1.0), .6) if False else None
        # under it: the tubes' turntable, spare torpedoes against the casing, the rail their hoist runs on
        x, z = 7.72, -7.2; A.lathe([(1.35, on(7.7, z)-.06), (1.35, on(7.7, z)+.1), (0, on(7.7, z)+.1)], sg*x, 0, z, 'y', 40, 'grey'); A.beam((sg*7.7, GD-.42, -13), (sg*7.7, GD-.42, -1.4), .1, .18, 'dark')
        for v in (.55, 1.2, 1.85): A.lathe([(0, -3.3), (.12, -3.28), (.2, -3.1), (.262, -2.7), (.262, 1.6), (.2, 2.6), (.09, 3.2), (0, 3.22)], sg*4.35, on(4, -7)+v, -7.2, 'z', 18, 'dark')
        [A.beam((sg*4.1, on(4, z), z), (sg*4.1, GD-.2, z), .1, .1, 'grey') for z in (-9.0, -5.4)]
    w = [(3.95, -15.6), (3.95, -.9)]; o = both(w); A.prism(o, lambda x, z: on(x, z)-.06, GD-.06, 'grey', bottom=False, top=False); footband(A, o, on); deck_plate(A, both([(4.5, z0), (4.5, -.85)]), GD-.0, .1, 'deck')
    fit(A, w, on, GD-.1, [(0, .06, 'd'), (0, .9, 'd'), (0, .16, 's'), (0, .8, 's')])
    A.box(8.9, SD-GD+.02, .16, 0, (SD+GD)/2-.04, -.88, .02, 'grey')


def platform20(out):
    """The platform abaft her third funnel for four of her Oerlikons: a horseshoe on lattice legs, its screen, what stands under it."""
    A = P('Oerlikon_Platform'); out.append(A); A.crease = 27; v = 13.42; q = [(1.35, -9.0), (1.35, -13.1), (4.35, -13.1), (4.35, -5.4), (1.35, -5.4)]; o = [(4.35, -13.1), (4.35, -5.4), (-4.35, -5.4), (-4.35, -13.1), (-1.45, -13.1), (-1.45, -9.2), (1.45, -9.2), (1.45, -13.1)]
    deck_plate(A, o, v, .1, 'deck'); shield(A, o, v-.06, v+.95, closed=True, every=1.1)
    for sg in (1, -1):
        L_ = [(4.2, -12.9), (4.2, -9.3), (4.2, -5.6)]; M = [(1.7, -12.9), (1.7, -9.3), (1.7, -5.6)]
        for x, z in L_+M: A.beam((sg*x, GD, z), (sg*x, v-.1, z), .12, .12, 'grey')
        for (a, b), (c, d) in list(zip(L_, L_[1:]))+[(L_[0], M[0]), (L_[2], M[2])]: A.beam((sg*a, GD+.1, b), (sg*c, v-.2, d), .07, .07, 'grey'); A.beam((sg*c, GD+.1, d), (sg*a, v-.2, b), .07, .07, 'grey')
        for z in (-9.3, -5.7): ready_box(A, sg*2.4, v, z, .85, .75, .45, 0)
        ready_box(A, sg*3.9, v, -9.3, .85, .75, .45, sg*pi/2); A.lathe([(.5, 0), (.5, .03), (0, .03)], sg*3.2, v, UZ[0], 'y', 24, 'grey'); A.lathe([(.5, 0), (.5, .03), (0, .03)], sg*3.2, v, UZ[1], 'y', 24, 'grey')
        A.stairs((sg*2.9, GD, -15.4), (sg*2.9, v, -13.2), .6); o_ = side([(2.0, -12.4), (3.8, -12.4), (3.8, -6.2), (2.0, -6.2)], sg); A.prism(o_, GD-.02, 12.1, 'grey', bottom=False); footband(A, o_, GD, .16); A.door(sg*3.8, GD+.1, -8.0, X_(sg), .62, 1.5); A.port(sg*3.8, GD+1.35, -10.4, X_(sg), .15)
    # her galley's great funnel and the vents grouped round it, a railed ring at its head
    z = -17.0; A.lathe([(1.25, on(0, z)-.1), (1.25, 15.0), (1.75, 15.12), (1.75, 15.24), (1.3, 15.26), (1.3, 17.2), (1.18, 17.32), (0, 17.32)], 0, 0, z, 'y', 40, 'grey'); lines_on(A, [(1.68*math.cos(t), z+1.68*math.sin(t)) for t in [2*pi*i/16 for i in range(17)]], 15.24, h=.95, every=.8)
    for i in range(14): a = 2*pi*i/14; A.tube([(1.34*math.cos(a), GD, z+1.34*math.sin(a)), (1.34*math.cos(a), 14.9, z+1.34*math.sin(a))], .07 if i % 3 else .12, 8, 'grey')
    A.rungs(1.3, GD+.3, 17.0, z, 'x+', .4, .33, .16); [A.ring(1.31, .025, 0, v_, z, 'y', 36, 4, 'grey') for v_ in (16.0, 16.8)]


# ---- abaft that: the box of a house her aircraft crews had, the guns' roofs, her after director and control -------------------------------------
H1 = [(2.6, -23.0), (2.6, -18.6)]
H2 = [(2.9, -34.4), (2.9, -30.2), (2.9, -23.6)]
H3 = [(2.65, -39.4), (2.65, -34.4)]
RF = 15.95


def after(out):
    A = P('After_House'); out.append(A); A.crease = 27; low = [(2.9, -40.2), (2.9, -15.8)]; o = both(low); A.prism(o, lambda x, z: on(x, z)-.06, GD-.05, 'grey', bottom=False, top=False); footband(A, o, on); A.prism(o, GD-.06, GD, 'deck', bottom=False)
    fit(A, low, on, GD-.1, [(0, .04, 's'), (0, .1, 'd'), (0, .2, 's'), (0, .52, 's'), (0, .6, 'd'), (0, .68, 'G'), (0, .78, 's'), (0, .86, 'd'), (0, .94, 's')])
    # the forward one, ribbed with stiffeners, floats nested on its roof
    o = both(H1); A.prism(o, GD-.02, 13.2, 'grey', bottom=False); A.tube([(x, 13.2, z) for x, z in o], .035, 5, 'grey', closed=True); lines_on(A, o+[o[0]], 13.2, h=.95, every=1.2); fit(A, H1, GD, 13.2, [(0, .8, 'd'), (0, .2, 'p')])
    for sg in (1, -1): [A.beam((sg*2.63, GD+.05, z), (sg*2.63, 13.1, z), .07, .09, 'grey') for z in (-22.6, -21.6, -20.7, -18.9)]; raft_(A, sg*1.1, 13.22, -20.0, 2, 1.35, 2.4)
    # the tall one: a plain box, its roof carrying a tub at each fore corner, her after control and high-angle director
    o = both(H2); A.prism(o, GD-.02, RF, 'grey', bottom=False, top=False); deck_plate(A, both([(3.0, -34.5), (3.0, -23.5)]), RF, .1, 'deck'); footband(A, o, GD, .18); [A.tube([(x*1.003, v, z) for x, z in o], .028, 4, 'grey', closed=True) for v in (12.8,)]
    fit(A, H2, GD, 12.7, [(0, .3, 'd'), (0, .7, 's'), (1, .12, 's'), (1, .36, 'g'), (1, .6, 's'), (1, .85, 'd')]); fit(A, H2, 12.8, RF-.1, [(0, .5, 'p'), (1, .2, 'p'), (1, .5, 'g'), (1, .75, 'p')]); A.door(0, GD+.1, -23.6, 'z+', .7, 1.6); [A.port(s*1.6, 14.4, -23.6, 'z+', .16) for s in (1, -1)]
    for sg in (1, -1):
        x, z = 2.75, -24.8; A.lathe([(.5, 14.6), (1.2, 15.5), (1.25, 15.62), (1.25, 16.0), (0, 16.0)], sg*x, 0, z, 'y', 36, 'grey'); shield(A, ring_of(sg*x, z, 1.26, *((-.4, pi+.9) if sg > 0 else (pi-.9, 2*pi+.4)), 22), 15.9, 16.85, every=.9)
        rails(A, [(sg*2.95, -34.3), (sg*2.95, -26.1)], RF, closed=False, every=1.3); A.rungs(sg*2.9, GD+.3, RF-.1, -28.4, X_(sg), .42, .33, .13); pomdir(A, sg*2.2, RF, -33.4, sg*2.2); ready_box(A, sg*1.2, RF, -25.3, .8, .75, .4, 0); mushroom(A, sg*2.4, RF, -27.4, .2, .6)
    rails(A, [(2.9, -34.4), (-2.9, -34.4)], RF, closed=False, every=1.3)
    # her after 8-inch director's cab, turned aft; the high-angle one before it, raised
    A.lathe([(1.2, RF-.02), (1.2, RF+.7), (0, RF+.7)], 0, 0, -31.2, 'y', 40, 'grey'); A.push(T(0, RF+.75, -31.2) @ Matrix.Diagonal((.72, .72, .72, 1.0))); dct(A, 0, 0, -1, False); A.pop()
    A.lathe([(.95, RF-.02), (.95, RF+1.6), (1.1, RF+1.75), (0, RF+1.75)], 0, 0, -28.2, 'y', 40, 'grey'); A.push(T(0, RF+1.75, -28.2) @ Matrix.Scale(.84, 4)); hacs4(A, 0, 0, 0, pi); A.pop(); A.rungs(.95, RF+.2, RF+1.7, -28.2, 'x+', .36, .3, .1)
    # the pom-poms' platforms: round-ended decks from the house out over her side deck, each on a drum of a store
    for sg in (1, -1):
        x, z = 6.85, -30.6; R = 2.55; arc = [(x+R*math.cos(t), z+R*math.sin(t)) for t in [lerp(-pi/2, pi/2, i/20) for i in range(21)]]; o = side([(2.85, z-R)]+arc+[(2.85, z+R)], sg); deck_plate(A, o, PA, .1, 'deck'); shield(A, [(sg*a, b) for a, b in [(3.0, z-R)]+arc+[(3.0, z+R)]], PA-.45, PA+.95, every=1.0)
        r = 1.95; dr = [(x-.3+r*math.cos(t), z+r*math.sin(t)) for t in [2*pi*i/20 for i in range(20)]]; o = side(dr, sg); A.prism(o, lambda a, b: on(a, b)-.06, PA-.06, 'grey', bottom=False, top=False); footband(A, o, on); A.push(T(sg*(x-.3), 0, z) @ RY(sg*pi/2)); A.door(.5, on(8, z)+.12, 1.88, 'z+', .66, 1.5, ) ; A.port(-.6, on(8, z)+1.6, 1.86, 'z+', .16); A.pop()
        for a in (-1.2, -.4, .4, 1.2): A.beam((sg*(x-.3+1.9*math.cos(a)), PA-.9, z+1.9*math.sin(a)), (sg*(x+2.4*math.cos(a)), PA-.12, z+2.4*math.sin(a)), .07, .1, 'grey')
        A.lathe([(1.9, PA), (1.9, PA+.04), (0, PA+.04)], sg*x, 0, z, 'y', 44, 'grey') if False else None; [ready_box(A, sg*a, PA, b, .85, .75, .4, 0) for a, b in ((4.2, z+2.1), (4.2, z-2.1))]; A.rungs(sg*4.6, on(4, z)+.3, PA-.1, z-R-.02, 'z-', .42, .33, .1)
        A.lathe([(.42, 0), (.46, .1), (.46, 1.7), (.3, 2.1), (0, 2.2)], sg*7.9, on(7.9, -34.6), -34.6, 'y', 22, 'grey')
    # the last of them: her after lamp in its round screen, the crews' shelters, a vent like a drum
    o = both(H3); A.prism(o, GD-.02, 13.0, 'grey', bottom=False); A.tube([(x, 13.0, z) for x, z in o], .035, 5, 'grey', closed=True); footband(A, o, GD, .16); fit(A, H3, GD, 13.0, [(0, .2, 'd'), (0, .5, 'g'), (0, .8, 's')]); lines_on(A, [(2.55, -35.0), (2.55, -39.3), (-2.55, -39.3), (-2.55, -35.0)], 13.0, h=.95, every=1.2)
    A.lathe([(1.5, 12.98), (1.5, 13.75), (0, 13.75)], 0, 0, -35.2-.1, 'y', 36, 'grey') if False else A.lathe([(.7, 12.98), (.7, 13.2), (1.55, 13.6), (1.55, 13.75), (0, 13.75)], 0, 0, -35.2, 'y', 36, 'grey')
    for sg in (1, -1): A.lathe([(.75, GD), (.75, 13.9), (.82, 13.95), (.82, 14.5), (0, 14.6)], sg*1.75, 0, -38.3, 'y', 28, 'grey'); A.lathe([(1.15, 11.6), (1.15, 12.5), (1.1, 12.5), (1.1, 11.66), (0, 11.66)], sg*3.85, 0, -36.4, 'y', 28, 'grey'); [A.beam((sg*2.65, 10.6, -36.4+e), (sg*3.8, 11.6, -36.4+e), .08, .08, 'grey') for e in (-.6, .6)]; signal12(A, sg*3.85, 11.66, -36.4, sg*1.9, .9)
    # the ladder up to X's deck behind the mast, the gangway across
    A.stairs((2.0, on(2, -40.4)+.02, -40.5), (2.0, SD, -43.4), .7) if False else None


def boats(out):
    B = P('Boats'); out.append(B)
    for sg in (1, -1):
        cutter(B, sg, 8.05, 8.75, 26.6); cutter(B, sg, 8.3, 8.75, 6.6); cutter(B, sg, 7.75, 8.7, -42.4, 8.23)
        x = 7.05; v = on(7, -23)+.95; launch(B, sg*x, v, -22.8, 10.67, 2.75, 1.4, 0, cover=False, cabin=True); [B.box(2.0, .3, .24, sg*x, on(7, z)+.16, z, .02, 'wood') for z in (-26.0, -22.8, -19.6)]; [B.beam((sg*(x+s*1.0), on(7, z), z), (sg*(x+s*1.15), on(7, z)+1.0, z), .11, .11, 'wood') for z in (-25.6, -20.0) for s in (1, -1)]


def crane_(out):
    """Her crane, stowed: its lattice jib laid athwart over her starboard launch from a post on her middle line."""
    C = P('Crane'); out.append(C); C.crease = 28; lattice_crane(C, 0, GD, -23.3+.0, -pi/2*1.0, 3.6, 10.2, 1.2) if False else None
    x0, y0, z = 1.5, 13.9, -23.25; C.lathe([(.55, GD), (.55, 13.2), (.7, 13.3), (.7, 13.6), (0, 13.6)], x0, 0, z, 'y', 28, 'grey') if False else None
    a, b = Vector((2.7, 14.6, -23.3)), Vector((-9.4, 11.0, -21.6)); u = (b-a).normalized(); s = u.cross(Vector((0, 1, 0))).normalized(); w = s.cross(u); L_ = (b-a).length; at = lambda t, p, q: a+u*(L_*t)+s*p+w*q; h = lambda t: .62*(1-abs(t-.35)*.9) if t > .35 else .3+.32*t/.35
    N = 16
    for p in (1, -1):
        for q in (1, -1): C.tube([tuple(at(i/N, p*h(i/N), q*h(i/N))) for i in range(N+1)], .055, 7, 'grey')
        for i in range(N): t0, t1 = i/N, (i+1)/N; k = 1 if i % 2 else -1; C.rod(tuple(at(t0, p*h(t0), k*h(t0))), tuple(at(t1, p*h(t1), -k*h(t1))), .032, 5, 'grey'); C.rod(tuple(at(t0, k*h(t0), p*h(t0))), tuple(at(t1, -k*h(t1), p*h(t1))), .032, 5, 'grey')
    C.box(1.0, 1.3, 1.2, 2.55, 14.4, -23.2, .06, 'grey'); C.lathe([(.5, GD), (.5, 13.6), (.68, 13.75), (0, 13.75)], 2.55, 0, -23.2, 'y', 24, 'grey') if False else C.beam((2.55, 13.2, -23.2), (2.55, 13.9, -23.2), .8, .8, 'grey')
    C.lathe([(.32, -.1), (.32, .1), (.26, .1), (.26, -.1), (.32, -.1)], b.x, b.y, b.z, 'z', 22, 'dark'); C.box(.4, .3, .4, b.x, b.y, b.z, .04, 'grey'); C.rod(tuple(b), (b.x, b.y-1.5, b.z), .02, 5, 'rail'); C.box(.2, .36, .16, b.x, b.y-1.65, b.z, .03, 'dark')
    C.lathe([(.4, -.55), (.4, -.5), (.22, -.45), (.22, .45), (.4, .5), (.4, .55), (0, .55)], 1.6, 13.75, -22.2, 'x', 22, 'grey'); C.box(1.3, .3, .9, 1.6, 13.35, -22.2, .04, 'grey'); [C.rod((1.6+e, 13.95, -22.3), tuple(at(.3, e, .6)), .014, 4, 'rail') for e in (-.12, .12)]
    C.tube([(-6.6, on(6, -22.6), -24.3+.2), (-6.6, 11.3, -24.1)], .09, 8, 'grey') if False else None


# ---- the eight-sided house X's barbette rises from ----------------------------------------------------------------------------------------------
XH = [(1.9, -57.5), (3.4, -57.2), (5.9, -54.2), (5.9, -47.2), (3.2, -42.6), (1.6, -41.6)]


def xhouse(out):
    A = P('X_House'); out.append(A); A.crease = 27; o = both(XH); A.prism(o, lambda x, z: on(x, z)-.06, SD-.06, 'grey', bottom=False, top=False); footband(A, o, on); lip = [(1.95, -57.65), (3.48, -57.34), (6.02, -54.26), (6.02, -47.16), (3.28, -42.46), (1.62, -41.45)]; deck_plate(A, both(lip), SD, .1, 'deck')
    fit(A, XH, on, SD-.1, [(1, .3, 's'), (1, .7, 'd'), (2, .1, 's'), (2, .3, 'd'), (2, .5, 'g'), (2, .7, 's'), (2, .9, 's'), (3, .25, 's'), (3, .55, 'h'), (3, .8, 's')]); [A.port(s*1.0, on(0, -57)+1.6, -57.5, 'z-', .16) for s in (1, -1)]; A.door(0, on(0, -57)+.12, -57.5, 'z-', .7, 1.6)
    rails(A, [(x*.985, z) for x, z in both(lip)], SD, closed=False, every=1.5, holes=[(0, -50.98, 3.3)])
    for sg in (1, -1):
        for x, z, a in ((4.9, -46.8, sg*.9), (3.6, -55.6, sg*2.4)): ready_box(A, sg*x, SD, z, .95, .85, .5, a)
        for x, z in ((5.0, -53.6), (3.0, -44.2), (5.3, -48.6)): mushroom(A, sg*x, SD, z, .24, .75)
        A.tube([(sg*(5.9+.05), SD+.36, -53.6), (sg*5.7, SD+.36, -48.0)], .11, 10, 'canvas') if False else None; [A.tube([(sg*(5.35-.0*k), SD+.12+.12*(k > 1), -52.6+.0), (sg*5.35+sg*.13*(k % 2), SD+.12+.12*(k > 1), -49.8)], .06, 7, 'canvas') for k in range(4)]
        A.stairs((sg*2.4, on(2.4, -39)+.0, -40.4), (sg*2.4, SD, -42.9), .66) if False else None; cable_drum(A, sg*4.4, on(4.4, -58.4), -58.6, sg*.4, .5, .9)
        A.lathe([(.4, 0), (.44, .1), (.44, 1.6), (.28, 2.0), (0, 2.1)], sg*6.6, on(6.6, -55.2), -55.6, 'y', 22, 'grey')
    # the gangway from the after house over to it
    o = both([(1.1, -41.7), (1.1, -39.3)]); deck_plate(A, o, SD-.02, .09, 'deck'); [lines_on(A, [(s*1.05, -41.6), (s*1.05, -39.4)], SD, h=.95, every=1.1) for s in (1, -1)]


# ---- her mainmast -------------------------------------------------------------------------------------------------------------------------------------
MSA = 23.2; MM = lambda v: lerp(-42.7, -40.9, (v-SD)/(MSA-SD)) if False else lerp(-40.9, -43.0, (v-SD)/(MSA-SD))


def mainmast(out):
    M_ = P('Mainmast'); out.append(M_); M_.crease = 28; tripod(M_, SD, MM(SD), MSA+1.2, MM(MSA+1.2), (2.2, SD, -44.4+.6, .9), .27); ladder(M_, lambda v: (0, MM(v)), 11.2, MSA-.2, .27, 1); starfish(M_, MM(MSA), MSA, [(.7, -44.3), (1.5, -43.7), (1.5, -42.2), (.6, -41.6)])
    zt = lambda v: MM(MSA)-.72-(v-MSA)*.07; r = table([(MSA-1.6, .15), (28, .11), (33.6, .045)]); pole(M_, (0, MSA-1.7, zt(MSA-1.7)), (0, 33.6, zt(33.6)), r); [M_.box(.48, .3, 1.05, 0, v, MM(v)-.36, .04, 'grey') for v in (MSA-1.4, MSA+.9)]; ladder(M_, lambda v: (0, zt(v)), MSA+1.2, 32.0, .13, -1)
    yard_on(M_, MSA+.6, MM(MSA)+.45, 3.6, .06); yard_on(M_, 28.8, zt(28.8)-.14, 1.9, .045); aerial279(M_, 33.6, zt(33.6)); M_.tube([(0, 19.6, MM(19.6)-.3), (0, 23.6, -47.6)], .08, 9, 'grey'); M_.rod((0, 23.5, -47.4), (0, 27.0, zt(27)-.1), .012, 4, 'rail')
    M_.box(.7, .9, .7, 0, 24.7, MM(MSA)-.0, .06, 'grey') if False else None


# ---- her quarterdeck -----------------------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    Q = P('Quarterdeck'); out.append(Q)
    for sg in (1, -1):
        for x, z, r, h in ((6.4, -45.6, .28, .75), (6.6, -59.8, .3, .75), (5.4, -63.6, .3, .75), (4.6, -70.0, .3, .75), (3.6, -75.2, .28, .75), (3.6, -80.0, .28, .7), (2.4, -85.4, .24, .65), (7.6, -38.0, .26, .7)): mushroom(Q, sg*x, on(x, z), z, r*.85, h)
        for x, z, a in ((3.9, -61.6, sg*.4), (4.6, -66.8, sg*pi/2)): ready_box(Q, sg*x, on(x, z), z, 1.0, .85, .5, a)
        for x, z in ((3.0, -73.0), (6.0, -61.4)): hatch(Q, sg*x, on(x, z), z, .9, 1.2)
        # her brow stowed along the edge of her deck, a ladder of planks
        x = 5.55; Q.push(T(sg*x, on(x, -68.2)+.24, -68.2) @ RY(sg*.17)); [Q.beam((e, 0, -3.6), (e, 0, 3.6), .08, .2, 'wood') for e in (-.42, .42)]; [Q.beam((-.42, .04, z), (.42, .04, z), .08, .05, 'wood') for z in [-3.4+.4*i for i in range(18)]]; Q.pop()
        hosereel(Q, sg*5.9, on(5.9, -58.0), -58.0, sg*pi/2, .32, .5); cable_drum(Q, sg*2.9, on(3, -83.2), -83.2, 0, .46, .75)
        x, z = sg*(ME(-78)-.6), -78.0; v = on(4, z); Q.lathe([(.18, 0), (.18, .08), (.11, .26), (.1, .8), (0, .8)], x, v, z, 'y', 14, 'grey'); Q.tube([(x, v+.2, z), (x, v+2.3, z), (x+sg*.18, v+2.75, z), (x+sg*.75, v+2.95, z), (x+sg*1.2, v+2.85, z)], .075, 9, 'grey')
        with Q.at(T(sg*1.0, on(1, -88.4), -88.4)): Q.box(.7, .12, 2.2, 0, .06, 0, .02, 'grey'); [Q.cyl(.23, .7, 0, .35, e, 'x', 16, .03, 'grey') for e in (-.8, -.27, .27, .8)]; [Q.rod((s*.36, .1, e), (s*.36, .64, e), .025, 5, 'grey') for s in (1, -1) for e in (-1.05, 1.05)]
    capstan(Q, 0, -76.4, .72); hatch(Q, 0, on(0, -80.4), -80.4, 1.1, 1.4); hatch(Q, 0, on(0, -71.2), -71.2, 1.1, 1.4); Q.box(1.3, .55, 1.6, 0, on(0, -84.2)+.27, -84.2, .04, 'grey'); [Q.box(.5, .03, .6, s*.3, on(0, -84.2)+.56, -84.2+e, .01, 'glass') for s in (1, -1) for e in (.4, -.4)]; Q.wall([(1.1, -86.3), (-1.1, -86.3)], on(0, -86), on(0, -86)+1.5, .05); Q.beam((-1.1, on(0, -86)+1.5, -86.3), (1.1, on(0, -86)+1.5, -86.3), .09, .06, 'grey')
    a, b = -93.6, on(0, -93.6); e = .5; Q.tube([(e, b, a), (e, b+7.0, a-.75)], .05, 8, 'grey'); [Q.rod((x, b, a+z), (e, b+2.6, a-.22), .026, 5, 'grey') for x, z in ((.15, 1.1), (.85, 1.1))]; Q.lathe([(.08, 0), (.11, .06), (0, .14)], e, b+7.0, a-.75, 'y', 12, 'grey')
    K_.gear(Q, [FR(z) for z in (-90.2, -68.6, -48.2)], [FR(z) for z in (-83.6, -52.6)]); zz = [lerp(-91.6, -16.6, i/44) for i in range(45)]
    for sg in (1, -1): lines_on(Q, [(sg*(ME(z)-.12), z) for z in zz], lambda x, z: MD(x, z)-.01, every=1.7)
    arc = [(ME(-91.6)-.12, -91.6), (1.75, -92.9), (1.1, -93.8), (0, -94.2)]; lines_on(Q, both(arc), lambda x, z: MD(x, z)-.01, every=1.4)


# ---- her aerials and halyards ----------------------------------------------------------------------------------------------------------------
def rigging(out):
    W = P('Rigging'); out.append(W); w = lambda a, b, r=.014, sag=0.0, n=8: [W.rod(tuple(lerp(a[k], b[k], i/n)-(sag*4*(i/n)*(1-i/n) if k == 1 else 0) for k in range(3)), tuple(lerp(a[k], b[k], (i+1)/n)-(sag*4*((i+1)/n)*(1-(i+1)/n) if k == 1 else 0) for k in range(3)), r, 3, 'rail') for i in range(n)]
    fz, mz = FM(MSF)+.5, MM(MSA)+.45
    for q in (1, -1):
        w((q*2.6, MSF+.6, fz), (q*1.8, MSA+.7, mz), sag=.7, n=12); w((q*4.8, MSF+.6, fz), (q*3.2, MSA+.7, mz), sag=.8, n=12); w((q*5.4, MSF+.55, fz), (q*4.0, WD+1.0, 29.0), n=2); w((q*4.9, MSF+.55, fz), (q*3.5, WD+1.0, 29.0), n=2); w((q*4.2, MSF+.55, fz), (q*3.0, WD+1.0, 29.6), n=2)
        w((q*.1, 31.6, FM(MSF)-1.1), (q*5.9, SD+.1, 15.6), n=3); w((q*.1, MSF-.4, FM(MSF)), (q*5.9, SD+.1, 19.8), n=3); w((q*.1, MSA-.3, MM(MSA)), (q*5.6, SD+.1, -48.0), n=3); w((q*.1, 28.4, MM(MSA)-1.0), (q*5.7, SD+.1, -52.8), n=3)
    w((0, 35.8, FM(MSF)-1.5), (.35, on(0, 95)+7.0, 95.2), sag=.9, n=14); w((0, 33.0, MM(MSA)-1.4), (.5, on(0, -94)+6.7, -94.3), sag=.7, n=12)
