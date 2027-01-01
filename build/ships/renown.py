"""Steel Currents: Naval Battles. HMS Renown as she was in 1942, three years after she was rebuilt: six 15-inch in three
twins, twenty 4.5-inch in ten low round houses, three eight-barrelled pom-poms and twenty Oerlikons, her tower bridge, her
hangars either side of her after funnel and the catapult laid across her.

*Measured* off the Office of Naval Intelligence's side view and plan of her (ONI 201, to scale) and her official rig drawing of
October 1939 (National Maritime Museum, Greenwich). *Looked at* for what those two leave out: a plan and a side view in
colour of her in 1942, and photographs. *Worked out*: her sections (renown_lines.py) and the fittings of her walls. Her kit is
her navy's (royalnavy.py), her walls are fitted out as the Bismarck's are (bismarck.py). Metres: z from her middle, y from her
waterline. Her big searchlights are the game's own (shared/lampSeats.js)."""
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
import bismarck as bk
from bismarck import fit, footband, knees, wall_at, capstan, ov, shield
from kgv import dct, hacs4, starfish, ladder, raft_wall, panes, front, lobe, both, slab, crane_rn, trunk_, X_

K_ = Deck(L, None); MD, ME = K_.MD, K_.ME
def on(x, z): return MD(x, z)
bk.on = on
SH = lambda z: MD(ME(z), z)
S, D2, BD, SG, CP, AD = 9.95, 12.85, 13.7, 18.9, 20.75, 23.35         # shelter deck, the deck over it, boat deck, signal deck, compass platform, air defence platform over it
FT1 = 26.0; FT_ = .3048

# ---- her mountings ------------------------------------------------------------------------------------------
KINDS = {**rn.KINDS, 'aa1': light.KINDS['aa1']}
TT = [(61.4, 9.45), (45.5, 12.45), (-78.4, 6.35)]
Q45 = [(10.35, 14.6), (10.75, 7.75), (10.75, .9), (10.3, -40.0), (10.2, -46.6)]                         # trained abeam: ahead or astern each looks into the next
PM = [(6.85, -2.7, 15.95, 0)]; PA = (-63.6, 11.75)
SEATS = [('bl15m', 'Turret_1', 0, TT[0][1], TT[0][0], 0), ('bl15mu', 'Turret_2', 0, TT[1][1], TT[1][0], 0), ('bl15m', 'Turret_3', 0, TT[2][1], TT[2][0], pi), ('pom8', 'Pom_C', 0, PA[1]+.02, PA[0], pi)]
OE = [(8.45, 27.6, S), (4.65, 4.7, D2), (5.85, 10.7, D2), (4.75, 25.6, SG), (4.0, -55.4, S+.55), (7.3, -52.2, S), (3.6, -91.5, None), (2.7, -97.5, None), (10.0, 31.6, S)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z) in enumerate(Q45): SEATS.append(('qf45', f'Four_{s}{i+1}', sg*x, S+.1, z, sg*pi/2))
    for i, (x, z, y, a) in enumerate(PM): SEATS.append(('pom8', f'Pom_{s}{i+1}', sg*x, y+.02, z, a))
    for i, (x, z, y) in enumerate(OE): SEATS.append(('aa1', f'Oer_{s}{i+1:02d}', sg*x, (y if y else on(x, z))+.03, z, sg*pi/2))
    SEATS.append(('aa1', f'Oer_B_{s}', sg*1.9, TT[1][1]+2.78, TT[1][0]-3.6, sg*pi/2))
SEATS.sort(key=lambda s: s[1])

SHEET = {'main': ['bl15m', 'bl15mu'], 'sec': ['qf45'], 'names': ['A', 'B', 'Y'], 'on': {'Oer_B_P': 'B', 'Oer_B_S': 'B'}, 'aa': [
    ('pom8', '2-pdr Mk VIII octuple', 40, .5, 3400, 'pompom', (-.17, 1.40), ['Her three eight-barrelled pom-poms: one a side on the round platforms between her funnels, one', 'at the after end of her shelter deck.']),
    ('aa1', '20mm Oerlikon', 20, .12, 1800, 'oer', (-.17, 1.48), ['Her twenty single Oerlikons: about her bridge and her fore funnel, on her after superstructure', 'and her quarterdeck, and two on the roof of B turret, which ride round with it.'])]}
VIEWS = {'plan': ((-900, 14, -2), (0, 18, -2), 6.9), 'bow': ((100, 35, 196), (0, 8, 34), 32), 'quarter': ((-104, 41, -200), (0, 8, -32), 32), 'port': ((360, 20, 0), (0, 12, 0), 42), 'stbd': ((-360, 20, 0), (0, 12, 0), 42), 'top': ((0, 370, 0), (0, 0, .01), 40), 'bridge': ((36, 30, 74), (0, 17, 30), 36),
         'brsd': ((46, 22, 28), (0, 18, 24), 40), 'brbk': ((-32, 36, -4), (0, 19, 24), 40), 'brfr': ((6, 20, 76), (0, 18, 34), 30), 'mid': ((52, 34, 2), (0, 12, -10), 46), 'mid2': ((-46, 34, -46), (0, 12, -14), 46), 'after': ((34, 28, -84), (0, 11, -52), 40), 'aftp': ((44, 16, -52), (0, 12, -50), 40), 'side': ((70, 11, 6), (12, 7, -2), 50), 'under': ((46, -20, -166), (0, -5, -100), 34),
         'fcsl': ((26, 26, 134), (0, 7, 92), 40), 'stern': ((34, 20, -164), (0, 5, -98), 34), 'fun': ((30, 34, -24), (0, 17, -2), 44), 'top_': ((20, 40, 48), (0, 27, 27), 32), 'cat': ((30, 26, -58), (0, 9, -26), 44)}
LAMPS = [(3.05, 17.6, 8.6, 1), (3.15, 14.0, -45.2, 1)]


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=44, up=9, across=12); H.crease = 40; out.append(H)
    dk(top, lambda z: 'wood' if z < 84.2 else 'deck'); dk(low, lambda z: 'wood')
    underwater(out); sides(out); forecastle(out); barbettes(out); shelter(out); tower(out); bridge(out); foremast(out); funnels(out); block(out); boats(out); cranes(out); catapult(out); after(out); mainmast(out); quarterdeck(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'bl15m': 28, 'bl15mu': 28, 'qf45': 28, 'pom8': 30, 'aa1': 35})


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


# ---- her shelter deck, before and abaft the well for her aeroplanes ------------------------------------------------------------
zz_ = lambda a, b, n: [lerp(a, b, i/n) for i in range(n+1)]
WF = [(ME(z)-.04, z) for z in zz_(-2.0, 33.8, 12)]+[(5.6, 46.6)]                                       # her wall forward, flush with her side
WA = [(0, -69.7), (1.5, -69.35), (2.65, -68.4), (3.3, -66.9), (ME(-51.8)-.2, -52.4)]+[(ME(z)-.04, z) for z in zz_(-51.5, -36.4, 6)]


def shelter(out):
    A = P('Shelter_Deck'); out.append(A); lowr = lambda x, z: L.deck(x, z, z < ZB+.2)-.06
    for W, n in ((WF, 0), (WA, 1)):
        o = both(W) if n == 0 else W[1:]+[(-x, z) for x, z in W[1:][::-1]]+[(0, -69.7)]
        A.prism(o, (lambda x, z: on(x, z)-.06) if n == 0 else lowr, S-.06, 'grey', bottom=False, top=False); deck_plate(A, [(x*1.004, z) for x, z in o], S, .11, 'wood')
    seam = lambda W, v: A.tube([(x*1.002, v, z) for x, z in W], .035, 5, 'grey')
    for q in (1, -1): [seam([(q*x, z) for x, z in W], v) for W, v in ((WF, 8.7), (WA, 8.6), (WA[:5], 7.2))]
    nf = len(WF)-2
    fit(A, WF, on, S-.12, [(i, .5, 's') for i in range(0, 12)]+[(i, .02, 's') for i in range(1, 12, 3)]+[(nf, t, w) for t, w in ((.08, 's'), (.2, 'd'), (.32, 's'), (.44, 'g'), (.55, 's'), (.66, 's'), (.78, 'd'), (.9, 's'))])
    fit(A, WA, lowr, 7.1, [(3, t, w) for t, w in ((.06, 's'), (.16, 'd'), (.27, 's'), (.38, 's'), (.5, 'g'), (.62, 's'), (.74, 'd'), (.88, 's'))]); fit(A, WA, 7.3, S-.1, [(3, t, w) for t, w in ((.08, 's'), (.2, 's'), (.34, 'g'), (.46, 's'), (.58, 'h'), (.7, 's'), (.84, 's'))]+[(i, .5, 's') for i in range(5, 11)])
    # the bulkheads that face the well: doors, scuttles, the shutters of her stores
    for z, w, zz in ((-2.0, 'z-', -2.06), (-36.4, 'z+', -36.34)):
        for sg in (1, -1):
            for x in ((11.4,) if z > -9 else (1.4, 6.0, 11.6)): A.door(sg*x, on(x, z)+.12, z, w, .7, 1.6)
            for x in ((12.5,) if z > -9 else (3.0, 7.6, 9.4, 12.6)): A.port(sg*x, on(x, z)+1.75, z, w, .16)
        A.tube([(-13.1, 8.9, zz), (13.1, 8.9, zz)], .03, 5, 'grey') if z < -9 else None
    for sg in (1, -1):
        # dark steel laid round her 4.5-inch in place of teak, a coaming round each of their wells
        for o in ([(8.2, -1.9), (13.25, -1.9), (12.95, 17.6), (8.2, 17.6)], [(7.6, -49.6), (12.55, -49.6), (13.0, -36.6), (7.6, -36.6)]): A.prism(side(o, sg), S+.004, S+.014, 'deck', bottom=False)
        for x, z in Q45: A.lathe([(2.55, -.02), (2.55, .1), (2.45, .14), (2.3, .14), (2.3, .06), (0, .06)], sg*x, S, z, 'y', 56, 'grey'); A.bolts(30, 2.5, sg*x, S+.1, z, r=.022); [ready_box(A, sg*(x-3.1), S, z+e, .95, .9, .5, sg*pi/2) for e in (-.8, .8)]
        # hand rails and screens at her deck's edge
        lines_on(A, [(sg*(ME(z)-.16), z) for z in zz_(19.4, 33.8, 6)]+[(sg*5.75, 46.3)], S, every=1.7); lines_on(A, [(sg*(x-.12), z) for x, z in (WA[4], (ME(-50.6)-.04, -50.6))], S, every=1.3)      # none abreast her 4.5-inch: their guns lie too low over her deck for them
        A.tube([(sg*(ME(z)-.1), S+.06, z) for z in zz_(-1.9, 19.2, 10)], .05, 6, 'grey'); A.tube([(sg*(ME(z)-.1), S+.06, z) for z in zz_(-50.4, -36.6, 7)], .05, 6, 'grey')
        [A.tube([(sg*a, S+.06, z), (sg*b, S+.06, z)], .05, 6, 'grey') for a, b, z in ((9.4, 13.0, -36.55), (11.6, 13.2, -2.12))]
        for x, z, a in ((8.6, 20.6, 0), (7.4, 35.4, sg*.6), (11.6, 20.8, sg*pi/2), (10.8, 28.6, sg*pi/2), (6.6, -39.0, sg*pi/2), (6.6, -44.6, sg*pi/2), (9.0, -52.0, 0), (5.6, -60.2, sg*.5)): ready_box(A, sg*x, S, z, 1.1, .9, .55, a)
        for x, z, r, h in ((7.6, 22.6, .36, .95), (11.8, 24.2, .4, 1.0), (9.6, 34.2, .36, .95), (6.6, 38.4, .34, .9), (7.4, 20.6, .36, 1.0), (5.6, -41.6, .34, .9), (10.4, -52.6, .36, .95), (6.2, -58.0, .34, .9), (5.0, -63.6, .3, .85)): mushroom(A, sg*x, S, z, r*.85, h)
        for x, z, w, l in ((9.6, 24.0, 1.0, 1.4), (8.4, 37.0, .9, 1.2), (8.0, -55.4, 1.0, 1.4), (4.4, -61.6, .9, 1.2)): hatch(A, sg*x, S, z, w, l)
        for x, z, yw in ((7.7, 30.6, 1.0), (6.4, -47.4, 2.6), (12.2, 30.2, 1.2)): cowl(A, sg*x, S, z, sg*yw, .3, 1.7)
        hosereel(A, sg*10.4, S, 21.6, 0, .34, .5); hosereel(A, sg*7.0, S, -51.6, sg*pi/2, .34, .5); cable_drum(A, sg*6.6, S, 41.2, sg*.5, .55, .8)
        # her cutters lying on their chocks beside her tower, their davits by them
        with A.at(T(sg*9.2, S+.62, 38.0-2.2) @ RY(sg*-.48) if False else T(sg*7.1, S+.6, 34.0) @ RY(-sg*.42)): A.whaleboat(0, 0, 0, 7.6, 2.0, 1.0, cover=True, gripes=(-2.0, 2.0)); [A.box(1.6, .5, .22, 0, -.36, e, .02, 'wood') for e in (-2.0, 2.0)]
        for x, z in ((8.45, 27.6), (10.0, 31.6), (7.3, -52.2)): shield(A, [(sg*x+1.45*math.cos(t), z+1.45*math.sin(t)) for t in [lerp(-1.7, 1.7, i/16) if sg > 0 else pi+lerp(-1.7, 1.7, i/16) for i in range(17)]], S-.02, S+1.0, every=1.1); A.lathe([(.55, -.02), (.55, .03), (0, .03)], sg*x, S, z, 'y', 24, 'grey')
        for x0, z0, x1, z1 in ((7.9, 41.6, 7.0, 39.0),): A.stairs((sg*x0, on(x0, z0), z0), (sg*x1, S, z1), .75) if False else None
        A.stairs((sg*(ME(-54)-.7), L.deck(11.5, -58, True), -58.2), (sg*10.9, S, -53.2), .75) if False else A.rungs(sg*8.6, 5.4, S-.1, -59.0, X_(sg), .42, .33, .14) if False else None


# ---- the deck over it, the lower part of her bridge ----------------------------------------------------------------------------
H1 = [(6.35, 1.2), (6.55, 2.2), (6.55, 9.4), (5.2, 14.4), (4.9, 21.8)]                        # the house her fore funnel stands on
D2_ = [(6.75, .9), (6.95, 9.2), (6.95, 11.0), (6.7, 12.2), (5.6, 14.6), (5.3, 21.8)]
T1 = [(4.55, 21.8), (4.75, 23.0), (4.75, 30.2), (3.2, 34.4), (2.2, 37.5)]                    # her tower
P1 = [(5.35, 15.4), (5.75, 20.0), (5.75, 30.4), (4.0, 34.8), (2.55, 37.9)]                    # her signal deck
T2 = [(3.75, 22.4), (3.75, 30.6), (2.35, 38.2)]
CB = [(2.75, 28.6), (3.45, 30.4), (3.45, 33.8), (2.35, 38.55)]                               # the closed compass platform
P3 = [(4.4, 21.6), (4.9, 22.6), (4.9, 28.6), (3.5, 30.6), (3.5, 33.8), (2.4, 38.6)]            # the air defence platform over it


def tower(out):
    B = P('Tower'); out.append(B); B.crease = 24; o = both(H1); B.prism(o, S-.01, D2-.06, 'grey', bottom=False, top=False); footband(B, o, S); slab(B, D2_, D2); [B.tube([(x*1.003, v, z) for x, z in o], .03, 4, 'grey', closed=True) for v in (11.7,)]
    fit(B, H1, S, D2-.1, [(0, .5, 's'), (1, .08, 'd'), (1, .22, 's'), (1, .38, 's'), (1, .52, 'g'), (1, .66, 's'), (1, .82, 'd'), (1, .94, 's'), (2, .2, 's'), (2, .5, 'd'), (2, .8, 's'), (3, .12, 's'), (3, .3, 'g'), (3, .5, 's'), (3, .72, 'd'), (3, .9, 's')])
    for sg in (1, -1):
        B.door(sg*3.4, S+.12, 1.2, 'z-', .7, 1.6); B.port(sg*5.0, S+1.75, 1.2, 'z-', .16); lines_on(B, [(sg*(x-.1), z) for x, z in D2_], D2, every=1.6); knees(B, H1, D2-.1, .4, 1.6, .5) if sg > 0 else None
        for x, z in ((4.65, 4.7), (5.85, 10.7)): B.lathe([(.55, -.02), (.55, .03), (0, .03)], sg*x, D2, z, 'y', 24, 'grey')
        for x, z, a in ((3.0, 11.6, 0), (5.4, 1.9, 0), (4.4, 16.2, sg*pi/2), (4.3, 19.6, sg*pi/2)): ready_box(B, sg*x, D2, z, .95, .85, .48, a)
        for x, z, r, h in ((3.2, 13.4, .3, .9), (6.0, 6.6, .3, .85), (2.6, 1.8, .3, .9)): mushroom(B, sg*x, D2, z, r, h)
        B.stairs((sg*7.35, S, 17.2), (sg*6.0, S+.0, 17.2), .7) if False else B.rungs(sg*6.55, S+.3, D2-.1, 8.4, X_(sg), .42, .33, .12); B.stairs((sg*3.9, D2, 17.4), (sg*3.9, D2+2.3, 20.6), .66) if False else None
    # an office on that deck between her mast's legs and her funnel, with vents on its roof
    h = [(1.9, 11.2), (1.9, 14.8)]; o = both(h); B.prism(o, D2-.01, 15.1, 'grey', bottom=False); deck_plate(B, [(x*1.05, 13+(z-13)*1.05) for x, z in o], 15.14, .07); footband(B, o, D2, .18); [B.port(s*1.9, D2+1.5, z, X_(s), .15) for s in (1, -1) for z in (12.0, 14.0)]; B.door(0, D2+.12, 11.2, 'z-', .64, 1.6); [mushroom(B, s*.9, 15.2, 12.4, .22, .6) for s in (1, -1)]; B.box(1.2, 1.5, 1.0, 0, 15.9, 13.9, .05, 'grey')
    # the tower itself: a flat face, sides that open to a gallery half-way up, floors marked by their seams
    o = both(T1); B.prism(o, S-.01, SG-.06, 'grey', bottom=False, top=False); footband(B, o, S); [B.tube([(x*1.003, v, z) for x, z in o], .03, 4, 'grey', closed=True) for v in (D2, 15.9)]
    fit(B, T1, S, D2-.1, [(1, .1, 's'), (1, .24, 'd'), (1, .4, 's'), (1, .56, 's'), (1, .72, 'g'), (1, .88, 's'), (2, .3, 's'), (2, .7, 's'), (3, .5, 'd')]); fit(B, T1, D2, 15.8, [(1, .08, 's'), (1, .2, 'd'), (1, .9, 's'), (2, .2, 's'), (2, .5, 'g'), (2, .8, 's'), (3, .3, 's'), (3, .75, 's')]); fit(B, T1, 15.95, SG-.1, [(1, .1, 's'), (1, .3, 's'), (1, .5, 'g'), (1, .7, 's'), (1, .9, 's'), (2, .3, 's'), (2, .7, 's'), (3, .3, 's'), (3, .75, 's')])
    for x in (-1.3, 0, 1.3): B.port(x, 14.5, 37.5, 'z+', .16); B.port(x, 17.2, 37.5, 'z+', .16) if x else None
    for sg in (1, -1):
        B.port(sg*1.3, 11.8, 37.5, 'z+', .16)
        with B.at(wall_at(B, 11.6, T1, 2, .5, sg)): B.box(.9, 1.2, .06, 0, 0, .02, .03, 'grey')
        for i, t, v in ((2, .55, 14.4),): raft_wall(B, wall_at(B, v, T1, i, t, sg), 1.45, 2.5)
        # the open gallery let into her side: a dark bay under a deep lintel, a stanchion and a rail in it
        x = sg*4.75; B.box(.05, 1.9, 2.4, x, 14.45, 28.4, .02, 'black'); [B.beam((x, 13.4, z), (x, 15.5, z), .12, .1, 'grey') for z in (27.2, 28.4, 29.6)]; B.beam((x, 15.45, 27.1), (x, 15.45, 29.7), .14, .16, 'grey'); [B.tube([(x+sg*.05, v, 27.2), (x+sg*.05, v, 29.6)], .022, 5, 'rail') for v in (13.85, 14.3)]
        trunk_(B, sg, 4.75, 23.8, S, SG-.4); trunk_(B, sg, 4.75, 26.4, S, 15.4); B.rungs(sg*4.75, S+.3, SG-.1, 30.0, X_(sg), .42, .33, .12)
        # round galleries off her tower for her air look-outs, on brackets
        c = [(sg*5.6+1.3*math.cos(t), 24.8+1.3*math.sin(t)) for t in [2*pi*i/28 for i in range(28)]]; deck_plate(B, c, 15.95, .1); shield(B, c, 15.7, 17.0, closed=True, every=1.1); B.lathe([(.1, 14.3), (.5, 14.7), (1.15, 15.85), (0, 15.85)], sg*5.6, 0, 24.8, 'y', 28, 'grey'); lookout(B, sg*5.7, 15.95, 24.8, sg*1.2)
    # two platforms between her tower and her foremast
    for v, z0, z1, w in ((15.2, 16.6, 21.9, 1.9),): o = both([(w, z0), (w, z1)]); deck_plate(B, o, v, .09); lines_on(B, [(w-.05, z1), (w-.05, z0+.05), (-w+.05, z0+.05), (-w+.05, z1)], v, every=1.2); [B.beam((s*w*.9, v-.1, z0+.3), (s*w*.9, D2, z0+.3), .12, .12, 'grey') for s in (1, -1)]


# ---- her bridge ------------------------------------------------------------------------------------------------------------------------
def bridge(out):
    B = P('Bridge'); out.append(B); B.crease = 24
    # her signal deck round the tower's head, back to her foremast, screened to a man's chest; its brackets
    slab(B, P1, SG); shield(B, P1, SG-.35, SG+1.1, every=1.15); shield(B, [(-x, z) for x, z in P1], SG-.35, SG+1.1, every=1.15); shield(B, [(2.55, 37.9), (-2.55, 37.9)], SG-.35, SG+1.1, every=1.1); lines_on(B, [(-5.3, 15.45), (5.3, 15.45)], SG, every=1.4)
    for sg in (1, -1):
        for z in (23.4, 25.6, 27.8, 30.0): bracket(B, (sg*4.7, z), (sg*5.7, z), SG-.1, 1.4, .07)
        for z in (17.0, 20.4): B.beam((sg*4.6, SG-.1, z), (sg*4.6, D2, z), .15, .15, 'grey')
        B.beam((sg*4.6, SG-.4, 20.4), (sg*4.6, D2+1.2, 17.0), .08, .08, 'grey'); B.beam((-sg*0-4.6 if False else sg*4.6, SG-.16, 15.6), (sg*4.6, SG-.16, 21.8), .14, .2, 'grey')
        signal12(B, sg*4.9, SG, 29.2, sg*1.2, 1.35); signal12(B, sg*4.9, SG, 21.6, sg*1.8, 1.35); flagbag(B, sg*3.2, SG, 16.6, 1.9); target_post(B, sg*3.3, SG, 34.6, sg*.8); lookout(B, sg*4.6, SG, 31.9, sg*1.0); pomdir(B, sg*4.7, SG, 18.6, sg*pi/2)
        B.lathe([(.55, -.02), (.55, .03), (0, .03)], sg*4.75, SG, 25.6, 'y', 24, 'grey'); ready_box(B, sg*4.2, SG, 27.6, .8, .8, .42, sg*pi/2); B.rungs(sg*3.75, SG+.3, AD-.1, 28.0, X_(sg), .42, .33, .12)
    o = both(T2); B.prism(o, SG-.01, CP-.05, 'grey', bottom=False, top=False); footband(B, o, SG); fit(B, T2, SG, CP-.1, [(0, .08, 's'), (0, .2, 'd'), (0, .36, 's'), (0, .52, 's'), (0, .68, 'g'), (0, .84, 's'), (1, .15, 's'), (1, .35, 's'), (1, .55, 's'), (1, .75, 's'), (1, .92, 's')]); [B.port(x, SG+1.15, 38.2, 'z+', .15) for x in (-1.4, 0, 1.4)]
    # the after part of that house carried on up to her directors
    h = [(3.75, 22.4), (3.75, 28.7)]; o = both(h); B.prism(o, CP-.1, AD-.06, 'grey', bottom=False, top=False); fit(B, h, CP-.05, AD-.1, [(0, .12, 's'), (0, .3, 'g'), (0, .48, 's'), (0, .66, 'd'), (0, .84, 's')]); [B.port(s*2.0, CP+1.4, 22.4, 'z-', .15) for s in (1, -1)]; B.door(0, SG+.12, 22.4, 'z-', .66, 1.6)
    # her compass platform: closed, windows from side to side; its floor stands out over the tower on a deep flare
    a, b, c, d = (2.2, SG+.9, 38.1), (2.35, CP+.05, 38.55), (3.45, CP+.05, 33.8), (3.2, SG+.9, 33.9)
    B.add([a, b, c, d]+[(-x, y, z) for x, y, z in (a, b, c, d)], [(0, 1, 5, 4), (0, 3, 2, 1), (4, 5, 6, 7), (1, 2, 6, 5), (0, 4, 7, 3), (3, 7, 6, 2)], 'grey'); B.tube([(-2.35, CP+.05, 38.55), (2.35, CP+.05, 38.55)], .035, 5, 'grey'); [B.tube([(sg*2.35, CP+.05, 38.55), (sg*3.45, CP+.05, 33.8)], .03, 5, 'grey') for sg in (1, -1)]
    o = both(CB); B.prism(o, CP-.05, AD-.05, 'grey', bottom=False, top=False); deck_plate(B, [(x*.98, z) for x, z in o], CP, .05); slab(B, P3, AD)
    panes(B, CB, CP+1.5, ((1, 3), (2, 4)), .74, .6); front(B, 38.55, CP+1.5, [-1.8, -.9, 0, .9, 1.8], .74, .6); B.tube([(x*1.004, CP+1.02, z) for x, z in CB]+[(-x*1.004, CP+1.02, z) for x, z in CB[::-1]], .035, 5, 'grey')
    # the air defence platform on its roof: its screen, a windscreen on it, look-outs' sights in a ring
    for q in (1, -1): shield(B, [(q*x, z) for x, z in P3], AD-.3, AD+1.15, every=1.05)
    shield(B, [(2.4, 38.6), (-2.4, 38.6)], AD-.3, AD+1.15, every=1.05); lines_on(B, [(-4.35, 21.65), (4.35, 21.65)], AD, every=1.2)
    for sg in (1, -1):
        for x, z, a in ((3.0, 33.4, 1.4), (2.6, 35.4, 1.0), (2.1, 37.4, .5), (4.2, 26.8, 1.6)): target_post(B, sg*x, AD, z, sg*a)
        for z in (23.2, 25.4, 27.6): bracket(B, (sg*3.75, z), (sg*4.85, z), AD-.1, 1.2, .06)
        lookout(B, sg*4.2, AD, 24.6, sg*1.4); voicepipes(B, sg*1.1, AD, 37.6, pi-sg*.2, 3); stand_box(B, sg*1.6, AD, 36.0, pi-sg*.3, 0); duckboard(B, sg*2.2, AD, 34.6, .9, 2.4); ready_box(B, sg*3.6, AD, 28.0, .8, .8, .42, 0)
    B.lathe([(.16, 0), (.16, 1.0), (.26, 1.05), (.26, 1.2), (0, 1.26)], .0, AD, 34.6, 'y', 16, 'grey')
    # her 15-inch director on its round armoured trunk, her two high-angle directors on tall ones behind it
    v = 24.75; B.lathe([(1.75, AD), (1.75, v-.2), (1.62, v-.1), (1.62, v), (0, v)], 0, 0, 30.4, 'y', 48, 'grey'); B.lathe([(1.85, AD), (1.85, AD+.22), (1.75, AD+.24)], 0, 0, 30.4, 'y', 44, 'dark'); dct(B, v+.2, 30.4)
    for sg in (1, -1):
        x = sg*2.85; B.lathe([(1.02, AD), (1.02, 27.5), (1.14, 27.6), (1.14, 27.8), (0, 27.8)], x, 0, 23.4, 'y', 40, 'grey'); B.lathe([(1.12, AD), (1.12, AD+.22), (1.02, AD+.24)], x, 0, 23.4, 'y', 36, 'dark'); [B.ring(1.03, .022, x, w, 23.4, 'y', 40, 4, 'grey') for w in (24.9, 26.3)]; hacs4(B, x, 27.8, 23.4, 0, 1.45)
        with B.at(T(x, 0, 23.4) @ RY(sg*pi/2)): B.rungs(0, AD+.3, 27.6, 1.02, 'z+', .4, .33, .12)
        B.push(T(x, 0, 23.4) @ RY(pi*.75*-sg)); B.door(0, AD+.12, 1.0, 'z+', .6, 1.5); B.pop()
    h = [(1.5, 24.8), (1.5, 27.4)]; o = both(h); B.prism(o, AD-.01, 25.6, 'grey', bottom=False); B.tube([(x, 25.6, z) for x, z in o], .035, 5, 'grey', closed=True); [B.port(s*1.5, 24.8, 26.1, X_(s), .15) for s in (1, -1)]; B.lathe([(.62, 25.6), (.62, 26.4), (.74, 26.5), (.74, 27.0), (0, 27.0)], 0, 0, 25.9, 'y', 28, 'grey'); B.cyl(.09, .9, 0, 27.5, 25.9, 'x', 12, .01, 'dark'); [B.rod((s*.3, 27.0, 25.9), (s*.3, 27.5, 25.9), .03, 5, 'grey') for s in (1, -1)]


# ---- her foremast: a tripod ------------------------------------------------------------------------------------------------------------
FM, ST = 18.3, 34.9
def leg(q, v): t = (v-D2)/(31.4-D2); return (q*lerp(3.7, .4, t), v, lerp(14.2, 17.9, t))


def foremast(out):
    M_ = P('Foremast'); out.append(M_); M_.crease = 28; M_.tube([(0, D2, FM), (0, ST+.1, FM)], .42, 26, 'grey'); M_.lathe([(.8, 0), (.8, .12), (.5, .24), (0, .24)], 0, D2, FM, 'y', 28, 'grey')
    for q in (1, -1):
        M_.tube([leg(q, D2), leg(q, 31.4)], .28, 20, 'grey'); M_.lathe([(.55, 0), (.55, .1), (.36, .2), (0, .2)], leg(q, D2)[0], D2, 14.2, 'y', 22, 'grey')
        for v in (22.6, 27.0): x, y, z = leg(q, v); M_.tube([(x, y, z), (0, y, FM)], .06, 8, 'grey')
    ladder(M_, lambda v: (0, FM), SG+.4, ST-.2, .4, -1); starfish(M_, FM, ST, [(.9, 15.6), (2.0, 16.6), (2.3, 19.4), (1.5, 21.0), (0, 21.6)])
    # the lantern of her surface radar before the mast's head, and the little office under the starfish
    M_.lathe([(.5, 0), (.5, .55), (1.0, .8), (1.0, 1.0), (0, 1.0)], 0, ST, 19.7, 'y', 32, 'grey'); M_.lathe([(.92, 1.0), (.92, 2.7), (.8, 3.0), (.45, 3.2), (0, 3.25)], 0, ST, 19.7, 'y', 32, 'canvas'); [M_.beam((.93*math.cos(a), ST+1.0, 19.7+.93*math.sin(a)), (.93*math.cos(a), ST+2.72, 19.7+.93*math.sin(a)), .06, .06, 'grey') for a in [2*pi*i/8 for i in range(8)]]; [M_.ring(.94, .03, 0, ST+v, 19.7, 'y', 32, 5, 'grey') for v in (1.02, 1.85, 2.7)]
    o = both([(1.1, 16.4), (1.1, 18.0)]); M_.prism(o, 31.3, 33.2, 'grey'); [M_.tube([(x, v, z) for x, z in o], .03, 5, 'grey', closed=True) for v in (31.3, 33.2)]; [M_.port(s*1.1, 32.4, 17.2, X_(s), .14) for s in (1, -1)]; M_.door(0, 31.35, 16.4, 'z-', .58, 1.5)
    zt = FM-.95; r = table([(ST-1.8, .2), (42, .14), (50.0, .06)]); pole(M_, (0, ST-1.9, zt), (0, 50.0, zt), r); [M_.box(.7, .36, 1.5, 0, v, FM-.45, .05, 'grey') for v in (ST-1.5, ST-.1)]; ladder(M_, lambda v: (0, zt), ST+.6, 48, .16, -1)
    yard_on(M_, ST-.35, FM+1.5, 7.6, .1); yard_on(M_, 39.6, zt-.2, 4.2, .07); yard_on(M_, 44.4, zt-.2, 3.0, .055)
    for q in (1, -1): M_.rod((q*4.4, ST-.35, FM+1.5), (q*.4, ST-2.6, FM), .035, 6, 'grey'); [M_.rod((q*e, 49.4, zt-.6), (q*e, 49.4, zt+.6), .02, 4, 'dark') for e in (.45, .9)]
    M_.rod((-1.1, 49.4, zt), (1.1, 49.4, zt), .03, 5, 'dark'); M_.lathe([(.1, 0), (.15, .1), (.1, .26), (0, .3)], 0, 50.0, zt, 'y', 14, 'dark')


# ---- her funnels ------------------------------------------------------------------------------------------------------------------------
def tear(w, z0, z1, n=14, d=0.0):
    """A funnel in plan: a round nose at z1, its greatest breadth `w` a third of the way aft, drawn in to a narrow round tail at z0."""
    zw = z1-w*1.12; r = .42; p = [(w*math.cos(t), zw+(z1-zw)*math.sin(t)) for t in zz_(0, pi/2, n)]
    m = table([(0, w), (.25, w*.985), (.5, w*.87), (.75, w*.6), (.93, r+.1), (1, r)]); q = [(m(t), lerp(zw, z0+r, t)) for t in zz_(0, 1, 9)][::-1]; tail = [(r*math.cos(t), z0+r+r*math.sin(t)) for t in zz_(-pi/2, 0, 5)]
    h = tail[:-1]+q[:-1]+p; zc = (z0+z1)/2; h = [(x+d*x/w if x > .01 else 0, zc+(z-zc)*(1+d/(z1-z0)*2)) for x, z in h]; return h+[(-x, z) for x, z in h[1:-1][::-1]]


FU = [(2.1, 1.75, 9.6, D2), (2.1, -16.2, -8.4, BD)]


def funnels(out):
    B = P('Funnels'); out.append(B); B.crease = 30
    for k, (w, z0, z1, y0) in enumerate(FU):
        O = lambda d, v: [(x, v, z) for x, z in tear(w, z0, z1, d=d)]; n = len(O(0, 0)); c0 = O(.34, y0); zc = (z0+z1)/2
        B.loft([O(.34, y0-.02), O(.34, y0+1.5), O(.03, y0+1.95)], 'grey', caps=False); footband(B, [(x, z) for x, _, z in c0], y0); B.tube(O(.35, y0+1.5), .035, 5, 'grey', closed=True)
        B.loft([O(0, y0+1.8), O(0, FT1-.75), O(.1, FT1-.66), O(.1, FT1-.4), O(.2, FT1-.34), O(.2, FT1), O(-.12, FT1), O(-.14, FT1-2.6)], 'grey', caps=False); c = O(-.13, FT1-2.5); B.add(c, [tuple(range(n))[::-1]], 'black'); B.add(c, [tuple(range(n))], 'black'); B.tube(O(.21, FT1-.08), .05, 6, 'dark', closed=True)
        for v in (18.6, 21.9): B.tube(O(.02, v), 1, mat='grey', closed=True, sq=(.16, .07))
        for i in range(0, n, 4): q = O(.006, 0)[i]; B.beam((q[0], y0+2.0, q[2]), (q[0], FT1-.8, q[2]), .08, .02, 'grey')
        B.tube(O(.17, FT1-1.6), .02, 5, 'rail', closed=True); [B.rod(O(0, FT1-1.6)[i], O(.17, FT1-1.6)[i], .015, 4, 'rail') for i in range(0, n, 4)]
        # the ribs of its cage, low over its mouth, and a steam pipe's head up through them
        half = lambda z: max([abs(x)+0 for x, z_ in tear(w, z0, z1) if abs(z_-z) < .5] or [.4])
        for t in (.06, .2, .36, .52, .68, .84, .96): z = lerp(z0, z1, t); ww = half(z); h = .3+.85*math.sin(pi*min(1, .15+t*.8)); B.tube([(ww*math.cos(a), FT1+h*math.sin(a), z) for a in zz_(0, pi, 10)], .035, 5, 'dark')
        for x in (-.9, 0, .9): B.tube([(x, FT1+(.3+.85*math.sin(pi*min(1, .15+t*.8)))*math.sqrt(max(0, 1-(x/max(half(lerp(z0, z1, t)), .95))**2)), lerp(z0, z1, t)) for t in ([lerp(0.03, .98, i/14) for i in range(15)] if x == 0 else [lerp(.3, .96, i/10) for i in range(11)])], .03, 5, 'dark')
        B.cyl(.15, 2.0, 0, FT1+.5, zc+1.2, 'y', 14, .01, 'dark')
        for s in (1, -1):
            B.port(s*(w-.02), 23.6, z1-w*1.12, X_(s), .24); B.rungs(s*(w-.03), y0+2.1, FT1-.9, z1-w*1.5, X_(s), .42, .34, .14)
            x, z = s*.95, z0-.1+.6; B.tube([(x*.95+s*.25, y0+.3, z), (x*.95+s*.25, FT1-1.0, z), (x*.95+s*.3, FT1-.4, z)], .13, 12, 'grey'); [B.beam((x*.95+s*.05, v, z), (x*.95-s*.3, v, z+.2), .06, .06, 'grey') for v in (17, 20.2, 23.2)]
    # the platforms on her fore funnel: her two forty-four inch lamps on the lower one, a look-out's gallery over it
    v = 17.6; pl = [(2.2, 5.2), (3.9, 6.6), (4.35, 8.6), (3.7, 10.3), (2.0, 11.2), (0, 11.4)]; q = pl+[(-x, z) for x, z in pl[:-1][::-1]]; deck_plate(B, q, v, .1); shield(B, q, v-.25, v+1.05, every=1.1)
    for s in (1, -1):
        for x, z in pl[:-1]: r = math.hypot(x, z-6.5); B.push(T(0, v-.1, 6.5) @ RY(math.atan2(s*x, z-6.5))); B.side([(1.7, 0), (r, 0), (r, -.12), (1.8, -1.5)], .07, 0, mat='grey'); B.pop()
        ready_box(B, s*.9, v, 10.6, .8, .8, .42, 0)
        with B.at(T(s*4.4, 0, 7.0)): B.lathe([(.2, 13.0), (.2, v-1.4), (.24, v-1.3), (0, v-1.3)], -s*.9, 0, 0, 'y', 14, 'grey')
    v = 21.9; pl = [(1.9, 7.6), (2.9, 8.6), (2.4, 10.2), (0, 10.7)]; q = pl+[(-x, z) for x, z in pl[:-1][::-1]]; deck_plate(B, q, v, .08); lines_on(B, [(x*.97, z-.04) for x, z in q], v, h=1.0, every=1.0); [B.beam((s*x, v-.08, z), (s*x*.7, v-1.2, z-.9), .08, .08, 'grey') for s in (1, -1) for x, z in pl[1:3]]; B.lathe([(.07, 0), (.1, .3), (.24, .8), (.26, .84), (.2, .84), (.05, .3)], .5, v+.6, 9.7, 'z', 16, 'brass'); B.rungs(-.6, D2+2.0, v-.1, 9.75, 'z+', .42, .33, .16)


# ---- the block round her after funnel: her two hangars, the boat deck over them, the round towers of her pom-poms -----------------
HB = [(9.35, -19.8), (9.35, -5.2), (7.0, -3.2), (3.6, -3.2)]
BDK = [(9.75, -20.0), (9.75, -17.2), (11.5, -16.0), (11.5, -5.6), (9.6, -4.6), (6.0, -3.0), (3.4, -2.9)]


def block(out):
    B = P('Hangars'); out.append(B); B.crease = 26; o = both(HB); B.prism(o, lambda x, z: on(x, z)-.06, BD-.06, 'grey', bottom=False, top=False); footband(B, o, on); slab(B, BDK, BD); [B.tube([(x*1.002, v, z) for x, z in o], .03, 4, 'grey', closed=True) for v in (10.55,)]
    fit(B, HB, on, 10.4, [(0, t, w) for t, w in ((.08, 's'), (.2, 'd'), (.32, 's'), (.45, 'g'), (.58, 's'), (.7, 'd'), (.84, 's'), (.94, 's'))]+[(1, .3, 's'), (1, .7, 'd'), (2, .5, 's')]); fit(B, HB, 10.6, BD-.1, [(0, t, w) for t, w in ((.1, 's'), (.26, 'g'), (.42, 's'), (.58, 's'), (.74, 'g'), (.9, 's'))]+[(2, .5, 's')])
    for sg in (1, -1):
        # a hangar either side of the trunk of her funnel, its roller shutter in ribs, the rails that run out of it to her catapult
        x = sg*5.75; B.box(6.3, 5.3, .16, x, 10.0+.05, -19.86, .04, 'grey'); [B.beam((x-2.95, 7.7+.31*i, -19.96), (x+2.95, 7.7+.31*i, -19.96), .06, .05, 'grey') for i in range(16)]; [B.beam((x+e, 7.4, -19.97), (x+e, 12.75, -19.97), .2, .18, 'grey') for e in (-3.2, 3.2)]; B.box(6.7, .55, .6, x, 12.95, -20.05, .06, 'grey')
        for e in (-1.05, 1.05): B.beam((x+e, on(5, -23)+.05, -20.1), (x+e, on(5, -23)+.05, -25.6), .16, .1, 'dark')
        # a second shelf for her cutters outside its wall, stanchions from her side up to the boat deck
        o = side([(9.35, -15.8), (11.4, -15.8), (11.4, -5.8), (9.35, -5.8)], sg); deck_plate(B, o, 10.55, .08); [B.beam((sg*11.3, on(11, z), z), (sg*11.3, BD-.1, z), .14, .14, 'grey') for z in (-15.6, -12.4, -9.1, -6.0)]; [B.beam((sg*9.4, BD-.6, z), (sg*11.3, BD-.12, z), .1, .1, 'grey') for z in (-15.6, -12.4, -9.1, -6.0)]
        # the round tower her pom-pom stands on: a plain trunk, a deep flare, a screen to a man's chest
        X, Z, _, _ = PM[0]; X *= sg; B.lathe([(1.75, on(6, Z)-.1), (1.75, 12.6), (2.2, 13.7), (3.2, 15.5), (3.3, 15.55), (3.3, 15.75), (0, 15.75)], X, 0, Z, 'y', 52, 'grey'); B.lathe([(2.6, 15.74), (2.6, 15.97), (0, 15.97)], X, 0, Z, 'y', 44, 'grey'); [B.ring(1.76, .024, X, v, Z, 'y', 48, 4, 'grey') for v in (9.9, 12.0)]; shield(B, [(X+3.24*math.cos(t), Z+3.24*math.sin(t)) for t in [2*pi*i/40 for i in range(40)]], 15.7, 16.65, closed=True, every=1.1)
        for i in range(12): a = 2*pi*i/12; B.push(T(X, 0, Z) @ RY(a)); B.side([(1.8, 12.8), (3.2, 15.5), (2.4, 15.2), (1.85, 14.0)], .06, 0, mat='grey') if False else None; B.pop()
        with B.at(T(X, 0, Z) @ RY(sg*pi/2)): B.rungs(0, 8.0, 12.6, 1.75, 'z+', .42, .33, .12); B.port(0, 0, 0, 'z+', .01) if False else None
        with B.at(T(X, 0, Z) @ RY(sg*pi*.2)): B.door(0, S+.12, 1.73, 'z+', .66, 1.55); B.port(0, 12.0, 1.74, 'z+', .15)
        lines_on(B, [(sg*x, z) for x, z in ((9.6, -19.85), (9.6, -17.3), (11.35, -16.0), (11.35, -5.7), (9.7, -4.8))], BD, every=1.6)
        for x, z, a in ((2.9, -4.2, 0), (2.7, -18.6, 0), (8.6, -19.0, sg*pi/2)): ready_box(B, sg*x, BD, z, 1.0, .85, .5, a)
        for x, z, r, h in ((3.3, -17.6, .32, .95), (3.0, -6.2, .32, .95), (5.7, -19.2, .3, .9)): mushroom(B, sg*x, BD, z, r, h)
        raft_(B, sg*2.8, BD, -7.4) if False else None
    h = [(1.5, -7.6), (1.5, -3.6)]; o = both(h); B.prism(o, BD-.01, 16.0, 'grey', bottom=False); deck_plate(B, [(x*1.05, -5.6+(z+5.6)*1.04) for x, z in o], 16.05, .07); footband(B, o, BD, .18); B.door(0, BD+.12, -3.6, 'z+', .64, 1.6); [B.port(s*1.5, 15.2, z, X_(s), .15) for s in (1, -1) for z in (-6.6, -4.8)]; [mushroom(B, s*.7, 16.1, -6.6, .22, .6) for s in (1, -1)]
    h = [(1.7, -19.4), (1.7, -17.4)]; o = both(h); B.prism(o, BD-.01, 15.7, 'grey', bottom=False); B.tube([(x, 15.7, z) for x, z in o], .03, 5, 'grey', closed=True); [B.port(s*.9, 15.0, -19.4, 'z-', .14) for s in (1, -1)]; B.door(0, BD+.1, -19.4, 'z-', .6, 1.55)
    A = [(-9.35, -19.9), (-2.4, -19.9)]


# ---- her boats --------------------------------------------------------------------------------------------------------------------------
def boats(out):
    B = P('Boats'); out.append(B); D = BD
    for x, z, l, b, h, kind in ((7.5, -12.4, 12.8, 3.0, 1.6, 'open'), (-7.5, -12.4, 12.8, 3.0, 1.6, 'open'), (4.15, -12.0, 13.6, 2.7, 1.4, 'cabin'), (-4.15, -12.0, 13.6, 2.7, 1.4, 'cabin')):
        launch(B, x, D+.52, z, l, b, h, 0, cover=False, cabin=kind == 'cabin')
        with B.at(T(x, 0, z)):
            for e in (-.3, 0, .3): B.box(b*.86, .2, .24, 0, D+.1, l*e, .02, 'wood'); [B.beam((s*b*.42, D+.05, l*e), (s*b*.47, D+.95 if h > 1.45 else D+.7, l*e), .13, .13, 'wood') for s in (1, -1)]
    for sg in (1, -1):                                                         # two cutters a side stowed one over another under the boat deck's edge
        for v, l, b, cov in ((on(10.4, -11)+.6, 9.1, 1.75, True), (10.6+.62, 8.2, 1.7, False)):
            B.whaleboat(sg*10.42, v, -10.8, l, b, 1.05, cover=cov, gripes=(-2.4, 2.4)); [B.box(1.5, .5, .22, sg*10.42, v-.38, -10.8+e, .02, 'wood') for e in (-2.4, 2.4)]


# ---- her cranes, for her aeroplanes and her boats ----------------------------------------------------------------------------------------
def cranes(out):
    A = P('Crane_Houses'); out.append(A); A.crease = 30
    for sg, s in ((1, 'Port'), (-1, 'Starboard')):
        x, z = sg*12.0, -17.6; b = on(12, z); o = [(x+1.75*math.cos(t), z+1.75*math.sin(t)) for t in [2*pi*i/36 for i in range(36)]]; A.prism(o, lambda a, c: on(a, c)-.06, 12.1, 'grey', bottom=False); A.lathe([(1.85, 11.9), (1.95, 12.0), (1.95, 12.15), (0, 12.15)], x, 0, z, 'y', 40, 'grey'); [A.ring(1.76, .024, x, v, z, 'y', 40, 4, 'grey') for v in (8.9, 10.5)]; footband(A, o, on)
        with A.at(T(x, 0, z) @ RY(pi)): A.door(0, b+.12, 1.73, 'z+', .66, 1.6); A.port(.0, 11.2, 1.74, 'z+', .15)
        with A.at(T(x, 0, z) @ RY(sg*pi*.62)): A.rungs(0, b+.3, 12.0, 1.75, 'z+', .42, .33, .13)
        C = P(f'Crane_{s}'); out.append(C); C.crease = 28
        with C.at(T(x, 12.14, z) @ RY(pi)): crane_rn(C, 0, 0, 0, .62)


# ---- her catapult, built across her ---------------------------------------------------------------------------------------------------------
CZ = -27.8


def catapult(out):
    K = P('Catapult_Track'); out.append(K); y = on(0, CZ)-.02; cat_track(K, y, CZ, 15.7, 1.0)
    for sg in (1, -1):
        o = side([(ME(CZ)-.1, CZ-2.9), (ME(CZ)-.1, CZ+2.9), (15.9, CZ+1.3), (15.9, CZ-1.3)], sg); K.prism(o, y-.62, y-.12, 'grey'); [bracket(K, (sg*(ME(CZ)-.02), z), (sg*15.6, z), y-.6, 1.7, .08) for z in (CZ-1.7, CZ, CZ+1.7)]
        # the turntables where its rails cross those from her hangars; its winches, hatches and vents in the well
        K.lathe([(1.35, -.01), (1.35, .06), (1.25, .08), (0, .08)], sg*5.75, on(5.7, CZ), CZ, 'y', 40, 'dark'); K.bolts(20, 1.3, sg*5.75, on(5.7, CZ)+.07, CZ, r=.02)
        for x, z in ((11.4, -33.2), (2.4, -23.0), (2.2, -33.6)): hatch(K, sg*x, on(x, z), z, 1.2, 1.5)
        K.box(1.2, .8, .9, sg*9.6, on(9, -32.4)+.4, -32.4, .06, 'grey'); [K.cyl(.32, .3, sg*9.6+e, on(9, -32.4)+.7, -32.4, 'x', 18, .02, 'grey') for e in (-.75, .75)]
        for x, z in ((12.4, -35.2), (9.4, -35.4), (4.4, -34.6), (11.6, -22.0)): mushroom(K, sg*x, on(x, z), z, .26, .8)
        for x, z in ((5.75, -31.8),): K.beam((sg*x-1.05, on(5, z)+.05, -29.3), (sg*x-1.05, on(5, z)+.05, -35.0), .16, .1, 'dark'); K.beam((sg*x+1.05, on(5, z)+.05, -29.3), (sg*x+1.05, on(5, z)+.05, -35.0), .16, .1, 'dark')
        lines_on(K, [(sg*(ME(z)-.14), z) for z in zz_(-35.9, -31.0, 3)], lambda x, z: MD(x, z)-.01, every=1.6); lines_on(K, [(sg*(ME(z)-.14), z) for z in zz_(-24.6, -20.0, 3)], lambda x, z: MD(x, z)-.01, every=1.5)
        lines_on(K, [(sg*(ME(z)-.14), z) for z in zz_(-15.4, -3.0, 5)], lambda x, z: MD(x, z)-.01, every=1.6)


# ---- her after superstructure ----------------------------------------------------------------------------------------------------------------
AF = [(4.1, -53.4), (4.35, -52.0), (4.35, -36.6)]; ADK = 12.6


def after(out):
    B = P('After_Superstructure'); out.append(B); B.crease = 26; o = both(AF); B.prism(o, S-.01, ADK-.06, 'grey', bottom=False, top=False); footband(B, o, S); slab(B, [(x*1.06, z-(.2 if z < -50 else -.1 if z > -40 else 0)) for x, z in AF], ADK)
    fit(B, AF, S, ADK-.1, [(1, t, w) for t, w in ((.06, 's'), (.15, 'd'), (.25, 's'), (.34, 'g'), (.44, 's'), (.54, 's'), (.64, 'd'), (.74, 's'), (.84, 'h'), (.94, 's'))]); [B.door(s*2.4, S+.12, -53.4, 'z-', .68, 1.6) for s in (1, -1)]; [B.port(s*x, S+1.7, -53.4, 'z-', .15) for s in (1, -1) for x in (1.0, 3.5)]; [B.port(s*x, S+1.7, -36.6, 'z+', .16) for s in (1, -1) for x in (1.0, 3.4)]; [B.door(s*2.2, S+.12, -36.6, 'z+', .68, 1.6) for s in (1, -1)]
    for sg in (1, -1):
        for t in (.2, .49): raft_wall(B, wall_at(B, S+1.35, AF, 1, t, sg), 1.3, 2.4) if False else None
        lines_on(B, [(sg*x, z) for x, z in ((1.9, -53.5), (4.2, -53.5), (4.5, -52.0), (4.5, -36.75))], ADK, every=1.5); B.rungs(sg*4.35, S+.3, ADK-.1, -50.4, X_(sg), .42, .33, .12)
        # her after high-angle directors on round trunks at its fore corners
        x, z = sg*3.35, -38.5; B.lathe([(1.02, S), (1.02, 15.0), (1.14, 15.1), (1.14, 15.3), (0, 15.3)], x, 0, z, 'y', 40, 'grey'); [B.ring(1.03, .022, x, v, z, 'y', 40, 4, 'grey') for v in (13.6,)]; hacs4(B, x, 15.3, z, 0, 1.45)
        with B.at(T(x, 0, z) @ RY(pi-sg*.5)): B.rungs(0, ADK+.3, 15.0, 1.02, 'z+', .4, .33, .12)
        # the platform of her two after forty-four inch lamps
        x, z = sg*3.15, -45.2; B.lathe([(1.0, ADK), (1.0, 13.85), (1.15, 13.95), (0, 13.95)], x, 0, z, 'y', 36, 'grey'); B.lathe([(1.12, 13.9), (1.12, 14.0), (0, 14.0)], x, 0, z, 'y', 36, 'deck')
        for x, z, a in ((2.0, -41.8, sg*pi/2), (3.4, -48.4, sg*pi/2), (3.6, -41.6, sg*pi/2)): ready_box(B, sg*x, ADK, z, .95, .85, .48, a)
        for x, z in ((3.4, -49.8), (1.9, -48.6)): mushroom(B, sg*x, ADK, z, .28, .8)
        # Oerlikons on low round stands abaft it
        x, z = sg*4.0, -55.4; B.lathe([(1.45, S-.01), (1.45, S+.55), (0, S+.55)], x, 0, z, 'y', 36, 'grey'); B.lathe([(1.4, S+.554), (0, S+.554)], x, 0, z, 'y', 30, 'deck'); shield(B, [(x+1.45*math.cos(t), z+1.45*math.sin(t)) for t in [lerp(-2.2, 1.75, i/18) if sg > 0 else pi-lerp(-2.2, 1.75, i/18) for i in range(19)]], S+.4, S+1.55, every=1.0)
    # the block abaft her mainmast: a signal office, a lamp's stand on its roof; the radar office behind it
    h = [(1.6, -43.6), (1.6, -40.6)]; o = both(h); B.prism(o, ADK-.01, 15.9, 'grey', bottom=False); deck_plate(B, [(x*1.06, -42.1+(z+42.1)*1.05) for x, z in o], 15.95, .08); footband(B, o, ADK, .18); [B.port(s*1.6, 14.3, z, X_(s), .15) for s in (1, -1) for z in (-42.8, -41.4)]; B.door(0, ADK+.12, -43.6, 'z-', .64, 1.6); lines_on(B, [(1.6, -43.6), (-1.6, -43.6)], 15.95, h=.95, every=1.0); [lines_on(B, [(s*1.6, -43.6), (s*1.6, -40.7)], 15.95, h=.95, every=1.0) for s in (1, -1)]
    h = [(1.7, -52.9), (1.7, -51.0)]; o = both(h); B.prism(o, ADK-.01, 14.8, 'grey', bottom=False); B.tube([(x, 14.8, z) for x, z in o], .035, 5, 'grey', closed=True); [B.port(s*1.7, 14.1, -52.0, X_(s), .15) for s in (1, -1)]; B.door(0, ADK+.1, -51.0, 'z+', .62, 1.55)
    B.lathe([(.9, ADK), (.9, 15.0), (1.3, 15.4), (1.3, 15.5), (0, 15.5)], .0, 0, -48.4, 'y', 32, 'grey'); lines_on(B, [(1.25*math.cos(a), -48.4+1.25*math.sin(a)) for a in [2*pi*i/16 for i in range(17)]], 15.5, h=.95, every=.8); B.rungs(0, ADK+.3, 15.3, -47.5, 'z+', .4, .33, .13); signal12(B, 0, 15.5, -48.4, pi, 1.3)
    # her after director for the 15-inch on its armoured trunk
    B.lathe([(1.85, S-.01), (1.85, 11.8), (1.62, 11.9), (1.62, 12.05), (0, 12.05)], 0, 0, -58.0, 'y', 48, 'grey'); B.lathe([(1.97, S), (1.97, S+.24), (1.87, S+.26)], 0, 0, -58.0, 'y', 44, 'dark'); dct(B, 12.25, -58.0, -1, False); B.push(T(0, 0, -58.0) @ RY(.0)); B.door(0, S+.12, 1.83, 'z+', .62, 1.5); B.pop()
    # the round stand of her after pom-pom, a screen about it
    z = PA[0]; B.lathe([(2.75, S-.01), (2.75, PA[1]-.12), (2.95, PA[1]-.04), (2.95, PA[1]), (0, PA[1])], 0, 0, z, 'y', 56, 'grey'); B.lathe([(2.6, PA[1]-.01), (2.6, PA[1]+.02), (0, PA[1]+.02)], 0, 0, z, 'y', 44, 'deck'); shield(B, [(2.95*math.cos(t), z+2.95*math.sin(t)) for t in [2*pi*i/36 for i in range(36)]], PA[1]-.1, PA[1]+.85, closed=True, every=1.1); fit(B, ov(2.75, 2.75, z, 24), S, PA[1]-.2, [(i, .5, 's') for i in range(2, 24, 5)], sg=(1,)) if False else None
    for s in (1, -1):
        with B.at(T(0, 0, z) @ RY(s*1.9)): B.rungs(0, S+.3, PA[1]+.7, 2.95, 'z+', .42, .33, .1)
        with B.at(T(0, 0, z) @ RY(s*.7)): B.locker(0, S, 3.3, 1.2, .9, .5, 0, 'grey') if False else B.port(0, S+1.0, 2.74, 'z+', .14)
        shield(B, side([(8.6, -58.6), (3.35, -66.8), (2.7, -68.3), (1.4, -69.3)], s), S-.02, S+.95, every=1.2)
        pomdir(B, s*5.6, S, -56.6, pi-s*.5)


# ---- her mainmast ----------------------------------------------------------------------------------------------------------------------------
MM, MS = -39.0, 26.3


def mainmast(out):
    M_ = P('Mainmast'); out.append(M_); M_.crease = 28; M_.tube([(0, ADK, MM), (0, MS+1.3, MM)], .3, 24, 'grey'); lg = lambda q, v: (q*lerp(1.5, .25, (v-15.9)/(25.2-15.9)), v, lerp(-41.6, -39.3, (v-15.9)/(25.2-15.9))); M_.lathe([(.6, 0), (.6, .1), (.36, .2), (0, .2)], 0, ADK, MM, 'y', 22, 'grey')
    for q in (1, -1): M_.tube([lg(q, 15.9), lg(q, 25.2)], .2, 16, 'grey'); M_.lathe([(.4, 0), (.4, .1), (.26, .2), (0, .2)], lg(q, 15.9)[0], 15.95, -41.6, 'y', 18, 'grey'); M_.tube([lg(q, 20.6), (0, 20.6, MM)], .05, 8, 'grey')
    ladder(M_, lambda v: (0, MM), 13.2, MS-.2, .3); starfish(M_, MM, MS, [(.9, -41.0), (1.6, -40.0), (1.6, -38.2), (.8, -37.3)])
    zt = MM-.7; r = table([(MS-1.6, .17), (34, .12), (40.8, .055)]); pole(M_, (0, MS-1.7, zt), (0, 40.8, zt), r); [M_.box(.6, .32, 1.2, 0, v, MM-.32, .05, 'grey') for v in (MS-1.4, MS+1.0)]; ladder(M_, lambda v: (0, zt), MS+1.4, 39, .15, -1); yard_on(M_, MS-.3, MM+.9, 4.6, .07); yard_on(M_, 33.8, zt-.2, 2.4, .05); yard_on(M_, 37.6, zt-.2, 1.7, .045)
    M_.tube([(0, 22.4, MM-.3), (0, 25.4, -44.2)], .09, 10, 'grey'); M_.rod((0, 25.4, -44.1), (0, 32.8, zt-.1), .014, 4, 'rail'); M_.lathe([(.1, 0), (.15, .1), (.1, .26), (0, .3)], 0, 40.8, zt, 'y', 14, 'dark')
    [M_.ring(.55, .035, 0, 34.8, zt+.7, ax, 24, 5, 'dark') for ax in ('x', 'z')]; M_.beam((0, 34.1, zt), (0, 34.1, zt+.8), .06, .06, 'grey'); M_.rod((0, 34.1, zt+.7), (0, 34.8, zt+.7), .03, 5, 'grey')


# ---- her quarterdeck ---------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    Q = P('Quarterdeck'); out.append(Q)
    for sg in (1, -1):
        for x, z, r, h in ((9.4, -65.2, .4, .95), (7.4, -71.8, .38, .95), (8.4, -78.6, .4, .85), (7.2, -84.6, .36, .85), (5.4, -89.8, .36, .85), (5.0, -95.0, .34, .8), (3.4, -103.0, .3, .8), (2.4, -109.0, .28, .75), (10.4, -58.0, .34, .85)): mushroom(Q, sg*x, on(x, z), z, r*.85, h)
        for x, z, a in ((8.6, -72.6, 0), (6.6, -87.4, 0), (4.8, -92.6, 0), (9.8, -62.0, sg*.6)): ready_box(Q, sg*x, on(x, z), z, 1.1, .8, .55, a)
        for x, z in ((4.2, -88.4), (3.0, -100.2), (6.6, -68.6), (9.6, -68.2)): hatch(Q, sg*x, on(x, z), z, 1.0, 1.4)
        for x, z in ((3.6, -91.5), (2.7, -97.5)): Q.lathe([(1.35, -.01), (1.35, .02), (0, .02)], sg*x, on(x, z)+.01, z, 'y', 32, 'deck'); shield(Q, [(sg*x+1.4*math.cos(t), z+1.4*math.sin(t)) for t in [lerp(-1.7, 1.7, i/16) if sg > 0 else pi+lerp(-1.7, 1.7, i/16) for i in range(17)]], on(x, z)-.03, on(x, z)+1.0, every=1.0)
        x, z = sg*(ME(-82)-.7), -82.0; v = on(7, z); Q.lathe([(.2, 0), (.2, .08), (.12, .3), (.11, .9), (0, .9)], x, v, z, 'y', 14, 'grey'); Q.tube([(x, v+.2, z), (x, v+2.6, z), (x+sg*.2, v+3.1, z), (x+sg*.9, v+3.3, z), (x+sg*1.4, v+3.2, z)], .085, 9, 'grey')
        hosereel(Q, sg*7.6, on(7.6, -76), -88.6+13, sg*pi/2, .34, .5); cable_drum(Q, sg*4.8, on(4.8, -99), -99.0, 0, .6, .9); paravane_(Q, sg*(ME(-63)-1.4), on(9, -63)+.62, -66.0, sg*.16)
        for i in range(3): Q.cyl(.3, 1.0, sg*1.9, on(2, -114)+.42, -113.0-.72*i, 'x', 16, .03, 'grey')
        [Q.beam((sg*e, on(2, -114)+.08, -112.4), (sg*e, on(2, -114)+.08, -115.0), .1, .12, 'grey') for e in (1.5, 2.3)]
    capstan(Q, 0, -105.4, .85); hatch(Q, 0, on(0, -94.6), -94.6, 1.3, 1.6); hatch(Q, 0, on(0, -86.8), -87.4, 1.3, 1.6)
    a, b = -119.4, on(0, -119.4); e = .34; Q.tube([(e, b, a), (e, b+7.0, a-.5)], .065, 8, 'grey'); [Q.rod((e+q*.6, b, a+1.3), (e, b+3.0, a-.2), .03, 5, 'grey') for q in (1, -1)]; Q.lathe([(.1, 0), (.14, .08), (0, .16)], e, b+7.0, a-.5, 'y', 12, 'grey')
    K_.gear(Q, [FR(z) for z in (-117, -108, -96, -80, -60)], [FR(z) for z in (-112, -100, -70)])
    zz = [lerp(-119.2, -52.8, i/44) for i in range(45)]
    for sg in (1, -1): lines_on(Q, [(sg*(ME(z)-.14), z) for z in zz], lambda x, z: MD(x, z)-.01, every=1.8)
    lines_on(Q, [(-1.5, -119.9), (0, -120.6), (1.5, -119.9)], lambda x, z: MD(0, -119.5), every=1.6)


# ---- her rigging -------------------------------------------------------------------------------------------------------------------------
def rigging(out):
    w = P('Rigging'); out.append(w)
    def span(A, B, sag=.5, r=.012, n=10):
        A, B = Vector(A), Vector(B); w.tube([A+(B-A)*(i/n)-Vector((0, 4*sag*(i/n)*(1-i/n), 0)) for i in range(n+1)], r, 4, 'rail')
        for t in (.06, .94): c = A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.26), (.05, -.2), (.03, -.1), (.05, 0), (.03, .1), (.05, .2), (0, .26)], ax='y', seg=7, mat='dark'); w.pop()
    f, m = FM-.95, MM-.7
    for q in (1, -1):
        for a, b in ((3.8, 2.2), (2.2, 1.1)): span((q*a, 39.65, f-.2), (q*b, 33.85, m-.2), 1.2)
        span((q*2.4, 44.45, f-.2), (q*1.4, 37.65, m-.2), 1.3)
        for t in (.42, .54, .66, .78, .9): w.rod((q*7.6*t, ST-.45, FM+1.5), (q*(2.6+1.7*(t-.42)), SG+1.0, 16.4), .008, 3, 'rail')
        w.rod((q*.2, 43.0, f), (q*1.9, ST+.05, 16.6), .014, 4, 'rail'); w.rod((q*.2, 36.0, m), (q*1.5, MS+.05, -40.0), .014, 4, 'rail'); w.rod((q*.3, MS-.2, MM), (q*12.4, S+.05, -36.8), .016, 4, 'rail'); w.rod((q*.3, ST-1.0, FM), (q*6.0, D2+.05, 12.6), .016, 4, 'rail')
        for z0, y0, x in ((5.8, D2, 6.4), (-12.4, BD, 9.2)):                                                                 # her funnels' stays
            for e in (-1, 1): w.rod((q*(1.9 if e > 0 else 1.3), FT1-.8, z0+e*1.7), (q*x, y0+.05, z0+e*3.0), .012, 3, 'rail')
    span((0, 49.0, f), (0, 40.6, m), 1.6); span((0, 40.4, m), (0, on(0, -113)+2.4, -113.0), 1.2); w.rod((0, on(0, -113), -113.0), (0, on(0, -113)+2.5, -113.0), .04, 6, 'grey')
