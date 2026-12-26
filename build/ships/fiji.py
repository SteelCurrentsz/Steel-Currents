"""Steel Currents: Naval Battles. HMS Fiji as she was in the spring of 1941: twelve 6-inch in four triples, eight 4-inch in
four twins, two eight-barrelled pom-poms, two fourfold half-inch, six 21-inch tubes in two triples, her Walruses.

*Measured* off her yard's own drawings of her as fitted (John Brown, Clydebank, September 1940, an eighth of an inch to the
foot; the Admiralty's copies): her profile, her forecastle deck, her superstructure decks, her hangars' roof, her chart house
flat, her lower and upper bridges, the lamps' platform. Where her machine guns went in her refit of July 1940 is marked on
them in red. *From photographs* of her and of her turrets' kind: the face of her bridge, her turrets, her hangars' doors.
*Worked out*: her sections (fiji_lines.py), the fittings of her walls. Her kit is her navy's (royalnavy.py) and some of it
the King George V's (kgv.py). Everything in metres: z from her middle, y from her waterline. Her big searchlights are the
game's own (shared/lampSeats.js)."""
from common import *
from hullform import FT
from fiji_lines import L, STATIONS, STERN, DR
from parts import bilge_keel, rudder
from usn_cruiser import pole, yard_on, launch
from usn_battleship import side
from decks import Deck
from kriegsmarine import *
from royalnavy import *
import random
import royalnavy as rn
import bismarck as bk
from bismarck import fit, footband, knees, wall_at, capstan, ov, shield
from kgv import starfish, ladder, raft_wall, raft_, panes, front, lobe, both, slab, X_, dct, crane_rn
from rodney import lamp18

ZB = L.zb


class Decks(Deck):
    def MD(s, x, z): return s.L.deck(x, z)


K_ = Decks(L, .02); MD, ME = K_.MD, K_.ME
UP = lambda x, z: L.deck(x, z, True)                                                     # her upper deck, which runs aft from under her forecastle deck
AFTER = [(9.42, ZB+.4), (9.36, -20), (9.24, -26), (9.06, -31.0), (8.6, -32.2), (6.62, -32.24), (6.5, -36.0), (6.12, -42.7), (5.78, -47.4), (2.6, -52.2), (0, -52.9)]        # the forecastle deck run on aft over her tubes and round X's barbette
aft_x = table(sorted((z, x) for x, z in AFTER))
FCY = lambda z: L.upper_y(max(z, -40.0))
FC = lambda x, z: FCY(z)+.004*max(0, 9-abs(x)) if z < ZB+.4 else MD(x, z)
def on(x, z): return FC(x, z) if z > -52.9 and (z > ZB or abs(x) < aft_x(z)) else UP(x, z)
bk.on = on
FR = L.f
SD, HR, CF, LB, UB = 9.4, 13.35, 12.1, 14.45, 16.75          # superstructure deck, hangar roof, chart house flat, lower bridge, upper bridge
SA, SL = 9.28, 11.53                                              # superstructure deck aft, the lamps' platform on her after funnel

# ---- her mountings ------------------------------------------------------------------------------------------
KINDS = rn.KINDS
TT = [(55.4, 7.86), (44.75, 10.33), (-48.6, 8.08), (-58.4, 5.7)]
F4 = [(6.9, -14.1, pi), (6.75, -27.3, 0)]
PM = (6.45, 14.3); TU = (6.55, -18.06); MG = (6.7, 28.5)
SEATS = [('bl6t', 'Turret_1', 0, TT[0][1], TT[0][0], 0), ('bl6t', 'Turret_2', 0, TT[1][1], TT[1][0], 0), ('bl6x', 'Turret_3', 0, TT[2][1], TT[2][0], pi), ('bl6t', 'Turret_4', 0, TT[3][1], TT[3][0], pi)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, a) in enumerate(F4): SEATS.append(('qf4', f'Four_{s}{i+1}', sg*x, on(x, z)+.1, z, a))
    SEATS.append(('pom8', f'Pom_{s}', sg*PM[0], HR+.1, PM[1], 0)); SEATS.append(('tt3b', f'Tubes_{s}', sg*TU[0], UP(*TU)+.05, TU[1], pi))
SEATS.sort(key=lambda s: s[1])          # as Blender writes them out, so the sheet and the model stand in one order

SHEET = {'main': ['bl6t', 'bl6x'], 'sec': ['qf4'], 'names': ['A', 'B', 'X', 'Y'], 'on': {}, 'aa': [
    ('pom8', '2-pdr Mk VIII octuple', 40, .35, 3600, 'pom', (-.17, 1.40), ["Her two eight-barrelled pom-poms, on her hangars' roofs either side of her fore funnel."])]}
VIEWS = {'plan': ((-900, 14, -2), (0, 12, 0), 11.6), 'bow': ((76, 28, 142), (0, 7, 24), 32), 'quarter': ((-80, 32, -144), (0, 7, -22), 32), 'port': ((260, 16, 0), (0, 9, 0), 42), 'stbd': ((-260, 16, 0), (0, 9, 0), 42), 'top': ((0, 430, 0), (0, 0, .01), 24), 'bridge': ((30, 24, 66), (0, 14, 32), 34),
         'brsd': ((38, 19, 32), (0, 14, 28), 40), 'brbk': ((-26, 32, 2), (0, 15, 26), 42), 'brfr': ((5, 17, 66), (0, 14, 34), 28), 'mid': ((40, 27, 2), (0, 8, -6), 46), 'mid2': ((-36, 26, -36), (0, 9, -10), 46), 'after': ((28, 24, -62), (0, 9, -32), 42), 'aftp': ((34, 11, -26), (3, 7, -22), 42), 'side': ((52, 9, 18), (8, 9, 16), 46),
         'under': ((34, -13, -116), (0, -3, -68), 34), 'fcsl': ((20, 21, 98), (0, 7, 66), 40), 'stern': ((24, 15, -112), (0, 4, -68), 34), 'fun': ((22, 26, 0), (0, 14, 14), 44), 'top_': ((14, 32, 42), (0, 22, 26), 34), 'tub': ((26, 7, -30), (6, 5.4, -19), 34), 'cat': ((14, 22, -8), (0, 8, 8), 50)}
LAMPS = [(2.2, SL, -11.75, 1), (2.14, 12.3, -30.9, 1)]
tear = lambda w, a, b, n=22: [(w*math.sin(t), b*math.cos(t)) for t in [lerp(0, pi/2, i/n) for i in range(n+1)]]+[(w*(1-u**1.75), -a*u) for u in [(i+1)/n for i in range(n)]]     # half a drop: round before, drawn to a point abaft


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=40, up=9, across=12); H.crease = 40; out.append(H)
    dk(top, lambda z: 'wood' if z < 76 else 'deck'); dk(low, lambda z: 'wood')
    underwater(out); sides(out); forecastle(out); barbettes(out); lower(out); hangars(out); bridge(out); tops(out); foremast(out); funnels(out); midships(out); boats(out); cranes(out); after(out); mainmast(out); quarterdeck(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'bl6t': 28, 'bl6x': 28, 'qf4': 28, 'pom8': 30, 'tt3b': 35})


# ---- below her waterline -------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); m = 1/FT
    K_.screws(K, [(4.95*m, FR(-51), 6.6, 4.95*m, FR(-59.66), 6.3, ((FR(-58.2), 3.6*m, 5.9*m),), 9.0), (2.1*m, FR(-64), 5.9, 2.2*m, FR(-75.46), 5.5, ((FR(-74.0), .9*m, 2.75*m),), 9.0)])
    # the deadwood, a plate frame that runs aft from her keel to hang her rudder on
    q = [(-61.5, -5.42), (-64.4, -5.25), (-66.6, -4.55), (-69.0, -3.95), (-72.0, -3.62), (-75.5, -3.52), (-78.7, -3.6), (-80.4, -4.1), (-81.3, -4.1), (-81.3, -1.2), (-78.0, -1.6), (-74, -2.6), (-69, -3.3), (-64, -4.4), (-61.5, -5.0)]
    K.side(q, .42, 0, mat='hull') if False else K.loft([[(x, y, z) for z, y in q] for x in (-.2, .2)], 'hull')
    rudder(K, [(-5.35, -79.0), (-3.4, -79.0), (-3.32, -81.4), (-1.05, -81.5)] if False else [(-5.35, -79.05), (-4.25, -79.05), (-3.95, -81.42), (-1.0, -81.42)], [(-5.35, -83.95), (-4.25, -84.1), (-3.95, -84.14), (-1.0, -84.2)], .62, x=0); K.lathe([(.3, -1.1), (.3, .1)], 0, 0, -81.6, 'y', 20, 'hull')
    bilge_keel(K, L, -26, 27, y=lambda z: -4.35+.0012*abs(z)**1.6, d=.7)


# ---- on her side ---------------------------------------------------------------------------------------------------------
def sides(out):
    F = P('Hull_Fittings'); out.append(F); F.tube([(0, y, L.z(L.stem((y-L.base)/FT))+.02) for y in [lerp(-4.6, 8.3, i/24) for i in range(25)]], .1, 8, 'hull'); up = [lerp(ZB, 84.2, i/110) for i in range(111)]; lo = [lerp(-83.5, ZB-.05, i/60) for i in range(61)]; SH = L.sheer_at
    for sg in (1, -1):
        for zz in (up, lo):
            F.tube([(sg*(ME(z)+.012), SH(z)+.012, z) for z in zz], .05, 6, 'grey'); F.tube([(sg*(ME(z)-.26), MD(ME(z)-.26, z)+.045, z) for z in zz[2:-2]], 1, mat='grey', sq=(.05, .09))
        # her belt: its upper lip, its two ends, its butts; the strakes over it
        a, b = -40.0, 47.0; F.tube([(sg*(L.half(z, 1.55)+.02), 1.55, z) for z in [lerp(a, b, i/80) for i in range(81)]], 1, mat='grey', sq=(.08, .08)); [F.tube([(sg*(L.half(z, v)+.02), v, z) for v in [lerp(-.6, 1.55, i/5) for i in range(6)]], 1, mat='grey', sq=(.08, .08)) for z in (a, b)]
        [F.tube([(sg*(L.half(z, v)+.004), v, z) for v in (.3, .9, 1.5)], .02, 4, 'grey') for z in range(-36, 47, 6)]
        # two rows of scuttles before her break, one abaft it
        for z0, z1, n, v in ((-13, 76, 34, 5.75), (12, 72, 22, 3.45), (-76, -17, 25, 3.45), (-12, 8, 8, 3.45)): [side_port(F, L, sg, z, v+max(0, (SH(z)-(4.5 if z < ZB else 6.95))*.7), .15) for z in [lerp(z0, z1, i/(n-1)) for i in range(n)]]
        for z in (66, 38, -8.6, -36, -66):                                                          # rungs up her side
            v = .7
            while v < SH(z)-.3: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.11), v, z-.2), (sg*(x+.11), v, z+.2), (sg*(x-.02), v, z+.2)], .016, 4, 'rail'); v += .34
        for z in (58, 47, 33, 24, 8.5, -3, -22, -44, -56, -70): h = min(SH(z)-.4, 5.2); F.tube([(sg*(L.half(z, h)-.05), h, z), (sg*(L.half(z, h)+.09), h-.1, z), (sg*(L.half(z, 1.7)+.09), 1.7, z)], .045, 6, 'grey')
        for z in (30.6, 41.6, -28.5): F.beam((sg*(L.half(z, 3.4)+.08), 3.6, z), (sg*(L.half(z, 1.3)+.1), 1.2, z), .22, .42, 'grey')          # the trunks of her heads' and galley's shoots
        # her accommodation ladders: aft down from her quarterdeck, forward from her break
        for z0, z1 in ((-52.4, -58.6), (20.6, 11.0)):
            v = SH(z0)-.1; F.stairs((sg*(L.half(z1, 1.1)+.55), 1.05, z1), (sg*(ME(z0)+.55), v, z0), .66); o = side([(ME(z0)-.02, z0-.1), (ME(z0)+1.0, z0-.1), (ME(z0)+1.0, z0+1.2), (ME(z0)-.02, z0+1.2)], sg); deck_plate(F, o, v+.03, .07); lines_on(F, [(sg*(ME(z0)+.95), z0-.1), (sg*(ME(z0)+.95), z0+1.15)], v+.03, h=.95, every=1.1)
        F.tube([(sg*(L.half(z, 5.6)+.2), 5.6, z) for z in [lerp(43, 30, i/8) for i in range(9)]], .11, 10, 'wood'); [F.cube(.36, .1, .12, sg*(L.half(z, 5.6)+.08), 5.45, z, 'grey') for z in (41, 36.5, 32)]           # a boat boom stowed along her
        # the leadsman's platform, her anchor in its hawse
        z = 45.6; v = SH(z); o = side([(ME(z)-.05, z-.6), (ME(z)+.95, z-.6), (ME(z)+.95, z+.6), (ME(z)-.05, z+.6)], sg); deck_plate(F, o, v-.02, .06); lines_on(F, [(sg*(ME(z)+.05), z-.55), (sg*(ME(z)+.9), z-.55), (sg*(ME(z)+.9), z+.55), (sg*(ME(z)+.05), z+.55)], v-.02, h=.95, every=.9)
        z = 78.3; v = SH(z)-1.55; x = L.half(z, v); a = math.atan2(L.half(z-.6, v)-L.half(z+.6, v), 1.2); b = math.atan2(L.half(z, v+.5)-L.half(z, v-.8), 1.3)
        with F.at(T(sg*(x+.08), v, z) @ RY(sg*(pi/2-a)) @ RX(b) @ Matrix.Scale(.72, 4)):
            F.lathe([(.74, -.24), (.9, -.1), (.9, .05), (.7, .15), (.6, .02), (.6, -.2)], 0, .1, 0, 'z', 26, 'grey'); F.lathe([(.6, 0), (0, 0)], 0, .1, 0, 'z', 20, 'black'); F.beam((0, .1, .12), (0, -1.75, .2), .3, .28, 'dark'); F.box(1.9, .42, .36, 0, -1.82, .22, .06, 'dark')
            for q in (-1, 1): F.side([(.06, -1.76), (.42, -1.76), (.37, -.85), (.24, -.5), (.09, -.85)], .3, q*.74, mat='dark')
    # the paravane chain's fairlead at her stem, the ladder down her transom, her fog buoy's chocks
    F.lathe([(.3, -.3), (.36, -.2), (.36, .2), (.3, .3), (.2, .24), (.2, -.24), (.3, -.3)], 0, SH(83.6)+.3, 83.6, 'z', 22, 'grey'); zt = lambda y: L.z(L.stern((y-L.base)/FT))
    for sg in (1, -1): F.tube([(sg*.24, y, zt(y)-.1) for y in (.6, 2.6, 4.6, 5.1)], .025, 6, 'rail'); F.tube([(sg*x, UP(x, -83.6)-.02, zt(5.1)-.03) for x in (0, 1.2, 2.1)], .05, 6, 'grey')
    [F.rod((-.24, .7+.34*i, zt(.7+.34*i)-.1), (.24, .7+.34*i, zt(.7+.34*i)-.1), .016, 5, 'rail') for i in range(13)]


def breakwater(F, q, hh, sg, lean=.7):
    q = [(sg*a, b) for a, b in q]; top = lambda a, b: on(a, b)+hh; F.wall(q, lambda a, b: on(a, b)-.05, top, .045); F.tube([(a, top(a, b), b) for a, b in q], .045, 6, 'grey')
    for (a, b), (c, d) in zip(q, q[1:]):
        l = math.dist((a, b), (c, d)); nx, nz = (d-b)/l, -(c-a)/l; s_ = -1 if nz > 0 else 1; k_ = max(1, int(l/1.2))
        for i in range(k_): t = (i+.5)/k_; x, z = lerp(a, c, t), lerp(b, d, t); F.beam((x, on(x, z)+hh*.92, z), (x+nx*s_*lean, on(x, z)+.02, z+nz*s_*lean), .045, .09, 'grey')


# ---- her forecastle ---------------------------------------------------------------------------------------------------------
def forecastle(out):
    F = P('Forecastle'); out.append(F)
    for sg in (1, -1):
        # cable: from her hawse aft over its stopper to the holder, down the navel pipe
        h, w = (sg*1.38, 77.7), (sg*1.42, 68.9); n = 26; F.cable([(lerp(h[0], w[0], i/n), on(1.4, lerp(h[1], w[1], i/n))+.12, lerp(h[1], w[1], i/n)) for i in range(n+1)]+[(sg*1.25, on(1.2, 67.2)+.25, 67.0), (sg*1.0, on(1, 71.4)+.16, 70.6)][:1], .085)
        F.lathe([(.8, -.02), (.84, .08), (.68, .18), (.46, .18), (.42, .02), (0, .02)], sg*1.38, on(1.4, 78.35), 78.35, 'y', 26, 'grey'); capstan(F, sg*1.45, 67.9, .72); F.lathe([(.5, 0), (.5, .14), (.36, .26), (.24, .26), (.24, .02), (0, .02)], sg*1.0, on(1, 71.45), 71.45, 'y', 22, 'grey')
        o = [(sg*x, on(x, z)+.018, z) for x, z in ((.85, 66.4), (2.0, 66.4), (2.0, 72.0), (1.85, 77.6), (.9, 77.6), (.85, 72.0))]; F.add(o, [tuple(range(6)) if sg < 0 else tuple(range(6))[::-1]], 'deck')
        for z in (74.4, 72.8): x = sg*1.4; F.box(.44, .28, .8, x, on(1.4, z)+.16, z, .03, 'grey'); F.beam((x, on(1.4, z)+.28, z), (x, on(1.4, z)+.6, z-.36), .07, .07, 'dark')
        for x, z, r, hh in ((3.4, 66.0, .28, .75), (2.7, 63.9, .26, .7), (5.6, 58.4, .32, .85), (4.6, 51.0, .34, .85), (6.4, 47.6, .3, .8), (4.6, 45.4, .3, .8), (1.0, 80.6, .2, .6), (4.4, 71.0, .24, .7), (7.2, 53.0, .28, .8)): mushroom(F, sg*x, on(x, z), z, r*.85, hh)
        for x, z in ((3.9, 61.4), (5.0, 48.0)): hatch(F, sg*x, on(x, z), z, .9, 1.2)
        for x, z, a in ((6.7, 50.2, sg*.3), (5.6, 61.2, sg*.5)): ready_box(F, sg*x, on(x, z), z, 1.0, .85, .5, a)
        for x, z, a in ((4.7, 60.2, sg*.8), (5.7, 48.9, sg*.7)): cable_drum(F, sg*x, on(x, z), z, a, .5, .8)
        breakwater(F, [(6.75, 59.1), (2.3, 63.25), (0, 63.25)], .95, sg)
        F.tube([(sg*x, on(x, 64.76)+.09, 64.76) for x in (0, 1.5, 3, 4.5, 6.0)], 1, mat='wood', sq=(.24, .18)) if sg > 0 else F.tube([(-x, on(x, 64.76)+.09, 64.76) for x in (0, 1.5, 3, 4.5, 6.0)], 1, mat='wood', sq=(.24, .18))     # the sill of teak across her
        # the cathead, its clump
        x, z = sg*(ME(73.9)-.2), 73.9; F.box(.7, .5, .8, x, on(x, z)+.22, z, .05, 'grey', RY(-sg*.4)); F.beam((x, on(x, z)+.45, z), (x+sg*.9, on(x, z)+.75, z+.3), .16, .16, 'grey')
        paravane_(F, sg*(ME(40.2)-1.05), on(8, 40)+.55, 40.0, 0.0) if False else None
        # an ammunition derrick stowed beside B's house
        a, b = (sg*4.25, on(4.2, 46.6)+2.62, 46.9), (sg*7.7, on(7, 41)+2.62, 41.4); F.tube([a, b], .1, 9, 'grey')
    capstan(F, 0, 69.76, .6)
    for x, z, w, l in ((0, 62.0, 1.1, 1.4), (0, 81.6, .8, 1.0)): hatch(F, x, on(0, z), z, w, l)
    a, b = 83.0, on(0, 83.0); F.tube([(.3, b, a), (.3, b+6.9, a+.0)], .05, 8, 'grey'); [F.rod((.3+q*.35, b, a-.9), (.3, b+2.4, a+.02), .024, 5, 'grey') for q in (1, -1)]; F.lathe([(.08, 0), (.11, .06), (0, .14)], .3, b+6.9, a, 'y', 12, 'grey')
    K_.gear(F, [FR(z) for z in (80.4, 60.4, 50.4, 9.0)], [FR(z) for z in (70.6, 53.6, 7.0)])
    for z0, z1, n in ((ZB, .2, 11), (3.9, 83.6, 56)):                                              # her guard rails, open at her catapult
        for sg in (1, -1): lines_on(F, [(sg*(ME(z)-.12), z) for z in [lerp(z0, z1, i/n) for i in range(n+1)]], lambda x, z: MD(x, z)-.01, every=1.7)


def barbettes(out):
    A = P('Barbettes'); out.append(A)
    for (z, y), b0 in zip(TT, (on(0, TT[0][0]), SD, on(0, TT[2][0]), UP(0, TT[3][0]))):
        A.lathe([(3.24, b0-.3), (3.24, y-.5), (3.34, y-.46), (3.34, y-.4), (0, y-.4)], 0, 0, z, 'y', 64, 'grey'); A.lathe([(3.34, b0-.06), (3.34, b0+.2), (3.24, b0+.22)], 0, 0, z, 'y', 64, 'dark')
        for i in range(12): a = 2*pi*(i+.5)/12; A.beam((3.25*math.cos(a), b0+.1, z+3.25*math.sin(a)), (3.25*math.cos(a), y-.5, z+3.25*math.sin(a)), .12, .02, 'grey') if y-b0 > .9 else None
        fd = 1 if z > 0 else -1; A.box(.9, .5, .5, 0, y-.45, z+fd*3.72, .05, 'grey'); A.rod((0, y-.4, z+fd*3.6), (0, y+.0, z+fd*4.3), .06, 8, 'grey'); [A.rod((q*.5, y-.3, z+fd*3.9), (q*.5, y-.3, z+fd*4.4), .03, 6, 'rail') for q in (1, -1)]     # the stops that keep her barrels off her decks


# ---- the house on her forecastle deck, forward -----------------------------------------------------------------------------------
W1 = [(8.12, 11.6), (8.12, 26.2), (7.98, 33.9), (7.72, 41.0), (4.9, 45.2), (2.0, 48.9), (.3, 49.6)]
CB = [(8.12, 26.0), (8.12, 28.5), (2.55, 34.6)]                                           # the cabins abaft her superstructure deck, slanting in to her bridge
BRF = [(2.55, 26.0), (2.55, 34.4)]+[(2.55*math.cos(t), 34.4+3.3*math.sin(t)) for t in [pi/2*i/9 for i in range(1, 9)]]      # her bridge's round front, all the way up


def lower(out):
    A = P('Lower_House'); out.append(A); A.crease = 27; w = [q for q in W1 if q[1] > 26]; o = both([(8.12, 26.0)]+w[1:]); foot = lambda x, z: on(x, z)-.06
    A.prism(o, foot, SD-.06, 'grey', bottom=False, top=False); footband(A, o, on); lip = both([(8.2, 26.0), (8.08, 33.9), (7.82, 41.1), (4.98, 45.36), (2.06, 49.1), (.3, 49.8)]); deck_plate(A, lip, SD, .1, 'deck'); q = [(8.12, 26.0)]+w[1:]
    fit(A, q, on, SD-.1, [(0, .07, 'd'), (0, .22, 's'), (0, .4, 's'), (0, .55, 's'), (0, .72, 'g'), (0, .88, 's'), (1, .1, 's'), (1, .28, 's'), (1, .46, 's'), (1, .62, 's'), (1, .8, 'd'), (1, .93, 's'), (2, .2, 's'), (2, .45, 's'), (2, .72, 'd'), (3, .3, 's'), (3, .7, 'g')])
    for sg in (1, -1):
        for z0, z1 in ((14.0, 19.0), (30.0, 35.4)): A.beam((sg*(lerp(8.12, 7.98, max(0, (z0-26)/8))+.28), on(8, z0)+.46, z0), (sg*(lerp(8.12, 7.98, max(0, (z1-26)/8))+.28), on(8, z1)+.46, z1), .34, .06, 'wood')                       # the hinged benches along her side
        A.rungs(sg*7.85, on(8, 37)+.3, SD-.1, 37.4, X_(sg), .42, .33, .13); A.stairs((sg*8.75, on(8.7, 28.6), 28.6), (sg*7.85, SD, 31.4), .62) if False else None
        # on her superstructure deck: three-ton winches, hawser reels, paravanes on their cradles, vents
        with A.at(T(sg*4.6, SD, 40.2) @ RY(sg*.55)): A.box(1.7, .3, 1.0, 0, .15, 0, .04, 'grey'); A.cyl(.34, .7, 0, .62, 0, 'x', 20, .03, 'grey'); [A.cyl(.42, .06, e, .62, 0, 'x', 20, .015, 'grey') for e in (-.4, .4)]; A.box(.5, .6, .7, .72, .6, 0, .05, 'grey'); A.cyl(.2, .3, -.72, .62, 0, 'x', 16, .03, 'dark'); A.handwheel(.18, -.95, .8, .1, ax='x', mat='dark')
        paravane_(A, sg*6.9, SD+.55, 37.6, 0.0)
        for x, z, a in ((3.5, 37.9, sg*.7), (4.6, 34.9, sg*.75)): cable_drum(A, sg*x, SD, z, a, .42, .7)
        for x, z, r, hh in ((7.3, 41.0, .24, .6), (7.2, 34.2, .24, .7), (5.6, 36.4, .22, .65), (3.9, 42.6, .2, .6)): mushroom(A, sg*x, SD, z, r, hh)
        for x, z, a in ((6.4, 32.9, 0), (3.0, 38.9, 0)): ready_box(A, sg*x, SD, z, .9, .8, .45, a)
        hatch(A, sg*2.9, SD, 40.8 if sg > 0 else 40.4, .9, 1.0)
        # ammunition derricks over B's deck: a post, a boom, its guys
        p0 = (sg*6.55, SD, 39.4); A.lathe([(.2, 0), (.2, .06), (.11, .14), (.09, 3.6), (0, 3.66)], *p0, 'y', 14, 'grey'); A.tube([(p0[0], SD+.5, p0[2]-.12), (p0[0]+sg*.5, SD+4.6, p0[2]-1.9)], .07, 9, 'grey'); [A.rod((p0[0], SD+3.55, p0[2]), (p0[0]+sg*.5+e, SD+4.55, p0[2]-1.9), .014, 4, 'rail') for e in (-.04, .04)]; A.rod((p0[0]+sg*.5, SD+4.5, p0[2]-1.9), (p0[0]+sg*.5, SD+2.9, p0[2]-1.9), .012, 4, 'rail')
    A.box(1.3, .7, 1.1, 0, SD+.35, 39.1, .05, 'grey')
    rails(A, [(x*.99, z) for x, z in lip], SD, closed=False, every=1.5, holes=[(0, 44.75, 5.05)])
    # the cabins, three walls each side round her bridge's foot, their flat roof level with her hangars'
    o = side(CB+[(2.55, 26.0)], 1); 
    for sg in (1, -1):
        o = side(CB+[(2.5, 34.6), (2.5, 26.0)], sg); A.prism(o, SD-.02, HR-.06, 'grey', bottom=False, top=False)
    fit(A, CB, SD, HR-.1, [(0, .5, 's'), (1, .12, 's'), (1, .32, 's'), (1, .5, 'g'), (1, .68, 's'), (1, .87, 'd')]); fit(A, CB, SD+1.9, HR-.1, [(1, .2, 'p'), (1, .6, 'p')])
    for sg in (1, -1):                                                         # a derrick stowed on their slanting wall, valves and pipes
        with A.at(wall_at(A, SD+2.3, CB, 1, .5, sg)): A.tube([(-3.2, 0, .16), (3.2, 0, .16)], .075, 9, 'grey'); [A.box(.1, .26, .24, e, -.02, .1, .01, 'grey') for e in (-2.4, 0, 2.4)]


# ---- her two hangars, either side of her fore funnel -----------------------------------------------------------------------------
HG = [(8.25, 11.6), (8.25, 26.05)]
ROOF = [(8.33, 11.45), (8.33, 11.9)]+[(6.45+2.95*math.cos(t), 14.3+2.95*math.sin(t)) for t in [lerp(-.88, .88, i/12) for i in range(13)]]+[(8.33, 16.8), (8.33, 28.55), (2.62, 34.75)]


def hangars(out):
    A = P('Hangars'); out.append(A); A.crease = 27
    for sg in (1, -1):
        o = side([(8.25, 11.6), (8.25, 26.05), (2.0, 26.05), (2.0, 11.6)], sg); A.prism(o, lambda x, z: on(x, z)-.06, HR-.06, 'grey', bottom=False, top=False); footband(A, o, on)
        r = side(ROOF+[(1.9, 34.75), (1.9, 11.45)], sg); deck_plate(A, r, HR, .11, 'deck')
        # its mouth aft, on her catapult: the shutter in its leaves, the frame and the box it rolls into, rails run out over her deck
        x0, x1 = sg*2.3, sg*7.95; c = (x0+x1)/2; w = abs(x1-x0); b = on(5, 11.5); A.box(w+.44, 5.8, .1, c, b+2.95, 11.56, .03, 'grey'); A.box(w, 5.5, .06, c, b+2.8, 11.5, .02, 'grey')
        for i in range(1, 19): A.beam((x0, b+.1+.29*i, 11.46), (x1, b+.1+.29*i, 11.46), .045, .04, 'grey')
        for i in range(5): A.beam((lerp(x0, x1, i/4), b+.05, 11.44), (lerp(x0, x1, i/4), b+5.6, 11.44), .08, .1, 'grey')
        A.box(w+.6, .3, .4, c, b+5.75, 11.4, .05, 'grey'); [A.cyl(.11, .3, x, b+5.75, 11.18, 'x', 12, .01, 'dark') for x in (x0+sg*.6, x1-sg*.6)]
        for e in (4.45, 5.65): A.beam((sg*e, on(5, 9)+.03, 11.5), (sg*e, on(5, 6)+.03, 5.0), .1, .06, 'dark')
        # floats hung on its side: two flat, two on end; benches, scuttles, a ladder
        with_ = lambda z, y, up: raft_wall(A, T(sg*8.27, y, z) @ RY(sg*pi/2), 1.35, 2.5, up)
        with_(13.9, 11.85, False); with_(17.3, 11.85, False); with_(20.05, 11.55, True); with_(21.75, 11.55, True); A.beam((sg*8.55, b+.46, 13.2), (sg*8.55, b+.46, 25.0), .34, .06, 'wood')
        for z in (13.4, 16.6, 19.8, 23.0, 25.0): A.beam((sg*8.27, b+.4, z), (sg*8.68, b+.4, z), .06, .08, 'grey'); A.rod((sg*8.3, b+.05, z), (sg*8.64, b+.4, z), .02, 5, 'grey')
        A.rungs(sg*8.25, b+.3, HR-.1, 23.4, X_(sg), .42, .33, .12); A.door(0, 0, 0, 'z+', .1, .1) if False else None
        fit(A, HG, on, SD-.1, [(0, .06, 'g'), (0, .3, 's'), (0, .5, 's'), (0, .97, 's')], sg=(sg,)); fit(A, HG, SD, HR-.1, [(0, .94, 'g')], sg=(sg,))
        # round lips for her pom-poms, their screens, the brackets under them
        shield(A, side([(3.4, 11.6), (8.33, 11.5)]+ROOF[2:15]+[(8.33, 17.2)], sg), HR-.1, HR+1.0, every=1.1)
        for t in (-.6, 0, .6): a_, b_ = 6.45+2.9*math.cos(t), 14.3+2.9*math.sin(t); bracket(A, (sg*8.2, b_), (sg*a_, b_), HR-.12, 1.0, .06)
        rails(A, [(sg*x, z) for x, z in [(8.25, 17.3), (8.25, 22.4)]], HR, closed=False, every=1.4); shield(A, side([(8.33, 25.2), (8.33, 28.55), (3.0, 34.35)], sg), HR-.1, HR+1.05, every=1.1)
        A.lathe([(2.0, HR-.02), (2.0, HR+.08), (0, HR+.08)], sg*PM[0], 0, PM[1], 'y', 48, 'grey')
        # the pom-pom's ready room and its crew's shelter, lockers, tanks
        q = side([(2.0, 18.7), (5.65, 18.7), (5.65, 20.6), (4.6, 20.6), (4.6, 22.3), (2.0, 22.3)], sg); A.prism(q, HR-.02, HR+2.05, 'grey', bottom=False); A.tube([(x, HR+2.05, z) for x, z in q], .03, 5, 'grey', closed=True); footband(A, q, HR, .16); A.door(sg*4.9, HR+.08, 18.7, 'z-', .62, 1.55); A.port(sg*5.65, HR+1.4, 19.6, X_(sg), .14); mushroom(A, sg*3.4, HR+2.05, 20.4, .2, .55)
        for x, z, a in ((4.5, 12.6, 0), (3.2, 13.6, sg*pi/2), (6.9, 18.3, 0), (3.9, 17.2, 0)): ready_box(A, sg*x, HR, z, 1.0, .85, .5, a)
        A.cyl(.42, 1.1, sg*2.9, HR+.55, 17.3, 'y', 22, .05, 'grey'); mushroom(A, sg*2.7, HR, 12.6, .28, .9); mushroom(A, sg*7.6, HR, 20.6, .22, .6)
        # her two high-angle directors on their trunks, the pom-poms' own beside them
        A.lathe([(1.02, HR-.02), (1.02, HR+1.35), (0, HR+1.35)], sg*5.9, 0, 24.45, 'y', 40, 'grey'); A.lathe([(1.12, HR), (1.12, HR+.2), (1.02, HR+.22)], sg*5.9, 0, 24.45, 'y', 40, 'dark'); hacs(A, sg*5.9, HR+1.35, 24.45, sg*.0); A.rungs(sg*5.9, HR+.2, HR+1.9, 23.42, 'z-', .36, .3, .1)
        A.lathe([(.5, HR-1.1), (1.02, HR-.3), (1.02, HR), (0, HR)], sg*8.1, 0, 23.35, 'y', 32, 'grey'); pomdir(A, sg*8.1, HR+.0, 23.35, sg*pi/2)
        # her fourfold machine gun where it went in July 1940, its lockers; the open rangefinder of nine feet
        x, z = MG; A.lathe([(1.0, HR-.01), (1.0, HR+.12), (0, HR+.12)], sg*x, 0, z, 'y', 32, 'grey'); quad05(A, sg*x, HR+.12, z, sg*.5, .3); ready_box(A, sg*5.0, HR, 26.9, .9, .8, .45, 0); A.stairs((sg*3.3, HR, 28.5), (sg*3.3, LB+.0, 26.9), .56) if False else None
        with A.at(T(sg*4.9, HR, 30.9)): A.lathe([(.3, 0), (.3, .06), (.13, .12), (.11, 1.1), (0, 1.1)], ax='y', seg=18, mat='grey'); A.lathe([(.12, -1.35), (.15, -1.33), (.15, -1.12), (.11, -1.05), (.11, 1.05), (.15, 1.12), (.15, 1.33), (.12, 1.35), (0, 1.35)], 0, 1.25, 0, 'z' if False else 'x', 16, 'grey'); A.box(.34, .3, .3, 0, 1.25, -.12, .04, 'dark'); A.box(.34, .06, .32, 0, .7, -.5, .02, 'canvas')
        cable_drum(A, sg*3.6, HR, 29.4, 0, .36, .6); target_post(A, sg*3.7, HR, 32.4, sg*.7); lookout(A, sg*5.2, HR, 29.2, sg*.9)
    # between them: the drying room and the fan chamber under her fore funnel, her boiler rooms' trunks, a ladder up abaft the funnel
    o = both([(2.05, 17.2), (2.05, 26.2)]); A.prism(o, lambda x, z: on(x, z)-.06, HR-.06, 'grey', bottom=False, top=False); deck_plate(A, both([(2.02, 11.4), (2.02, 26.2)]), HR-.02, .1, 'deck')
    A.prism(both([(1.9, 10.2), (1.9, 11.5)]), lambda x, z: on(x, z)-.06, HR-.9, 'grey', bottom=False); [grille(A, s*1.25, 9.0, 10.2, pi, .8, 1.1, lid=False) for s in (1, -1)]; [A.lathe([(.62, 0), (.62, .7), (.5, 1.0), (0, 1.1)], s*1.25, HR-.9, 10.85, 'y', 26, 'grey') for s in (1, -1)]; A.rungs(0, on(0, 10)+.3, HR-1.0, 10.2, 'z-', .42, .33, .12)


# ---- her bridge -------------------------------------------------------------------------------------------------------------------
B1 = [(1.95, 19.3), (1.95, 26.3), (2.6, 26.4)]+BRF[1:]                                                              # the chart house flat
B2 = [(1.95, 22.9), (1.95, 30.3), (2.5, 31.6)]+[(x*.98, z) for x, z in BRF[1:]]                                     # her lower bridge: the signal house, the offices, the wheelhouse before
P2 = [(5.85, 18.5), (5.85, 21.3), (2.95, 22.2), (2.75, 26.9)]+[(3.4+1.05*math.cos(t), 27.95+1.05*math.sin(t)) for t in [lerp(-1.4, 1.4, i/10) for i in range(11)]]+[(2.7, 29.0), (2.62, 32.0)]
UP_ = [(2.35, 21.0), (3.35, 21.6), (3.35, 25.7), (2.5, 26.2), (3.15, 26.8), (3.15, 29.5), (2.62, 30.6), (2.66, 34.4)]+[(2.66*math.cos(t), 34.4+3.42*math.sin(t)) for t in [pi/2*i/9 for i in range(1, 9)]]


def bridge(out):
    B = P('Bridge'); out.append(B); B.crease = 27; n = len(BRF)
    o = both(BRF); B.prism(o, SD-.02, LB-.004, 'grey', bottom=False); footband(B, o, SD); [B.tube([(x*1.004, v, z+(.01 if z > 34 else 0)) for x, z in o], .028, 4, 'grey', closed=True) for v in (CF, )]
    fit(B, BRF, SD, CF-.1, [(1, .5, 's'), (3, .5, 's'), (5, .5, 's'), (7, .5, 's')]); fit(B, BRF, CF, LB-.05, [(1, .5, 'p'), (3, .5, 'p'), (5, .5, 'p'), (7, .5, 'p')])
    o = both(B1[:3]); B.prism(both([(1.95, 22.6), (1.95, 26.4)]), HR-.02, LB-.06, 'grey', bottom=False, top=False)
    # its front: warning lamps, the steaming light, a foghorn's trumpet, a ladder of rungs
    B.rungs(1.2, SD+.4, CF+1.9, 37.32, 'z+', .4, .32, .12) if False else None
    [(B.box(.3, .3, .24, 0, v, 37.82, .04, 'grey'), B.lathe([(.1, 0), (0, .03)], 0, v, 37.94, 'z', 14, 'glass')) for v in (11.3, 13.4)]
    # her lower bridge's deck: the signal deck aft of all, out over her hangars; the lamps' lobes; galleries to her wheelhouse
    pl = both([(5.85, 18.5), (5.85, 21.3), (2.95, 22.2), (2.75, 26.9)]+P2[4:15]+[(2.7, 29.0), (2.62, 32.0)]); deck_plate(B, pl, LB, .1, 'deck')
    for sg in (1, -1):
        shield(B, [(sg*x, z) for x, z in P2[:3]], LB-.1, LB+1.12, every=1.1); shield(B, [(sg*x, z) for x, z in P2[4:15]], LB-.1, LB+1.12, every=.9); rails(B, [(sg*x, z) for x, z in ((2.9, 22.3), (2.72, 26.8))], LB, closed=False, every=1.2); rails(B, [(sg*2.62, 29.1), (sg*2.6, 31.4)], LB, closed=False, every=1.1); rails(B, [(sg*5.8, 18.55), (sg*.2, 18.55)], LB, closed=False, every=1.3)
        for x, z in ((5.4, 18.9), (5.4, 21.0), (3.2, 18.9)): pillar(B, sg*x, HR+(2.05 if False else 0), LB-.08, z, .07)
        for z in (27.2, 28.7): bracket(B, (sg*2.0, z), (sg*4.2, z), LB-.1, .95, .06)
        lamp18(B, sg*5.0, LB, 19.4, sg*1.6); lamp18(B, sg*3.6, LB, 27.95, sg*1.5); signal12(B, sg*4.3, LB, 20.9, sg*1.3, 1.3); flagbag(B, sg*2.2, LB, 21.3, 1.7); flagbag(B, sg*3.9, LB, 18.95, 1.3)
        B.rungs(sg*2.0, HR+.2, LB-.1, 23.9, X_(sg), .4, .33, .12); speaker(B, sg*1.97, LB+1.9, 25.2, sg*pi/2); phone(B, sg*1.97, LB+1.3, 26.0, sg*pi/2)
    o = both(B2); B.prism(o, LB-.01, UB-.06, 'grey', bottom=False, top=False); footband(B, o, LB, .16); fit(B, B2, LB, UB-.05, [(0, .08, 'p'), (0, .24, 'd'), (0, .4, 'p'), (0, .56, 'g'), (0, .72, 'p'), (0, .9, 'd'), (2, .2, 'd'), (2, .6, 'p')])
    for i in range(3, len(B2)-1):                                                # her wheelhouse's windows, a big square one in each flat of the round
        for sg in (1, -1):
            with B.at(wall_at(B, LB+1.42, B2, i, .5, sg)): B.box(.52, .72, .05, 0, 0, .005, .03, 'grey'); B.cube(.4, .58, .03, 0, 0, .03, 'glass'); B.cube(.56, .035, .14, 0, .42, .07, 'grey')
    z_ = B2[-1][1]+.005; [(B.box(.44, .72, .05, e, LB+1.42, z_, .03, 'grey'), B.cube(.33, .58, .03, e, LB+1.42, z_+.03, 'glass')) for e in (-.24, .24)]; B.cube(1.0, .035, .14, 0, LB+1.84, z_+.07, 'grey')
    # her upper bridge: open, screened all round; wings for the lookouts, the torpedo control each side, the compass platform before
    slab(B, UP_, UB); [shield(B, [(q*x, z) for x, z in UP_], UB-.34, UB+1.42, every=1.05) for q in (1, -1)]; nose = UP_[-1]; shield(B, [(nose[0], nose[1]), (0, 37.84), (-nose[0], nose[1])], UB-.34, UB+1.42, every=1.0); rails(B, [(2.3, 21.05), (-2.3, 21.05)], UB, closed=False, every=1.1)
    knees(B, [(1.95, 22.9), (1.95, 30.3)], UB-.1, 1.3, 1.2, .9)
    w = [q for q in UP_ if q[1] >= 33.0]; P_ = [(x, z) for x, z in [(2.66, 33.4)]+w]+[(0, 37.84)]+[(-x, z) for x, z in ([(2.66, 33.4)]+w)[::-1]]; windscreen(B, P_, UB+1.42)                 # the baffle that throws the wind up over it
    c = [(1.66*math.cos(t), 28.25+1.66*math.sin(t)) for t in [2*pi*i/40 for i in range(40)]]; B.prism(c, UB-.01, UB+1.95, 'grey', bottom=False); B.lathe([(1.66, 0), (2.0, .02), (2.0, .08), (0, .08)], 0, UB+1.93, 28.25, 'y', 44, 'grey'); B.door(0, UB+.1, 28.25-1.62, 'z-', .6, 1.55); [B.port(1.66*math.sin(a), UB+1.35, 28.25+1.66*math.cos(a), a, .13) for a in (.5, -.5, 1.3, -1.3)]
    B.prism(both([(1.3, 29.6), (1.3, 31.2)]), UB+1.78, UB+1.84, 'grey'); [B.rod((s*1.2, UB, 31.1), (s*1.2, UB+1.8, 31.1), .035, 7, 'grey') for s in (1, -1)]                                       # the captain's shelter's awning
    B.prism([(1.05, 35.9), (1.05, 37.0), (-1.05, 37.0), (-1.05, 35.9)], UB, UB+.1, 'wood'); us_ = lambda x, z: (B.lathe([(.24, 0), (.24, .05), (.12, .12), (.1, .95), (.22, 1.0), (.24, 1.2), (0, 1.26)], x, UB+.08, z, 'y', 20, 'dark'))
    us_(-.55, 36.7); us_(.55, 36.7); B.box(1.1, .95, .8, 0, UB+.48, 31.7, .03, 'grey'); B.box(1.2, .05, .9, 0, UB+.98, 31.7, .02, 'wood')
    for sg in (1, -1):
        for z, a in ((22.2, 1.5), (23.4, 1.5), (24.7, 1.4)): lookout(B, sg*2.95, UB, z, sg*a)
        for x, z, a in ((1.7, 22.4, 1.6), (1.7, 24.6, 1.6), (2.75, 27.6, 1.5), (2.1, 32.7, .9)): target_post(B, sg*x, UB, z, sg*a)
        voicepipes(B, sg*1.9, UB, 34.0, sg*.5, 3); phone(B, sg*2.55, UB+.95, 33.2, -sg*pi/2); duckboard(B, sg*2.0, UB, 31.2, .8, 1.6); ready_box(B, sg*2.55, UB, 29.0, .7, .75, .4, sg*pi/2)
    B.box(1.4, 1.1, 1.0, 0, UB+.55, 24.4, .04, 'grey')


# ---- her director tower ---------------------------------------------------------------------------------------------------------------
def tops(out):
    D = P('Director'); out.append(D); D.crease = 28; y = UB+2.01
    D.push(T(0, y, 28.25) @ Matrix.Diagonal((.86, 1.0, .9, 1.0))); dct(D, .35, 0, 1, False); D.pop()
    # the hood at its back over the rangefinder, higher than the rest
    D.box(1.5, .95, 1.2, 0, y+3.35, 27.25, .08, 'grey'); D.box(1.0, .16, .04, 0, y+3.5, 27.87, .01, 'glass'); D.box(1.3, .06, 1.0, 0, y+3.86, 27.25, .02, 'grey'); D.rungs(0, y+.6, y+3.6, 26.7, 'z-', .38, .3, .12)


# ---- her foremast -----------------------------------------------------------------------------------------------------------------------
FM, FT_ = 22.06, 27.35


def foremast(out):
    M_ = P('Foremast'); out.append(M_); M_.crease = 28; M_.tube([(0, on(0, FM), FM), (0, FT_+1.2, FM-.15)], .27, 22, 'grey'); M_.lathe([(.5, 0), (.5, .1), (.32, .2), (0, .2)], 0, LB, FM, 'y', 24, 'grey'); lg = lambda q, v: (q*lerp(2.35, .2, (v-HR)/(26.6-HR)), v, lerp(18.1, 21.7, (v-HR)/(26.6-HR)))
    for q in (1, -1):
        M_.tube([lg(q, HR), lg(q, 26.6)], .19, 16, 'grey'); M_.lathe([(.42, 0), (.42, .1), (.26, .18), (0, .18)], lg(q, HR)[0], HR, 18.1, 'y', 18, 'grey')
        for v in (18.9, 22.6): M_.tube([lg(q, v), (0, v, FM)], .045, 7, 'grey')
    ladder(M_, lambda v: (0, FM), LB+.4, FT_-.2, .27, -1); starfish(M_, FM, FT_, [(.7, 20.9), (1.35, 21.6), (1.35, 23.0), (.6, 23.8)])
    zt = FM-.75; r = table([(FT_-1.6, .16), (31, .12), (34.8, .05)]); pole(M_, (0, FT_-1.7, zt), (0, 34.8, zt), r); [M_.box(.5, .3, 1.15, 0, v, FM-.35, .04, 'grey') for v in (FT_-1.4, FT_+.95)]; ladder(M_, lambda v: (0, zt), FT_+1.2, 33.4, .14, -1)
    yard_on(M_, FT_+.55, FM+.5, 5.5, .075); yard_on(M_, 31.0, zt-.15, 2.2, .045)
    for q in (1, -1): M_.rod((q*3.4, FT_+.55, FM+.5), (q*.3, FT_-1.6, FM), .028, 6, 'grey'); lamp_(M_, q*.45, FT_-.6, FM+.3, 0)
    aerial279(M_, 34.8, zt)
    M_.beam((0, 24.2, FM), (0, 24.2, FM+1.5), .1, .1, 'grey'); M_.box(.3, .34, .24, 0, 24.45, FM+1.5, .04, 'grey'); M_.lathe([(.1, 0), (0, .03)], 0, 24.45, FM+1.62, 'z', 14, 'glass')


def aerial279(M_, v, z):
    """The air warning set's aerial on her masthead: two crossed dipoles before their reflectors, on a turning head."""
    M_.lathe([(.11, 0), (.15, .1), (.15, .34), (.05, .4), (.05, 1.0), (0, 1.02)], 0, v, z, 'y', 14, 'dark'); w = v+.75; M_.rod((0, w, z-.7), (0, w, z+.8), .03, 6, 'dark')
    for e in (-.7, .8): M_.rod((-1.75, w, z+e), (1.75, w, z+e), .024, 5, 'dark'); [M_.rod((s*1.2, w-.55, z+e), (s*1.2, w+.55, z+e), .02, 5, 'dark') for s in (1, -1)]
    [M_.rod((s*1.2, w, z-.7), (s*1.2, w, z+.8), .018, 5, 'dark') for s in (1, -1)]


# ---- her funnels, drop-shaped ----------------------------------------------------------------------------------------------------------------
FU = [(14.85, 1.34, 2.6, 1.95, HR-.05, 20.75), (-9.6, 1.36, 2.95, 1.98, None, 18.35)]           # its middle, half breadth, how far abaft and before, foot, lip


def funnels(out):
    B = P('Funnels'); out.append(B); B.crease = 32
    for k, (z, w, a, b, y0, v1) in enumerate(FU):
        y0 = on(0, z) if y0 is None else y0; h = tear(w, a, b); o = [(x, zz) for x, zz in h]+[(-x, zz) for x, zz in h[::-1][1:-1]]; n = len(o)
        O = lambda d, v: [(x*(1+d/w), v, z+zz*(1+d/((a+b)/2))) for x, zz in o]
        B.loft([O(0, y0-.02), O(0, v1-.55), O(.0, v1-.42), O(.24, v1-.14), O(.24, v1), O(-.03, v1+.1), O(-.1, v1), O(-.12, v1-2.4)], 'grey', caps=False); c = O(-.11, v1-2.3); B.add(c, [tuple(range(n))[::-1]], 'black'); B.add(c, [tuple(range(n))], 'black'); B.tube(O(.24, v1-.07), .035, 6, 'dark', closed=True)
        B.loft([O(.09, y0-.02), O(.09, y0+.3), O(.0, y0+.34)], 'dark', caps=False)
        for v in (y0+2.2, lerp(y0, v1, .62)): B.tube(O(.018, v), 1, mat='grey', closed=True, sq=(.12, .05))
        B.tube(O(.16, v1-1.25), .018, 5, 'rail', closed=True); [B.rod(O(0, v1-1.25)[i], O(.16, v1-1.25)[i], .014, 4, 'rail') for i in range(0, n, 4)]
        for i in (4, 9, 14, 19, 26, 33): [B.beam((s*o[i][0], y0+.4, z+o[i][1]), (s*o[i][0], v1-.6, z+o[i][1]), .06, .02, 'grey') for s in (1, -1)]
        # the low vault of bars over its mouth
        for e in (-.62, -.3, .0, .3, .62):
            zz = z+(b*e if e > 0 else a*e)*1.0; ww = next((lerp(p[0], q[0], (p[1]-(zz-z))/(p[1]-q[1])) for p, q in zip(h, h[1:]) if q[1] <= zz-z <= p[1]), .4); hh = .78*(1-abs(e)*.55); B.tube([(ww*math.cos(t), v1+hh*math.sin(t), zz) for t in [pi*j/12 for j in range(13)]], .028, 5, 'dark')
        B.tube([(0, v1+.78*math.sqrt(max(0, 1-(e*.98)**2))*1.0, z+(b*e if e > 0 else a*e)) for e in [lerp(-1, 1, i/18) for i in range(19)]], .028, 5, 'dark')
        for s in (1, -1): B.port(s*w, v1-1.9, z, X_(s), .16); B.rungs(s*(w-.02), y0+.4, v1-.6, z-.55, X_(s), .4, .33, .13)
        # steam pipes: her siren's before, two waste pipes abaft
        x, zz = .55, z-a*.8; [B.tube([(s*x, y0+.2, zz-.1), (s*x, v1-.4, zz-.1), (s*(x+.03), v1+.35, zz-.1)], .1, 11, 'grey') for s in (1, -1)]; zz = z+b+.16; B.tube([(0, y0+.2, zz), (0, v1-1.0, zz)], .075, 10, 'grey'); B.lathe([(.06, 0), (.08, .26), (.2, .68), (.22, .72), (.17, .72), (.04, .26)], 0, v1-1.05, zz+.02, 'z', 16, 'brass')
    # her fore funnel's downtakes: the angular hoods before it, their screens
    h = [(1.95, 17.0), (1.95, 19.2)]
    B.loft([[(x, HR-.02, z), (x, HR+3.35, 16.95) if False else (x, HR+3.3, 17.0), (x, HR+3.3, 17.35), (x, HR+1.2, 19.25), (x, HR-.02, 19.25)] for x, z in ((-1.75, 17.0), (1.75, 17.0))], 'grey'); [grille(B, s*.85, HR+2.3, 18.28, 0, 1.3, .9, lid=False) for s in (1, -1)]; [grille(B, s*1.76, HR+1.1, 18.0, s*pi/2, .9, 1.1) for s in (1, -1)]
    # the lamps' platform on lattice legs abaft her after funnel's middle
    z = -11.75; o = [(2.2+1.32*math.cos(t), z+1.3*math.sin(t)) for t in [lerp(-pi/2, pi/2, i/14) for i in range(15)]]; pl = [(.3, z-1.3)]+o+[(1.1, z+1.3)]
    for sg in (1, -1):
        q = side(pl+[(.9, z+.6), (.3, z-.6)], sg); deck_plate(B, q, SL, .09); lines_on(B, [(sg*x, zz) for x, zz in pl], SL, h=1.05, every=.9); legs = [(3.1, z-1.0), (3.1, z+1.0), (1.35, z-1.0), (1.35, z+1.0)]; b0 = on(2, z)
        for x, zz in legs: B.tube([(sg*x, b0, zz), (sg*x, SL-.08, zz)], .06, 8, 'grey')
        for (a, b), (c, d) in ((legs[0], legs[1]), (legs[2], legs[3]), (legs[0], legs[2]), (legs[1], legs[3])):
            for v0, v2 in ((b0+.1, lerp(b0, SL, .5)), (lerp(b0, SL, .5), SL-.12)): B.beam((sg*a, v0, b), (sg*c, v2, d), .05, .05, 'grey'); B.beam((sg*c, v0, d), (sg*a, v2, b), .05, .05, 'grey')
            B.beam((sg*a, lerp(b0, SL, .5), b), (sg*c, lerp(b0, SL, .5), d), .05, .05, 'grey')
        B.rungs(sg*3.1, b0+.3, SL-.1, z, X_(sg), .4, .33, .02)


# ---- her waist: the catapult across her, what stands on her deck there ---------------------------------------------------------------------
def midships(out):
    K = P('Catapult_Track'); out.append(K); zc = 2.06; cat_track(K, on(0, zc)-.02, zc, 10.4, .8)
    M = P('Midships'); out.append(M); M.crease = 28
    for sg in (1, -1):
        o = side([(9.3, zc-1.6), (9.3, zc+1.6), (10.7, zc+1.2), (10.7, zc-1.2)], sg); K.prism(o, on(9.3, zc)-.3, on(9.3, zc)-.04, 'grey'); [bracket(K, (sg*9.4, z), (sg*10.6, z), on(9.3, zc)-.28, 1.1, .07) for z in (zc-1.1, zc+1.1)]
        for x, z in ((8.4, 6.8), (8.6, -1.4), (3.0, 7.0), (7.0, .2), (3.2, -2.9)): mushroom(M, sg*x, on(x, z), z, .22, .65)
        hatch(M, sg*3.4, on(3, 5.0), 5.4, 1.0, 1.3); M.box(1.0, .8, .8, sg*2.0, on(2, -4.6)+.4, -4.7, .05, 'grey'); [M.cyl(.28, .26, sg*2.0+e, on(2, -4.7)+.62, -4.7, 'x', 18, .02, 'grey') for e in (-.62, .62)]
        for x, z, a in ((3.9, -6.6, 0), (5.2, -3.6, sg*pi/2), (4.0, -12.6, 0), (4.6, -23.4, sg*.3), (8.6, -21.0, sg*pi/2), (4.7, -30.4, 0)): ready_box(M, sg*x, on(x, z), z, 1.1, .9, .55, a)
        # the shelter for her 4-inch crews between the guns, open in the waist, lockers about it; floats laid flat
        x0 = 7.0; q = side([(5.6, -22.4), (7.9, -22.4), (8.4, -20.7), (7.9, -19.0), (5.6, -19.0)], sg); M.prism(q, lambda x, z: on(x, z)-.05, on(6, -20)+1.95, 'grey', bottom=False); M.tube([(x, on(6, -20)+1.95, z) for x, z in q], .03, 5, 'grey', closed=True); footband(M, q, on, .16); M.door(sg*6.6, on(6, -19)+.06, -19.0, 'z+', .62, 1.5); M.port(sg*7.2, on(6, -22)+1.4, -22.4, 'z-', .14)
        for z in (-14.1, -27.3): M.lathe([(1.5, -.05), (1.5, .1), (0, .1)], sg*(6.9 if z > -20 else 6.75), on(6.9, z), z, 'y', 44, 'grey')
        raft_(M, sg*1.9, on(2, -12)+.0, -14.6, 1, 1.35, 2.4) if False else None
        hosereel(M, sg*3.5, on(3.5, 8.6), 8.6, 0, .32, .5); [M.cyl(.3, 1.0, sg*4.5, on(4.5, -1)+.42, -1.2-.7*i, 'x', 18, .04, 'grey') for i in range(2)]
    M.box(1.5, 1.35, 3.0, 0, on(0, -16)+.67, -20.6, .05, 'grey') if False else None


# ---- her boats -------------------------------------------------------------------------------------------------------------------------
def boats(out):
    B = P('Boats'); out.append(B); D = SA
    for x, kind, cab in ((1.48, 'boat', True), (-1.48, 'barge', True)):
        launch(B, x, D+.5, -23.75, 10.67, 2.75, 1.35, 0, cover=False, cabin=cab)
        for z in (-27.2, -23.7, -20.4): B.box(2.2, .2, .22, x, D+.1, z, .02, 'wood'); [B.beam((x+s*1.05, D+.05, z), (x+s*1.2, D+.85, z), .11, .11, 'wood') for s in (1, -1)]
    v = on(0, -16.4)+.45; launch(B, 0, v, -16.3, 7.62, 2.2, 1.05, pi/2, cover=False, cabin=False); [B.box(.22, .4, 1.7, e, v-.25, -16.3, .02, 'wood') for e in (-2.2, 0, 2.2)]
    v = on(0, -13.6)+.4; launch(B, .2, v, -13.75, 4.88, 1.6, .8, pi/2, cover=False, cabin=True); [B.box(.2, .36, 1.2, e, v-.22, -13.75, .02, 'wood') for e in (-1.3, 1.5)]
    v = on(0, -4)+.6; B.whaleboat(.0, v, -5.7, 4.88, 1.55, .75, cover=True); [B.box(1.1, .5, .16, 0, v-.36, z, .02, 'wood') for z in (-6.9, -4.5)]                             # her sailing dinghy
    for sg in (1, -1): K_.davit_boat(B, sg, FR(-8.1), False, 8.23, .25)                       # her whalers at their davits


def cranes(out):
    for sg, s in ((1, 'Port'), (-1, 'Starboard')): C = P(f'Crane_{s}'); out.append(C); C.crease = 28; crane_rn(C, sg*5.73, on(5.7, -9.07), -9.07, 1.29)          # luffed up, clear of the Walrus on her catapult


# ---- abaft her tubes: the forecastle deck run on over them, the ward room under it, the house on it ----------------------------------------
WU = [(3.75, ZB+.1), (3.75, -29.6), (6.5, -31.2), (6.45, -36.0), (6.0, -42.7), (5.65, -47.3), (3.2, -50.9)][::-1]
SO = [(5.42, -30.7), (5.02, -38.6), (3.9, -40.0), (1.85, -41.3)]


def after(out):
    A = P('After_Superstructure'); out.append(A); A.crease = 27
    # the deck over her tubes: planked, its beams, the pillars at its edge
    q = [(x, z) for x, z in AFTER if abs(x) > .01]; o = [(x, z) for x, z in q]+[(-x, z) for x, z in q[::-1]]; top = lambda x, z: FC(x, z); A.prism(o, lambda x, z: top(x, z)-.14, lambda x, z: top(x, z)-.008, 'grey', top=False); A.prism(o, lambda x, z: top(x, z)-.01, lambda x, z: top(x, z)-.004, 'wood', bottom=False); A.tube([(x, top(x, z)-.05, z) for x, z in o], .06, 6, 'grey')
    for z in [ZB-1.3-1.55*i for i in range(10)]: x = aft_x(z)-.05; A.beam((-x, FCY(z)-.24, z), (x, FCY(z)-.24, z), .08, .2, 'grey')
    [A.beam((s*x, FCY(-20)-.28, ZB), (s*x, FCY(-28)-.28, -31.0), .1, .26, 'grey') for s in (1, -1) for x in (8.95, 5.6)]
    for sg in (1, -1):
        for z in (-15.7, -24.4, -30.9): x = aft_x(z)-.22; v = UP(x, z); A.lathe([(.2, 0), (.2, .05), (.11, .14), (.11, FCY(z)-v-.5), (.2, FCY(z)-v-.3), (.2, FCY(z)-v-.26), (0, FCY(z)-v-.26)], sg*x, v, z, 'y', 16, 'grey')
        x, z, v = TU[0], TU[1], UP(*TU); A.lathe([(1.5, -.06), (1.5, .05), (0, .05)], sg*x, v, z, 'y', 40, 'grey')
        lines_on(A, [(sg*(ME(z)-.12), z) for z in [lerp(ZB-.3, -34.0, i/12) for i in range(13)]], lambda x, z: UP(x, z), every=1.6)
        A.stairs((sg*7.7, UP(7.7, -35.2), -35.4), (sg*7.5, FCY(-32.2)-.05, -32.35), .66)
        # spare torpedoes on the wall of her tubes' bay, the hoist rail over them
        for v_ in (.75, 1.45): A.lathe([(0, -3.3), (.12, -3.28), (.2, -3.1), (.262, -2.7), (.262, 1.6), (.2, 2.6), (.09, 3.2), (0, 3.22)], sg*4.12, UP(4, -20)+v_, -20.6, 'z', 18, 'dark') if False else None
        A.beam((sg*6.55, FCY(-18)-.42, ZB-.4), (sg*6.55, FCY(-26)-.42, -27.5), .1, .16, 'dark')
    # the ward room and its cabins on her upper deck
    o = both(WU); A.prism(o, lambda x, z: UP(x, z)-.06, lambda x, z: FC(x, z)-.13, 'grey', bottom=False, top=False); footband(A, o, UP); hi = 6.6
    fit(A, WU, UP, hi, [(5, .94, 'd'), (5, .8, 's'), (5, .66, 'g'), (5, .5, 'd'), (5, .34, 's'), (5, .2, 'h'), (5, .07, 's'), (4, .5, 's'), (3, .8, 's'), (3, .5, 's'), (3, .18, 'd'), (2, .88, 's'), (2, .66, 's'), (2, .44, 'g'), (2, .2, 's'), (1, .8, 's'), (1, .45, 's'), (1, .15, 'd'), (0, .5, 's')])
    # the bulkhead at the break of her side, across the fore end of her tubes' bay, a door each side in it
    n = 14; X = [lerp(-1, 1, i/n) for i in range(n+1)]; e_ = ME(ZB)-.06; V = [(x*e_, UP(x*e_, ZB)-.1, ZB+.03) for x in X]+[(x*e_, FC(x*e_, ZB)-.05, ZB+.03) for x in X]; A.add(V, [(i+1, i, i+n+1, i+n+2) for i in range(n)], 'grey')
    for sg in (1, -1): A.door(sg*5.2, UP(5, ZB)+.12, ZB+.02, 'z-', .66, 1.6); A.port(sg*7.2, UP(7, ZB)+1.5, ZB+.02, 'z-', .15); A.box(.5, .7, .24, sg*8.2, UP(8, ZB)+1.2, ZB-.12, .03, 'grey'); A.tube([(sg*6.3, UP(6, ZB)+.1, ZB-.1), (sg*6.3, FC(6, ZB)-.3, ZB-.1)], .06, 8, 'grey')
    q = [(x, z) for x, z in AFTER if z < -31.5]; rails(A, [(x*.985, z) for x, z in q[:-1]], FCY(-40), closed=False, every=1.5, holes=[(0, -48.6, 4.9)]) if False else [lines_on(A, [(s*x*.985, z) for x, z in [(9.0, -29.6)]+q[:-2]], lambda x, z: FCY(z), every=1.5) for s in (1, -1)]
    [lines_on(A, [(s*(aft_x(z)-.12), z) for z in [lerp(ZB, -25.6, i/7) for i in range(8)]], lambda x, z: FCY(z), every=1.5) for s in (1, -1)]
    # the house on her forecastle deck: cabins and galleys, her boats' deck run forward from it
    o = both(SO+[(5.42, -30.7)][:0])[::1]; wall_ = [(1.85, -41.3), (3.9, -40.0), (5.02, -38.6), (5.42, -30.7), (2.9, -28.5)]; o = both(wall_[::1]); A.prism(o, lambda x, z: FC(x, z)-.06, SA-.06, 'grey', bottom=False, top=False); footband(A, o, lambda x, z: FCY(z)); lip = [(1.95, -41.45), (4.0, -40.1), (5.16, -38.65), (5.56, -30.65), (3.02, -28.35), (3.02, -18.3)]; deck_plate(A, both(lip), SA, .1, 'deck')
    fit(A, wall_, lambda x, z: FCY(z), SA-.1, [(0, .5, 's'), (1, .5, 's'), (2, .1, 'd'), (2, .24, 's'), (2, .4, 's'), (2, .56, 'g'), (2, .72, 's'), (2, .88, 'd'), (3, .5, 's')]); A.door(0, FCY(-41)+.1, -41.3, 'z-', .66, 1.6); [A.port(s*1.2, FCY(-41)+1.5, -41.3, 'z-', .15) for s in (1, -1)]
    h = [(1.6, -28.6), (1.6, -21.4)]; o = both(h); A.prism(o, lambda x, z: FC(x, z)-.06, SA-.08, 'grey', bottom=False, top=False); footband(A, o, lambda x, z: FCY(z)); fit(A, h, lambda x, z: FCY(z), SA-.1, [(0, .15, 'd'), (0, .4, 's'), (0, .62, 'g'), (0, .85, 's')]); A.door(0, FCY(-21)+.1, -21.4, 'z+', .66, 1.6)
    for sg in (1, -1):
        for z in (-27.0, -24.4, -21.6, -18.9): pillar(A, sg*2.75, FCY(z), SA-.08, z, .07); A.beam((sg*1.5, SA-.16, z), (sg*2.95, SA-.16, z), .08, .16, 'grey')
        o = side([(3.0, -27.4), (3.7, -26.0), (3.7, -20.8), (3.0, -19.4)], sg); deck_plate(A, o, SA-.02, .05, 'deck'); rails(A, [(sg*x, z) for x, z in ((3.05, -27.3), (3.66, -26.0), (3.66, -20.8), (3.05, -19.5))], SA, closed=False, every=1.4); [bracket(A, (sg*2.9, z), (sg*3.6, z), SA-.08, .7, .05) for z in (-25.6, -23.4, -21.2)]
        rails(A, [(sg*x*.985, z) for x, z in lip[:5]], SA, closed=False, every=1.4)
        # on its roof: skylights, vents, shelters abaft the mast
        for x, z, w, l in ((3.5, -31.4, .9, 1.4), (4.1, -34.2, .8, 1.2)): A.box(w, .5, l, sg*x, SA+.25, z, .04, 'grey'); [A.box(w*.36, .03, l*.4, sg*x+s*w*.22, SA+.51, z+e*l*.24, .01, 'glass') for s in (1, -1) for e in (1, -1)]
        for x, z in ((4.6, -36.6), (2.7, -38.6), (4.7, -32.4), (2.2, -29.4)): mushroom(A, sg*x, SA, z, .22, .65)
        ready_box(A, sg*3.3, SA, -37.0, .9, .8, .45, 0); wl = side([(.6, -38.4), (3.0, -36.2)], sg); A.wall(wl, SA, SA+1.9, .04); A.beam((sg*.6, SA+1.9, -38.4), (sg*3.0, SA+1.9, -36.2), .08, .05, 'grey')
        A.rungs(sg*5.2, FCY(-35)+.3, SA-.1, -35.2, X_(sg), .42, .33, .14)
        for x, z, a in ((5.6, -45.4, sg*.1), (4.4, -43.2, sg*.7)): cable_drum(A, sg*x, FCY(-45), z, a, .42, .7)
        with A.at(T(sg*3.9, FCY(-43), -44.0) @ RY(-sg*.6)): A.box(1.5, .28, .9, 0, .14, 0, .04, 'grey'); A.cyl(.3, .62, 0, .56, 0, 'x', 20, .03, 'grey'); [A.cyl(.37, .05, e, .56, 0, 'x', 20, .012, 'grey') for e in (-.36, .36)]; A.box(.44, .54, .62, .64, .54, 0, .05, 'grey')
        for x, z in ((4.9, -42.9), (3.6, -41.9), (7.9, -29.6), (8.3, -24.4)): mushroom(A, sg*x, FCY(z), z, .22, .65)
        A.push(T(sg*6.85, FCY(-34)+.24, -30.2)); A.tube([(x, 0, z) for x, z in rrect(-.55, -1.25, .55, 1.25, .48, 5)], .16, 10, 'canvas', closed=True); [A.beam((-.5, -.05, e), (.5, -.05, e), .08, .04, 'wood') for e in (-.8, -.4, 0, .4, .8)]; A.pop()
        p0 = (sg*5.55, FCY(-43), -41.5); A.lathe([(.2, 0), (.2, .06), (.11, .14), (.09, 3.6), (0, 3.66)], *p0, 'y', 14, 'grey'); A.tube([(p0[0], p0[1]+.5, p0[2]+.12), (p0[0]+sg*.5, p0[1]+4.4, p0[2]+1.7)], .07, 9, 'grey'); A.rod((p0[0], p0[1]+3.55, p0[2]), (p0[0]+sg*.5, p0[1]+4.35, p0[2]+1.7), .014, 4, 'rail'); A.rod((p0[0]+sg*.5, p0[1]+4.3, p0[2]+1.7), (p0[0]+sg*.5, p0[1]+2.8, p0[2]+1.7), .012, 4, 'rail')
    # her after high-angle director on its magazine, the machine-gun crews' shelter before it
    o = [(1.75*math.cos(t), -39.75+1.75*math.sin(t)) for t in [2*pi*(i+.5)/8 for i in range(8)]]; A.prism(o, SA-.01, SA+2.1, 'grey', bottom=False); footband(A, o, SA, .18); A.tube([(x, SA+2.1, z) for x, z in o], .03, 5, 'grey', closed=True); A.door(0, SA+.08, -39.75+1.62, 'z+', .6, 1.5); [A.port(s*1.62, SA+1.4, -39.75, X_(s), .13) for s in (1, -1)]; hacs(A, 0, SA+2.1, -39.75, pi); A.rungs(1.62, SA+.3, SA+2.1, -40.3, 'x+', .38, .3, .1)


# ---- her mainmast ------------------------------------------------------------------------------------------------------------------------
MM, MS = -31.93, 22.4


def mainmast(out):
    M_ = P('Mainmast'); out.append(M_); M_.crease = 28; M_.tube([(0, FCY(-32), MM), (0, MS+1.1, MM)], .25, 20, 'grey'); lg = lambda q, v: (q*lerp(1.85, .15, (v-SA)/(21.6-SA)), v, lerp(-29.3, -31.65, (v-SA)/(21.6-SA)))
    for q in (1, -1): M_.tube([lg(q, SA), lg(q, 21.6)], .17, 15, 'grey'); M_.lathe([(.38, 0), (.38, .1), (.24, .18), (0, .18)], lg(q, SA)[0], SA, -29.3, 'y', 18, 'grey'); [M_.tube([lg(q, v), (0, v, MM)], .04, 7, 'grey') for v in (16.6, 19.4)]
    ladder(M_, lambda v: (0, MM), 13.2, MS-.2, .25, -1); starfish(M_, MM, MS, [(.6, -33.2), (1.2, -32.6), (1.2, -31.2), (.6, -30.6)])
    zt = MM-.7; r = table([(MS-1.5, .14), (26, .1), (29.6, .045)]); pole(M_, (0, MS-1.6, zt), (0, 29.6, zt), r); [M_.box(.46, .28, 1.05, 0, v, MM-.33, .04, 'grey') for v in (MS-1.3, MS+.85)]; ladder(M_, lambda v: (0, zt), MS+1.1, 28.4, .12, -1); yard_on(M_, MS+.6, MM+.45, 2.5, .05); aerial279(M_, 29.6, zt)
    M_.tube([(0, 19.0, MM-.3), (0, 22.6, -35.9)], .075, 9, 'grey'); M_.rod((0, 22.5, -35.8), (0, 25.6, zt-.1), .012, 4, 'rail')                                                                # her gaff
    M_.tube([(.42, SA, MM+.35), (.42, 18.0, MM+.35)], .13, 12, 'grey'); M_.lathe([(.13, 0), (.24, .08), (.24, .55), (.15, .62), (0, .62)], .42, 18.0, MM+.35, 'y', 16, 'dark')                 # her galley's funnel up its fore side
    # the two round stands for her after lamps, each on its flared foot, bridged to the mast
    for s in (1, -1):
        x, z, v = s*2.14, -30.9, 12.3; M_.lathe([(.62, SA), (.62, SA+1.2), (1.36, v-.35), (1.36, v), (0, v)], x, 0, z, 'y', 36, 'grey'); M_.lathe([(.72, SA), (.72, SA+.2), (.62, SA+.22)], x, 0, z, 'y', 32, 'dark'); M_.lathe([(1.3, .004), (0, .004)], x, v, z, 'y', 30, 'deck'); rails(M_, [(x+1.3*math.cos(t), z+1.3*math.sin(t)) for t in [2*pi*i/16 for i in range(16)]], v, every=.8); M_.beam((0, v-.2, MM), (x, v-.2, z), .4, .16, 'grey'); M_.rungs(x, SA+.3, v-.1, z-1.34, 'z-', .38, .32, .02)


# ---- her quarterdeck ----------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    Q = P('Quarterdeck'); out.append(Q)
    for sg in (1, -1):
        for x, z, r, h in ((7.0, -44.0, .3, .75), (6.7, -50.2, .3, .75), (5.6, -56.0, .3, .75), (4.9, -62.6, .32, .8), (3.2, -65.4, .28, .75), (3.6, -70.4, .28, .7), (2.2, -73.2, .26, .7), (2.7, -78.6, .24, .65)): mushroom(Q, sg*x, UP(x, z), z, r*.85, h)
        for x, z, a in ((6.2, -47.4+.0, sg*.5), (4.6, -66.0, 0), (6.0, -53.0, sg*.4)): ready_box(Q, sg*x, UP(x, z), z, 1.0, .85, .5, a)
        for x, z in ((2.5, -68.0), (5.7, -58.4)): hatch(Q, sg*x, UP(x, z), z, .9, 1.2)
        z = -80.6; Q.push(T(sg*1.5, UP(1.5, z)+.2, z)); Q.tube([(x, 0, zz) for x, zz in rrect(-.5, -1.1, .5, 1.1, .44, 5)], .15, 10, 'canvas', closed=True); [Q.beam((-.45, -.05, e), (.45, -.05, e), .08, .04, 'wood') for e in (-.7, 0, .7)]; Q.pop()
        x, z = sg*(ME(-64)-.6), -64.0; v = UP(5, z); Q.lathe([(.18, 0), (.18, .08), (.11, .26), (.1, .8), (0, .8)], x, v, z, 'y', 14, 'grey'); Q.tube([(x, v+.2, z), (x, v+2.3, z), (x+sg*.18, v+2.75, z), (x+sg*.75, v+2.95, z), (x+sg*1.2, v+2.85, z)], .075, 9, 'grey')
        cable_drum(Q, sg*4.0, UP(4, -73), -73.0, 0, .46, .75); hosereel(Q, sg*5.6, UP(5.6, -61), -61.0, sg*pi/2, .32, .5)
        with Q.at(T(sg*2.55, UP(2.6, -82.3), -82.3)): Q.box(.7, .12, 1.7, 0, .06, 0, .02, 'grey'); [Q.cyl(.22, .7, 0, .34, e, 'x', 16, .03, 'grey') for e in (-.55, 0, .55)]; [Q.rod((s*.36, .1, e), (s*.36, .62, e), .025, 5, 'grey') for s in (1, -1) for e in (-.8, .8)]                                   # depth charges in their rack
    capstan(Q, 0, -67.6, .66); hatch(Q, 0, UP(0, -71.6), -71.6, 1.1, 1.4); hatch(Q, 0, UP(0, -77.4), -77.4, 1.0, 1.3); Q.box(1.1, .5, 1.4, 0, UP(0, -64.6)+.25, -64.6, .04, 'grey')
    a, b = -83.0, UP(0, -83.0); e = .55; Q.tube([(e, b, a), (e, b+7.4, a-.75)], .05, 8, 'grey'); [Q.rod((x, b, a+z), (e, b+2.6, a-.22), .026, 5, 'grey') for x, z in ((.42, 1.1), (.82, .5))]; Q.lathe([(.08, 0), (.11, .06), (0, .14)], e, b+7.4, a-.75, 'y', 12, 'grey')
    sh = L; L_ = lambda zs: [K_ for _ in ()]
    K_.gear(Q, [FR(z) for z in (-79.6, -60.0, -43.0)], [FR(z) for z in (-76.0, -47.0)])
    zz = [lerp(-82.9, -37.0, i/30) for i in range(31)]
    for sg in (1, -1): lines_on(Q, [(sg*(ME(z)-.12), z) for z in zz], lambda x, z: UP(x, z)-.01, every=1.7)
    lines_on(Q, [(-2.3, -83.2), (2.3, -83.2)], lambda x, z: UP(x, z)-.01, every=1.4)


# ---- her aerials and halyards ----------------------------------------------------------------------------------------------------------------
def rigging(out):
    W = P('Rigging'); out.append(W); w = lambda a, b, r=.014, sag=0.0, n=8: [W.rod(tuple(lerp(a[k], b[k], i/n)-(sag*4*(i/n)*(1-i/n) if k == 1 else 0) for k in range(3)), tuple(lerp(a[k], b[k], (i+1)/n)-(sag*4*((i+1)/n)*(1-(i+1)/n) if k == 1 else 0) for k in range(3)), r, 3, 'rail') for i in range(n)]
    for q in (1, -1):
        w((q*2.4, FT_+.6, FM+.4), (q*1.6, MS+.7, MM+.5), sag=.7, n=12); w((q*4.2, FT_+.6, FM+.4), (q*2.4, MS+.7, MM+.5), sag=.8, n=12); w((q*4.9, FT_+.55, FM+.5), (q*3.7, LB+1.0, 19.0), n=2); w((q*4.5, FT_+.55, FM+.5), (q*3.3, LB+1.0, 19.0), n=2); w((q*3.9, FT_+.55, FM+.5), (q*2.5, LB+1.0, 21.4), n=2); w((q*3.5, FT_+.55, FM+.5), (q*1.9, LB+1.0, 21.4), n=2)
        w((q*.1, 31.2, FM-.75), (q*1.8, HR+.3, 17.8), n=3); w((q*.1, FT_-.4, FM), (q*7.9, HR+.1, 21.6), n=3); w((q*.1, MS-.3, MM), (q*5.0, SA+.1, -35.6), n=3); w((q*.1, 26.6, MM-.7), (q*4.9, SA+.1, -37.4), n=3)
    w((0, 34.3, FM-.75), (.3, on(0, 83)+6.6, 83.0), sag=.9, n=14); w((0, 29.2, MM-.7), (.5, UP(0, -83)+7.0, -83.6), sag=.7, n=12)
    from parts import whip
