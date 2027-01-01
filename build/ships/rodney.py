"""Steel Currents: Naval Battles. HMS Rodney as she was in 1944: nine 16-inch in three triples, all of them forward of her
bridge, twelve 6-inch in six twins, six single 4.7-inch, six eight-barrelled pom-poms and forty-three Oerlikons.

*Measured* off her yard's own profile of her as fitted (Cammell Laird, 1928, an eighth of an inch to the foot): where her
turrets, her tower, her funnel, her mast and her directors stand and how high. *Off a coloured view of her* as she was in
1942, from both sides, from above and end on, set to the same scale: her deck's plan, what her refits put on her, how broad
each thing is. *From photographs*: her turrets, the face of her tower. *Worked out*: her sections (rodney_lines.py), the
fittings of her walls. Her kit is her navy's (royalnavy.py) and some of it the King George V's (kgv.py). Everything in
metres: z from her middle, y from her waterline. Her big searchlights are the game's own (shared/lampSeats.js)."""
from common import *
from hullform import FT
from rodney_lines import L, STATIONS, STERN, DR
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

K_ = Deck(L, .02); MD, ME = K_.MD, K_.ME
def on(x, z): return MD(x, z)
bk.on = on
SH = lambda z: MD(ME(z), z); FR_ = lambda z: L.f(z)
SD, CT, NV, PJ, CB, AB, DP, AA = 10.45, 12.7, 15.15, 17.8, 21.4, 23.6, 26.0, 33.1          # shelter deck, conning tower platform, navigating deck, projectors, captain's bridge, admiral's bridge, director platform, air defence top

# ---- her mountings ------------------------------------------------------------------------------------------
KINDS = {**rn.KINDS, 'aa1': light.KINDS['aa1']}
TT = [(42.1, 8.5), (22.65, 11.0), (-.6, 8.5)]
SX = [(11.4, -54.2, 8.32, 0), (11.55, -63.1, 9.8, 0), (9.95, -72.0, 8.32, pi)]
FO = [(7.75, -30.8, SD, 0), (7.75, -45.9, SD, 0), (3.15, -86.2, None, pi)]
PM = [(4.15, -42.4, 14.7, 0), (4.15, -75.4, 12.5, pi)]
SEATS = [('bl16', 'Turret_1', 0, TT[0][1], TT[0][0], 0), ('bl16t', 'Turret_2', 0, TT[1][1], TT[1][0], 0), ('bl16', 'Turret_3', 0, TT[2][1], TT[2][0], 0),
         ('pom8', 'Pom_B', 0, TT[1][1]+2.99, TT[1][0]-3.55, 0), ('pom8', 'Pom_Q', 0, on(0, -99.2)+.1, -99.2, pi), ('aa1', 'Oer_CT', 0, 18.12, -14.3, 0)]
OE = [(2.7, 70.0, None), (4.0, 65.6, None), (5.3, 61.4, None), (10.0, 57.0, None), (13.2, 28.0, None), (13.9, 22.2, None), (14.3, 16.4, None), (14.4, 10.4, None), (13.5, -23.6, None), (13.5, -35.6, None), (13.5, -40.8, None),
      (8.5, -36.0, SD+.0), (8.5, -39.6, SD), (4.9, -19.9, CT), (5.2, -29.9, PJ), (5.15, -29.25, DP), (2.0, -66.6, 23.0), (7.6, -80.4, None), (7.6, -88.2, None), (5.2, -94.6, None)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, y, a) in enumerate(SX): SEATS.append(('bl6', f'Six_{s}{i+1}', sg*x, y, z, a))
    for i, (x, z, y, a) in enumerate(FO): SEATS.append(('ha47', f'Four_{s}{i+1}', sg*x, y+.06 if y else on(x, z)+.06, z, a))
    for i, (x, z, y, a) in enumerate(PM): SEATS.append(('pom8', f'Pom_{s}{i+1}', sg*x, y+.02, z, a))
    for i, (x, z, y) in enumerate(OE): SEATS.append(('aa1', f'Oer_{s}{i+1:02d}', sg*x, (y if y else on(x, z))+.03, z, sg*pi/2))
    SEATS.append(('aa1', f'Oer_X_{s}', sg*1.7, TT[2][1]+2.71, TT[2][0]-2.0, sg*pi/2))
SEATS.sort(key=lambda s: s[1])

SHEET = {'main': ['bl16', 'bl16t'], 'sec': ['bl6'], 'names': ['A', 'B', 'X'], 'on': {'Pom_B': 'B', 'Oer_X_P': 'X', 'Oer_X_S': 'X'}, 'aa': [
    ('ha47', '4.7" QF Mk VIII', 120, 3.6, 5200, 'ha', (-.087, 1.57), ['Her six single 4.7-inch, on open mountings: two a side on her shelter deck, two on her', 'quarterdeck.'], 'dp'),
    ('pom8', '2-pdr Mk VIII octuple', 40, .5, 3400, 'pompom', (-.17, 1.40), ['Her six eight-barrelled pom-poms: abreast her funnel, abaft her mainmast, one on her', 'quarterdeck and one on the roof of B turret, which rides round with it.']),
    ('aa1', '20mm Oerlikon', 20, .12, 1800, 'oer', (-.17, 1.48), ['Her forty-three single Oerlikons: along her forecastle, her waist and her quarterdeck, about', 'her tower and her mainmast, on her conning tower\'s hood, and two on the roof of X turret.'])]}
VIEWS = {'plan': ((-900, 14, -2), (0, 18, -2), 6.2), 'bow': ((92, 34, 176), (0, 8, 26), 32), 'quarter': ((-96, 40, -180), (0, 8, -30), 32), 'port': ((330, 20, 0), (0, 12, 0), 42), 'stbd': ((-330, 20, 0), (0, 12, 0), 42), 'top': ((0, 340, 0), (0, 0, .01), 40),
         'brsd': ((46, 24, -8), (0, 19, -24), 42), 'brbk': ((-34, 38, -62), (0, 18, -28), 40), 'brfr': ((8, 20, 24), (0, 18, -20), 40), 'mid': ((46, 34, -44), (0, 11, -56), 46), 'mid2': ((-44, 32, -88), (0, 12, -58), 46), 'after': ((30, 26, -116), (0, 11, -80), 40),
         'fcsl': ((24, 24, 112), (0, 7, 74), 40), 'stern': ((32, 18, -146), (0, 5, -88), 34), 'under': ((40, -16, -140), (0, -4, -84), 40), 'fun': ((26, 32, -66), (0, 17, -46), 44), 'top_': ((20, 42, 2), (0, 28, -24), 34), 'tur': ((26, 24, 60), (0, 10, 24), 46)}
LAMPS = [(3.05, 20.0, -49.1, 1), (1.75, 19.4, -72.2, 1)]


def build():
    out = []; H = P('Hull'); H.crease = 40; out.append(H); L.shell(H, STATIONS, STERN, rows=44, across=12, camber=.02, paint=lambda z: 'wood' if z < 98 else 'deck')
    underwater(out); sides(out); forecastle(out); barbettes(out); houses(out); conning(out); tower(out); tops(out); funnel(out); tubs(out); boats(out); mainmast(out); after(out); crane_(out); quarterdeck(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'bl16': 28, 'bl16t': 28, 'bl6': 28, 'ha47': 28, 'pom8': 30, 'aa1': 35})


# ---- below her waterline -------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); m = 1/FT
    K_.screws(K, [(3.9*m, FR_(-60.0), 11.6, 4.7*m, FR_(-87.4), 13.2, ((FR_(-85.2), 1.9*m, 5.2*m),), 12.0)])
    rudder(K, [(-8.9, -92.5), (-6.6, -92.1), (-3.2, -92.0)], [(-8.9, -98.4), (-6.6, -99.5), (-2.9, -99.8)], .85, x=0); K.lathe([(.6, -4.4), (.6, -2.0)], 0, 0, -94.4, 'y', 22, 'hull'); bilge_keel(K, L, -36, 34, y=lambda z: -7.75+.0012*abs(z)**1.6, d=.9)


# ---- on her side ---------------------------------------------------------------------------------------------------------
def sides(out):
    F = P('Hull_Fittings'); out.append(F); zz = [lerp(-106.6, 107.0, i/160) for i in range(161)]; stem = lambda y: L.z(L.stem((y-L.base)/FT))
    F.tube([(0, y, stem(y)+.02) for y in [lerp(-8.2, SH(107)-.1, i/24) for i in range(25)]], .1, 8, 'hull')
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.015), SH(z)+.012, z) for z in zz], .055, 6, 'grey'); F.tube([(sg*(ME(z)-.3), MD(ME(z)-.3, z)+.05, z) for z in zz[2:-2]], 1, mat='grey', sq=(.06, .1))
        F.tube([(sg*(L.half(z, SH(z)-2.3)+.05), SH(z)-2.3, z) for z in zz[3:-3]], 1, mat='grey', sq=(.2, .1))          # her degaussing cable in its casing
        for z in range(-102, 104, 3): v = SH(z)-2.3; F.beam((sg*(L.half(z, v)+.06), v-.16, z), (sg*(L.half(z, v)+.06), v+.16, z), .1, .14, 'grey')
        for z0, z1, n, d in ((-103, -62, 20, 1.2), (-58, 30, 38, 1.2), (34, 94, 24, 1.2), (-100, -64, 17, 3.5), (-60, 26, 34, 3.5), (32, 92, 22, 3.5)): [side_port(F, L, sg, z, SH(z)-d, .17) for z in [lerp(z0, z1, i/(n-1)) for i in range(n)]]
        for z in (88, 54, 14, -20, -48, -84):                                                          # rungs up her side
            v = .8
            while v < SH(z)-.3: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.11), v, z-.2), (sg*(x+.11), v, z+.2), (sg*(x-.02), v, z+.2)], .017, 4, 'rail'); v += .36
        for z in range(-92, 96, 12): F.tube([(sg*(L.half(z, 4.4)-.05), 4.4, z), (sg*(L.half(z, 4.4)+.12), 4.3, z), (sg*(L.half(z, 1.9)+.12), 1.9, z)], .05, 6, 'grey')
        for z in (-27.0, -51.0): F.beam((sg*(L.half(z, 5.4)+.12), 5.5, z), (sg*(L.half(z, .8)+.14), .6, z), .3, .56, 'grey')
        for z0, z1 in ((-12.6, -21.2), (-78.0, -85.6)):                                                    # her accommodation ladders, down
            v = SH(z0)-.1; F.stairs((sg*(L.half(z1, 1.2)+.62), 1.15, z1), (sg*(ME(z0)+.62), v, z0), .75); o = side([(ME(z0)-.02, z0-.1), (ME(z0)+1.1, z0-.1), (ME(z0)+1.1, z0+1.3), (ME(z0)-.02, z0+1.3)], sg); deck_plate(F, o, v+.03, .07); lines_on(F, [(sg*(ME(z0)+1.05), z0-.05), (sg*(ME(z0)+1.05), z0+1.25)], v+.03, every=1.0)
        F.tube([(sg*(L.half(z, 4.9)+.24), 4.9, z) for z in [lerp(50, 33, i/8) for i in range(9)]], .14, 10, 'wood'); [F.cube(.42, .12, .14, sg*(L.half(z, 4.9)+.1), 4.72, z, 'grey') for z in (48, 41.5, 35)]          # her boat boom
        for z in ((94.8,) if sg > 0 else (94.8, 99.4)):                                                 # her anchors: one to port, two to starboard
            v = SH(z)-1.7; x = L.half(z, v); a = math.atan2(L.half(z-.6, v)-L.half(z+.6, v), 1.2); b = math.atan2(L.half(z, v+.5)-L.half(z, v-.8), 1.3)
            with F.at(T(sg*(x+.1), v, z) @ RY(sg*(pi/2-a)) @ RX(b)):
                F.lathe([(.74, -.24), (.9, -.1), (.9, .05), (.7, .15), (.6, .02), (.6, -.2)], 0, .1, 0, 'z', 26, 'grey'); F.lathe([(.6, 0), (0, 0)], 0, .1, 0, 'z', 20, 'black'); F.beam((0, .1, .12), (0, -1.75, .2), .3, .28, 'dark'); F.box(1.9, .42, .36, 0, -1.82, .22, .06, 'dark')
                for q in (-1, 1): F.side([(.06, -1.76), (.42, -1.76), (.37, -.85), (.24, -.5), (.09, -.85)], .3, q*.74, mat='dark')
        # her torpedo tube's door, low in her bow
        with F.at(T(sg*(L.half(71.6, -5.2)+.02), -5.2, 71.6) @ RY(sg*1.32)): F.lathe([(.48, -.1), (.48, .05), (.4, .08), (0, .08)], 0, 0, 0, 'z', 24, 'hull'); F.ring(.44, .03, 0, 0, .06, 'z', 24, 5, 'hull')
    F.lathe([(.5, -.4), (.58, -.26), (.58, .26), (.5, .4), (.36, .32), (.36, -.32), (.5, -.4)], 0, SH(107)+.42, 107.2, 'z', 24, 'grey')


# ---- her forecastle ---------------------------------------------------------------------------------------------------------
def breakwater(F, q, hh, sg, lean=.8):
    q = [(sg*a, b) for a, b in q]; top = lambda a, b: on(a, b)+hh; F.wall(q, lambda a, b: on(a, b)-.05, top, .05); F.tube([(a, top(a, b), b) for a, b in q], .05, 6, 'grey')
    for (a, b), (c, d) in zip(q, q[1:]):
        l = math.dist((a, b), (c, d)); nx, nz = (d-b)/l, -(c-a)/l; s_ = -1 if nz > 0 else 1; k_ = max(1, int(l/1.3))
        for i in range(k_): t = (i+.5)/k_; x, z = lerp(a, c, t), lerp(b, d, t); F.beam((x, on(x, z)+hh*.92, z), (x+nx*s_*lean, on(x, z)+.02, z+nz*s_*lean), .05, .1, 'grey')


def forecastle(out):
    F = P('Forecastle'); out.append(F)
    # her cables: two to starboard, one to port, from the hawse to the cable holders, each on its iron deck strip
    for sg, x0, z0, x1 in ((1, 2.6, 95.2, 1.9), (-1, 2.3, 99.0, .2), (-1, 3.4, 94.4, 2.4)):
        z1 = 78.6; n = 30; at = lambda t: (sg*lerp(x0, x1, t), lerp(z0, z1, t)); F.cable([(at(i/n)[0], on(2, at(i/n)[1])+.15, at(i/n)[1]) for i in range(n+1)]+[(sg*(x1-.1)+(0 if x1 > 1 else .5), on(2, 76)+.3, 76.6), (sg*(x1-.5) if x1 > 1 else .6, on(1.6, 75)+.2, 74.6)], .115)
        F.lathe([(1.0, -.02), (1.05, .1), (.85, .22), (.6, .22), (.55, .02), (0, .02)], sg*(x0+.1), on(x0, z0+.8), z0+.8, 'y', 28, 'grey'); capstan(F, sg*x1+(0 if x1 > 1 else -.6), 77.2, .92); xx = sg*(x1-.5) if x1 > 1 else .6; F.lathe([(.66, 0), (.66, .18), (.48, .33), (.32, .33), (.32, .02), (0, .02)], xx, on(1.8, 74.2), 74.2, 'y', 24, 'grey')
        for z in (91.4, 87.0): x, _ = at((z0-z)/(z0-z1)); F.box(.56, .36, 1.1, x, on(2.6, z)+.2, z, .04, 'grey'); F.beam((x, on(2.6, z)+.34, z), (x, on(2.6, z)+.74, z-.44), .09, .09, 'dark')
        a = [at(t) for t in (0, .25, .5, .75, .97)]; o = [(x+.55, on(x, z)+.02, z) for x, z in a]+[(x-.55, on(x, z)+.02, z) for x, z in a[::-1]]; F.add(o, [tuple(range(10))[::-1]], 'deck')
    for sg in (1, -1):
        for x, z, r, hh in ((1.2, 102.6, .26, .8), (2.2, 100.8, .26, .8), (4.4, 81.0, .36, .9), (5.6, 74.6, .4, .95), (6.4, 69.4, .4, .95), (7.4, 63.8, .4, .95), (8.6, 58.4, .36, .9), (8.6, 47.0, .36, .85), (9.6, 41.0, .36, .85), (12.0, 37.6, .36, .85), (9.4, 30.4, .36, .85), (8.2, 25.6, .36, .85), (10.6, 18.6, .36, .85), (11.8, 9.8, .36, .85), (9.0, 6.6, .36, .85), (11.6, -4.6, .36, .85), (13.6, -9.6, .36, .85)): mushroom(F, sg*x, on(x, z), z, r*.85, hh)
        for x, z in ((3.4, 71.6), (7.6, 53.6), (8.4, 34.8), (8.2, 13.6), (9.6, -10.6)): hatch(F, sg*x, on(x, z), z, 1.0, 1.4)
        for x, z, a in ((5.2, 72.4, 0), (6.4, 66.6, 0), (3.2, 60.2, 0), (9.8, 50.6, sg*pi/2), (12.6, 25.2, 0), (12.6, 13.4, 0), (11.0, 2.4, sg*pi/2), (8.0, 31.4, 0)): ready_box(F, sg*x, on(x, z), z, 1.2, .9, .55, a)
        for x, z, a in ((7.6, 56.0, sg*.35), (9.6, 36.2, sg*.7), (9.8, 11.2, sg*.5), (12.4, -14.6, 0)): cable_drum(F, sg*x, on(x, z), z, a, .6, .9)
        x, z = sg*(ME(84.0)-.65), 84.0; v = on(5, z); F.lathe([(.2, 0), (.2, .08), (.12, .3), (.11, .9), (0, .9)], x, v, z, 'y', 14, 'grey'); F.tube([(x, v+.2, z), (x, v+2.3, z), (x+sg*.2, v+2.8, z), (x+sg*.8, v+3.0, z), (x+sg*1.3, v+2.9, z)], .08, 9, 'grey')
        # spare spars lashed either hand of A and of X
        for zc in (40.6, -2.2):
            for k in range(4): z0, z1 = zc-5.4+.5*(k % 2), zc+5.4-.4*(k % 3); F.tube([(sg*(7.5+.3*k), on(8, z)+.3+.14*(k % 2), z) for z in (z0, z1)], .12, 9, 'wood')
            for z in (zc-3.8, zc, zc+3.8): F.box(1.5, .2, .2, sg*7.95, on(8, z)+.1, z, .03, 'grey')
        paravane_(F, sg*(ME(33)-1.7), on(12, 33)+.62, 33.0, 0.0); hosereel(F, sg*8.4, on(8.4, 60.8), 60.8, sg*pi/2, .34, .5); hosereel(F, sg*10.6, on(10.6, 6.8), 6.8, sg*pi/2, .34, .5)
        breakwater(F, [(10.1, 65.6), (1.5, 73.0), (0, 73.0)], 1.05, sg, 1.0); breakwater(F, [(6.3, 53.2), (1.9, 57.6), (0, 57.6)], .5, sg, .4); breakwater(F, [(14.7, 13.0), (5.0, 24.6)], .95, sg)
        # her stream anchor's davit, the canvas-covered stores by her breakwater
        F.box(1.5, 1.0, 2.6, sg*3.2, on(3, 69.6)+.5, 69.4, .1, 'grey') if sg < 0 else None
    F.box(1.1, .6, 9.6, 0, on(0, 65.6)+.3, 65.8, .08, 'grey'); [F.tube([(e, on(0, 65)+.75+.12*(k % 2), 61.0+.3*k), (e, on(0, 65)+.75+.12*(k % 2), 70.4-.3*k)], .1, 9, 'wood') for k, e in enumerate((-.38, -.12, .14, .4))]          # spars over the torpedo hatch
    hatch(F, 0, on(0, 84.6), 84.6, 1.3, 1.7); hatch(F, 0, on(0, 89.6), 89.6, 1.0, 1.4); F.box(1.2, .8, 1.5, -1.7, on(0, 71)+.4, 82.0, .06, 'grey')
    a, b = 105.6, on(0, 105.6); F.tube([(0, b, a), (0, b+6.4, a+.35)], .055, 8, 'grey'); [F.rod((q*.4, b, a-1.0), (0, b+2.4, a+.12), .025, 5, 'grey') for q in (1, -1)]
    K_.gear(F, [FR_(z) for z in (103.0, 92.4, 78, 58, 38, 4)], [FR_(z) for z in (98.4, 81.6, 60.4, 36, 1.0)])
    zz = [lerp(-20.0, 105.6, i/80) for i in range(81)]
    for sg in (1, -1): rails(F, [(sg*(ME(z)-.14), z) for z in zz], lambda x, z: MD(x, z)-.01, closed=False, every=1.8, holes=[(sg*16.0, -12.0, .9)])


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
                for a, h in ((.8, .55), (2.3, .55)): r = R+1.2; A.lathe([(.2, 0), (.2, .3), (.34, .33), (.34, .46), (.2, .52), (0, .54)], s*r*math.sin(a), on(r*math.sin(a), z), r*math.cos(a), 'y', 18, 'grey')


# ---- her shelter deck: the long house that runs from her tower to her after director --------------------------------------------------
H1 = [(4.6, -82.7), (6.2, -80.6), (6.2, -69.6), (7.6, -67.2), (7.6, -49.8), (9.7, -47.8), (9.7, -28.6), (8.4, -23.4), (5.4, -17.2), (3.6, -15.6), (3.4, -12.4), (2.3, -10.5), (1.2, -9.9)]


def houses(out):
    A = P('Shelter_Deck'); out.append(A); A.crease = 26; o = both(H1); A.prism(o, lambda x, z: on(x, z)-.06, SD-.06, 'grey', bottom=False, top=False); footband(A, o, on)
    deck_plate(A, [(x+(.1 if x > 0 else -.1)*(abs(x) > 3), z+(.1 if z > -12 else -.1 if z < -82 else 0)) for x, z in o], SD, .1, 'wood')
    fit(A, H1, on, SD-.1, [(0, .5, 's'), (1, .1, 's'), (1, .3, 'd'), (1, .52, 's'), (1, .74, 'g'), (1, .92, 's'), (2, .5, 's'), (3, .06, 's'), (3, .16, 'd'), (3, .27, 's'), (3, .38, 'g'), (3, .5, 's'), (3, .62, 'd'), (3, .73, 's'), (3, .86, 'h'), (4, .5, 's'),
                        (5, .05, 's'), (5, .14, 's'), (5, .25, 'd'), (5, .36, 'g'), (5, .48, 's'), (5, .58, 'd'), (5, .7, 's'), (5, .8, 's'), (5, .92, 'g'), (6, .3, 's'), (6, .7, 'd'), (7, .2, 's'), (7, .5, 'd'), (7, .8, 's'), (9, .5, 's'), (10, .5, 's')])
    A.port(0, on(0, -10)+1.6, -9.9, 'z+', .17)
    # the screens round her 4.7-inch: her shelter deck's edge carried up breast high, rafts hung outside it
    S1 = [(5.6, -27.2), (6.9, -25.2), (8.5, -25.0), (9.98, -28.7), (9.98, -33.0), (8.4, -34.2)]; S2 = [(6.4, -48.9), (7.6, -49.4), (9.98, -47.7), (9.98, -43.4), (8.6, -41.4)]
    for sg in (1, -1):
        for S_ in (S1, S2): shield(A, side(S_, sg)[::1] if sg > 0 else [(-x, z) for x, z in S_], SD-.02, SD+1.15, every=1.1)
        for S_ in (S1[2:], S2[1:]):                                             # the sponsons that carry them out past her deck's edge
            o = [(sg*x, z) for x, z in S_]+[(sg*8.0, S_[-1][1]), (sg*8.0, S_[0][1])]; A.prism(o, SD-.2, SD-.004, 'grey')
        for z in (-29.8, -31.95, -44.5, -46.65): raft_wall(A, T(sg*10.0, SD+.3, z) @ RY(sg*pi/2), 1.35, 2.05, False)
        for x, z, _, a in FO[:2]: A.lathe([(1.35, -.02), (1.35, .05), (0, .05)], sg*x, SD, z, 'y', 48, 'grey')
        for x, z in ((8.5, -36.0), (8.5, -39.6)): A.lathe([(.55, -.02), (.55, .03), (0, .03)], sg*x, SD, z, 'y', 24, 'grey')
        rails(A, [(sg*9.6, z) for z in (-34.0, -35.6, -37.2, -38.8, -40.4, -41.6)], SD, closed=False, every=1.4); rails(A, [(sg*x, z) for x, z in ((8.3, -23.6), (5.45, -17.4), (3.55, -15.5), (3.35, -12.4), (2.25, -10.6), (1.1, -10.0))], SD, closed=False, every=1.4); rails(A, [(sg*x, z) for x, z in ((7.5, -50.2), (7.5, -67.0), (6.1, -69.6), (6.1, -70.6))], SD, closed=False, every=1.6)
        for x, z, a in ((6.1, -26.6, sg*pi/2), (5.6, -34.2, 0), (9.0, -27.6, sg*pi/2), (5.6, -48.6, 0), (9.2, -42.9, sg*pi/2), (6.4, -37.8, 0)): ready_box(A, sg*x, SD, z, 1.0, .85, .5, a)
        for x, z in ((7.2, -24.6-.0), (7.2, -35.0), (6.6, -41.2)): mushroom(A, sg*x, SD, z, .26, .75)
        A.stairs((sg*10.6, on(11, -24), -23.6), (sg*8.8, SD, -25.2-.6), .7) if False else A.rungs(sg*9.7, on(10, -40)+.3, SD-.1, -37.6, X_(sg), .42, .33, .12)
        A.stairs((sg*8.12, on(8, -53), -53.2), (sg*7.9, SD, -50.1), .6)
    # the second house on it, under her tower's foot: the conning tower's platform over it, and the one that runs aft to her funnel
    G = [(5.0, -33.8), (5.6, -31.0), (5.6, -23.4), (4.6, -18.0), (3.2, -16.0), (3.0, -12.8), (2.0, -11.3), (1.0, -10.8)]; o = both(G); A.prism(o, SD-.02, CT-.06, 'grey', bottom=False, top=False); footband(A, o, SD); PL = [(6.3, -33.9), (6.6, -31.0), (6.6, -23.0), (5.9, -18.6), (3.9, -16.2), (3.5, -12.4), (2.4, -10.4), (1.2, -9.8)]; slab(A, PL, CT)
    fit(A, G, SD, CT-.08, [(0, .5, 's'), (1, .12, 'p'), (1, .3, 'd'), (1, .5, 'p'), (1, .68, 'p'), (1, .86, 'p'), (2, .3, 'p'), (2, .7, 'p'), (4, .5, 'p'), (5, .5, 'p')]); knees(A, [q for q in G[1:4]], CT-.1, .95, 1.7, .8); knees(A, G[4:7], CT-.1, .45, 1.2, .8)
    for q in (1, -1): shield(A, [(q*x, z) for x, z in PL[2:]], CT-.35, CT+1.12, every=1.1); rails(A, [(q*x*.985, z) for x, z in PL[:3]], CT, closed=False, every=1.4)
    shield(A, [(-1.2, -9.8), (1.2, -9.8)], CT-.35, CT+1.12, every=1.1)
    G2 = [(2.6, -43.4), (2.6, -39.8), (4.4, -39.0), (4.4, -33.8)]; o = both(G2); A.prism(o, SD-.02, 12.94, 'grey', bottom=False, top=False); footband(A, o, SD); deck_plate(A, [(x*1.03, z-(.06 if z < -43 else 0)) for x, z in o], 13.0, .09); fit(A, G2, SD, 12.9, [(0, .4, 'd'), (0, .8, 'g'), (1, .5, 'p'), (2, .12, 'p'), (2, .34, 'd'), (2, .56, 'g'), (2, .78, 'p')]); rails(A, [(x*.99, z) for x, z in G2[1:]], 13.0, closed=False, every=1.3); rails(A, [(-x*.99, z) for x, z in G2[1:]], 13.0, closed=False, every=1.3)
    # on it: lockers, a galley's vents, the torpedo control tower with its rangefinder across it
    A.prism([(1.5, -38.6), (1.5, -36.4), (-1.5, -36.4), (-1.5, -38.6)], 13.0, 15.0, 'grey'); A.lathe([(1.0, 15.0), (1.0, 15.9), (1.12, 16.0), (1.12, 16.6), (0, 16.6)], 0, 0, -37.5, 'y', 36, 'grey'); A.cyl(.19, 4.2, 0, 16.9, -37.5, 'x', 18, .02, 'grey'); [A.box(.3, .3, .1, q*1.85, 16.9, -37.3, .03, 'grey') for q in (1, -1)]; A.door(0, 13.1, -38.6, 'z-', .66, 1.6)
    for x, z, w, l, h in ((2.9, -35.3, 1.5, 1.6, 1.7), (-2.9, -35.3, 1.5, 1.6, 1.7), (2.6, -41.2+3.0, 1.0, 1.2, 1.1), (0, -41.6, 1.8, 2.2, 1.5)): A.box(w, h, l, x, 13.0+h/2, z, .05, 'grey'); [A.box(w*.7, .4, .05, x, 13.0+h*.62, z+q*l/2, .02, 'dark') for q in (1, -1)]
    for q in (1, -1): mushroom(A, q*3.7, 13.0, -37.6, .26, .7)


# ---- her conning tower -------------------------------------------------------------------------------------------------------------------
def conning(out):
    C = P('Conning_Tower'); out.append(C); C.crease = 28; z = -14.1; o = lambda k: [(2.15*k*math.cos(t), z+2.95*k*math.sin(t)) for t in [2*pi*i/48 for i in range(48)]]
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


# ---- her tower ------------------------------------------------------------------------------------------------------------------------
TW = [(2.7, -31.0), (3.9, -28.0), (3.9, -20.9), (2.05, -17.4)]          # aft to forward: her flat face, her slanting shoulders, her sides, her back drawn in


def grown(o, d):
    """The outline a plate's breadth further out."""
    n = len(o); r = []
    for i, (x, z) in enumerate(o):
        ns = [];
        for a, b in ((o[i-1], o[i]) if i else ((0, z), (x, z)), (o[i], o[i+1]) if i < n-1 else ((x, z), (0, z))): l = math.dist(a, b); ns.append(((b[1]-a[1])/l, -(b[0]-a[0])/l))
        (a, b), (c, e) = ns; k = 1+a*c+b*e; r.append((x+d*(a+c)/k, z+d*(b+e)/k))
    return r


def tower(out):
    B = P('Tower'); out.append(B); B.crease = 24; o = both(TW); B.prism(o, CT-.02, DP-.05, 'grey', bottom=False, top=False); footband(B, o, CT)
    lv = [(CT, NV), (NV, PJ), (PJ, CB), (CB, AB), (AB, DP)]; [B.tube([(x*1.003, v, z) for x, z in grown_loop(.01)], .032, 4, 'grey', closed=True) for v in (NV, PJ)]
    fit(B, TW, CT, NV-.05, [(0, .5, 'd'), (1, .12, 's'), (1, .32, 'd'), (1, .52, 's'), (1, .7, 'g'), (1, .88, 's'), (2, .3, 's'), (2, .7, 's')]); fit(B, TW, NV, PJ-.05, [(0, .4, 's'), (1, .14, 's'), (1, .34, 's'), (1, .56, 'g'), (1, .78, 's'), (2, .3, 's'), (2, .7, 's')]); fit(B, TW, PJ, CB-.3, [(0, .5, 's'), (1, .1, 's'), (1, .3, 'd'), (1, .5, 's'), (1, .68, 'g'), (1, .86, 's'), (2, .5, 's')])
    fit(B, TW, CB, AB-.05, [(0, .5, 'p'), (1, .14, 'p'), (1, .34, 'd'), (1, .56, 'p')]); fit(B, TW, AB, DP-.05, [(0, .5, 'p'), (1, .2, 'p'), (1, .4, 'd')])
    for v in (NV+1.62, PJ+1.62): [B.port(x, v, -17.4, 'z+', .17) for x in (-1.1, 1.1)]
    B.rungs(0, CT+.3, CB-.2, -17.4, 'z+', .42, .33, .12)
    # her tower's back: doors on to each deck, scuttles, a ladder up it, the pipes of her heads and her galley
    for v in (CT, NV, PJ, CB, AB): [B.port(x, v+1.62, -31.0, 'z-', .16) for x in (-1.9, .2, 1.9)]; B.door(-.85, v+.14, -31.0, 'z-', .66, 1.6); B.tube([(x, v+.02, -31.01) for x in (-2.7, 2.7)], .03, 4, 'grey')
    B.rungs(1.05, CT+.3, DP-.2, -31.0, 'z-', .42, .33, .12); [B.tube([(x, CT+.05, -31.1), (x, h, -31.1)], r_, 10, 'grey') for x, h, r_ in ((2.4, DP-.2, .09), (-2.3, CB-.4, .11), (-2.0, PJ-.2, .07))]; [B.box(.5, .7, .24, x, v+1.2, -31.12, .03, 'grey') for x, v in ((-1.55, NV), (1.6, PJ), (-1.6, CB))]
    for sg in (1, -1): B.rungs(sg*3.9, CT+.3, PJ-.2, -23.4, X_(sg), .42, .33, .12); raft_wall(B, wall_at(B, 13.95, TW, 1, .22, sg) @ T(0, 0, .02), 1.3, 2.3, False) if False else None
    # the projectors' gallery round her after half, its wings on struts, a cabin abaft each; an Oerlikon on either wing
    G1 = [(2.8, -32.2), (5.6, -31.6), (6.6, -30.4), (6.6, -28.6), (5.2, -27.0), (5.2, -21.4), (4.2, -19.6)]; slab(B, G1, PJ)
    for q in (1, -1):
        shield(B, [(q*x, z) for x, z in G1], PJ-.3, PJ+1.12, every=1.1); B.lathe([(.55, -.02), (.55, .03), (0, .03)], q*5.2, PJ, -29.9, 'y', 24, 'grey')
        for z, x in ((-31.0, 5.9), (-29.0, 6.4), (-26.0, 5.1), (-23.0, 5.1)): z0 = max(-30.2, z); xi = 3.9 if z > -28 else lerp(2.7, 3.9, (z0+31)/3); B.push(T(0, PJ-.1, z)); B.side([(0, 0), (0, 0), (0, 0)], .01, 0) if False else None; B.pop(); B.add([(q*(xi-.1), PJ-.1, z), (q*x, PJ-.1, z), (q*x, PJ-.28, z), (q*(xi-.1), PJ-1.9, z), (q*(xi-.1), PJ-.1, z+.06), (q*x, PJ-.1, z+.06), (q*x, PJ-.28, z+.06), (q*(xi-.1), PJ-1.9, z+.06)], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], 'grey')
        lamp18(B, q*4.6, PJ, -24.2, q*1.4); lamp18(B, q*4.55, PJ, -21.8, q*1.1); flagbag(B, q*3.6, PJ, -31.7, 1.4) if False else None; target_post(B, q*4.6, PJ, -26.2, q*1.6)
    # the captain's bridge: an open gallery each side, and forward the closed bridge with its long row of windows
    W2 = [(3.0, -31.8), (4.9, -29.6), (5.3, -27.4), (5.3, -21.4), (3.0, -16.9), (2.2, -16.6)]; bridge_deck(B, CB, W2, -20.4, [(4.05, -21.2), (2.5, -16.62)], AB)
    W3 = [(3.0, -31.8), (4.9, -29.6), (5.2, -27.4), (5.2, -21.0), (2.85, -16.7), (2.1, -16.4)]; bridge_deck(B, AB, W3, -20.0, [(4.0, -20.9), (2.4, -16.42)], DP)
    # on the director platform's edge: the tactical rangefinder, yards for signals
    for q in (1, -1): B.beam((q*3.2, DP-.35, -18.6), (q*8.6, DP+.1, -19.6), .1, .12, 'grey'); B.rod((q*3.6, DP+1.0, -20.0), (q*8.4, DP+.14, -19.56), .025, 5, 'grey'); [B.rod((q*x, DP-.35+.083*(x-3.2), -18.6-.185*(x-3.2)), (q*x, DP-.7+.083*(x-3.2), -18.6-.185*(x-3.2)), .02, 4, 'dark') for x in (5.6, 6.6, 7.6, 8.4)]


def grown_loop(d): return both(grown(TW, d))


def lamp18(p, x, y, z, yaw):
    """An eighteen-inch signalling projector on its post."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(.24, 0), (.24, .05), (.08, .1), (.07, .95), (0, .95)], ax='y', seg=16, mat='grey'); p.side([(-.06, .9), (.06, .9), (.06, 1.0), (-.06, 1.0)], .56, 0, mat='grey'); [p.beam((q*.27, .95, 0), (q*.27, 1.35, 0), .04, .06, 'grey') for q in (1, -1)]
        p.lathe([(0, -.26), (.2, -.24), (.25, -.16), (.25, .2), (.27, .21), (.27, .25), (.22, .25), (.22, .2), (0, .2)], 0, 1.32, 0, 'z', 24, 'grey'); p.lathe([(.22, .215), (0, .215)], 0, 1.32, 0, 'z', 24, 'glass'); [p.cube(.4, .02, .02, 0, 1.32+e, .235, 'dark') for e in (-.12, 0, .12)]


def bridge_deck(B, y, half, zf, nose, roof):
    """One of her two bridges: its deck out round the tower, screens, and the closed part before it, glazed all round, its lid the next deck up."""
    slab(B, half, y); k = [i for i, (x, z) in enumerate(half) if z <= -21.0]; gal = [half[i] for i in k]
    for q in (1, -1): shield(B, [(q*x, z) for x, z in gal], y-.32, y+1.12, every=1.1)
    knees(B, [(3.9, -28.0), (3.9, -21.2)], y-.1, half[2][0]-3.95, 1.6, .9)
    o = both([(3.6, nose[0][1]), *nose]); B.prism(o, y-.35, roof-.06, 'grey', bottom=False, top=False); B.tube([(x*1.004, y-.34, z) for x, z in o], .04, 5, 'grey'); [B.tube([(x*1.004, v, z) for x, z in o], .03, 4, 'grey') for v in (y+.98, y+1.9)]
    b = [(3.9, -21.2), nose[0], nose[1]]; panes(B, b, y+1.44, ((1, 5),), .74, .72); n = 5; w = nose[1][0]; front(B, nose[1][1], y+1.44, [lerp(-w+.5, w-.5, i/(n-1)) for i in range(n)], .74, .72)
    lid = [(x+(.3 if x > 0 else -.3), z+(.35 if z > -19 else 0)) for x, z in o]; B.prism(lid, roof-.2, roof-.1, 'grey')
    for q in (1, -1):
        B.door(q*4.2, y+.1, nose[0][1]-.0, 'z-', .5, 1.6) if False else None
        for z, a in ((-23.4, 1.5), (-26.4, 1.7)): target_post(B, q*4.7, y, z, q*a)
        lookout(B, q*4.3, y, -28.8, q*1.9); voicepipes(B, q*4.06, y, -24.8, q*pi/2, 3); phone(B, q*3.92, y+1.3, -22.2, q*pi/2); speaker(B, q*3.92, y+1.95, -25.8, q*pi/2)


# ---- her directors and the mast between them ---------------------------------------------------------------------------------------------------
def tops(out):
    B = P('Directors'); out.append(B); B.crease = 28
    # the platform they stand on: broad wings, narrow before; its screen
    W = [(2.4, -32.4), (5.6, -30.6), (6.7, -28.4), (6.7, -24.4), (5.0, -21.6), (2.9, -18.6), (1.6, -18.0)]; slab(B, W, DP, th=.14); knees(B, [(3.9, -28.0), (3.9, -21.2)], DP-.14, 2.3, 1.6, 1.3)
    for q in (1, -1): shield(B, [(q*x, z) for x, z in W], DP-.4, DP+1.08, every=1.1)
    shield(B, [(-1.6, -18.0), (1.6, -18.0)], DP-.4, DP+1.08, every=1.1)
    # the main director tower on its armoured drum, the radar over it
    z = -22.9; B.lathe([(1.95, DP), (1.95, 27.3), (1.66, 27.45), (1.62, 27.95), (0, 27.95)], 0, 0, z, 'y', 52, 'grey'); B.lathe([(2.05, DP), (2.05, DP+.24), (1.95, DP+.26)], 0, 0, z, 'y', 48, 'dark'); [B.bolt(1.8*math.cos(t), 27.36, z+1.8*math.sin(t), .03, ax='y', mat='grey') for t in [2*pi*i/26 for i in range(26)]]
    for a in (.7, 2.4, -.7, -2.4): B.push(T(0, 0, z) @ RY(a)); B.port(0, 26.75, 1.95, 'z+', .13); B.pop()
    dct(B, 28.3, z)
    # her two secondary directors, one on either wing
    for q in (1, -1):
        with B.at(T(q*4.35, DP, -26.4)):
            B.lathe([(1.42, 0), (1.42, .9), (1.5, .95), (1.5, 1.1), (1.38, 1.15), (1.38, 2.55), (1.26, 2.78), (0, 2.84)], ax='y', seg=44, mat='grey'); B.ring(1.4, .02, 0, 1.75, 0, 'y', 44, 4, 'grey'); B.bolts(24, 1.46, 0, 1.1, 0, r=.02)
            for e in (-.5, .5): B.push(T(e, 2.0, math.sqrt(1.38**2-.25))); B.box(.4, .28, .12, 0, 0, 0, .03, 'grey'); B.cube(.28, .14, .02, 0, 0, .065, 'black'); B.box(.46, .035, .16, 0, .18, .04, .01, 'grey'); B.pop()
            B.box(.7, .3, .7, 0, 2.95, -.2, .05, 'grey'); B.box(.5, .1, .03, 0, 2.99, .16, .01, 'glass'); B.cyl(.12, 3.1, 0, 2.4, -.35, 'x', 14, .015, 'grey'); B.push(RY(q*pi/2)); B.rungs(0, .3, 2.7, 1.42, 'z+', .38, .3, .1); B.pop(); B.push(RY(pi)); B.door(0, .1, 1.36, 'z+', .6, 1.45) if False else None; B.pop()
    # the trunk that carries her air defence top, flared under it; the radar office abaft
    t = lambda k, a: [(1.02*k*math.cos(u), -28.0+a*k*math.sin(u)) for u in [2*pi*i/32 for i in range(32)]]; B.loft([[(x, v, zz) for x, zz in t(k, 1.15)] for v, k in ((DP-.02, 1.0), (31.4, 1.0), (31.8, 1.03))], 'grey', caps=False); [B.tube([(x, v, zz) for x, zz in t(1.01, 1.15)], .025, 4, 'grey', closed=True) for v in (28.0, 30.0)]
    TP = [(1.2, -32.4), (2.3, -31.6), (2.9, -29.6), (2.9, -27.2), (2.2, -25.8), (1.0, -25.2)]; lo = [(x*.42, -28.0+(zz+28.0)*.42) for x, zz in both(TP)]; B.loft([[(x, 31.5, zz) for x, zz in lo], [(x, AA-.1, zz) for x, zz in both(TP)]], 'grey', caps=False); slab(B, TP, AA)
    shield(B, both(TP), AA-.02, AA+1.2, closed=True, every=1.05); [B.lathe([(.24, 0), (.24, .04), (0, .04)], 0, 0, 0, 'z', 18, 'black', r=T(q*1.75, 32.35, zz) @ RY(q*pi/2) @ RX(.85)) for q in (1, -1) for zz in (-30.2, -29.0, -27.6, -26.6)]
    hacs4(B, 0, AA, -27.7); lookout(B, 1.9, AA, -30.4, 1.9); lookout(B, -1.9, AA, -30.4, -1.9); target_post(B, 0, AA, -31.4, pi)
    h = [(1.5, -32.1), (1.5, -29.6)]; o = both(h); B.prism(o, DP-.02, 30.2, 'grey', bottom=False); B.tube([(x, 30.2, zz) for x, zz in o], .035, 5, 'grey', closed=True); footband(B, o, DP); fit(B, h, DP, 28.1, [(0, .3, 'p'), (0, .7, 'g')]); fit(B, h, 28.15, 30.1, [(0, .5, 'p')]); B.door(0, DP+.12, -32.1, 'z-', .62, 1.55); B.box(1.5, .7, 1.1, 0, 30.55, -31.2, .05, 'grey')
    ladder(B, lambda v: (0, -28.0), 30.4, AA-.1, 1.16, -1); [B.rungs(q*1.03, DP+.3, AA-1.6, -28.0, X_(q), .38, .32, .1) for q in (1,)]
    # her fore topmast, a pole up abaft the top
    zt = -32.7; r = table([(DP-2, .2), (36, .16), (42.8, .11), (49.4, .05)]); pole(B, (0, CB-1.0, zt), (0, 49.4, zt), r); [B.box(.6, .3, 1.0, 0, v, zt+.45, .05, 'grey') for v in (CB-.5, DP-.3, 30.0, AA-.2)]; ladder(B, lambda v: (0, zt), AA+1.4, 42.0, .16, -1)
    yard_on(B, 37.4, zt-.2, 4.0, .07); yard_on(B, 41.4, zt-.2, 3.0, .055); deck_plate(B, [(.6, zt-.9), (.6, zt+.7), (-.6, zt+.7), (-.6, zt-.9)], 42.8, .07); lines_on(B, [(.55, zt-.85), (.55, zt+.65), (-.55, zt+.65), (-.55, zt-.85), (.55, zt-.85)], 42.8, h=.9, every=.9); B.lathe([(.28, 0), (.32, .3), (.28, .65), (0, .72)], 0, 42.85, zt+.42, 'y', 18, 'dark')
    aerial(B, zt)


def aerial(B, zt, v=47.6):
    """The frame of an air warning set on her masthead: two rows of dipoles on a cross."""
    for e in (-.9, .9): B.rod((-.85, v+e, zt), (.85, v+e, zt), .028, 5, 'dark'); [B.rod((x, v+e, zt-.55), (x, v+e, zt+.75), .016, 4, 'dark') for x in (-.8, 0, .8)]
    [B.rod((x, v-.9, zt), (x, v+.9, zt), .022, 5, 'dark') for x in (-.8, .8)]


# ---- her funnel -----------------------------------------------------------------------------------------------------------------------------
FZ, FT1 = -46.3, 24.3


def funnel(out):
    B = P('Funnel'); out.append(B); B.crease = 30; w, l = 2.2, 3.3; O = lambda d, v: [(x, v, zz) for x, zz in capsule(w+d, l+d, FZ)]; n = len(O(0, 0))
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
    # its siren platform before it, and the broad one round its back for two of her forty-four inch lamps
    v = 20.0; hf = [(0, -51.2), (2.4, -51.2), (4.5, -50.2), (4.7, -48.6), (3.9, -46.9), (2.2, -46.4)]; pl = hf+[(-x, z) for x, z in hf[1:][::-1]]; deck_plate(B, pl, v, .1); shield(B, pl[1:], v-.25, v+1.05, closed=False, every=1.1); shield(B, [(-2.4, -51.2), (2.4, -51.2)], v-.25, v+1.05, every=1.1)
    for s in (1, -1):
        for x, zz in hf[1:-1]: r = math.hypot(x, zz-FZ); B.push(T(0, v-.1, FZ) @ RY(math.atan2(s*x, zz-FZ))); B.side([(2.3, 0), (r, 0), (r, -.12), (2.4, -1.7)], .07, 0, mat='grey'); B.pop()
        B.box(1.5, 2.3, 1.6, s*2.2, 14.75, -49.7-.0, .06, 'grey') if False else None; B.prism(side([(1.2, -51.4), (2.6, -51.4), (2.6, -49.4), (1.2, -49.4)], s), SD-.02, 13.2, 'grey', bottom=False); [B.box(1.0, .6, .06, s*1.9, 11.2+.75*k, -51.42, .02, 'dark') for k in range(3)]
        ready_box(B, s*1.0, v, -50.6, .8, .8, .42, 0)
        B.prism(side([(1.3, -50.9), (2.4, -50.9), (2.4, -49.8), (1.3, -49.8)], s), 14.6, 16.6, 'grey'); [B.beam((s*x, 13.2, zz), (s*x, 14.6, zz), .09, .09, 'grey') for x in (1.36, 2.34) for zz in (-50.84, -49.86)]; [B.beam((s*1.36, 13.2, zz), (s*2.34, 14.6, zz), .06, .06, 'grey') for zz in (-50.84, -49.86)]; [B.beam((s*1.4, 14.9+.25*i, -50.94), (s*2.3, 14.9+.25*i, -50.94), .05, .04, 'dark') for i in range(6)]; [B.beam((s*x, 16.6, -50.3), (s*x, v-.1, -50.3), .08, .08, 'grey') for x in (1.5, 2.2)]
    o = [(1.3, -43.1), (1.3, -41.9), (-1.3, -41.9), (-1.3, -43.1)]; deck_plate(B, o, 21.4, .08); rails(B, [(1.25, -43.0), (1.25, -41.95), (-1.25, -41.95), (-1.25, -43.0)], 21.4, closed=False, every=1.0); [B.rod((s*1.1, 21.35, -42.0), (s*1.0, 20.2, -43.1), .04, 6, 'grey') for s in (1, -1)]; [B.lathe([(.07, 0), (.1, .3), (.24, .8), (.26, .84), (.2, .84), (.05, .3)], s*.6, 22.3, -42.9, 'z', 16, 'brass') for s in (1, -1)]


# ---- the tubs of her pom-poms ----------------------------------------------------------------------------------------------------------------
def tubs(out):
    B = P('Pom_Pom_Tubs'); out.append(B); B.crease = 28
    for sg in (1, -1):
        # abreast her funnel: a round tub flared up from its trunk, its screen, its lockers
        x, z, v, _ = PM[0]; x *= sg; B.lathe([(1.25, SD-.02), (1.25, 11.9), (2.72, v-.35), (2.78, v-.2), (2.78, v), (0, v)], x, 0, z, 'y', 56, 'grey'); B.lathe([(1.33, SD), (1.33, SD+.24), (1.25, SD+.26)], x, 0, z, 'y', 40, 'dark'); B.lathe([(2.7, v+.006), (0, v+.006)], x, 0, z, 'y', 48, 'deck')
        shield(B, ring_of(x, z, 2.78, 0, 2*pi, 48)[:-1], v-.02, v+1.1, closed=True, every=1.1); [B.ring(1.26+(k*.0), .02, x, h, z, 'y', 40, 4, 'grey') for k, h in enumerate((11.2,))]
        for i in range(12): a = 2*pi*i/12; B.beam((x+1.28*math.cos(a), 11.9, z+1.28*math.sin(a)), (x+2.72*math.cos(a), v-.36, z+2.72*math.sin(a)), .05, .08, 'grey')
        for a in (2.6, 3.3, 4.0): pass
        B.push(T(x, 0, z) @ RY(sg*2.4)); B.door(0, SD+.15, 1.2, 'z+', .6, 1.3); B.pop()
    # her director for them, on a pillar between the funnel and the tubs
    # abaft her mainmast: one broad platform for two, its screen drawn round it, standing out over the house on knees
    v = PM[1][2]; hf = [(3.0, -79.2), (6.0, -78.9), (7.2, -77.6), (7.3, -73.8), (6.4, -72.0), (3.4, -71.3), (0, -71.3)]; pl = hf[:-1]+[(-x, z) for x, z in hf[:-1][::-1]]; deck_plate(B, pl, v, .12)
    B.loft([[(x*.80, SD-.02, -75.4+(z+75.4)*.82) for x, z in pl], [(x*.84, 11.4, -75.4+(z+75.4)*.86) for x, z in pl], [(x, v-.12, z) for x, z in pl]], 'grey', caps=False); footband(B, [(x*.80, -75.4+(z+75.4)*.82) for x, z in pl], SD); shield(B, pl, v-.02, v+1.12, closed=True, every=1.1)
    for sg in (1, -1):
        B.push(T(sg*5.72, 0, -75.6) @ RY(sg*pi/2)); [B.port(e, 11.35, .0, 'z+', .15) for e in (-1.6, 1.4)]; B.pop()
        for x, z in ((1.0, -78.3), (1.0, -72.4)): ready_box(B, sg*x, v, z, 1.1, .85, .5, 0)


# ---- her boats, on her shelter deck abaft the funnel -------------------------------------------------------------------------------------------
def boats(out):
    B = P('Boats'); out.append(B); D = SD
    for x, z, l, b, h, kind in ((5.75, -59.0, 14.2, 3.1, 1.75, 'cabin'), (-5.75, -59.0, 14.2, 3.1, 1.75, 'cabin'), (2.1, -59.2, 12.6, 2.9, 1.5, 'open'), (-2.1, -59.2, 12.6, 2.9, 1.5, 'open')):
        launch(B, x, D+.6, z, l, b, h, 0, cover=False, cabin=kind == 'cabin')
        for e in (-.32, 0, .32): B.box(b*.86, .22, .26, x, D+.11, z+l*e, .02, 'wood'); [B.beam((x+s*b*.42, D+.05, z+l*e), (x+s*b*.47, D+1.0, z+l*e), .14, .14, 'wood') for s in (1, -1)]
    for sg in (1, -1):
        # the steam pinnaces' funnels, hinged; her cutters turned in on her upper deck at their davits, abreast her tower
        B.lathe([(.2, 0), (.2, 1.5), (.24, 1.55), (.24, 1.62), (.17, 1.62), (.17, 1.2)], sg*5.75, D+2.2, -57.4, 'y', 16, 'grey') if sg > 0 else None
        for x, z in ((3.95, -52.4), (4.0, -66.0)): mushroom(B, sg*x, D, z, .28, .8)
        ready_box(B, sg*1.6, D, -52.2, 1.2, .9, .55, 0)
    for s, z, cov in ((-1, -26.6, False),):
        v = on(12, z)+.55; x = 12.1; B.whaleboat(s*x, v, z, 8.4, 2.4, 1.1, cover=cov, gripes=(-2.4, 2.4)); [B.box(1.9, .42, .24, s*x, v-.32, z+e, .02, 'wood') for e in (-2.4, 2.4)]
        for e in (-3.3, 3.3): a = s*(ME(z+e)-.8); d = on(14, z+e); B.lathe([(.26, 0), (.26, .1), (.16, .3), (.15, .9), (0, .9)], a, d, z+e, 'y', 14, 'grey'); B.tube([(a, d+.2, z+e), (a, d+2.6, z+e), (a-s*.14, d+3.2, z+e), (a-s*.6, d+3.6, z+e), (a-s*2.3, d+3.75, z+e)], .1, 10, 'grey'); B.cube(.14, .26, .14, a-s*2.3, d+3.6, z+e, 'dark'); B.rod((a-s*2.3, d+3.5, z+e), (a-s*2.3, v+1.25, z+e), .014, 4, 'rail')


# ---- her mainmast: a tripod, her derrick on it --------------------------------------------------------------------------------------------------
MM, MS = -68.2, 30.6


def mainmast(out):
    M_ = P('Mainmast'); out.append(M_); M_.crease = 28; M_.tube([(0, SD, MM), (0, MS+1.2, MM)], .46, 28, 'grey'); M_.lathe([(.85, 0), (.85, .12), (.55, .26), (0, .26)], 0, SD, MM, 'y', 28, 'grey'); lg = lambda q, v: (q*lerp(2.5, .3, (v-SD)/(28.0-SD)), v, lerp(-73.0+1.2, -68.75, (v-SD)/(28.0-SD)))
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
    for q in (1, -1): [M_.rod((q*.16, y, MM+.5), tuple(b+Vector((q*.12, .2, -e))), .016, 4, 'rail') for y, e in ((28.4, .2), (26.8, .4), (24.9, .9))]; M_.rod(tuple(b+Vector((q*.1, 0, 0))), (q*.9, 20.05, -51.1), .016, 4, 'rail')
    [M_.cyl(.22, .4, 0, y, MM+.62, 'x', 16, .02, 'dark') for y in (28.4, 26.8, 24.9)]; M_.rod(tuple(b), (0, 15.6, -51.9), .02, 5, 'rail'); M_.box(.3, .5, .24, 0, 15.4, -51.9, .04, 'dark'); M_.tube([(0, 15.15, -51.9), (.12, 15.0, -51.9), (0, 14.85, -51.9), (-.13, 14.98, -51.9)], .035, 6, 'dark')


# ---- her after director, the screen of her after 4.7-inch ----------------------------------------------------------------------------------------
def after(out):
    B = P('After_Superstructure'); out.append(B); B.crease = 28; z = -80.9
    B.lathe([(1.75, SD-.02), (1.75, 13.6), (1.62, 13.65), (1.62, 14.0), (0, 14.0)], 0, 0, z, 'y', 48, 'grey'); B.lathe([(1.85, SD), (1.85, SD+.24), (1.75, SD+.26)], 0, 0, z, 'y', 44, 'dark'); B.ring(1.77, .024, 0, 12.2, z, 'y', 44, 4, 'grey'); dct(B, 14.3, z, -1)
    B.push(T(0, 0, z) @ RY(pi)); B.door(.5, SD+.15, 1.7, 'z+', .62, 1.55); B.pop(); [(B.push(T(0, 0, z) @ RY(a)), B.port(0, 12.0, 1.75, 'z+', .15), B.pop()) for a in (1.9, -1.9)]
    # the round post for the pom-poms' director, before it
    B.lathe([(.8, SD), (.8, 14.6), (1.3, 15.2), (1.36, 15.3), (1.36, 15.4), (0, 15.4)], 0, 0, -77.2, 'y', 36, 'grey'); shield(B, ring_of(0, -77.2, 1.34, 0, 2*pi, 28)[:-1], 15.35, 16.4, closed=True, every=1.1); pomdir(B, 0, 15.4, -77.2, pi)
    rails(B, [(6.1, -80.0), (4.5, -82.6), (-4.5, -82.6), (-6.1, -80.0)], SD, closed=False, every=1.4)
    S_ = [(0, -90.3), (1.6, -90.3), (4.4, -89.9), (5.9, -88.4), (6.2, -85.6), (5.6, -82.6), (4.7, -82.4)]; q = S_[::-1]; pts = [(-x, zz) for x, zz in q]+S_[1:]; k = len(pts)
    B.wall(pts, lambda x, zz: on(x, zz)-.05, lambda x, zz: on(x, zz)+1.15, .05); B.tube([(x, on(x, zz)+1.15, zz) for x, zz in pts], .045, 6, 'grey'); [B.beam((lerp(a[0], b[0], t), on(*a), lerp(a[1], b[1], t)), (lerp(a[0], b[0], t), on(*a)+1.1, lerp(a[1], b[1], t)), .06, .07, 'grey') for a, b in zip(pts, pts[1:]) for t in (.2, .6)]
    for sg in (1, -1):
        for x, zz, a in ((1.0, -83.6, 0), (1.0, -89.4, 0), (5.65, -86.0, sg*pi/2)): ready_box(B, sg*x, on(x, zz), zz, 1.0, .85, .5, a)
        x, _, _, _ = FO[2]; B.lathe([(1.35, -.1), (1.35, .05), (0, .05)], sg*x, on(x, -86.2), -86.2, 'y', 48, 'grey')


# ---- her crane, beside the conning tower to port ------------------------------------------------------------------------------------------------
def crane_(out):
    C = P('Crane'); out.append(C); C.crease = 28; x, z = 6.9, -14.0; b = on(x, z)
    C.lathe([(1.2, -.1), (1.2, .12), (1.0, .2), (.95, 1.0), (1.1, 1.1), (1.1, 1.25), (0, 1.25)], x, b, z, 'y', 40, 'grey'); C.bolts(20, 1.1, x, b+.12, z, r=.026); a = Vector((10.9, b+1.75, -31.4)); h = Vector((x, b+2.0, z)); d = a-h; yaw = math.atan2(d.x, d.z); l = math.hypot(d.x, d.z)
    with C.at(T(x, b+1.25, z) @ RY(yaw)):
        C.box(2.0, .24, 2.2, 0, .12, 0, .04, 'grey'); C.box(1.5, 1.4, 1.1, 0, .9, -.6, .05, 'grey'); [C.box(1.0, .5, .05, 0, 1.0, -1.16, .02, 'dark') for _ in (0,)]; [C.side([(-.9, .2), (1.1, .2), (1.0, .8), (.1, 2.3), (-.35, 2.3)], .09, q*.88, mat='grey') for q in (1, -1)]; C.cyl(.32, 1.4, 0, .75, .4, 'x', 20, .02, 'dark'); C.cyl(.1, 1.8, 0, 2.2, -.1, 'x', 12, .01, 'dark')
        n = 18; N = [(lerp(.8, l, i/n), lerp(.7, .35, i/n)+.55*math.sin(pi*i/n*.9), lerp(.72, .2, i/n), .16+.42*math.sin(pi*min(1, (i+1.5)/(n+1.5)))) for i in range(n+1)]; c = lambda i, q, e: (q*N[i][2], N[i][1]+.2+e*N[i][3], N[i][0])
        for q in (1, -1):
            for e in (1, -1): C.tube([c(i, q, e) for i in range(n+1)], .065, 8, 'grey')
            for i in range(n): C.beam(c(i, q, -1), c(i, q, 1), .055, .055, 'grey'); C.beam(c(i, q, 1 if i % 2 else -1), c(i+1, q, -1 if i % 2 else 1), .045, .045, 'grey')
            C.rod((q*.2, 2.2, -.1), (q*.15, N[-1][1]+.4, l-.3), .016, 4, 'rail')
        for i in range(n+1):
            for e in (1, -1): C.beam(c(i, 1, e), c(i, -1, e), .045, .045, 'grey')
        [C.lathe([(.34, -.035), (.34, .035), (.28, .03), (.28, -.03), (.34, -.035)], q*.12, N[-1][1]+.2, l, 'x', 20, 'dark') for q in (1, -1)]
    C.box(.7, 1.45, .3, 10.75, b+.72, -30.8, .04, 'grey'); C.box(1.3, .12, .5, 10.75, b+1.5, -30.8, .03, 'wood')


# ---- her quarterdeck -------------------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    Q = P('Quarterdeck'); out.append(Q)
    for x, z, y, _ in SX:                                                       # the rings under her 6-inch turrets
        for sg in (1, -1): b = on(x, z); Q.lathe([(2.36, b-.2), (2.36, y-.22), (2.44, y-.2), (2.44, y-.14), (0, y-.14)], sg*x, 0, z, 'y', 60, 'grey'); Q.lathe([(2.42, b-.2), (2.42, b+.22), (2.36, b+.24)], sg*x, 0, z, 'y', 60, 'dark'); (Q.push(T(sg*x, 0, z) @ RY(sg*pi/2)), Q.rungs(0, b+.3, y-.3, 2.36, 'z+', .4, .32, .1), Q.port(1.2, b+1.2, math.sqrt(2.36**2-1.44), .0, .14), Q.pop()) if y-b > 1.5 else None
    # the quarterdeck pom-pom's screen, a shelter before it
    S_ = [(2.3, -95.7), (3.0, -97.4), (3.0, -100.4), (1.7, -102.2)]; pts = [(x, z) for x, z in S_]+[(-x, z) for x, z in S_[::-1]]; Q.wall(pts, lambda x, z: on(x, z)-.05, lambda x, z: on(x, z)+1.2, .05); Q.tube([(x, on(x, z)+1.2, z) for x, z in pts], .045, 6, 'grey'); [Q.beam((lerp(a[0], b[0], t), on(*a), lerp(a[1], b[1], t)), (lerp(a[0], b[0], t), on(*a)+1.15, lerp(a[1], b[1], t)), .06, .07, 'grey') for a, b in zip(pts, pts[1:]) for t in (.25, .75)]
    b = on(0, -94.8); Q.box(4.6, 1.75, 1.7, 0, b+.86, -94.8, .05, 'grey'); Q.box(4.8, .08, 1.9, 0, b+1.77, -94.8, .02, 'grey'); [Q.door(e, b+.08, -95.66, 'z-', .66, 1.5) for e in (-1.2, 1.2)]; Q.lathe([(1.7, -.1), (1.7, .09), (0, .09)], 0, on(0, -99.2), -99.2, 'y', 52, 'grey')
    for sg in (1, -1):
        for x, z, r, h in ((12.6, -18.0, .36, .85), (13.8, -29.6, .36, .85), (13.4, -47.4, .36, .8), (14.3, -57.6, .34, .7), (13.4, -67.4, .34, .7), (8.8, -83.6, .36, .85), (7.4, -92.4, .36, .85), (1.4, -92.6, .34, .8), (2.0, -104.2, .28, .75)): mushroom(Q, sg*x, on(x, z), z, r*.85, h)
        for x, z, a in ((11.4, -21.6 if sg < 0 else -19.4, 0), (12.0, -44.6, 0), (9.6, -81.2, sg*.5), (4.4, -92.6, 0)): ready_box(Q, sg*x, on(x, z), z, 1.2, .9, .55, a)
        for x, z in ((11.6, -38.2), (10.4, -83.8+.0), (3.6, -91.9)): hatch(Q, sg*x, on(x, z), z, 1.0, 1.5)
        x, z = sg*(ME(-91)-.7), -91.0; v = on(7, z); Q.lathe([(.2, 0), (.2, .08), (.12, .3), (.11, .9), (0, .9)], x, v, z, 'y', 14, 'grey'); Q.tube([(x, v+.2, z), (x, v+2.6, z), (x+sg*.2, v+3.1, z), (x+sg*.9, v+3.3, z), (x+sg*1.4, v+3.2, z)], .085, 9, 'grey')
        hosereel(Q, sg*13.6, on(13.6, -44.2), -44.2, sg*pi/2, .34, .5); cable_drum(Q, sg*6.4, on(6.4, -90.6), -90.6, 0, .6, .9) if False else None; paravane_(Q, sg*(ME(-32)-1.4), on(14, -31)+.62, -30.6, 0.0) if False else None
    capstan(Q, 0, -92.6, .8); a, b = -105.2, on(0, -105.2); e = .78; Q.tube([(e, b, a), (e, b+8.0, a-.5)], .065, 8, 'grey'); [Q.rod((x, b, a+z), (e, b+2.9, a-.2), .03, 5, 'grey') for x, z in ((.61, 1.3), (1.1, .6))]; Q.lathe([(.1, 0), (.14, .08), (0, .16)], e, b+8.0, a-.5, 'y', 12, 'grey')
    K_.gear(Q, [FR_(z) for z in (-103.4, -94, -78, -50, -28)], [FR_(z) for z in (-101.6, -84.6, -46.4)])
    zz = [lerp(-106.0, -20.0, i/60) for i in range(61)]
    for sg in (1, -1): rails(Q, [(sg*(ME(z)-.14), z) for z in zz], lambda x, z: MD(x, z)-.01, closed=False, every=1.8, holes=[(sg*ME(-77.4), -77.4, .9)])


# ---- her rigging -------------------------------------------------------------------------------------------------------------------------
def rigging(out):
    w = P('Rigging'); out.append(w)
    def span(A, B, sag=.5, r=.012, n=10):
        A, B = Vector(A), Vector(B); w.tube([A+(B-A)*(i/n)-Vector((0, 4*sag*(i/n)*(1-i/n), 0)) for i in range(n+1)], r, 4, 'rail')
        for t in (.06, .94): c = A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.26), (.05, -.2), (.03, -.1), (.05, 0), (.03, .1), (.05, .2), (0, .26)], ax='y', seg=7, mat='dark'); w.pop()
    f, m = -32.7, -69.3
    for q in (1, -1):
        for a, b in ((3.4, 3.2), (1.8, 1.7)): span((q*a, 37.45, f-.2), (q*b, 37.05, m-.2), 1.1)
        span((q*2.6, 41.45, f-.2), (q*2.4, 40.65, m-.2), 1.2)
        for t in (.5, .66, .82): w.rod((q*6.9*t, MS-.5, MM+1.2), (q*(3.6+2.0*(t-.4)), SD+1.0, -69.9), .008, 3, 'rail')
        w.rod((q*.2, 41.0, f), (q*2.2, AA+.1, -31.6), .014, 4, 'rail'); w.rod((q*.2, 39.0, m), (q*2.2, MS+.05, -71.3), .014, 4, 'rail'); w.rod((q*.4, MS-.3, MM), (q*7.3, SD+.05, -64.6), .016, 4, 'rail')
        for t in (5.6, 6.6, 7.6): w.rod((q*t, DP-.7+.083*(t-3.2), -18.6-.185*(t-3.2)), (q*(4.0+.25*(t-5)), PJ+1.2, -20.4), .008, 3, 'rail')
        for e in (-1, 1): w.rod((q*2.0, FT1-.7, FZ+e*1.6), (q*(7.4 if e < 0 else 9.3), SD+(.05 if e < 0 else .1), FZ+(e*3.8 if e < 0 else 5.2)), .012, 3, 'rail')
    span((0, 48.6, f), (0, 48.4, m), 1.4); span((0, 48.2, m), (.78, on(0, -105.2)+7.8, -105.65), 1.0); span((0, 42.0, f), (0, on(0, 103)+1.8, 103.4), 1.6); w.rod((0, on(0, 103.4), 103.4), (0, on(0, 103.4)+1.9, 103.4), .04, 6, 'grey')
