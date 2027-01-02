"""Steel Currents: Naval Battles. (Remodeled) The G3, the battlecruiser the Admiralty ordered in October 1921 and cancelled at Washington,
as she would have looked in 1944 had she been built: nine 16-inch in three triples, sixteen 6-inch in eight twins, six single
4.7-inch, and the pom-poms, Oerlikons and radar that her navy's ships had been given by then.

*Measured* off the Admiralty's own sheet of her, "1921-22 Capital Ships, Armour and Protection" (National Maritime Museum,
Greenwich): her hull (g3_lines.py), where her barbettes, her conning tower, her tower, her uptakes, her funnels, her mainmast,
her 6-inch turrets and her after superstructure stand and how high. *Off a side view of the design* set to the same scale: how
high her funnels and masts reach, her directors, her boats. *Carried over* from the Rodney, which was drawn from her the year
after and kept her guns, her conning tower and her tower: the detail of those (rodney.py), at the G3's own places; her tower is
shorter fore and aft, for X turret trains round close behind it. *Worked out*: the rest of her wartime fit and the fittings of
her walls. Everything in metres: z from her middle, y from her waterline. A part drawn as the Rodney's is drawn at that ship's
own places and levels and moved to hers in one piece (`Q_`). Her big searchlights are the game's own (shared/lampSeats.js)."""
from common import *
from hullform import FT
from g3_lines import L, STATIONS, STERN, DR
from parts import bilge_keel, rudder
from usn_cruiser import pole, yard_on, launch
from usn_battleship import side
from decks import Deck
from kriegsmarine import *
from royalnavy import *
import guns as light
import random
import royalnavy as rn
import bismarck as bk
from bismarck import fit, footband, knees, wall_at, capstan, ov, shield
from kgv import dct, hacs4, starfish, ladder, capsule, raft_wall, raft_, panes, front, lobe, both, slab, X_
from rodney import grown, lamp18, aerial

import g3_up as up, traced
K_ = Deck(L, .02); MD, ME = K_.MD, K_.ME; up.MD, up.ME = MD, ME
OF = [0.0, 0.0]          # how far along her, and up, the part in hand is moved
def on(x, z): return MD(x, z+OF[0])-OF[1]


def Q_(name, dz=0.0, dy=0.0):
    p = P(name); OF[0], OF[1] = dz, dy; p.push(T(0, dy, dz)); return p


bk.on = on
SH = lambda z: MD(ME(z), z); FR_ = lambda z: L.f(z)
DT, DY = 40.3, -1.3          # the Rodney's tower to hers: forward and down
SD, CT, NV, PJ, CB, AB, DP, AA = 10.45, 12.7, 15.15, 17.8, 21.4, 23.6, 26.0, 33.1          # the Rodney's levels, for what is drawn as hers
sd, ct = SD+DY, CT+DY          # her own shelter deck and conning tower platform
SA, MP_ = up.SA, up.MP; CT_ = up.CT; ZM, ZA, ZF = up.ZM, up.ZA, up.ZF          # her mainmast, her after funnel, her fore funnel

# ---- her mountings ------------------------------------------------------------------------------------------
def ha47s(b, g): r = rn.ha47(b, g); traced.gunscreen(b); return r
KINDS = {**rn.KINDS, 'aa1': light.KINDS['aa1'], 'ha47': (ha47s, 1)}
TT = [(68.5, 8.1), (49.3, 10.85), (8.3, 7.35)]
SX = [(10.5, 42.6, 8.3, 0), (10.1, 34.3, 9.7, 0), (9.5, -81.4, 11.0, pi), (8.3, -92.7, 8.3, pi)]
FO = [(10.7, -51.6, SA+.02, 0), (11.1, -70.8, SA+.02, pi), (3.7, -122.4, None, pi)]
PM = [(4.6, -21.5, 13.6, 'cone', pi/2), (3.75, -39.7, 13.75, 'boat', pi/2), (10.9, -61.2, SA, 'ring', pi/2), (4.2, -73.0, SA, 'ring', pi/2), (4.15, -98.4, SA+.45, 'deck', pi/2), (4.0, -103.4, 13.9, 'cone', pi/2), (4.0, -109.7, 13.9, 'cone', pi/2), (4.0, -115.2, SA+.45, 'deck', pi/2)]
SEATS = [('bl16', 'Turret_1', 0, TT[0][1], TT[0][0], 0), ('bl16t', 'Turret_2', 0, TT[1][1], TT[1][0], 0), ('bl16', 'Turret_3', 0, TT[2][1], TT[2][0], pi),
         ('pom8', 'Pom_B', 0, TT[1][1]+2.99, TT[1][0]-3.55, 0), ('pom8', 'Pom_X', 0, TT[2][1]+2.72, TT[2][0]+3.55, pi), ('aa1', 'Oer_Y', 0, SA+3.42, -116.2, pi), ('aa1', 'Oer_Z', 0, SA+3.42, -97.8, 0)]
OE = [(2.6, 91.2, None), (5.6, 90.4, None), (3.2, 87.6, None), (6.9, 86.4, None), (4.2, 84.0, None), (8.4, 83.0, None), (7.6, 24.6, None), (8.0, -12.6, None), (9.6, -23.6, None), (10.6, -27.0, None), (5.7, 19.4, 16.76), (5.5, 17.5, 16.76), (6.3, 24.3, 16.95), (5.35, 25.0, 14.46), (3.75, 28.7, CT_),
      (8.6, -54.6, SA), (8.4, -66.6, SA), (7.6, -103.2, None), (7.0, -110.6, None)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, y, a) in enumerate(SX): SEATS.append(('bl6', f'Six_{s}{i+1}', sg*x, y, z, a))
    for i, (x, z, y, a) in enumerate(FO): SEATS.append(('ha47', f'Four_{s}{i+1}', sg*x, y+.06 if y else on(x, z)+.06, z, a if a == pi else sg*a))
    for i, (x, z, y, k_, a) in enumerate(PM): SEATS.append(('pom8', f'Pom_{s}{i+1}', sg*x, y+.05, z, sg*a))
    for i, (x, z, y) in enumerate(OE): SEATS.append(('aa1', f'Oer_{s}{i+1:02d}', sg*x, (y if y else on(x, z))+.03, z, sg*pi/2))
SEATS.sort(key=lambda s: s[1])

SHEET = {'main': ['bl16', 'bl16t'], 'sec': ['bl6'], 'names': ['A', 'B', 'X'], 'on': {'Pom_B': 'B', 'Pom_X': 'X'}, 'aa': [
    ('ha47', '4.7" QF Mk VIII', 120, 3.6, 5200, 'ha', (-.087, 1.57), ['Her six single 4.7-inch, in shields open behind: two a side on her shelter deck abreast her', 'funnels, two on her quarterdeck.'], 'dp'),
    ('pom8', '2-pdr Mk VIII octuple', 40, .5, 3400, 'pompom', (-.17, 1.40), ['Her nine eight-barrelled pom-poms: abreast her tower, between her funnels, abaft her boats,', 'at the after end of her shelter deck, and one on the roof of B turret, which rides round with it.']),
    ('aa1', '20mm Oerlikon', 20, .12, 1800, 'oer', (-.17, 1.48), ['Her forty-nine single Oerlikons: along her decks, about her tower and her mainmast, on her', "conning tower's hood, and two on the roof of X turret."])]}
VIEWS = {'plan': ((-900, 14, 0), (0, 18, 0), 5.7), 'bow': ((96, 34, 196), (0, 8, 38), 32), 'quarter': ((-100, 40, -196), (0, 8, -36), 32), 'port': ((360, 20, 0), (0, 12, 0), 42), 'stbd': ((-360, 20, 0), (0, 12, 0), 42), 'top': ((0, 370, 0), (0, 0, .1), 44),
         'brsd': ((46, 22, 34), (0, 18, 16), 42), 'brbk': ((-34, 36, -20), (0, 17, 12), 40), 'brfr': ((8, 20, 66), (0, 17, 20), 40), 'mid': ((46, 34, -18), (0, 11, -32), 46), 'mid2': ((-46, 34, -84), (0, 11, -60), 46), 'after': ((34, 26, -122), (0, 9, -90), 42), 'nose': ((30, 14, 150), (0, 4, 112), 36),
         'fcsl': ((24, 24, 132), (0, 7, 92), 40), 'stern': ((34, 18, -170), (0, 4, -110), 34), 'under': ((40, -18, -162), (0, -5, -104), 40), 'fun': ((30, 30, -2), (0, 15, -26), 44), 'top_': ((20, 40, 44), (0, 27, 16), 34), 'xt': ((26, 24, -14), (0, 9, 6), 44), 'six': ((26, 18, 50), (4, 9, 28), 44), 'han': ((10, 18, -30), (0, 10, 2), 44)}
LAMPS = [(3.95, 18.4, ZF-1.85, 1), (2.15, 20.0, -41.2, 1)]


def build():
    out = []; H = P('Hull'); H.crease = 40; out.append(H); L.shell(H, STATIONS, STERN, rows=44, across=12, camber=.02, paint=lambda z: 'wood' if z < 114 else 'deck')
    underwater(out); sides(out); forecastle(out); barbettes(out); up.houses(out); up.conning(out); up.tower(out); up.tops(out); up.funnel_(out, 'Fore_Funnel', ZF, up.LF, True); up.funnel_(out, 'After_Funnel', ZA, up.LA, False)
    up.deckhouses(out); up.aftergear(out); up.tubs(out, [q[:4] for q in PM]); up.boats(out); up.mainmast(out); up.after(out); quarterdeck(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'bl16': 28, 'bl16t': 28, 'bl6': 28, 'ha47': 28, 'pom8': 30, 'aa1': 35})


# ---- below her waterline -------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); m = 1/FT
    K_.screws(K, [(8.3*m, FR_(-68.0), 11.4, 8.9*m, FR_(-101.5), 11.6, ((FR_(-98.9), 5.4*m, 7.8*m),), 24.0), (4.2*m, FR_(-82.0), 9.6, 4.9*m, FR_(-111.0), 10.0, ((FR_(-108.2), 1.8*m, 4.4*m),), 24.0)])
    rudder(K, [(-9.3, -112.7), (-7.6, -112.7), (-4.0, -112.9)], [(-9.3, -120.0), (-7.0, -120.6), (-3.2, -120.9)], .85, x=0); K.lathe([(.6, -5.4), (.6, -3.0)], 0, 0, -115.4, "y", 22, "hull"); bilge_keel(K, L, -46, 38, y=lambda z: -8.25+.0011*abs(z)**1.6, d=.9)


# ---- on her side ---------------------------------------------------------------------------------------------------------
def sides(out):
    F = P('Hull_Fittings'); out.append(F); zz = [lerp(-127.6, 129.4, i/180) for i in range(181)]; stem = lambda y: L.z(L.stem((y-L.base)/FT))
    F.tube([(0, y, stem(y)+.02) for y in [lerp(-9.7, SH(129.4)-.1, i/24) for i in range(25)]], .1, 8, 'hull')
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.015), SH(z)+.012, z) for z in zz], .055, 6, 'grey'); F.tube([(sg*(ME(z)-.3), MD(ME(z)-.3, z)+.05, z) for z in zz[2:-4]], 1, mat='grey', sq=(.06, .1))
        for z0, z1, n, d in ((-124, -92, 14, 1.15), (-88, 62, 44, 1.3), (66, 118, 18, 1.15), (-122, 118, 74, 3.3)): [side_port(F, L, sg, z, SH(z)-d, .17) for z in [lerp(z0, z1, i/(n-1)) for i in range(n)]]
        for z in ((116.6,) if sg > 0 else (116.6, 121.0)):                                                 # her anchors: one to port, two to starboard
            v = SH(z)-1.8; x = L.half(z, v); a = math.atan2(L.half(z-.6, v)-L.half(z+.6, v), 1.2); b = math.atan2(L.half(z, v+.5)-L.half(z, v-.8), 1.3)
            with F.at(T(sg*(x+.1), v, z) @ RY(sg*(pi/2-a)) @ RX(b)):
                F.lathe([(.74, -.24), (.9, -.1), (.9, .05), (.7, .15), (.6, .02), (.6, -.2)], 0, .1, 0, 'z', 26, 'grey'); F.lathe([(.6, 0), (0, 0)], 0, .1, 0, 'z', 20, 'black'); F.beam((0, .1, .12), (0, -1.75, .2), .3, .28, 'dark'); F.box(1.7, .34, .34, 0, -1.8, .22, .05, 'dark')
                for q in (-1, 1): F.side([(.06, -1.76), (.42, -1.76), (.37, -.85), (.24, -.5), (.09, -.85)], .3, q*.74, mat='dark')
        # her torpedo tube's door, low in her bow
        with F.at(T(sg*(L.half(88.0, -5.6)+.02), -5.6, 88.0) @ RY(sg*1.36)): F.lathe([(.48, -.1), (.48, .05), (.4, .08), (0, .08)], 0, 0, 0, 'z', 24, 'hull'); F.ring(.44, .03, 0, 0, .06, 'z', 24, 5, 'hull')
    F.lathe([(.5, -.4), (.58, -.26), (.58, .26), (.5, .4), (.36, .32), (.36, -.32), (.5, -.4)], 0, SH(129.4)+.42, 129.6, 'z', 24, 'grey')


# ---- her forecastle ------------------------------------------------------------------------------------------------
def breakwater(F, q, hh, sg, lean=.8):
    q = [(sg*a, b) for a, b in q]; top = lambda a, b: on(a, b)+hh; F.wall(q, lambda a, b: on(a, b)-.05, top, .05); F.tube([(a, top(a, b), b) for a, b in q], .05, 6, 'grey')
    for (a, b), (c, d) in zip(q, q[1:]):
        l = math.dist((a, b), (c, d)); nx, nz = (d-b)/l, -(c-a)/l; s_ = -1 if nz > 0 else 1; k_ = max(1, int(l/1.3))
        for i in range(k_): t = (i+.5)/k_; x, z = lerp(a, c, t), lerp(b, d, t); F.beam((x, on(x, z)+hh*.92, z), (x+nx*s_*lean, on(x, z)+.02, z+nz*s_*lean), .05, .1, 'grey')


def forecastle(out):
    F = P('Forecastle'); out.append(F); cx = lambda x, z: min(x, ME(z)-.75)
    # her cables: two to starboard, one to port, from the hawse to the cable holders, each on its iron deck strip
    for sg, x0, z0, x1 in ((1, 1.35, 117.0, 1.9), (-1, 1.0, 121.0, .2), (-1, 1.75, 116.2, 2.4)):
        z1 = 101.0; n = 30; at = lambda t: (sg*lerp(x0, x1, t), lerp(z0, z1, t)); F.cable([(at(i/n)[0], on(1, at(i/n)[1])+.15, at(i/n)[1]) for i in range(n+1)]+[(sg*(x1-.1)+(0 if x1 > 1 else .5), on(2, 98.6)+.3, 99.0), (sg*(x1-.5) if x1 > 1 else .6, on(2, 98)+.1, 98.2)])
        F.lathe([(.7, -.02), (.74, .1), (.6, .2), (.45, .2), (.4, .02), (0, .02)], sg*(x0+.05), on(x0, z0+.6), z0+.6, 'y', 28, 'grey'); capstan(F, sg*x1+(0 if x1 > 1 else -.6), 99.6, .92); xx = sg*(x1-.5) if x1 > 1 else .6; F.lathe([(.34, -.02), (.34, .16), (.26, .2), (.2, .2), (.2, .02), (0, .02)], xx, on(1, 97.6), 97.6, 'y', 20, 'grey')
        for z in (112.6, 107.4): x, _ = at((z0-z)/(z0-z1)); F.box(.5, .36, 1.0, x, on(1, z)+.2, z, .04, 'grey'); F.beam((x, on(1, z)+.34, z), (x, on(1, z)+.74, z-.44), .09, .09, 'dark')
        a = [at(t) for t in (0, .25, .5, .75, .97)]; o = [(x+.45, on(x, z)+.02, z) for x, z in a]+[(x-.45, on(x, z)+.02, z) for x, z in a[::-1]]; F.add(o, [tuple(range(10))[::-1]], 'deck')
    for sg in (1, -1):
        for x, z, r, hh in ((.95, 124.4, .22, .75), (3.2, 104.4, .34, .85), (4.0, 97.2, .36, .9), (4.6, 92.0, .4, .95), (6.0, 86.6, .4, .95), (6.6, 79.6, .4, .95), (8.6, 75.6, .36, .9), (9.0, 64.6, .36, .85), (9.2, 55.0, .36, .85), (11.6, 45.2, .36, .85), (12.2, 28.4, .36, .85), (12.8, 18.6, .36, .85), (12.4, 7.6, .36, .8), (11.8, -7.6, .36, .85), (6.4, -13.6, .34, .8)): mushroom(F, sg*x, on(x, z), z, r*.85, hh)
        for x, z in ((3.2, 94.0), (6.4, 76.2), (8.6, 52.6), (12.0, 36.6), (13.0, 22.6), (10.8, -9.6)): hatch(F, sg*x, on(x, z), z, 1.0, 1.4)
        for x, z, a in ((3.4, 89.6, 0), (6.6, 84.0-1.2, 0), (3.2, 80.2, 0), (10.6, 62.0, sg*pi/2), (12.4, 42.6, 0), (13.2, 30.6, 0), (12.6, 8.4+1.6, sg*pi/2), (13.2, .6, 0), (13.0, -6.2, 0)): ready_box(F, sg*x, on(x, z), z, 1.2, .9, .55, a)
        for x, z, a in ((6.2, 73.2, sg*.35), (10.4, 53.0, sg*.7), (10.8, 38.6, sg*.5), (11.8, -11.4, 0)): cable_drum(F, sg*x, on(x, z), z, a, .6, .9)
        x, z = sg*(ME(100.0)-.6), 100.0; v = on(4, z); F.lathe([(.2, 0), (.2, .08), (.12, .3), (.11, .9), (0, .9)], x, v, z, 'y', 14, 'grey'); F.tube([(x, v+.2, z), (x, v+2.3, z), (x+sg*.2, v+2.8, z), (x+sg*.8, v+3.0, z), (x+sg*1.3, v+2.9, z)], .085, 9, 'grey')
        paravane_(F, sg*(ME(46)-1.6), on(11, 46)+.62, 46.6, 0.0); hosereel(F, sg*8.4, on(8.4, 78.6), 78.6, sg*pi/2, .34, .5); hosereel(F, sg*12.6, on(12.6, 14.8), 14.8, sg*pi/2, .34, .5)
        breakwater(F, [(8.3, 81.6), (1.5, 90.0), (0, 90.0)], 1.05, sg, 1.0); breakwater(F, [(6.3, 71.6), (1.9, 76.0), (0, 76.0)], .5, sg, .4); breakwater(F, [(12.6, 34.6+3.2), (6.6, 47.6)], .95, sg)
    F.box(1.1, .6, 7.6, 0, on(0, 83)+.3, 83.0, .08, 'grey'); [F.tube([(e, on(0, 83)+.75+.12*(k % 2), 79.2+.3*k), (e, on(0, 83)+.75+.12*(k % 2), 86.8-.3*k)], .1, 9, 'wood') for k, e in enumerate((-.38, -.12, .14, .4))]          # spars over a long locker
    hatch(F, 0, on(0, 94.6), 94.6, 1.2, 1.6); hatch(F, 0, on(0, 107.0), 107.0, .8, 1.1); F.box(1.2, .8, 1.5, -1.9, on(0, 103)+.4, 95.4, .06, 'grey')
    a, b = 127.4, on(0, 127.4); F.tube([(0, b, a), (0, b+6.4, a+.35)], .055, 8, 'grey'); [F.rod((q*.3, b, a-1.0), (0, b+2.4, a+.12), .025, 5, 'grey') for q in (1, -1)]
    K_.gear(F, [FR_(z) for z in (123.0, 112.0, 98, 76, 56, 22, -10)], [FR_(z) for z in (119.0, 103.6, 82.4, 50, 17.0)])
    zz = [lerp(-20.0, 127.6, i/92) for i in range(93)]
    for sg in (1, -1): rails(F, [(sg*(ME(z)-.14), z) for z in zz], lambda x, z: MD(x, z)-.01, closed=False, every=1.8, holes=[(sg*ME(24.6), 24.6, .9)])


# ---- the rings under her turrets ----------------------------------------------------------------------------------------------
def barbettes(out):
    A = P('Barbettes'); out.append(A); R = 5.15
    for z, y1 in TT:
        b = on(0, z); y = y1-.21; A.lathe([(R, b-.4), (R, y-.1), (R+.04, y-.08), (R+.04, y-.02), (R-.1, y), (0, y)], 0, 0, z, 'y', 88, 'grey'); A.lathe([(R+.06, b-.3), (R+.06, b+.26), (R, b+.28)], 0, 0, z, 'y', 88, 'dark')
        for k in range(8): a = 2*pi*(k+.5)/8; A.beam(((R+.004)*math.cos(a), b, z+(R+.004)*math.sin(a)), ((R+.004)*math.cos(a), y-.1, z+(R+.004)*math.sin(a)), .16, .02, 'grey')
        with A.at(T(0, 0, z)):
            for s in (1, -1):
                if y1-b > 3:
                    for a in (.34, .72, 1.2, 1.9, 2.5): trunk(A, R, b, y1-(.8 if a < 1 else 1.1), s*a, .62, .5)
                    A.push(RY(s*1.6)); A.rungs(0, b+.3, y1-.5, R, 'z+', .42, .33, .11); A.pop(); A.push(RY(s*2.2)); A.door(0, b+.22, R-.02, 'z+', .68, 1.55); A.pop(); A.ring(R+.02, .026, 0, lerp(b, y1, .55), 0, 'y', 80, 4, 'grey')
                    for a in (.1, 1.0): A.push(RY(s*a)); A.port(0, b+2.2, R, 'z+', .15); A.pop()
                for a, h in ((.8, .55), (2.3, .55)): r = R+1.2; A.lathe([(.2, 0), (.2, .3), (.34, .33), (.34, .46), (.2, .52), (0, .54)], s*r*math.sin(a), on(r*math.sin(a), z+r*math.cos(a)), r*math.cos(a), 'y', 18, 'grey')


# ---- her quarterdeck -------------------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    Q = P('Quarterdeck'); out.append(Q)
    for i, (x, z, y, _) in enumerate(SX):                                                       # the rings under her 6-inch turrets
        for sg in (1, -1):
            b = SA if i == 2 else on(x, z); Q.lathe([(2.36, b-.2), (2.36, y-.22), (2.44, y-.2), (2.44, y-.14), (0, y-.14)], sg*x, 0, z, 'y', 60, 'grey'); Q.lathe([(2.42, b-.2), (2.42, b+.2), (2.36, b+.22)], sg*x, 0, z, 'y', 60, 'dark')
    # a round screen about each 4.7-inch on her quarterdeck, open to her side abaft
    for sg in (1, -1):
        x, z = FO[2][:2]; pts = [(sg*(x+2.15*math.sin(t)), z+2.15*math.cos(t)) for t in [lerp(-2.5, 2.0, i/22) for i in range(23)]]; pts = [(a, b) for a, b in pts if abs(a) < ME(b)-.12]
        Q.wall(pts, lambda x, zz: on(x, zz)-.05, lambda x, zz: on(x, zz)+1.1, .06); Q.tube([(a, on(a, b)+1.1, b) for a, b in pts], .045, 6, 'grey')
    for sg in (1, -1):
        x, zq = FO[2][:2]; Q.lathe([(1.35, -.1), (1.35, .05), (0, .05)], sg*x, on(x, zq), zq, 'y', 48, 'grey')
        for x, z, a in ((1.0, -118.6, 0), (1.0, -123.4, 0), (12.6, -51.6, 0), (13.6, -59.6, 0), (8.6, -98.2, sg*.4), (6.6, -107.0, sg*pi/2)): ready_box(Q, sg*x, on(x, z), z, 1.1, .85, .5, a)
        for x, z, r, h in ((12.6, -24.4, .36, .85), (14.2, -40.2, .36, .85), (13.4, -50.0, .36, .8), (8.8, -89.6, .34, .7), (8.0, -100.6, .36, .85), (7.0, -112.6, .36, .85), (2.2, -115.6, .34, .8), (2.4, -125.4, .28, .75)): mushroom(Q, sg*x, on(x, z), z, r*.85, h)
        for x, z in ((11.4, -27.4), (7.8, -103.6), (3.8, -115.7)): hatch(Q, sg*x, on(x, z), z, 1.0, 1.5)
        x, z = sg*(ME(-110)-.7), -110.0; v = on(7, z); Q.lathe([(.2, 0), (.2, .08), (.12, .3), (.11, .9), (0, .9)], x, v, z, 'y', 14, 'grey'); Q.tube([(x, v+.2, z), (x, v+2.6, z), (x+sg*.2, v+3.1, z), (x+sg*.9, v+3.3, z), (x+sg*1.4, v+3.2, z)], .085, 9, 'grey')
        hosereel(Q, sg*12.4, on(12.4, -22.8), -22.8, sg*pi/2, .34, .5)
    capstan(Q, 0, -116.4, .8); a, b = -126.9, on(0, -126.9); e = .78; Q.tube([(e, b, a), (e, b+8.0, a-.5)], .065, 8, 'grey'); [Q.rod((x, b, a+z), (e, b+2.9, a-.2), .03, 5, 'grey') for x, z in ((.61, 1.3), (1.1, .6))]; Q.lathe([(.1, 0), (.14, .08), (0, .16)], e, b+8.0, a-.5, 'y', 12, 'grey')
    K_.gear(Q, [FR_(z) for z in (-125.0, -114, -98, -58, -34)], [])
    zz = [lerp(-127.5, -20.0, i/70) for i in range(71)]
    for sg in (1, -1): rails(Q, [(sg*(ME(z)-.14), z) for z in zz], lambda x, z: MD(x, z)-.01, closed=False, every=1.8, holes=[(sg*ME(-96.4), -96.4, .9)])


# ---- her rigging -------------------------------------------------------------------------------------------------------------------------
def rigging(out):
    w = P('Rigging'); out.append(w); d = DY
    def span(A, B, sag=.5, r=.012, n=10):
        A, B = Vector(A), Vector(B); w.tube([A+(B-A)*(i/n)-Vector((0, 4*sag*(i/n)*(1-i/n), 0)) for i in range(n+1)], r, 4, 'rail')
        for t in (.06, .94): c = A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.26), (.05, -.2), (.03, -.1), (.05, 0), (.03, .1), (.05, .2), (0, .26)], ax='y', seg=7, mat='dark'); w.pop()
    f, m = 13.15, ZM+.6
    for q in (1, -1):
        for a, b, y in ((.85, 3.6, 42.3), (.6, 2.9, 42.3), (.5, 1.7, 40.65), (.3, 1.2, 40.65)): span((q*a, 32.2, 11.5), (q*b, y, m+.4), .2, .016)          # the long run of wires from behind her top up to her mainmast's yards
        w.rod((q*.15, 40.0, f), (q*.95, 31.3, 11.7), .014, 4, 'rail'); w.rod((q*.15, 40.0, f), (q*1.0, 32.5, 15.0), .014, 4, 'rail')
        for e, r in ((1.8, 2.0), (1.0, 1.4), (-1.6, 1.9)): w.rod((q*.2, 40.4, m), (q*r, MP_+.1, ZM-.2+e), .014, 4, 'rail')
        w.rod((q*5.8, 37.4, m), (q*4.2, MP_-.45, ZM), .01, 4, 'rail'); w.rod((q*7.4, 29.9, -46.3), (q*5.8, 37.4, m), .01, 4, 'rail')
        for t in (3.2, 4.2, 5.2, 6.2, 7.2): w.rod((q*t, 29.9, -46.35), (q*(t+.9), SA+.05, -50.2), .01, 3, 'rail')
    w.rod((0, on(0, 125.4), 125.4), (0, on(0, 125.4)+1.9, 125.4), .04, 6, 'grey')
