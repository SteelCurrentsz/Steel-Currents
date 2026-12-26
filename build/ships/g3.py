"""Steel Currents: Naval Battles. The G3, the battlecruiser the Admiralty ordered in October 1921 and cancelled at Washington,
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

K_ = Deck(L, .02); MD, ME = K_.MD, K_.ME
OF = [0.0, 0.0]          # how far along her, and up, the part in hand is moved
def on(x, z): return MD(x, z+OF[0])-OF[1]


def Q_(name, dz=0.0, dy=0.0):
    p = P(name); OF[0], OF[1] = dz, dy; p.push(T(0, dy, dz)); return p


bk.on = on
SH = lambda z: MD(ME(z), z); FR_ = lambda z: L.f(z)
DT, DY = 40.3, -1.3          # the Rodney's tower to hers: forward and down
SD, CT, NV, PJ, CB, AB, DP, AA = 10.45, 12.7, 15.15, 17.8, 21.4, 23.6, 26.0, 33.1          # the Rodney's levels, for what is drawn as hers
sd, ct = SD+DY, CT+DY          # her own shelter deck and conning tower platform
ZM, ZA, ZF = -55.5, -35.5, -20.7          # her mainmast, her after funnel, her fore funnel

# ---- her mountings ------------------------------------------------------------------------------------------
KINDS = {**rn.KINDS, 'aa1': light.KINDS['aa1']}
TT = [(60.7, 8.1), (41.3, 10.85), (2.65, 7.35)]
SX = [(8.0, 33.4, 7.15, 0), (6.9, 25.3, 9.75, 0), (7.7, -83.5, 9.75, pi), (7.2, -92.7, 7.4, pi)]
FO = [(7.75, -24.2, sd, 0), (7.75, -46.5, sd, 0), (3.3, -121.6, None, pi)]
PM = [(4.15, -28.1, 14.7+DY, 0), (8.2, 16.4, sd+.35, 0), (4.15, -76.4, 12.5+DY, pi), (3.1, -109.0, sd+.35, pi)]
SEATS = [('bl16', 'Turret_1', 0, TT[0][1], TT[0][0], 0), ('bl16t', 'Turret_2', 0, TT[1][1], TT[1][0], 0), ('bl16', 'Turret_3', 0, TT[2][1], TT[2][0], pi),
         ('pom8', 'Pom_B', 0, TT[1][1]+2.99, TT[1][0]-3.55, 0), ('aa1', 'Oer_CT', 0, 18.12+DY, -14.3+DT, 0)]
OE = [(2.9, 92.4, None), (5.3, 88.0, None), (4.2, 84.4, None), (8.8, 72.4, None), (10.9, 56.6, None), (12.9, 40.4, None), (13.4, 33.0, None), (14.6, 12.0, None), (14.7, 4.4, None), (14.7, -3.2, None), (14.4, -21.0, None), (14.2, -31.0, None),
      (8.4, -30.6, sd), (8.4, -34.6, sd), (8.4, -38.6, sd), (5.0, -19.9+DT, ct), (5.2, -26.6+DT, PJ+DY), (3.3, -27.55+DT, DP+DY), (2.0, -57.1, 23.0+DY), (11.4, -68.4, sd), (11.2, -73.4, sd), (4.4, -101.6, sd), (4.6, -126.2, None)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, y, a) in enumerate(SX): SEATS.append(('bl6', f'Six_{s}{i+1}', sg*x, y, z, a))
    for i, (x, z, y, a) in enumerate(FO): SEATS.append(('ha47', f'Four_{s}{i+1}', sg*x, y+.06 if y else on(x, z)+.06, z, a))
    for i, (x, z, y, a) in enumerate(PM): SEATS.append(('pom8', f'Pom_{s}{i+1}', sg*x, y+.02, z, a))
    for i, (x, z, y) in enumerate(OE): SEATS.append(('aa1', f'Oer_{s}{i+1:02d}', sg*x, (y if y else on(x, z))+.03, z, sg*pi/2))
    SEATS.append(('aa1', f'Oer_X_{s}', sg*1.7, TT[2][1]+2.71, TT[2][0]+2.0, sg*pi/2))
SEATS.sort(key=lambda s: s[1])

SHEET = {'main': ['bl16', 'bl16t'], 'sec': ['bl6'], 'names': ['A', 'B', 'X'], 'on': {'Pom_B': 'B', 'Oer_X_P': 'X', 'Oer_X_S': 'X'}, 'aa': [
    ('ha47', '4.7" QF Mk VIII', 120, 3.6, 5200, 'ha', (-.087, 1.57), ['Her six single 4.7-inch, on open mountings: two a side on her shelter deck abreast her', 'funnels, two on her quarterdeck.'], 'dp'),
    ('pom8', '2-pdr Mk VIII octuple', 40, .5, 3400, 'pompom', (-.17, 1.40), ['Her nine eight-barrelled pom-poms: abreast her tower, between her funnels, abaft her boats,', 'at the after end of her shelter deck, and one on the roof of B turret, which rides round with it.']),
    ('aa1', '20mm Oerlikon', 20, .12, 1800, 'oer', (-.17, 1.48), ['Her forty-nine single Oerlikons: along her decks, about her tower and her mainmast, on her', "conning tower's hood, and two on the roof of X turret."])]}
VIEWS = {'plan': ((-900, 14, 0), (0, 18, 0), 5.7), 'bow': ((96, 34, 196), (0, 8, 38), 32), 'quarter': ((-100, 40, -196), (0, 8, -36), 32), 'port': ((360, 20, 0), (0, 12, 0), 42), 'stbd': ((-360, 20, 0), (0, 12, 0), 42), 'top': ((0, 370, 0), (0, 0, .1), 44),
         'brsd': ((46, 22, 34), (0, 18, 16), 42), 'brbk': ((-34, 36, -20), (0, 17, 12), 40), 'brfr': ((8, 20, 66), (0, 17, 20), 40), 'mid': ((46, 34, -18), (0, 11, -32), 46), 'mid2': ((-46, 34, -84), (0, 11, -60), 46), 'after': ((34, 26, -122), (0, 9, -90), 42), 'nose': ((30, 14, 150), (0, 4, 112), 36),
         'fcsl': ((24, 24, 132), (0, 7, 92), 40), 'stern': ((34, 18, -170), (0, 4, -110), 34), 'under': ((40, -18, -162), (0, -5, -104), 40), 'fun': ((30, 30, -2), (0, 15, -26), 44), 'top_': ((20, 40, 44), (0, 27, 16), 34), 'xt': ((26, 24, -14), (0, 9, 6), 44), 'six': ((26, 18, 50), (4, 9, 28), 44), 'han': ((10, 18, -30), (0, 10, 2), 44)}
LAMPS = [(3.05, 20.0+DY, -49.1+ZA+46.3-1.0, 1), (1.75, 19.4+DY, ZM+4.0, 1)]


def build():
    out = []; H = P('Hull'); H.crease = 40; out.append(H); L.shell(H, STATIONS, STERN, rows=44, across=12, camber=.02, paint=lambda z: 'wood' if z < 114 else 'deck')
    underwater(out); sides(out); forecastle(out); barbettes(out); houses(out); conning(out); tower(out); tops(out); funnel_(out, 'Fore_Funnel', ZF, 3.3, False); funnel_(out, 'After_Funnel', ZA, 4.3, True); OF[:] = [0, 0]
    tubs(out); boats(out); mainmast(out); after(out); OF[:] = [0, 0]; quarterdeck(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'bl16': 28, 'bl16t': 28, 'bl6': 28, 'ha47': 28, 'pom8': 30, 'aa1': 35})


# ---- below her waterline -------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); m = 1/FT
    K_.screws(K, [(8.3*m, FR_(-70.0), 12.0, 8.9*m, FR_(-98.8), 12.6, ((FR_(-96.8), 5.4*m, 7.8*m),), 24.0), (4.2*m, FR_(-83.0), 9.8, 4.95*m, FR_(-110.0), 10.4, ((FR_(-108.0), 1.8*m, 4.4*m),), 24.0)])
    rudder(K, [(-9.75, -116.8), (-7.6, -116.6), (-4.2, -116.5)], [(-9.75, -123.0), (-7.0, -123.9), (-3.2, -124.1)], .85, x=0); K.lathe([(.6, -5.4), (.6, -3.0)], 0, 0, -118.7, 'y', 22, 'hull'); bilge_keel(K, L, -46, 38, y=lambda z: -8.25+.0011*abs(z)**1.6, d=.9)


# ---- on her side ---------------------------------------------------------------------------------------------------------
def sides(out):
    F = P('Hull_Fittings'); out.append(F); zz = [lerp(-129.4, 129.4, i/180) for i in range(181)]; stem = lambda y: L.z(L.stem((y-L.base)/FT))
    F.tube([(0, y, stem(y)+.02) for y in [lerp(-9.7, SH(129.4)-.1, i/24) for i in range(25)]], .1, 8, 'hull')
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.015), SH(z)+.012, z) for z in zz], .055, 6, 'grey'); F.tube([(sg*(ME(z)-.3), MD(ME(z)-.3, z)+.05, z) for z in zz[2:-4]], 1, mat='grey', sq=(.06, .1))
        F.tube([(sg*(L.half(z, SH(z)-2.1)+.05), SH(z)-2.1, z) for z in zz[4:-5]], 1, mat='grey', sq=(.2, .1))          # her degaussing cable in its casing
        for z in range(-123, 122, 3): v = SH(z)-2.1; F.beam((sg*(L.half(z, v)+.06), v-.16, z), (sg*(L.half(z, v)+.06), v+.16, z), .1, .14, 'grey')
        for z0, z1, n, d in ((-124, -92, 14, 1.15), (-88, 62, 58, 1.15), (66, 118, 20, 1.15), (-122, -94, 12, 3.4), (74, 116, 16, 3.5)): [side_port(F, L, sg, z, SH(z)-d, .17) for z in [lerp(z0, z1, i/(n-1)) for i in range(n)]]
        for z in (106, 70, 30, -12, -52, -104):                                                          # rungs up her side
            v = .8
            while v < SH(z)-.3: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.11), v, z-.2), (sg*(x+.11), v, z+.2), (sg*(x-.02), v, z+.2)], .017, 4, 'rail'); v += .36
        for z in range(-114, 114, 12): F.tube([(sg*(L.half(z, 3.6)-.05), 3.6, z), (sg*(L.half(z, 3.6)+.12), 3.5, z), (sg*(L.half(z, 1.5)+.12), 1.5, z)], .05, 6, 'grey')
        for z in (8.0, -44.0): F.beam((sg*(L.half(z, 4.4)+.12), 4.5, z), (sg*(L.half(z, .8)+.14), .6, z), .3, .56, 'grey')
        for z0, z1 in ((24.0, 16.6), (-97.0, -104.4)):                                                    # her accommodation ladders, down
            v = SH(z0)-.1; F.stairs((sg*(L.half(z1, 1.2)+.62), 1.15, z1), (sg*(ME(z0)+.62), v, z0), .75); o = side([(ME(z0)-.02, z0-.1), (ME(z0)+1.1, z0-.1), (ME(z0)+1.1, z0+1.3), (ME(z0)-.02, z0+1.3)], sg); deck_plate(F, o, v+.03, .07); lines_on(F, [(sg*(ME(z0)+1.05), z0-.05), (sg*(ME(z0)+1.05), z0+1.25)], v+.03, h=1.0, every=.7) if True else None
            F.box(.8, .1, .9, sg*(L.half(z1, 1.0)+.62), 1.1, z1-.4, .02, 'wood')
        F.tube([(sg*(L.half(z, 4.2)+.24), 4.2, z) for z in [lerp(58, 41, i/8) for i in range(9)]], .14, 10, 'wood'); [F.cube(.42, .12, .14, sg*(L.half(z, 4.2)+.1), 4.02, z, 'grey') for z in (56, 49.5, 43)]          # her boat boom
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
        # spare spars lashed either hand of A, and of X
        for zc, xs in ((58.6, 7.6), (-2.6, 9.0)):
            for k in range(4): z0, z1 = zc-5.0+.5*(k % 2), zc+5.0-.4*(k % 3); F.tube([(sg*(xs+.3*k), on(xs, z)+.3+.14*(k % 2), z) for z in (z0, z1)], .12, 9, 'wood')
            for z in (zc-3.8, zc, zc+3.8): F.box(1.5, .2, .2, sg*(xs+.45), on(xs, z)+.1, z, .03, 'grey')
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


# ---- her shelter deck: a house round the foot of her tower, and the long one from her funnels to her quarterdeck --------------------------
HF = [(3.0, 12.55), (8.6, 12.9), (10.7, 14.4), (10.7, 19.4), (10.0, 21.8), (10.0, 26.6), (8.6, 28.4), (4.6, 29.4), (2.4, 30.6), (1.2, 30.9)]
HA = [(4.6, -114.2), (5.4, -113.4), (5.4, -99.4), (3.4, -96.6), (3.1, -92.7), (3.7, -89.4), (5.4, -87.5), (8.0, -87.1), (10.4, -86.2), *[(ME(z)-.32, z) for z in (-82.6, -78, -73, -68, -63.4)], (11.8, -61.0), (9.6, -60.2), (9.6, -20.0), (8.0, -18.0), (3.4, -17.0)]


def houses(out):
    A = P('Shelter_Deck'); out.append(A); A.crease = 26
    for h in (HF, HA):
        o = both(h); A.prism(o, lambda x, z: on(x, z)-.06, sd-.06, 'grey', bottom=False, top=False); footband(A, o, on); g = both(grown(h, .1)); deck_plate(A, g, sd, .1, 'wood')
    fit(A, HF, on, sd-.1, [(0, .3, 'd'), (0, .7, 'g'), (1, .5, 's'), (2, .14, 's'), (2, .38, 'd'), (2, .62, 's'), (2, .86, 'g'), (4, .2, 's'), (4, .5, 'd'), (4, .8, 's'), (6, .3, 's'), (6, .7, 's'), (7, .5, 's')])
    fit(A, HA, on, sd-.1, [(1, .05, 's'), (1, .15, 'd'), (1, .26, 's'), (1, .4, 'g'), (1, .54, 's'), (1, .68, 'd'), (1, .8, 's'), (1, .93, 's'), (7, .5, 's'), *[(i, u, k) for i, k3 in ((9, 'sgs'), (10, 'sds'), (11, 'sgs'), (12, 'sds')) for u, k in zip((.2, .5, .8), k3)],
        (14, .5, 'd'), (15, .03, 's'), (15, .1, 'g'), (15, .17, 's'), (15, .24, 'd'), (15, .31, 's'), (15, .38, 's'), (15, .45, 'g'), (15, .52, 's'), (15, .59, 'd'), (15, .66, 's'), (15, .73, 's'), (15, .8, 'g'), (15, .87, 'd'), (15, .95, 's'), (17, .3, 's'), (17, .7, 'g')])
    A.door(-1.6, on(0, -17)+.12, -17.0, 'z+', .7, 1.6); A.port(1.4, on(0, -17)+1.65, -17.0, 'z+', .17); [A.port(x, on(0, -114)+1.6, -114.2, 'z-', .17) for x in (-2.6, 2.6)]; A.door(0, on(0, -114)+.12, -114.2, 'z-', .7, 1.6)
    # the screens round her 4.7-inch: her shelter deck's edge carried up breast high, rafts hung outside it
    S1 = [(5.6, -27.2), (6.9, -25.2), (8.5, -25.0), (9.98, -28.7), (9.98, -33.0), (8.4, -34.2)]; S2 = [(6.4, -48.9), (7.6, -49.4), (9.98, -47.7), (9.98, -43.4), (8.6, -41.4)]
    for sg in (1, -1):
        for S_, dz, c in ((S1, 6.6, 2), (S2, -.6, 1)):
            q = [(x, z+dz) for x, z in S_]; shield(A, [(sg*x, z) for x, z in q], sd-.02, sd+1.15, every=1.1)
            e = q[c:]; o = [(sg*x, z) for x, z in e]+[(sg*8.0, e[-1][1]), (sg*8.0, e[0][1])]; A.prism(o, sd-.2, sd-.004, 'grey')          # the sponsons that carry them out past her deck's edge
        for z in (-23.2, -25.35, -45.1, -47.25): raft_wall(A, T(sg*10.0, sd+.3, z) @ RY(sg*pi/2), 1.35, 2.05, False)
        for x, z, _, a in FO[:2]: A.lathe([(1.35, -.02), (1.35, .05), (0, .05)], sg*x, sd, z, 'y', 48, 'grey')
        for x, z in ((8.4, -30.6), (8.4, -34.6), (8.4, -38.6), (11.4, -68.4), (11.2, -73.4), (4.4, -101.6)): A.lathe([(.55, -.02), (.55, .03), (0, .03)], sg*x, sd, z, 'y', 24, 'grey')
        run = lambda q: rails(A, [(sg*x, z) for x, z in q], sd, closed=False, every=1.5)
        run([(9.55, z) for z in (-29.0, -33, -37, -41.0)]); run([(9.55, z) for z in (-50.4, -54, -57.4, -60.1)]+[(11.7, -60.9), *[(ME(z)-.36, z) for z in (-63.4, -68, -73, -78, -82.6)], (10.3, -86.1), (8.0, -87.0), (5.5, -87.4), (3.8, -89.4), (3.2, -92.7), (3.5, -96.6), (5.4, -99.4), (5.4, -105.6)])
        run([(3.4, -17.1), (5.8, -17.6)]); run([(3.1, 12.7), (5.4, 12.8)]); run([(9.9, 21.9), (9.9, 26.5), (8.5, 28.3), (4.6, 29.3), (3.4, 30.0)])
        for x, z, a in ((6.1, -20.0, sg*pi/2), (5.6, -28.6, 0), (5.7, -43.0, 0), (5.7, -49.6, 0), (9.0, -52.0, sg*pi/2), (9.0, -56.4, sg*pi/2), (10.6, -64.6, 0), (9.6, -79.0, sg*pi/2), (4.7, -103.8, sg*pi/2), (4.7, -106.0, sg*pi/2), (9.6, 13.9+7.2, 0)): ready_box(A, sg*x, sd, z, 1.0, .85, .5, a)
        for x, z in ((7.2, -35.0+7.2), (7.2, -40.6), (6.6, -53.6), (8.2, -58.6), (9.6, -76.0), (2.2, -99.6), (4.0, 13.2)): mushroom(A, sg*x, sd, z, .26, .75)
        A.stairs((sg*10.2, on(10, -38), -34.6), (sg*10.2, sd, -37.6), .7) if False else None
        A.rungs(sg*9.6, on(9, -40)+.3, sd-.1, -40.4, X_(sg), .42, .33, .12); A.rungs(sg*9.6, on(9, -57)+.3, sd-.1, -57.6, X_(sg), .42, .33, .12); A.stairs((sg*7.2, on(7, -101), -103.2), (sg*5.75, sd, -103.2+.0), .7) if False else None
        # her uptakes' casing on it, louvres along its sides, vents and skylights on its roof
    C = P('Uptakes'); out.append(C); C.crease = 26; cs = [(3.6, -42.3), (4.7, -41.2), (4.7, -19.6), (3.2, -17.5)]; o = both(cs); C.prism(o, sd-.02, 11.2, 'grey', bottom=False, top=False); deck_plate(C, both(grown(cs, .08)), 11.24, .09, 'deck'); footband(C, o, sd)
    fit(C, cs, sd, 11.15, [(0, .5, 's'), (1, .04, 'd'), (1, .13, 'g'), (1, .22, 'g'), (1, .33, 's'), (1, .42, 'd'), (1, .55, 'g'), (1, .64, 'g'), (1, .75, 's'), (1, .85, 'g'), (1, .95, 'd'), (2, .5, 's')])
    for sg in (1, -1):
        for z in (-19.4, -22.6, -31.6, -34.8, -38.0): mushroom(C, sg*3.9, 11.24, z, .3, .7)
        rails(C, [(sg*x, z) for x, z in ((3.5, -42.2), (4.6, -41.1), (4.6, -31.6))], 11.24, closed=False, every=1.5); rails(C, [(sg*x, z) for x, z in ((4.6, -24.6), (4.6, -19.7), (3.1, -17.6), (.2, -17.6))], 11.24, closed=False, every=1.5)
        C.rungs(sg*4.7, sd+.2, 11.2, -31.0, X_(sg), .42, .33, .12)
    # the second house round her tower's foot, the conning tower's platform over it
    G = [(4.4, 12.6), (5.4, 13.5), (5.4, 20.6), (3.1, 22.6), (2.75, 28.4), (1.4, 30.0)]; o = both(G); A.prism(o, sd-.02, ct-.06, 'grey', bottom=False, top=False); footband(A, o, sd); PL = [(4.8, 12.35), (6.0, 13.4), (6.0, 20.9), (3.35, 23.0), (3.05, 28.8), (1.6, 30.45)]; deck_plate(A, both(PL), ct, .1)
    fit(A, G, sd, ct-.08, [(0, .5, 's'), (1, .12, 's'), (1, .32, 'd'), (1, .54, 'g'), (1, .78, 's'), (3, .3, 's'), (3, .7, 's')]); knees(A, [(5.4, 13.6), (5.4, 20.4)], ct-.1, .56, .5, 1.3)
    for q in (1, -1): shield(A, [(q*x, z) for x, z in PL], ct-.35, ct+1.12, every=1.1)
    shield(A, [(-1.6, 30.45), (1.6, 30.45)], ct-.35, ct+1.12, every=1.1); A.port(0, sd+1.3, 30.0, 'z+', .17)
    for q in (1, -1): A.stairs((q*6.7, sd, 14.6-.6), (q*6.35, ct, 14.6+2.0), .6) if False else A.rungs(q*5.4, sd+.2, ct-.1, 19.4, X_(q), .42, .33, .12)


# ---- the tubs of her pom-poms ----------------------------------------------------------------------------------------------------------------
def tubs(out):
    B = P('Pom_Pom_Tubs'); out.append(B); B.crease = 28
    for sg in (1, -1):
        # between her funnels: a round tub flared up from its trunk, its screen, its lockers
        x, z, v, _ = PM[0]; x *= sg; B.lathe([(1.25, sd-.02), (1.25, 11.3), (2.72, v-.35), (2.78, v-.2), (2.78, v), (0, v)], x, 0, z, 'y', 56, 'grey'); B.lathe([(2.7, v+.006), (0, v+.006)], x, 0, z, 'y', 48, 'deck'); shield(B, ring_of(x, z, 2.78, 0, 2*pi, 48)[:-1], v-.02, v+1.1, closed=True, every=1.1)
        for i in range(12): a = 2*pi*i/12; B.beam((x+1.28*math.cos(a), 11.35, z+1.28*math.sin(a)), (x+2.72*math.cos(a), v-.36, z+2.72*math.sin(a)), .05, .08, 'grey')
        # abreast her tower, and at the after end of her shelter deck: low tubs on the deck
        for x, z, v, _ in (PM[1], PM[3]):
            r = 2.42 if z > 0 else 2.55; B.lathe([(r, sd-.02), (r, v-.02), (r-.04, v), (0, v)], sg*x, 0, z, 'y', 52, 'grey'); shield(B, ring_of(sg*x, z, r, 0, 2*pi, 44)[:-1], v-.02, v+1.05, closed=True, every=1.1)
    B.beam((0, 13.1, -28.1), (0, 13.1, -28.1+.01), .01, .01, 'grey') if False else None
    # abaft her boats: one broad platform for two, its screen drawn round it, standing out over the house on knees
    v = PM[2][2]; dz = -1.0; mz = -75.4+dz; hf = [(x, z+dz) for x, z in ((3.0, -79.2), (6.0, -78.9), (7.2, -77.6), (7.3, -73.8), (6.4, -72.0), (3.4, -71.3))]; pl = hf+[(-x, z) for x, z in hf[::-1]]; deck_plate(B, pl, v, .12)
    B.loft([[(x*.80, sd-.02, mz+(z-mz)*.82) for x, z in pl], [(x*.84, 10.1, mz+(z-mz)*.86) for x, z in pl], [(x, v-.12, z) for x, z in pl]], 'grey', caps=False); footband(B, [(x*.80, mz+(z-mz)*.82) for x, z in pl], sd); shield(B, pl, v-.02, v+1.12, closed=True, every=1.1)
    for sg in (1, -1):
        for x, z in ((1.0, -78.3+dz), (1.0, -72.4+dz)): ready_box(B, sg*x, v, z, 1.1, .85, .5, 0)


# ---- her boats, on her shelter deck abaft her mainmast -------------------------------------------------------------------------------------------
def boats(out):
    B = P('Boats'); out.append(B); D = sd
    for x, z, l, b, h, kind in ((5.75, -64.3, 14.2, 3.1, 1.75, 'cabin'), (-5.75, -64.3, 14.2, 3.1, 1.75, 'cabin'), (2.1, -64.6, 12.6, 2.9, 1.5, 'open'), (-2.1, -64.6, 12.6, 2.9, 1.5, 'open')):
        launch(B, x, D+.6, z, l, b, h, 0, cover=False, cabin=kind == 'cabin')
        for e in (-.32, 0, .32): B.box(b*.86, .22, .26, x, D+.11, z+l*e, .02, 'wood'); [B.beam((x+s*b*.42, D+.05, z+l*e), (x+s*b*.47, D+1.0, z+l*e), .14, .14, 'wood') for s in (1, -1)]
    B.lathe([(.2, 0), (.2, 1.5), (.24, 1.55), (.24, 1.62), (.17, 1.62), (.17, 1.2)], 5.75, D+2.2, -62.7, 'y', 16, 'grey')          # a steam pinnace's funnel, hinged
    # her cutters turned in on her deck at their davits, abreast her mainmast and her boat deck
    for s, z, cov in ((1, -50.6, False), (-1, -50.6, True)):
        v = on(12, z)+.55; x = 12.6; B.whaleboat(s*x, v, z, 8.4, 2.4, 1.1, cover=cov, gripes=(-2.4, 2.4)); [B.box(1.9, .42, .24, s*x, v-.32, z+e, .02, 'wood') for e in (-2.4, 2.4)]
        for e in (-3.3, 3.3): a = s*(ME(z+e)-.6); d = on(14, z+e); B.lathe([(.26, 0), (.26, .1), (.16, .3), (.15, .9), (0, .9)], a, d, z+e, 'y', 14, 'grey'); B.tube([(a, d+.2, z+e), (a, d+2.6, z+e), (a-s*.14, d+3.2, z+e), (a-s*.6, d+3.6, z+e), (a-s*2.1, d+3.75, z+e)], .1, 10, 'grey'); B.cube(.14, .26, .14, a-s*2.1, d+3.6, z+e, 'dark'); B.rod((a-s*2.1, d+3.5, z+e), (s*x, v+1.0, z+e*.92), .02, 5, 'rail')


# ---- her conning tower ---------------------------------------------------------------------------------------------
def conning(out):
    C = Q_('Conning_Tower', DT, DY); out.append(C); C.crease = 28; z = -14.1; o = lambda k: [(2.15*k*math.cos(t), z+2.95*k*math.sin(t)) for t in [2*pi*i/48 for i in range(48)]]
    C.loft([[(x, v, zz) for x, zz in o(k)] for v, k in ((CT-.02, 1.0), (14.55, 1.0), (14.72, .97), (NV-.05, .97))], 'grey', caps=False); C.prism(o(.97), NV-.06, NV, 'grey', bottom=False); C.tube([(x, 14.6, zz) for x, zz in o(1.004)], .04, 5, 'grey', closed=True); footband(C, o(1), CT)
    for t in (.4, .9, 1.57, 2.24, 2.74, -.5, -2.6):                       # the sighting slits, the plates' joints, bolts along the lid
        x, zz = 2.15*math.cos(t), z+2.95*math.sin(t); n = math.atan2(math.cos(t)/2.15, math.sin(t)/2.95); C.push(T(x, 14.1, zz) @ RY(n)); C.box(.86, .24, .1, 0, 0, .0, .03, 'grey'); C.cube(.66, .09, .04, 0, 0, .05, 'black'); C.pop()
    for t in (0, .65, 1.25, 1.9, 2.5, pi): x, zz = 2.155*math.cos(t), z+2.955*math.sin(t); C.beam((x, CT+.05, zz), (x, 13.7, zz), .12, .03, 'grey')
    [C.bolt(2.0*math.cos(t), NV, z+2.78*math.sin(t), .035, ax='y', mat='grey') for t in [2*pi*(i+.5)/40 for i in range(40)]]; C.door(0, CT+.1, z-2.93, 'z-', .66, 1.6); C.rungs(1.0, CT+1.9, NV, z-2.7, 'z-', .4, .3, .1)
    # the revolving hood on it, and the tub for an Oerlikon that was put over that
    C.lathe([(1.72, NV-.02), (1.72, NV+.22), (1.6, NV+.3), (1.6, NV+.95), (1.52, NV+1.25), (1.2, NV+1.8), (.92, NV+2.12), (.8, NV+2.2), (.8, 17.55), (1.5, 17.85), (1.52, 18.1), (0, 18.1)], 0, 0, -14.3, 'y', 48, 'grey'); [C.bolt(1.66*math.cos(t), NV+.22, -14.3+1.66*math.sin(t), .03, ax='y', mat='grey') for t in [2*pi*i/24 for i in range(24)]]
    for t in (.9, pi/2, 2.24): C.push(T(1.59*math.cos(t), NV+.72, -14.3+1.59*math.sin(t)) @ RY(pi/2-t)); C.box(.7, .3, .1, 0, 0, 0, .03, 'grey'); C.cube(.52, .13, .03, 0, 0, .055, 'black'); C.pop()
    C.cyl(.17, 3.9, 0, NV+1.05, -14.3, 'x', 18, .02, 'grey'); [C.box(.3, .3, .12, q*1.75, NV+1.05, -14.1, .03, 'grey') for q in (1, -1)]
    C.lathe([(1.5, 18.1), (1.5, 19.05)], 0, 0, -14.3, 'y', 40, 'grey'); C.lathe([(1.46, 19.05), (1.46, 18.1)], 0, 0, -14.3, 'y', 40, 'grey'); C.ring(1.48, .035, 0, 19.06, -14.3, 'y', 40, 6, 'grey'); C.rungs(0, 16.0, 19.0, -15.82, 'z-', .4, .3, .1)
    for q in (1, -1): target_post(C, q*2.7, CT, -13.2, q*1.0); lookout(C, q*1.7, CT, -10.7, q*.3); ready_box(C, q*3.1, CT, -16.4+.0, .8, .8, .42, 0) if False else None


# ---- her tower -----------------------------------------------------------------------------------------------------
TW = [(2.7, -27.7), (3.9, -25.4), (3.9, -20.9), (2.05, -17.4)]          # aft to forward: her flat face, her slanting shoulders, her sides, her back drawn in


def tower(out):
    B = Q_('Tower', DT, DY); out.append(B); B.crease = 24; o = both(TW); B.prism(o, CT-.02, DP-.05, 'grey', bottom=False, top=False); footband(B, o, CT)
    lv = [(CT, NV), (NV, PJ), (PJ, CB), (CB, AB), (AB, DP)]; [B.tube([(x*1.003, v, z) for x, z in grown_loop(.01)], .032, 4, 'grey', closed=True) for v in (NV, PJ)]
    fit(B, TW, CT, NV-.05, [(0, .5, 'd'), (1, .12, 's'), (1, .32, 'd'), (1, .52, 's'), (1, .7, 'g'), (1, .88, 's'), (2, .3, 's'), (2, .7, 's')]); fit(B, TW, NV, PJ-.05, [(0, .4, 's'), (1, .14, 's'), (1, .34, 's'), (1, .56, 'g'), (1, .78, 's'), (2, .3, 's'), (2, .7, 's')]); fit(B, TW, PJ, CB-.3, [(0, .5, 's'), (1, .1, 's'), (1, .3, 'd'), (1, .5, 's'), (1, .68, 'g'), (1, .86, 's'), (2, .5, 's')])
    fit(B, TW, CB, AB-.05, [(0, .5, 'p'), (1, .14, 'p'), (1, .34, 'd'), (1, .56, 'p')]); fit(B, TW, AB, DP-.05, [(0, .5, 'p'), (1, .2, 'p'), (1, .4, 'd')])
    for v in (NV+1.62, PJ+1.62): [B.port(x, v, -17.4, 'z+', .17) for x in (-1.1, 1.1)]
    B.rungs(0, CT+.3, CB-.2, -17.4, 'z+', .42, .33, .12)
    # her tower's back: doors on to each deck, scuttles, a ladder up it, the pipes of her heads and her galley
    for v in (CT, NV, PJ, CB, AB): [B.port(x, v+1.62, -27.7, 'z-', .16) for x in (-1.9, .2, 1.9)]; B.door(-.85, v+.14, -27.7, 'z-', .66, 1.6); B.tube([(x, v+.02, -27.71) for x in (-2.7, 2.7)], .03, 4, 'grey')
    B.rungs(1.05, CT+.3, DP-.2, -27.7, 'z-', .42, .33, .12); [B.tube([(x, CT+.05, -27.8), (x, h, -27.8)], r_, 10, 'grey') for x, h, r_ in ((2.4, DP-.2, .09), (-2.3, CB-.4, .11), (-2.0, PJ-.2, .07))]; [B.box(.5, .7, .24, x, v+1.2, -27.82, .03, 'grey') for x, v in ((-1.55, NV), (1.6, PJ), (-1.6, CB))]
    for sg in (1, -1): B.rungs(sg*3.9, CT+.3, PJ-.2, -23.4, X_(sg), .42, .33, .12); raft_wall(B, wall_at(B, 13.95, TW, 1, .22, sg) @ T(0, 0, .02), 1.3, 2.3, False) if False else None
    # the projectors' gallery round her after half, its wings on struts, a cabin abaft each; an Oerlikon on either wing
    G1 = [(2.8, -28.9), (5.6, -28.3), (6.6, -27.1), (6.6, -25.6), (5.2, -24.4), (5.2, -21.4), (4.2, -19.6)]; slab(B, G1, PJ)
    for q in (1, -1):
        shield(B, [(q*x, z) for x, z in G1], PJ-.3, PJ+1.12, every=1.1); B.lathe([(.55, -.02), (.55, .03), (0, .03)], q*5.2, PJ, -26.6, 'y', 24, 'grey')
        for z, x in ((-27.7, 5.9), (-26.2, 6.4), (-24.0, 5.1), (-22.0, 5.1)): z0 = max(-27.1, z); xi = 3.9 if z > -25.4 else lerp(2.7, 3.9, (z0+27.7)/2.3); B.push(T(0, PJ-.1, z)); B.side([(0, 0), (0, 0), (0, 0)], .01, 0) if False else None; B.pop(); B.add([(q*(xi-.1), PJ-.1, z), (q*x, PJ-.1, z), (q*x, PJ-.28, z), (q*(xi-.1), PJ-1.9, z), (q*(xi-.1), PJ-.1, z+.06), (q*x, PJ-.1, z+.06), (q*x, PJ-.28, z+.06), (q*(xi-.1), PJ-1.9, z+.06)], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], 'grey')
        lamp18(B, q*4.6, PJ, -23.4, q*1.4); lamp18(B, q*4.55, PJ, -21.8, q*1.1); flagbag(B, q*3.6, PJ, -31.7, 1.4) if False else None; target_post(B, q*4.6, PJ, -25.0, q*1.6)
    # the captain's bridge: an open gallery each side, and forward the closed bridge with its long row of windows
    W2 = [(3.0, -28.5), (4.9, -26.4), (5.3, -24.8), (5.3, -21.4), (3.0, -16.9), (2.2, -16.6)]; bridge_deck(B, CB, W2, -20.4, [(4.05, -21.2), (2.5, -16.62)], AB)
    W3 = [(3.0, -28.5), (4.9, -26.4), (5.2, -24.8), (5.2, -21.0), (2.85, -16.7), (2.1, -16.4)]; bridge_deck(B, AB, W3, -20.0, [(4.0, -20.9), (2.4, -16.42)], DP)
    # on the director platform's edge: the tactical rangefinder, yards for signals
    for q in (1, -1): B.beam((q*3.2, DP-.35, -18.6), (q*8.6, DP+.1, -19.6), .1, .12, 'grey'); B.rod((q*3.6, DP+1.0, -20.0), (q*8.4, DP+.14, -19.56), .025, 5, 'grey'); [B.rod((q*x, DP-.35+.083*(x-3.2), -18.6-.185*(x-3.2)), (q*x, DP-.7+.083*(x-3.2), -18.6-.185*(x-3.2)), .02, 4, 'dark') for x in (5.6, 6.6, 7.6, 8.4)]


def grown_loop(d): return both(grown(TW, d))


def bridge_deck(B, y, half, zf, nose, roof):
    """One of her two bridges: its deck out round the tower, screens, and the closed part before it, glazed all round, its lid the next deck up."""
    slab(B, half, y); k = [i for i, (x, z) in enumerate(half) if z <= -21.0]; gal = [half[i] for i in k]
    for q in (1, -1): shield(B, [(q*x, z) for x, z in gal], y-.32, y+1.12, every=1.1)
    knees(B, [(3.9, -25.4), (3.9, -21.2)], y-.1, half[2][0]-3.95, 1.6, .9)
    o = both([(3.6, nose[0][1]), *nose]); B.prism(o, y-.35, roof-.06, 'grey', bottom=False, top=False); B.tube([(x*1.004, y-.34, z) for x, z in o], .04, 5, 'grey'); [B.tube([(x*1.004, v, z) for x, z in o], .03, 4, 'grey') for v in (y+.98, y+1.9)]
    b = [(3.9, -21.2), nose[0], nose[1]]; panes(B, b, y+1.44, ((1, 5),), .74, .72); n = 5; w = nose[1][0]; front(B, nose[1][1], y+1.44, [lerp(-w+.5, w-.5, i/(n-1)) for i in range(n)], .74, .72)
    lid = [(x+(.3 if x > 0 else -.3), z+(.35 if z > -19 else 0)) for x, z in o]; B.prism(lid, roof-.2, roof-.1, 'grey')
    for q in (1, -1):
        B.door(q*4.2, y+.1, nose[0][1]-.0, 'z-', .5, 1.6) if False else None
        for z, a in ((-23.4, 1.5), (-24.9, 1.7)): target_post(B, q*4.7, y, z, q*a)
        lookout(B, q*4.3, y, -26.3, q*1.9); voicepipes(B, q*4.06, y, -24.0, q*pi/2, 3); phone(B, q*3.92, y+1.3, -22.2, q*pi/2); speaker(B, q*3.92, y+1.95, -25.2, q*pi/2)


# ---- her directors and the mast behind them ------------------------------------------------------------------------
def tops(out):
    B = Q_('Directors', DT, DY); out.append(B); B.crease = 28
    # the platform they stand on: broad wings, narrow before; its screen
    W = [(2.4, -29.2), (5.6, -27.6), (6.7, -26.4), (6.7, -23.6), (5.0, -21.6), (2.9, -18.6), (1.6, -18.0)]; slab(B, W, DP, th=.14); knees(B, [(3.9, -25.4), (3.9, -21.2)], DP-.14, 2.3, 1.6, 1.3)
    for q in (1, -1): shield(B, [(q*x, z) for x, z in W], DP-.4, DP+1.08, every=1.1)
    shield(B, [(-1.6, -18.0), (1.6, -18.0)], DP-.4, DP+1.08, every=1.1)
    # the main director tower on its armoured drum, the radar over it
    z = -22.9; B.lathe([(1.95, DP), (1.95, 27.3), (1.66, 27.45), (1.62, 27.95), (0, 27.95)], 0, 0, z, 'y', 52, 'grey'); B.lathe([(2.05, DP), (2.05, DP+.24), (1.95, DP+.26)], 0, 0, z, 'y', 48, 'dark'); [B.bolt(1.8*math.cos(t), 27.36, z+1.8*math.sin(t), .03, ax='y', mat='grey') for t in [2*pi*i/26 for i in range(26)]]
    for a in (.7, 2.4, -.7, -2.4): B.push(T(0, 0, z) @ RY(a)); B.port(0, 26.75, 1.95, 'z+', .13); B.pop()
    dct(B, 28.3, z)
    # her two secondary directors, one on either wing
    for q in (1, -1):
        with B.at(T(q*4.35, DP, -25.1)):
            B.lathe([(1.42, 0), (1.42, .9), (1.5, .95), (1.5, 1.1), (1.38, 1.15), (1.38, 2.55), (1.26, 2.78), (0, 2.84)], ax='y', seg=44, mat='grey'); B.ring(1.4, .02, 0, 1.75, 0, 'y', 44, 4, 'grey'); B.bolts(24, 1.46, 0, 1.1, 0, r=.02)
            for e in (-.5, .5): B.push(T(e, 2.0, math.sqrt(1.38**2-.25))); B.box(.4, .28, .12, 0, 0, 0, .03, 'grey'); B.cube(.28, .14, .02, 0, 0, .065, 'black'); B.box(.46, .035, .16, 0, .18, .04, .01, 'grey'); B.pop()
            B.box(.7, .3, .7, 0, 2.95, -.2, .05, 'grey'); B.box(.5, .1, .03, 0, 2.99, .16, .01, 'glass'); B.cyl(.12, 3.1, 0, 2.4, -.35, 'x', 14, .015, 'grey'); B.push(RY(q*pi/2)); B.rungs(0, .3, 2.7, 1.42, 'z+', .38, .3, .1); B.pop(); B.push(RY(pi)); B.door(0, .1, 1.36, 'z+', .6, 1.45) if False else None; B.pop()
    # the trunk that carries her air defence top, flared under it; the radar office abaft
    t = lambda k, a: [(1.02*k*math.cos(u), -25.95+a*k*math.sin(u)) for u in [2*pi*i/32 for i in range(32)]]; B.loft([[(x, v, zz) for x, zz in t(k, 1.15)] for v, k in ((DP-.02, 1.0), (31.4, 1.0), (31.8, 1.03))], 'grey', caps=False); [B.tube([(x, v, zz) for x, zz in t(1.01, 1.15)], .025, 4, 'grey', closed=True) for v in (28.0, 30.0)]
    TP = [(1.2, -30.35), (2.3, -29.55), (2.9, -27.55), (2.9, -25.15), (2.2, -23.75), (1.0, -23.15)]; lo = [(x*.42, -25.95+(zz+25.95)*.42) for x, zz in both(TP)]; B.loft([[(x, 31.5, zz) for x, zz in lo], [(x, AA-.1, zz) for x, zz in both(TP)]], 'grey', caps=False); slab(B, TP, AA)
    shield(B, both(TP), AA-.02, AA+1.2, closed=True, every=1.05); [B.lathe([(.24, 0), (.24, .04), (0, .04)], 0, 0, 0, 'z', 18, 'black', r=T(q*1.75, 32.35, zz) @ RY(q*pi/2) @ RX(.85)) for q in (1, -1) for zz in (-28.15, -26.95, -25.55, -24.55)]
    hacs4(B, 0, AA, -25.65); lookout(B, 1.9, AA, -28.35, 1.9); lookout(B, -1.9, AA, -28.35, -1.9); target_post(B, 0, AA, -29.35, pi)
    h = [(1.5, -28.95), (1.5, -27.2)]; o = both(h); B.prism(o, DP-.02, 30.2, 'grey', bottom=False); B.tube([(x, 30.2, zz) for x, zz in o], .035, 5, 'grey', closed=True); footband(B, o, DP); fit(B, h, DP, 28.1, [(0, .3, 'p'), (0, .7, 'g')]); fit(B, h, 28.15, 30.1, [(0, .5, 'p')]); B.door(0, DP+.12, -28.95, 'z-', .62, 1.55); B.box(1.5, .7, 1.1, 0, 30.55, -28.1, .05, 'grey')
    ladder(B, lambda v: (0, -25.95), 30.4, AA-.1, 1.16, -1); [B.rungs(q*1.03, DP+.3, AA-1.6, -25.95, X_(q), .38, .32, .1) for q in (1,)]
    # her fore topmast, a pole up abaft the top
    zt = -30.6; r = table([(DP-2, .2), (36, .16), (42.8, .11), (49.4, .05)]); pole(B, (0, CB-1.0, zt), (0, 49.4, zt), r); [B.box(.6, .3, 2.7, 0, v, zt+1.3, .05, 'grey') for v in (CB-.5, DP-.3, 30.0, AA-.2)]; ladder(B, lambda v: (0, zt), AA+1.4, 42.0, .16, -1)
    yard_on(B, 37.4, zt-.2, 4.0, .07); yard_on(B, 41.4, zt-.2, 3.0, .055); deck_plate(B, [(.6, zt-.9), (.6, zt+.7), (-.6, zt+.7), (-.6, zt-.9)], 42.8, .07); lines_on(B, [(.55, zt-.85), (.55, zt+.65), (-.55, zt+.65), (-.55, zt-.85), (.55, zt-.85)], 42.8, h=.9, every=.9); B.lathe([(.28, 0), (.32, .3), (.28, .65), (0, .72)], 0, 42.85, zt+.42, 'y', 18, 'dark')
    aerial(B, zt)


# ---- her funnels ---------------------------------------------------------------------------------------------------
FZ, FT1 = -46.3, 25.9          # where the Rodney's stands, whose make they are, and how high these two reach on that ship's levels


def funnel_(out, name, zf, l, back):
    B = Q_(name, zf-FZ, DY); out.append(B); B.crease = 30; w = 2.2; O = lambda d, v: [(x, v, zz) for x, zz in capsule(w+d, l+d, FZ)]; n = len(O(0, 0))
    yc = 13.6; B.loft([O(.45, SD-.02), O(.45, yc), O(.04, yc+.5)], 'grey', caps=False); footband(B, [(x, zz) for x, _, zz in O(.45, 0)], SD); B.tube(O(.46, yc), .035, 5, 'grey', closed=True)
    B.loft([O(0, yc+.3), O(0, FT1-.55), O(.12, FT1-.48), O(.12, FT1-.24), O(.22, FT1-.18), O(.22, FT1), O(-.12, FT1), O(-.14, FT1-2.6)], 'grey', caps=False); c = O(-.13, FT1-2.5); B.add(c, [tuple(range(n))[::-1]], 'black'); B.add(c, [tuple(range(n))], 'black'); B.tube(O(.23, FT1-.08), .05, 6, 'dark', closed=True)
    for v in (15.6, 18.2, 21.8): B.tube(O(.02, v), 1, mat='grey', closed=True, sq=(.16, .07))
    for i in range(0, n, 5): q = O(.006, 0)[i]; B.beam((q[0], yc+.5, q[2]), (q[0], FT1-.6, q[2]), .08, .02, 'grey')
    B.tube(O(.16, FT1-1.5), .02, 5, 'rail', closed=True); [B.rod(O(0, FT1-1.5)[i], O(.16, FT1-1.5)[i], .015, 4, 'rail') for i in range(0, n, 4)]
    for e in (-.96, -.6, -.2, .2, .6, .96):                                       # its cage
        h = .9*math.sqrt(max(0, 1-(e*.97)**2)); ww = math.sqrt(max(.05, w*w-max(0, abs(e*l)-(l-w))**2)); B.tube([(ww*math.cos(t), FT1+h*math.sin(t), FZ+e*l) for t in [pi*j/10 for j in range(11)]], .035, 5, 'dark')
    for x in (-1.2, 0, 1.2): B.tube([(x, FT1+.9*math.sqrt(max(0, 1-(e*.97)**2))*math.sqrt(max(0, 1-(x/w)**2)), FZ+e*l) for e in [lerp(-1, 1, i/16) for i in range(17)]], .03, 5, 'dark')
    for s in (1, -1):
        B.port(s*w, 22.8, FZ-.3, X_(s), .24); B.rungs(s*w, yc+.6, FT1-.5, FZ+1.1, X_(s), .42, .34, .13)
        for x, zz, h in ((s*1.35, FZ+l+.0, 23.2), (s*2.35, FZ-1.6, 21.6), (s*2.35, FZ+.2, 22.4)): B.tube([(x, SD+.3, zz), (x, h, zz), (x+s*.05, h+.5, zz)], .13, 12, 'grey'); B.lathe([(.13, 0), (.2, .16), (.2, .4), (.14, .42)], x+s*.05, h+.45, zz, 'y', 14, 'grey')
    if back: B.push(T(0, 0, 3.3-l)); lamp_stage(B); B.pop(); return
    o = [(1.3, -43.1), (1.3, -41.9), (-1.3, -41.9), (-1.3, -43.1)]; deck_plate(B, o, 21.4, .08); rails(B, [(1.25, -43.0), (1.25, -41.95), (-1.25, -41.95), (-1.25, -43.0)], 21.4, closed=False, every=1.0); [B.rod((s*1.1, 21.35, -42.0), (s*1.0, 20.2, -43.1), .04, 6, 'grey') for s in (1, -1)]; [B.lathe([(.07, 0), (.1, .3), (.24, .8), (.26, .84), (.2, .84), (.05, .3)], s*.6, 22.3, -42.9, 'z', 16, 'brass') for s in (1, -1)]


def lamp_stage(B):
    """The broad platform round the after funnel's back for two forty-four inch lamps, the trunks that hold it up."""
    v = 20.0; hf = [(0, -51.2), (2.4, -51.2), (4.5, -50.2), (4.7, -48.6), (3.9, -46.9), (2.2, -46.4)]; pl = hf+[(-x, z) for x, z in hf[1:][::-1]]; deck_plate(B, pl, v, .1); shield(B, pl[1:], v-.25, v+1.05, closed=False, every=1.1); shield(B, [(-2.4, -51.2), (2.4, -51.2)], v-.25, v+1.05, every=1.1)
    for s in (1, -1):
        for x, zz in hf[1:-1]: r = math.hypot(x, zz-FZ); B.push(T(0, v-.1, FZ) @ RY(math.atan2(s*x, zz-FZ))); B.side([(2.3, 0), (r, 0), (r, -.12), (2.4, -1.7)], .07, 0, mat='grey'); B.pop()
        B.box(1.5, 2.3, 1.6, s*2.2, 14.75, -49.7-.0, .06, 'grey') if False else None; B.prism(side([(1.2, -51.4), (2.6, -51.4), (2.6, -49.4), (1.2, -49.4)], s), SD-.02, 13.2, 'grey', bottom=False); [B.box(1.0, .6, .06, s*1.9, 11.2+.75*k, -51.42, .02, 'dark') for k in range(3)]
        ready_box(B, s*1.0, v, -50.6, .8, .8, .42, 0)
        B.prism(side([(1.3, -50.9), (2.4, -50.9), (2.4, -49.8), (1.3, -49.8)], s), 14.6, 16.6, 'grey'); [B.beam((s*x, 13.2, zz), (s*x, 14.6, zz), .09, .09, 'grey') for x in (1.36, 2.34) for zz in (-50.84, -49.86)]; [B.beam((s*1.36, 13.2, zz), (s*2.34, 14.6, zz), .06, .06, 'grey') for zz in (-50.84, -49.86)]; [B.beam((s*1.4, 14.9+.25*i, -50.94), (s*2.3, 14.9+.25*i, -50.94), .05, .04, 'dark') for i in range(6)]; [B.beam((s*x, 16.6, -50.3), (s*x, v-.1, -50.3), .08, .08, 'grey') for x in (1.5, 2.2)]


# ---- her mainmast: a tripod, her derrick on it ---------------------------------------------------------------------
MM, MS = -68.2, 30.6


def mainmast(out):
    M_ = P('Mainmast'); M_.push(T(0, DY, ZM) @ RY(pi) @ T(0, 0, -MM)); out.append(M_); M_.crease = 28; M_.tube([(0, SD, MM), (0, MS+1.2, MM)], .46, 28, 'grey'); M_.lathe([(.85, 0), (.85, .12), (.55, .26), (0, .26)], 0, SD, MM, 'y', 28, 'grey'); lg = lambda q, v: (q*lerp(2.5, .3, (v-SD)/(28.0-SD)), v, lerp(-73.0+1.2, -68.75, (v-SD)/(28.0-SD)))
    for q in (1, -1): M_.tube([lg(q, SD), lg(q, 28.0)], .33, 20, 'grey'); M_.lathe([(.62, 0), (.62, .1), (.4, .2), (0, .2)], lg(q, SD)[0], SD, lg(q, SD)[2], 'y', 22, 'grey')
    ladder(M_, lambda v: (0, MM), 15.0, MS-.2, .44, 1); starfish(M_, MM, MS, [(1.0, -73.0), (2.4, -71.4), (3.0, -68.6), (2.2, -66.6), (.9, -65.8)])
    # the hut at her foot: the derrick's winches, the office over it, vents
    h = [(1.3, -71.0), (1.3, -67.2)]; o = both(h); M_.prism(o, SD-.02, 14.3, 'grey', bottom=False); M_.tube([(x, 14.3, z) for x, z in o], .035, 5, 'grey', closed=True); footband(M_, o, SD); fit(M_, h, SD, 12.5, [(0, .3, 'd'), (0, .72, 'g')]); fit(M_, h, 12.5, 14.2, [(0, .3, 'p'), (0, .72, 'p')]); [mushroom(M_, q*.8, 14.3, -70.2, .24, .6) for q in (1, -1)]
    # abaft her struts the platform for two forty-four inch lamps; before the mast, higher, the one for two Oerlikons
    v = 19.4; hf = [(1.0, -69.6), (2.7, -70.2), (3.4, -71.6), (3.2, -73.2), (2.0, -74.1), (0, -74.3)]; pl = hf+[(-x, z) for x, z in hf[:-1][::-1]]; deck_plate(M_, pl, v, .1); shield(M_, hf[1:]+[(-x, z) for x, z in hf[1:-1][::-1]], v-.3, v+1.05, every=1.05)
    for q in (1, -1):
        for x, z in ((3.2, -71.8), (2.4, -73.7)): a = lg(q, 16.8); r = math.hypot(q*x-a[0], z-a[2]); M_.push(T(a[0], v-.1, a[2]) @ RY(math.atan2(q*x-a[0], z-a[2]))); M_.side([(-.3, 0), (r, 0), (r, -.12), (0, -2.4)], .07, 0, mat='grey'); M_.pop()
    v = 23.0; hf = [(.6, -68.7), (2.6, -68.3), (3.3, -67.2), (3.0, -65.8), (1.9, -65.0), (0, -64.8)][::-1]; pl = hf+[(-x, z) for x, z in hf[1:][::-1]]; deck_plate(M_, pl, v, .1); shield(M_, [(-x, z) for x, z in hf[1:][::-1]]+hf, v-.3, v+1.05, every=1.05); [M_.lathe([(.5, -.02), (.5, .03), (0, .03)], q*2.0, v, -66.6, 'y', 22, 'grey') for q in (1, -1)]
    for q in (1, -1, 0): r = 3.0 if q == 0 else 3.2; M_.push(T(0, v-.1, MM) @ RY(q*1.05)); M_.side([(.3, 0), (r, 0), (r, -.12), (.4, -2.0)], .07, 0, mat='grey'); M_.pop()
    pomdir(M_, 0, v, -65.9, 0) if False else None
    # her topmast and its yards
    zt = MM-3.3+.0; zt = -69.3; r = table([(MS-1.6, .2), (38, .14), (49.0, .05)]); pole(M_, (0, MS-2.0, zt), (0, 49.0, zt), r); [M_.box(.7, .36, 1.5, 0, v_, MM-.55, .05, 'grey') for v_ in (MS-1.6, MS+1.0)]; ladder(M_, lambda v_: (0, zt), MS+1.6, 42, .17, -1)
    yard_on(M_, MS-.4, MM+1.2, 6.9, .1); yard_on(M_, 37.0, zt-.2, 3.6, .06); yard_on(M_, 40.6, zt-.2, 2.8, .05); [M_.rod((q*4.0, MS-.4, MM+1.2), (q*.42, MS-2.6, MM), .035, 6, 'grey') for q in (1, -1)]; M_.lathe([(.55, 0), (.55, .2), (.75, .35), (.75, 1.7), (.6, 1.8), (0, 1.8)], 0, MS+.02, MM+1.35, 'y', 26, 'grey'); [M_.beam((.76*math.cos(a), MS+.4, MM+1.35+.76*math.sin(a)), (.76*math.cos(a), MS+1.7, MM+1.35+.76*math.sin(a)), .04, .03, 'dark') for a in [2*pi*i/14 for i in range(14)]]
    M_.beam((0, 33.0, zt), (0, 37.8, zt-4.4), .1, .1, 'grey'); aerial(M_, zt, 47.4); M_.lathe([(.1, 0), (.15, .1), (.1, .26), (0, .3)], 0, 49.0, zt, 'y', 14, 'dark')
    # her main derrick, topped down over her boats to her funnel's back, its purchases up to the mast
    a, b = Vector((0, 15.0, MM+.9)), Vector((0, 18.6, -51.9)); M_.cyl(.3, .8, 0, 14.95, MM+.7, 'y', 20, .03, 'grey'); M_.box(1.1, .3, .8, 0, 14.4, MM+.55, .04, 'grey'); u = (b-a).normalized(); L_ = (b-a).length; pts = [a+u*(L_*t) for t in (0, .04, .3, .5, .7, .96, 1)]; [M_.tube([p_, q_], rr, 18, 'grey') for p_, q_, rr in ((pts[0], pts[1], .2), (pts[1], pts[5], .25), (pts[5], pts[6], .18))]; [M_.tube([a+u*(L_*t-.12), a+u*(L_*t+.12)], .29, 18, 'grey') for t in (.05, .33, .67, .95)]
    for q in (1, -1): [M_.rod((q*.16, y, MM+.5), tuple(b+Vector((q*.12, .2, -e))), .016, 4, 'rail') for y, e in ((28.4, .2), (26.8, .4), (24.9, .9))]
    [M_.cyl(.22, .4, 0, y, MM+.62, 'x', 16, .02, 'dark') for y in (28.4, 26.8, 24.9)]; M_.rod(tuple(b), (0, 15.6, -51.9), .02, 5, 'rail'); M_.box(.3, .5, .24, 0, 15.4, -51.9, .04, 'dark'); M_.tube([(0, 15.15, -51.9), (.12, 15.0, -51.9), (0, 14.85, -51.9), (-.13, 14.98, -51.9)], .035, 6, 'dark')
    M_.pop()


# ---- her after director --------------------------------------------------------------------------------------------
def after(out):
    B = Q_('After_Superstructure', -14.6, DY); out.append(B); B.crease = 28; z = -80.9
    B.lathe([(1.75, SD-.02), (1.75, 13.6), (1.62, 13.65), (1.62, 14.0), (0, 14.0)], 0, 0, z, 'y', 48, 'grey'); B.lathe([(1.85, SD), (1.85, SD+.24), (1.75, SD+.26)], 0, 0, z, 'y', 44, 'dark'); B.ring(1.77, .024, 0, 12.2, z, 'y', 44, 4, 'grey'); dct(B, 14.3, z, -1)
    B.push(T(0, 0, z) @ RY(pi)); B.door(.5, SD+.15, 1.7, 'z+', .62, 1.55); B.pop(); [(B.push(T(0, 0, z) @ RY(a)), B.port(0, 12.0, 1.75, 'z+', .15), B.pop()) for a in (1.9, -1.9)]
    # the round post for the pom-poms' director, before it
    B.lathe([(.8, SD), (.8, 14.6), (1.3, 15.2), (1.36, 15.3), (1.36, 15.4), (0, 15.4)], 0, 0, -77.2, 'y', 36, 'grey'); shield(B, ring_of(0, -77.2, 1.34, 0, 2*pi, 28)[:-1], 15.35, 16.4, closed=True, every=1.1); pomdir(B, 0, 15.4, -77.2, pi)


# ---- her quarterdeck -------------------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    Q = P('Quarterdeck'); out.append(Q)
    for i, (x, z, y, _) in enumerate(SX):                                                       # the rings under her 6-inch turrets
        for sg in (1, -1):
            b = sd if i in (1, 2) else on(x, z); Q.lathe([(2.36, b-.2), (2.36, y-.22), (2.44, y-.2), (2.44, y-.14), (0, y-.14)], sg*x, 0, z, 'y', 60, 'grey'); Q.lathe([(2.42, b-.2), (2.42, b+.2), (2.36, b+.22)], sg*x, 0, z, 'y', 60, 'dark')
    # the screen round the 4.7-inch on her quarterdeck
    S_ = [(0, -124.4), (2.6, -124.4), (4.9, -123.8), (5.7, -122.2), (5.7, -119.4), (5.0, -117.8)]; q = S_[::-1]; pts = [(-x, zz) for x, zz in q]+S_[1:]
    Q.wall(pts, lambda x, zz: on(x, zz)-.05, lambda x, zz: on(x, zz)+1.15, .05); Q.tube([(x, on(x, zz)+1.15, zz) for x, zz in pts], .045, 6, 'grey'); [Q.beam((lerp(a[0], b[0], t), on(*a), lerp(a[1], b[1], t)), (lerp(a[0], b[0], t), on(*a)+1.1, lerp(a[1], b[1], t)), .06, .07, 'grey') for a, b in zip(pts, pts[1:]) for t in (.2, .6)]
    for sg in (1, -1):
        x = FO[2][0]; Q.lathe([(1.35, -.1), (1.35, .05), (0, .05)], sg*x, on(x, -121.6), -121.6, 'y', 48, 'grey')
        for x, z, a in ((1.0, -118.6, 0), (1.0, -123.4, 0), (12.6, -40.6, 0), (13.2, -57.6, 0), (8.6, -98.2, sg*.4), (6.6, -107.0, sg*pi/2)): ready_box(Q, sg*x, on(x, z), z, 1.1, .85, .5, a)
        for x, z, r, h in ((12.6, -24.4, .36, .85), (13.0, -36.4, .36, .85), (13.0, -44.4, .36, .8), (8.8, -89.6, .34, .7), (8.0, -100.6, .36, .85), (7.0, -112.6, .36, .85), (2.2, -115.6, .34, .8), (2.4, -127.2, .28, .75)): mushroom(Q, sg*x, on(x, z), z, r*.85, h)
        for x, z in ((11.8, -28.0), (7.8, -103.6), (3.8, -115.7)): hatch(Q, sg*x, on(x, z), z, 1.0, 1.5)
        x, z = sg*(ME(-110)-.7), -110.0; v = on(7, z); Q.lathe([(.2, 0), (.2, .08), (.12, .3), (.11, .9), (0, .9)], x, v, z, 'y', 14, 'grey'); Q.tube([(x, v+.2, z), (x, v+2.6, z), (x+sg*.2, v+3.1, z), (x+sg*.9, v+3.3, z), (x+sg*1.4, v+3.2, z)], .085, 9, 'grey')
        hosereel(Q, sg*12.4, on(12.4, -33.8), -33.8, sg*pi/2, .34, .5)
    capstan(Q, 0, -116.4, .8); a, b = -128.4, on(0, -128.4); e = .78; Q.tube([(e, b, a), (e, b+8.0, a-.5)], .065, 8, 'grey'); [Q.rod((x, b, a+z), (e, b+2.9, a-.2), .03, 5, 'grey') for x, z in ((.61, 1.3), (1.1, .6))]; Q.lathe([(.1, 0), (.14, .08), (0, .16)], e, b+8.0, a-.5, 'y', 12, 'grey')
    K_.gear(Q, [FR_(z) for z in (-126.4, -114, -98, -58, -34)], [FR_(z) for z in (-124.6, -106.6, -54.4)])
    zz = [lerp(-129.2, -20.0, i/70) for i in range(71)]
    for sg in (1, -1): rails(Q, [(sg*(ME(z)-.14), z) for z in zz], lambda x, z: MD(x, z)-.01, closed=False, every=1.8, holes=[(sg*ME(-96.4), -96.4, .9)])


# ---- her rigging -------------------------------------------------------------------------------------------------------------------------
def rigging(out):
    w = P('Rigging'); out.append(w); d = DY
    def span(A, B, sag=.5, r=.012, n=10):
        A, B = Vector(A), Vector(B); w.tube([A+(B-A)*(i/n)-Vector((0, 4*sag*(i/n)*(1-i/n), 0)) for i in range(n+1)], r, 4, 'rail')
        for t in (.06, .94): c = A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.26), (.05, -.2), (.03, -.1), (.05, 0), (.03, .1), (.05, .2), (0, .26)], ax='y', seg=7, mat='dark'); w.pop()
    f, m = -30.6+DT, ZM+1.1
    for q in (1, -1):
        for a, b in ((3.4, 3.2), (1.8, 1.7)): span((q*a, 37.45+d, f-.2), (q*b, 37.05+d, m+.2), 1.7)
        span((q*2.6, 41.45+d, f-.2), (q*2.4, 40.65+d, m+.2), 1.8)
        w.rod((q*.2, 41.0+d, f), (q*2.2, AA+.1+d, -29.5+DT), .014, 4, 'rail'); w.rod((q*.2, 39.0+d, m), (q*2.2, MS+.05+d, ZM+3.1), .014, 4, 'rail'); w.rod((q*.4, MS-.3+d, ZM), (q*8.6, sd+.05, ZM-3.4), .016, 4, 'rail')
        for t in (5.6, 6.6, 7.6): w.rod((q*t, DP-.7+d+.083*(t-3.2), DT-18.6-.185*(t-3.2)), (q*(4.0+.25*(t-5)), PJ+1.2+d, DT-20.4), .008, 3, 'rail')
        for zf, l in ((ZF, 3.3), (ZA, 4.3)):
            for e in (-1, 1): w.rod((q*2.0, FT1-.7+d, zf+e*(l-1.7)), (q*4.6, 11.3, zf+e*(l+(1.2 if zf == ZF and e < 0 else 2.2 if e < 0 else 1.0))), .012, 3, 'rail')
    span((0, 48.6+d, f), (0, 48.4+d, m), 2.0); span((0, 48.2+d, m), (.78, on(0, -128.4)+7.8, -128.9), 1.4); span((0, 42.0+d, f), (0, on(0, 125)+1.8, 125.4), 2.0); w.rod((0, on(0, 125.4), 125.4), (0, on(0, 125.4)+1.9, 125.4), .04, 6, 'grey')
