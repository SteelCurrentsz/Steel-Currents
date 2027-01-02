# Renown (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
"""Steel Currents: Naval Battles. HMS Renown late in the war: six 15-inch in three twins, twenty 4.5-inch in ten low domed houses, four eight-barrelled pom-poms
(one on B turret's roof) and her Oerlikons, twin and single; her tall tower, two capped funnels, a waist full of boats where her aeroplanes had been.

Her upperworks, guns and decks are traced off five pictures of her the owner supplied on 2 Jan 2027 (renown_up.py: how, and every height). Her hull is as it was:
*measured* off the Office of Naval Intelligence's side view and plan of her (ONI 201, to scale) and her official rig drawing of October 1939 (National Maritime Museum,
Greenwich), her sections *worked out* (renown_lines.py). Plain plate, as the pictures have her: nothing is hung on a wall they do not show. What her sister takes from
this file (repulse.py: her side, forecastle and barbettes as they were drawn first) stands after her own. Metres: z from her middle, y from her waterline. Her big
searchlights are the game's own (shared/lampSeats.js)."""
from common import *
import renown_lines as RL
from renown_lines import L, STATIONS, STERN, DR, FIN, ZB, F as FR
from parts import bilge_keel, rudder
from usn_cruiser import pole, yard_on, launch
from usn_battleship import side
from decks import Deck
from kriegsmarine import *
from royalnavy import *
import guns as light
import random
import royalnavy as rn
import renown_up as UP_
import bismarck as bk
from bismarck import fit, footband, knees, wall_at, capstan, ov, shield
from kgv import dct, hacs4, starfish, ladder, raft_wall, panes, front, lobe, both, slab, crane_rn, trunk_, X_

K_ = Deck(L, None); MD, ME = K_.MD, K_.ME
def on(x, z): return MD(x, z)
bk.on = on
SH = lambda z: MD(ME(z), z)
S = 9.95; FT_ = .3048                                                          # shelter deck
UP_.on, UP_.ME, UP_.SH = on, ME, SH

# ---- her mountings ------------------------------------------------------------------------------------------
KINDS = UP_.guns({**rn.KINDS, 'aa1': light.KINDS['aa1']})
TT = [(61.4, 9.45), (45.5, 12.45), (-78.4, 6.35)]                                              # where her sister's turrets stand; her own are UP_.NT
Q45 = [(10.35, 14.3), (10.75, 7.5), (11.05, .7), (11.0, -39.7), (10.2, -46.6)]                        # trained abeam: ahead or astern each looks into the next
SEATS = [('bl15m', 'Turret_1', 0, UP_.NT[0][1], UP_.NT[0][0], 0), ('bl15mu', 'Turret_2', 0, UP_.NT[1][1], UP_.NT[1][0], 0), ('bl15mw', 'Turret_3', 0, UP_.NT[2][1], UP_.NT[2][0], pi), ('pom8', 'Pom_A', 0, S+.95, -65.9, pi), ('pom8', 'Pom_B', 0, UP_.NT[1][1]+3.0, UP_.NT[1][0]-2.3, 0)]
OT = [(10.0, -24.5, 9.66), (8.9, -27.7, 9.66), (13.3, -22.9, 8.72), (13.3, -27.0, 8.72), (5.1, 4.1, 16.08), (7.3, -10.8, 13.57), (6.1, -13.0, 15.52), (5.35, 21.7, 15.17), (5.9, 11.3, 12.77), (4.5, -60.6, 10.02), (4.35, -56.3, 12.06)]     # her twins
OS = [(2.25, 10.5, 16.47), (4.5, 16.8, 12.77), (5.7, 26.5, 17.4), (9.0, 25.4, 10.02), (3.7, -43.9, 12.77), (4.9, -49.2, 12.77)]                                     # her singles
for s_, n_ in ((1, 'P'), (-1, 'S')):
    for i, (x, z) in enumerate(Q45): SEATS.append(('qf45', f'Four_{n_}{i+1}', s_*x, S+.03, z, s_*pi/2))
    SEATS.append(('pom8', f'Pom_{n_}1', s_*7.1, 15.95, -2.3, 0))
    for i, (x, z, y) in enumerate(OT): SEATS.append(('oer2', f'Twin_{n_}{i+1:02d}', s_*x, y, z, s_*pi/2))
    for i, (x, z, y) in enumerate(OS): SEATS.append(('aa1', f'Oer_{n_}{i+1:02d}', s_*x, y, z, s_*pi/2))
SEATS += [('oer2', 'Twin_C01', 0, 17.52, -1.4, pi/2), ('oer2', 'Twin_C02', 0, 12.77, -48.3, pi/2), ('aa1', 'Oer_C01', 0, 12.73, -60.6, pi)]
SEATS.sort(key=lambda s: s[1])

SHEET = {'main': ['bl15m', 'bl15mu', 'bl15mw'], 'sec': ['qf45'], 'names': ['A', 'B', 'Y'], 'on': {'Pom_B': 'B'}, 'aa': [
    ('pom8', '2-pdr Mk VIII octuple', 40, .5, 3400, 'pompom', (-.17, 1.40), ['Her four eight-barrelled pom-poms: one a side in the sponsons between her funnels, one on the', "roof of B turret, which rides round with it, one at the after end of her shelter deck."]),
    ('oer2', '20mm Oerlikon twin Mk V', 20, .12, 1800, 'oer2', (-.17, 1.48), ['Her twenty-four twin Oerlikons: on the platforms of her waist, round her funnels, her bridge', 'and her after superstructure.']),
    ('aa1', '20mm Oerlikon', 20, .12, 1800, 'oer', (-.17, 1.48), ['Her thirteen single Oerlikons: about her tower, her shelter deck and her after superstructure.'])]}
VIEWS = {'plan': ((-900, 14, -2), (0, 18, -2), 6.9), 'bow': ((100, 35, 196), (0, 8, 34), 32), 'quarter': ((-104, 41, -200), (0, 8, -32), 32), 'port': ((360, 20, 0), (0, 12, 0), 42), 'stbd': ((-360, 20, 0), (0, 12, 0), 42), 'top': ((0, 370, 0), (0, 0, .01), 40), 'bridge': ((36, 30, 74), (0, 17, 30), 36),
         'brsd': ((46, 22, 28), (0, 18, 24), 40), 'brbk': ((-32, 36, -4), (0, 19, 24), 40), 'brfr': ((6, 20, 76), (0, 18, 34), 30), 'mid': ((52, 34, 2), (0, 12, -10), 46), 'mid2': ((-46, 34, -46), (0, 12, -14), 46), 'after': ((34, 28, -84), (0, 11, -52), 40), 'aftp': ((44, 16, -52), (0, 12, -50), 40), 'side': ((70, 11, 6), (12, 7, -2), 50), 'under': ((46, -20, -166), (0, -5, -100), 34),
         'fcsl': ((26, 26, 134), (0, 7, 92), 40), 'stern': ((34, 20, -164), (0, 5, -98), 34), 'fun': ((30, 34, -24), (0, 17, -2), 44), 'top_': ((20, 40, 48), (0, 27, 27), 32)}
FACE_EACH = (4.5, 47, -73, 58, 20)
LAMPS = [(3.15, 17.95, 7.55, 1)]


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=44, up=9, across=12); H.crease = 40; out.append(H); U = UP_
    dk(top, lambda z: 'deck' if z > 82.5 or -20.0 < z < -2.5 else 'wood'); dk(low, lambda z: 'wood')
    underwater(out); U.sides(out, L, DR, lambda y: L.z(L.stem((y+DR)/FT_))); U.forecastle(out, on); U.barbettes(out, on); U.shelter(out, on); U.second(out); U.tower(out); U.foremast(out); U.funnels(out); U.block(out); U.boats(out); U.cranes(out); U.after(out); U.mainmast(out); U.quarterdeck(out, on); U.rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'bl15m': 28, 'bl15mu': 28, 'bl15mw': 28, 'qf45': 28, 'pom8': 30, 'aa1': 35, 'oer2': 30})


# ---- below her waterline -------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); Y = lambda h: h-DR
    m = 1/FT_; K_.screws(K, [(5.2*m, FR(-60), 1.9*m, 6.5*m, FR(-94.2), 2.95*m, ((FR(-92.0), 4.3*m, 6.0*m),), 8.0), (2.2*m, FR(-79), 1.75*m, 2.75*m, FR(-105.2), 2.35*m, ((FR(-103.0), 1.1*m, 3.0*m),), 8.0)])
    # her after deadwood: a thin blade down to her keel's line, cut up before her rudder; the rudder balanced behind it
    m = len(FIN); hi = [(z, RL.k(FR(z))+.8) for z in (-108.4, -105, -101, -97, -92, -87, -82, -77)]; o = [(z, Y(h)) for z, h in FIN+hi]
    for q in (1, -1): K.add([(q*(.03 if j < m else .4), y, z) for j, (z, y) in enumerate(o)], [tuple(range(len(o)))[::1 if q < 0 else -1]], 'hull')
    K.tube([(0, Y(h), z) for z, h in FIN], .07, 8, 'hull')
    rudder(K, [(-7.75, -105.9), (-6.2, -106.0), (-3.0, -107.4)], [(-7.75, -112.6), (-5.6, -113.4), (-2.35, -113.6)], .62, x=0); K.lathe([(.42, -3.4), (.42, -2.0)], 0, 0, -109.0, 'y', 22, 'hull')
    bilge_keel(K, L, -42, 38, y=lambda z: -6.3+.0011*abs(z)**1.6, d=.75)


# ======================================== what her sister takes from her (repulse.py) ==============================================
zz_ = lambda a, b, n: [lerp(a, b, i/n) for i in range(n+1)]


# ---- on her side ---------------------------------------------------------------------------------------------------------
def sides(out):
    F = P('Hull_Fittings'); out.append(F); F.tube([(0, y, L.z(L.stem((y+DR)/FT_))+.02) for y in [lerp(-7.4, 9.7, i/24) for i in range(25)]], .1, 8, 'hull'); up = [lerp(ZB, 120.4, i/120) for i in range(121)]; lo = [lerp(-120.4, ZB-.05, i/60) for i in range(61)]
    for sg in (1, -1):
        for zz in (up, lo):
            F.tube([(sg*(ME(z)+.015), SH(z)+.012, z) for z in zz], .06, 6, 'grey'); F.tube([(sg*(ME(z)-.32), MD(ME(z)-.32, z)+.05, z) for z in zz[2:-2]], 1, mat='grey', sq=(.06, .1))
        # the lip along the head of her belt and the seams of its plates over her bulge; the bulge's own top seam
        F.tube([(sg*(L.half(z, 3.0)+.02), 3.0, z) for z in [lerp(-72, 66, i/90) for i in range(91)]], 1, mat='grey', sq=(.1, .1))
        for z in range(-68, 66, 8): F.tube([(sg*(L.half(z, v)+.012), v, z) for v in (2.35, 2.65, 2.95)], 1, mat='grey', sq=(.03, .1))
        for z0, z1, n, v in ((-117, -56, 24, 3.2), (-46, 104, 40, 4.05), (-46, 116, 46, 5.95), (62, 112, 12, 3.0)): [side_port(F, L, sg, z, v+max(0, (SH(z)-(5.0 if z < ZB else 7.2))*.6), .16) for z in [lerp(z0, z1, i/(n-1)) for i in range(n)] if not (-51 < z < -46 or -15.5 < z < -9.5 or 100 < z < 108)]
        for z in (92, 52, 20, -33, -60, -92):                                                          # rungs up her side
            v = 2.4 if abs(z) < 70 else .8
            while v < SH(z)-.3: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.11), v, z-.2), (sg*(x+.11), v, z+.2), (sg*(x-.02), v, z+.2)], .017, 4, 'rail'); v += .36
        for z in range(-104, 104, 12): h = 5.3 if z > ZB else 3.6; F.tube([(sg*(L.half(z, h)-.05), h, z), (sg*(L.half(z, h)+.1), h-.1, z), (sg*(L.half(z, 2.6)+.1), 2.6, z)], .05, 6, 'grey')
        # the doors of her torpedo tubes: a pair of them a side at each of her two broadside rooms
        for z in (-12.5, -48.4):
            for e in (-.9, .9):
                v, zz = 4.35, z+e; x = L.half(zz, v); nx = math.atan2(L.half(zz-.5, v)-L.half(zz+.5, v), 1.0)
                with F.at(T(sg*(x+.0), v, zz) @ RY(sg*(pi/2-nx))): F.lathe([(.46, -.05), (.46, .05), (.4, .08), (0, .1)], 0, 0, 0, 'z', 30, 'grey'); F.ring(.4, .03, 0, 0, .07, 'z', 28, 5, 'dark'); [F.beam((q*.18, .52, .06), (q*.18, .1, .12), .07, .05, 'grey') for q in (1, -1)]; F.cyl(.04, .5, 0, .5, .08, 'x', 10, .008, 'dark'); F.bolts(12, .43, 0, 0, .05, r=.018) if False else None
        # her soil pipes' trunks, her accommodation ladders
        for z in (-6.0, 24.2): F.beam((sg*(L.half(z, 6.6)+.1), 6.7, z), (sg*(L.half(z, 2.6)+.12), 2.55, z), .26, .5, 'grey')
        for z0, z1 in ((-22.5, -31.5), (-84.0, -90.0)):
            v = SH(z0)-.1; vv = 2.3; F.stairs((sg*(max(L.half(z1, vv), ME(z0))+.62), vv, z1), (sg*(ME(z0)+.62), v, z0), .75); o = side([(ME(z0)-.02, z0-.1), (ME(z0)+1.1, z0-.1), (ME(z0)+1.1, z0+1.3), (ME(z0)-.02, z0+1.3)], sg); deck_plate(F, o, v+.03, .07); lines_on(F, [(sg*(ME(z0)+1.05), z0-.1), (sg*(ME(z0)+1.05), z0+1.25)], v+.03, h=.95, every=1.2)
        F.tube([(sg*(L.half(z, 6.6)+.24), 6.6, z) for z in [lerp(60, 44, i/8) for i in range(9)]], .13, 10, 'wood'); [F.cube(.42, .12, .14, sg*(L.half(z, 6.6)+.1), 6.42, z, 'grey') for z in (58, 52, 46)]
        # her anchors in their hawses: two to starboard, one to port
        for z in ((110.6,) if sg > 0 else (110.6, 105.6)):
            v = SH(z)-1.95; x = L.half(z, v); a = math.atan2(L.half(z-.6, v)-L.half(z+.6, v), 1.2); b = math.atan2(L.half(z, v+.5)-L.half(z, v-.8), 1.3)
            with F.at(T(sg*(x+.1), v, z) @ RY(sg*(pi/2-a)) @ RX(b)):
                F.lathe([(.74, -.24), (.9, -.1), (.9, .05), (.7, .15), (.6, .02), (.6, -.2)], 0, .1, 0, 'z', 26, 'grey'); F.lathe([(.6, 0), (0, 0)], 0, .1, 0, 'z', 20, 'black'); F.beam((0, .1, .12), (0, -1.75, .2), .3, .28, 'dark'); F.box(1.9, .42, .36, 0, -1.82, .22, .06, 'dark')
                for q in (-1, 1): F.side([(.06, -1.76), (.42, -1.76), (.37, -.85), (.24, -.5), (.09, -.85)], .3, q*.74, mat='dark')
    for sg in (1, -1): F.rod((sg*.3, SH(-120)+.0, -121.0), (sg*.3, .9, -120.95), .03, 6, 'rail')
    [F.rod((-.3, .9+.34*i, -121.05), (.3, .9+.34*i, -121.05), .018, 5, 'rail') for i in range(13)]


# ---- her forecastle ---------------------------------------------------------------------------------------------------------
def breakwater(F, q, hh, sg):
    """A bent plate across her deck, its head leaning a little forward, brackets behind it."""
    q = [(sg*a, b) for a, b in q]; F.wall(q, lambda a, b: on(a, b)-.05, lambda a, b: on(a, b)+hh(b), .05); F.tube([(a, on(a, b)+hh(b), b) for a, b in q], .05, 6, 'grey')
    for (a, b), (c, d) in zip(q, q[1:]):
        l = math.dist((a, b), (c, d)); nx, nz = (d-b)/l, -(c-a)/l; s_ = -1 if nz > 0 else 1; k_ = max(1, int(l/1.3))
        for i in range(k_): t = (i+.5)/k_; x, z = lerp(a, c, t), lerp(b, d, t); F.rod((x, on(x, z)+hh(z)*.9, z), (x+nx*s_*.8, on(x, z)+.02, z+nz*s_*.8), .035, 6, 'grey')


def forecastle(out):
    F = P('Forecastle'); out.append(F); X, Z = 1.95, 91.6
    for sg in (1, -1):
        h, w = (sg*2.9, 109.6), (sg*X, Z+1.6); n = 34; F.cable([(lerp(h[0], w[0], i/n), on(2.6, lerp(h[1], w[1], i/n))+.15, lerp(h[1], w[1], i/n)) for i in range(n+1)]+[(sg*(X-.3), on(1.6, Z-1.6)+.3, Z-1.7), (sg*1.3, on(1.2, Z-3.0)+.2, Z-3.4)], .11)
        F.lathe([(.7, 0), (.7, .18), (.5, .33), (.32, .33), (.32, .02), (0, .02)], sg*1.3, on(1.2, Z-3.8), Z-3.8, 'y', 24, 'grey'); capstan(F, sg*X, Z, .95)
        F.lathe([(1.0, -.02), (1.05, .1), (.85, .22), (.6, .22), (.55, .02), (0, .02)], sg*3.05, on(3.0, 110.2), 110.2, 'y', 28, 'grey')               # the hawsepipe's mouth in her deck
        for z in (105.4, 100.2): xx = lerp(h[0], w[0], (h[1]-z)/(h[1]-w[1])); F.box(.56, .36, 1.1, xx, on(2.6, z)+.2, z, .04, 'grey'); F.beam((xx, on(2.6, z)+.34, z), (xx, on(2.6, z)+.74, z-.44), .09, .09, 'dark')
        o = [(sg*(lerp(2.9, X, (109.6-z)/16)+e), on(2.6, z)+.02, z) for z, e in [(109, .75), (104, .75), (99, .75), (93.4, .9)]+[(93.4, -.8), (99, -.7), (104, -.7), (109, -.75)]]; F.add(o, [tuple(range(8)) if sg < 0 else tuple(range(8))[::-1]], 'deck')
        for x, z, r, hh in ((1.0, 115.4, .28, .85), (2.9, 114.0, .28, .85), (5.0, 97.0, .4, 1.0), (6.0, 89.0, .42, 1.1), (7.6, 82.2, .4, 1.0), (4.4, 84.6, .36, .95), (6.4, 77.6, .42, .95), (9.0, 68.4, .4, 1.0), (7.6, 62.6, .42, .95), (9.4, 57.2, .36, .95), (7.6, 53.8, .4, 1.0), (10.4, 49.6, .4, 1.05), (11.2, 42.0, .4, 1.0)): mushroom(F, sg*x, on(x, z), z, r*.85, hh)
        for x, z in ((3.4, 87.0), (5.6, 80.6), (9.0, 53.4), (9.9, 45.0)): hatch(F, sg*x, on(x, z), z, 1.0, 1.4)
        for x, z, a in ((6.0, 73.4, 0), (8.6, 60.2, sg*.3), (6.9, 56.0, 0), (9.2, 47.6, sg*pi/2)): ready_box(F, sg*x, on(x, z), z, 1.2, .9, .55, a)
        for x, z, a in ((7.0, 70.6, sg*.5), (8.0, 50.4, sg*.7)): cable_drum(F, sg*x, on(x, z), z, a, .6, .9)
        x, z = sg*(ME(101.0)-.65), 101.0; v = on(6, z); F.lathe([(.2, 0), (.2, .08), (.12, .3), (.11, .9), (0, .9)], x, v, z, 'y', 14, 'grey'); F.tube([(x, v+.2, z), (x, v+2.3, z), (x+sg*.2, v+2.8, z), (x+sg*.8, v+3.0, z), (x+sg*1.3, v+2.9, z)], .08, 9, 'grey')
        paravane_(F, sg*(ME(38)-1.2), on(12, 38)+.62, 38.0, 0.0); hosereel(F, sg*8.6, on(8.6, 55.2), 55.2, sg*pi/2, .34, .5)
        breakwater(F, [(ME(64.6)-.15, 64.6), (3.3, 73.0), (0, 73.0)], lambda z: lerp(.45, 1.15, min(1, (z-64.6)/8.4)), sg)
    capstan(F, 0, 96.4, .7)
    for x, z, w, l in ((0, 102.6, 1.4, 1.8), (0, 86.4, 1.4, 1.8), (-2.2, 104.6, .8, 1.1), (0, 79.0, 1.3, 1.7)):
        b = on(0, z)+.02; F.loft([[(x-w*.5, b, z-l*.5), (x+w*.5, b, z-l*.5), (x+w*.5, b+.55, z-l*.5), (x-w*.5, b+.55, z-l*.5)], [(x-w*.5, b, z+l*.3), (x+w*.5, b, z+l*.3), (x+w*.5, b+.45, z+l*.3), (x-w*.5, b+.45, z+l*.3)], [(x-.06, b, z+l*.9), (x+.06, b, z+l*.9), (x+.06, b+.08, z+l*.9), (x-.06, b+.08, z+l*.9)]], 'grey')
    a, b = 119.2, on(0, 119.2); F.tube([(.3, b, a), (.3, b+5.6, a+.35)], .055, 8, 'grey'); [F.rod((.3+q*.4, b, a-1.0), (.3, b+2.4, a+.12), .025, 5, 'grey') for q in (1, -1)]
    K_.gear(F, [FR(z) for z in (117, 106, 90, 72, 52)], [FR(z) for z in (113.4, 95, 67, 43)])
    zz = [lerp(34.6, 119.4, i/50) for i in range(51)]
    for sg in (1, -1): lines_on(F, [(sg*(ME(z)-.14), z) for z in zz], lambda x, z: MD(x, z)-.01, every=1.8)


# ---- the rings under her turrets ----------------------------------------------------------------------------------------------
def barbettes(out):
    A = P('Barbettes'); out.append(A); R = 4.9
    for z, y1 in TT:
        fd = 1 if z > 0 else -1; b = on(0, z); K_.barbette(A, FR(z), y1-.17, R, R+.02); A.lathe([(R+.1, b-.3), (R+.1, b+.28), (R+.05, b+.28)], 0, 0, z, 'y', 72, 'dark'); tall = y1-b > 4
        with A.at(T(0, 0, z) @ RY(0 if fd > 0 else pi)):
            for s in (1, -1):
                if tall:
                    for a in (.34, .62, 1.0): trunk(A, R, b, y1-(1.0 if a < 1 else 1.6), s*a, .62, .5)
                    A.push(RY(s*.82)); A.rungs(0, b+.3, y1-.5, R, 'z+', .42, .33, .11); A.pop(); A.push(RY(s*.1)); A.port(0, b+2.9, R, 'z+', .15); A.pop()
                for a, h in ((.75, .85), (1.35, .8), (2.5, .85)): r = R+1.25; mushroom(A, s*r*math.sin(a), on(r*math.sin(a)*s, z+fd*r*math.cos(a)), r*math.cos(a), .24, h) if not (tall and a > 1.5) else None
            if tall: [A.ring(R+.03, .028, 0, lerp(b, y1, t), 0, 'y', 72, 4, 'grey') for t in (.42, .74)]
