"""Steel Currents: Naval Battles. HMS Lion as she was laid down in 1939 and never finished: nine 16-inch in three triples,
sixteen 5.25-inch in eight twins, six eight-barrelled pom-poms, her two hangars and her Walruses.

*Measured* off the Admiralty's sheer drawing of her class, December 1938 (National Maritime Museum, Greenwich): her body plan
(lion_lines.py), where her turrets, her guns, her funnels and the ends of her houses stand. *Off a side view and a deck plan*
of the 1939 design set to one scale: her bridge, her masts, her pom-poms, her cranes and her boats. *Carried over* from the
King George V, whose next step she was and whose bridge, hangars, directors and cranes the design kept: the detail of them
(kgv.py). *Worked out*: the fittings of her walls. Everything in metres: z from her middle, y from her waterline. A part of
her drawn as the King George V's is drawn at that ship's own places and moved to hers in one piece (`Q_`)."""
from common import *
from hullform import FT
from lion_lines import L, STATIONS, STERN, DR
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
from bismarck import fit, footband, knees, wall_at, capstan, ov

K_ = Deck(L, .02); MD, ME = K_.MD, K_.ME
OZ = [0.0]          # how far along her the part in hand is moved
def on(x, z): return MD(x, z+OZ[0])
def me(z): return ME(z+OZ[0])


def Q_(name, dz=0.0):
    p = P(name); OZ[0] = dz; p.push(T(0, 0, dz)); return p


FWD, AFT, QD = -3.6, -3.0, -4.0          # her hangars, tower and catapult; her after superstructure; her quarterdeck
bk.on = on
SH = lambda z: MD(me(z), z+OZ[0])
S, N1, HR, BD, SG, LB, UB, CP, CR = 9.2, 11.9, 12.75, 11.7, 16.8, 19.14, 21.8, 22.4, 24.95          # shelter deck, No 1 platform, hangar roof, boat deck, signal deck, lower and upper bridge, compass platform and its roof
X_ = lambda s: 'x+' if s > 0 else 'x-'

# ---- her mountings ------------------------------------------------------------------------------------------
def turret16x(b, g):
    """X turret: the emergency director in its own armoured hood on the roof, looking the way her guns do."""
    r = turret16l(b, g); b.lathe([(1.75, 3.0), (1.75, 3.5), (1.6, 3.55), (0, 3.55)], 0, 0, -3.5, 'y', 44, 'grey'); dct(b, 3.7, -3.5, 1, False); return r


KINDS = {**rn.KINDS, 'bl16x': (turret16x, 3)}
TT = [(50.3, 7.75), (32.6, 11.25), (-64.8, 7.75)]
S5 = [(12.9, -2.2, S, 0), (12.6, 7.1, None, 0), (12.8, -26.4, S, pi), (12.2, -39.2, None, pi)]
PM = [(6.3, 7.5, HR+.3, 0), (5.5, .55, 15.2, 0)]; PA = (3.07, -50.1, BD+1.3)          # hers on her hangars at FWD, the pair on her after superstructure at AFT
SEATS = [('bl16l', 'Turret_1', 0, TT[0][1], TT[0][0], 0), ('bl16l', 'Turret_2', 0, TT[1][1], TT[1][0], 0), ('bl16x', 'Turret_3', 0, TT[2][1], TT[2][0], pi)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, y, a) in enumerate(S5): SEATS.append(('qf525', f'Five_{s}{i+1}', sg*x, y+.06 if y else MD(x, z)+.1, z, a))
    for i, (x, z, y, a) in enumerate(PM): SEATS.append(('pom8', f'Pom_{s}{i+1}', sg*x, y, z+FWD, a))
    SEATS.append(('pom8', f'Pom_{s}3', sg*PA[0], PA[2], PA[1]+AFT, pi))
SEATS.sort(key=lambda s: s[1])          # as Blender writes them out, so the sheet and the model stand in one order

SHEET = {'main': ['bl16l', 'bl16x'], 'sec': ['qf525'], 'names': ['A', 'B', 'X'], 'aa': [
    ('pom8', '2-pdr Mk VIII octuple', 40, .5, 3400, 'pompom', (-.17, 1.40), ['Her six eight-barrelled pom-poms: two a side abreast her fore funnel and her foremast, and a pair on', 'the after end of her superstructure, looking out over X turret.'])]}
VIEWS = {'plan': ((-900, 14, 0), (0, 18, 0), 6.2), 'bow': ((96, 34, 184), (0, 8, 32), 32), 'quarter': ((-100, 40, -186), (0, 8, -30), 32), 'port': ((340, 20, 0), (0, 12, 0), 42), 'stbd': ((-340, 20, 0), (0, 12, 0), 42), 'top': ((0, 365, 0), (0, 0, .01), 40), 'bridge': ((36, 30, 68), (0, 17, 22), 36),
         'brsd': ((48, 22, 22), (0, 17, 14), 40), 'brbk': ((-34, 40, -18), (0, 18, 12), 40), 'brfr': ((6, 20, 66), (0, 18, 24), 30), 'mid': ((52, 36, -2), (0, 11, -14), 46), 'mid2': ((-46, 34, -54), (0, 12, -24), 46), 'after': ((34, 30, -84), (0, 11, -48), 40), 'aftp': ((44, 16, -44), (0, 12, -42), 40), 'side': ((70, 11, 6), (12, 7, -2), 50), 'under': ((46, -20, -150), (0, -6, -92), 34),
         'fcsl': ((26, 28, 132), (0, 7, 84), 40), 'stern': ((34, 20, -160), (0, 5, -90), 34), 'fun': ((30, 34, -18), (0, 16, 2), 44), 'top_': ((20, 42, 36), (0, 29, 12), 32), 'han': ((10, 18, -30), (0, 10, 2), 44)}
LAMPS = []


def build():
    LAMPS.clear(); out = []; H = P('Hull'); H.crease = 40; out.append(H); L.shell(H, STATIONS, STERN, rows=44, across=12, camber=.02, paint=lambda z: 'wood' if z < 108 else 'deck')
    underwater(out); sides(out); forecastle(out); barbettes(out); lower(out); hangar(out); tower(out); bridge(out); tops(out); foremast(out); funnels(out); catapult(out); after(out); boats(out); cranes(out); mainmast(out); quarterdeck(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'bl16l': 28, 'bl16x': 28, 'qf525': 28, 'pom8': 30})


# ---- below her waterline -------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); m = 1/FT; q = lambda v: (112.8-v)/1.0
    zf = lambda z: L.f(z)
    K_Z = Deck(L, .02); K_Z.Z = lambda z: z                                                          # her shafts are given by where they stand, not by frames
    K_Z.y = lambda h: (h-DR)*FT; K_Z.screws(K, [(8.1*m, -64.0, 11.0, 8.9*m, -92.2, 11.6, ((-90.2, 5.4*m, 7.8*m),), -8.0), (4.2*m, -76.0, 8.8, 4.95*m, -101.9, 9.4, ((-99.9, 1.6*m, 4.4*m),), -8.0)])
    K.box(.55, .5, 7.0, 0, -4.35, -105.6, .1, 'hull')
    rudder(K, [(-9.05, -107.2), (-7.0, -107.0), (-3.4, -106.9)], [(-9.05, -113.0), (-6.6, -113.9), (-3.0, -114.1)], .8, x=0); K.lathe([(.55, -4.2), (.55, -2.4)], 0, 0, -109.0, 'y', 22, 'hull')
    bilge_keel(K, L, -48, 36, y=lambda z: -7.45+.0011*abs(z)**1.6, d=.9)


# ---- on her side ---------------------------------------------------------------------------------------------------------
def sides(out):
    F = P('Hull_Fittings'); out.append(F); zz = [lerp(-119.45, 118.6, i/170) for i in range(171)]; stem = lambda y: L.z(L.stem((y-L.base)/FT))
    F.tube([(0, y, stem(y)+.02) for y in [lerp(-8.9, SH(118.6)-.1, i/24) for i in range(25)]], .1, 8, 'hull')
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.015), SH(z)+.012, z) for z in zz], .055, 6, 'grey'); F.tube([(sg*(ME(z)-.3), MD(ME(z)-.3, z)+.05, z) for z in zz[2:-2]], 1, mat='grey', sq=(.06, .1))
        # her degaussing cable in its casing, up her side below her deck, and the butts of her belt
        F.tube([(sg*(L.half(z, SH(z)-2.15)+.05), SH(z)-2.15, z) for z in zz[3:-3]], 1, mat='grey', sq=(.2, .1))
        for z in range(-111, 114, 3): v = SH(z)-2.15; F.beam((sg*(L.half(z, v)+.06), v-.16, z), (sg*(L.half(z, v)+.06), v+.16, z), .1, .14, 'grey')
        for z0, z1, n, d in ((-114, -78, 17, 1.05), (-74, 55, 42, 1.05), (60, 106, 17, 1.1), (-112, -79, 15, 3.4), (61, 103, 15, 3.5)): [side_port(F, L, sg, z, SH(z)-d, .16) for z in [lerp(z0, z1, i/(n-1)) for i in range(n)]]
        for z in (98, 61, 24, -18, -50, -92):                                                          # rungs up her side
            v = .8
            while v < SH(z)-.3: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.11), v, z-.2), (sg*(x+.11), v, z+.2), (sg*(x-.02), v, z+.2)], .017, 4, 'rail'); v += .36
        for z in range(-104, 104, 12): F.tube([(sg*(L.half(z, 4.2)-.05), 4.2, z), (sg*(L.half(z, 4.2)+.12), 4.1, z), (sg*(L.half(z, 1.9)+.12), 1.9, z)], .05, 6, 'grey')
        F.beam((sg*(L.half(27.8, 5.2)+.12), 5.3, 27.8), (sg*(L.half(27.8, .8)+.14), .6, 27.8), .3, .56, 'grey')
        for z0, z1 in ((20.0, 11.8), (-61.4, -69.4)):                                                    # her accommodation ladders, down
            v = SH(z0)-.1; F.stairs((sg*(L.half(z1, 1.2)+.62), 1.15, z1), (sg*(ME(z0)+.62), v, z0), .75); o = side([(ME(z0)-.02, z0-.1), (ME(z0)+1.1, z0-.1), (ME(z0)+1.1, z0+1.3), (ME(z0)-.02, z0+1.3)], sg); deck_plate(F, o, v+.03, .07); lines_on(F, [(sg*(ME(z0)+1.05), z0-.1), (sg*(ME(z0)+1.05), z0+1.25)], v+.03, h=.95, every=1.2)
        F.tube([(sg*(L.half(z, 4.7)+.24), 4.7, z) for z in [lerp(56, 40, i/8) for i in range(9)]], .13, 10, 'wood'); [F.cube(.42, .12, .14, sg*(L.half(z, 4.7)+.1), 4.52, z, 'grey') for z in (54, 48, 42)]
        for z in ((110.4,) if sg > 0 else (110.4, 105.0)):                                                 # her anchors: two to starboard, one to port
            v = SH(z)-2.3; x = L.half(z, v); a = math.atan2(L.half(z-.6, v)-L.half(z+.6, v), 1.2); b = math.atan2(L.half(z, v+.5)-L.half(z, v-.8), 1.3)
            with F.at(T(sg*(x+.1), v, z) @ RY(sg*(pi/2-a)) @ RX(b)):
                F.lathe([(.74, -.24), (.9, -.1), (.9, .05), (.7, .15), (.6, .02), (.6, -.2)], 0, .1, 0, 'z', 26, 'grey'); F.lathe([(.6, 0), (0, 0)], 0, .1, 0, 'z', 20, 'black'); F.beam((0, .1, .12), (0, -1.75, .2), .3, .28, 'dark'); F.box(1.9, .42, .36, 0, -1.82, .22, .06, 'dark')
                for q in (-1, 1): F.side([(.06, -1.76), (.42, -1.76), (.37, -.85), (.24, -.5), (.09, -.85)], .3, q*.74, mat='dark')
    F.lathe([(.5, -.4), (.58, -.26), (.58, .26), (.5, .4), (.36, .32), (.36, -.32), (.5, -.4)], 0, SH(118.6)+.42, 119.0, 'z', 24, 'grey')


# ---- her forecastle ---------------------------------------------------------------------------------------------------------
def breakwater(F, q, hh, sg, lean=.8):
    q = [(sg*a, b) for a, b in q]; top = lambda a, b: on(a, b)+hh; F.wall(q, lambda a, b: on(a, b)-.05, top, .05); F.tube([(a, top(a, b), b) for a, b in q], .05, 6, 'grey')
    for (a, b), (c, d) in zip(q, q[1:]):
        l = math.dist((a, b), (c, d)); nx, nz = (d-b)/l, -(c-a)/l; s_ = -1 if nz > 0 else 1; k_ = max(1, int(l/1.3))
        for i in range(k_): t = (i+.5)/k_; x, z = lerp(a, c, t), lerp(b, d, t); F.beam((x, on(x, z)+hh*.92, z), (x+nx*s_*lean, on(x, z)+.02, z+nz*s_*lean), .05, .1, 'grey')


def forecastle(out):
    F = P('Forecastle'); out.append(F); X, Z = 2.35, 86.6; G = lambda z: z+max(0, min(1, (z-56)/14))*5.6          # her ground tackle stands further from her middle
    for sg in (1, -1):
        h, w = (sg*3.0, 108.6), (sg*X, Z+1.6); n = 44; F.cable([(lerp(h[0], w[0], i/n), on(2.6, lerp(h[1], w[1], i/n))+.15, lerp(h[1], w[1], i/n)) for i in range(n+1)]+[(sg*(X-.3), on(2.0, Z-1.6)+.3, Z-1.7), (sg*1.9, on(1.6, Z-3.0)+.2, Z-3.4)], .11)
        F.lathe([(.7, 0), (.7, .18), (.5, .33), (.32, .33), (.32, .02), (0, .02)], sg*1.9, on(1.9, Z-3.9), Z-3.9, 'y', 24, 'grey'); capstan(F, sg*X, Z, .95)
        F.lathe([(1.0, -.02), (1.05, .1), (.85, .22), (.6, .22), (.55, .02), (0, .02)], sg*3.15, on(3.0, 109.2), 109.2, 'y', 28, 'grey')               # the hawsepipe's mouth in her deck
        for z in (104.6, 96.2): xx = lerp(h[0], w[0], (h[1]-z)/(h[1]-w[1])); F.box(.56, .36, 1.1, xx, on(2.6, z)+.2, z, .04, 'grey'); F.beam((xx, on(2.6, z)+.34, z), (xx, on(2.6, z)+.74, z-.44), .09, .09, 'dark')
        o = [(sg*(lerp(3.0, X, (108.6-z)/20)+e), on(2.6, z)+.02, z) for z, e in [(108.2, .75), (102, .75), (95, .75), (88.8, .9)]+[(88.8, -.8), (95, -.7), (102, -.7), (108.2, -.75)]]; F.add(o, [tuple(range(8)) if sg < 0 else tuple(range(8))[::-1]], 'deck')
        for x, z, r, hh in ((1.0, 106.6, .28, .85), (2.6, 104.6, .28, .85), (5.0, 86.2, .4, .95), (6.6, 78.4, .42, 1.0), (3.2, 77.4, .36, .9), (5.0, 74.2, .45, 1.0), (8.6, 70.0, .4, .95), (6.3, 67.4, .4, .95), (9.0, 58.0, .36, .9), (10.4, 53.4, .4, .95), (11.6, 47.0, .4, .95), (9.6, 41.6, .4, .95), (12.8, 36.6, .36, .9), (10.2, 33.4, .4, .95)): z = G(z); mushroom(F, sg*x, on(x, z), z, r*.85, hh)
        for x, z in ((3.6, 72.0), (6.4, 63.8), (9.6, 36.6), (8.4, 28.0)): z = G(z); hatch(F, sg*x, on(x, z), z, 1.0, 1.4)
        for x, z, a in ((7.0, 74.4, 0), (4.4, 65.6, 0), (8.4, 55.4, sg*pi/2), (9.4, 44.0, sg*pi/2), (8.3, 40.4, 0), (11.2, 30.6, 0), (7.4, 26.6, sg*.4)): z = G(z); ready_box(F, sg*x, on(x, z), z, 1.2, .9, .55, a)
        for x, z, a in ((7.3, 60.6, sg*.35), (9.2, 25.4, sg*.7)): cable_drum(F, sg*x, on(x, z), z, a, .6, .9)
        x, z = sg*(ME(96.0)-.65), 96.0; v = on(5, z); F.lathe([(.2, 0), (.2, .08), (.12, .3), (.11, .9), (0, .9)], x, v, z, 'y', 14, 'grey'); F.tube([(x, v+.2, z), (x, v+2.3, z), (x+sg*.2, v+2.8, z), (x+sg*.8, v+3.0, z), (x+sg*1.3, v+2.9, z)], .08, 9, 'grey')
        # spare spars lashed either hand of A, her paravanes, the shelters on which her Oerlikons stand
        for k in range(4): z0, z1 = 43.9+.5*(k % 2), 54.6-.4*(k % 3); F.tube([(sg*(7.35+.32*k), on(8, z)+.3+.14*(k % 2), z) for z in (z0, z1)], .12, 9, 'wood')
        for z in (45.6, 49.2, 52.8): F.box(1.5, .2, .2, sg*7.85, on(8, z)+.1, z, .03, 'grey')
        paravane_(F, sg*(ME(40)-1.6), on(12, 40)+.62, 40.0, 0.0); hosereel(F, sg*9.0, on(9.0, 60.6), 60.6, sg*pi/2, .34, .5)
        breakwater(F, [(14.6, 29.4), (9.6, 33.3), (5.3, 36.4)], .95, sg); breakwater(F, [(10.2, 75.2), (4.0, 83.0), (0, 83.0)], 1.15, sg, 1.0)
    capstan(F, 0, 91.4, .7)
    for x, z, w, l in ((0, 98.0, 1.3, 1.7), (0, 79.4, 1.4, 1.8), (0, 103.4, .8, 1.1)):
        b = on(0, z)+.02; F.loft([[(x-w*.5, b, z-l*.5), (x+w*.5, b, z-l*.5), (x+w*.5, b+.5, z-l*.5), (x-w*.5, b+.5, z-l*.5)], [(x-w*.5, b, z+l*.3), (x+w*.5, b, z+l*.3), (x+w*.5, b+.4, z+l*.3), (x-w*.5, b+.4, z+l*.3)], [(x-.06, b, z+l*.9), (x+.06, b, z+l*.9), (x+.06, b+.08, z+l*.9), (x-.06, b+.08, z+l*.9)]], 'grey')
    a, b = 118.0, on(0, 118.0); F.tube([(0, b, a), (0, b+5.6, a+.35)], .055, 8, 'grey'); [F.rod((q*.4, b, a-1.0), (0, b+2.4, a+.12), .025, 5, 'grey') for q in (1, -1)]
    K_.gear(F, [FR_(z) for z in (114.6, 101, 86.4, 66, 46)], [FR_(z) for z in (112.2, 91, 68, 43.6)])
    zz = [lerp(-24.0, 118.2, i/80) for i in range(81)]
    for sg in (1, -1): rails(F, [(sg*(ME(z)-.14), z) for z in zz], lambda x, z: MD(x, z)-.01, closed=False, every=1.8, holes=[(sg*15.9, -14.9, 2.0), (sg*15.4, 20.6, 1.0)])


FR_ = lambda z: L.f(z)


# ---- the rings under her turrets ----------------------------------------------------------------------------------------------
def barbettes(out):
    A = P('Barbettes'); out.append(A)
    for (z, y1), R in zip(TT, (6.1, 6.1, 6.1)):
        b = on(0, z); y = y1-.17; A.lathe([(R, b-.4), (R, y-.1), (R+.04, y-.08), (R+.04, y-.02), (R-.1, y), (0, y)], 0, 0, z, 'y', 88, 'grey'); A.lathe([(R+.06, b-.3), (R+.06, b+.26), (R, b+.28)], 0, 0, z, 'y', 88, 'dark')
        for k in range(8): a = 2*pi*(k+.5)/8; A.beam(((R+.004)*math.cos(a), b, z+(R+.004)*math.sin(a)), ((R+.004)*math.cos(a), y-.1, z+(R+.004)*math.sin(a)), .16, .02, 'grey')
        with A.at(T(0, 0, z) @ RY(0 if z > 0 else pi)):
            for s in (1, -1):
                if y1-b > 3:
                    for a in (.42, .8, 1.25, 1.9): trunk(A, R, b, y1-(.9 if a < 1 else 1.4), s*a, .62, .5)
                    A.push(RY(s*1.6)); A.rungs(0, b+.3, y1-.5, R, 'z+', .42, .33, .11); A.pop(); A.push(RY(s*2.3)); A.door(0, b+.22, R-.02, 'z+', .68, 1.55); A.pop()
                    A.ring(R+.02, .026, 0, lerp(b, y1, .55), 0, 'y', 80, 4, 'grey')
                    for a in (.15, 1.02): A.push(RY(s*a)); A.raft(0, b+2.2, .28, .9, 1.7, .14, RX(pi/2)) if False else A.port(0, b+2.6, R, 'z+', .15); A.pop()
                for a, h in ((.75, .8), (1.35, .75), (2.5, .8)): r = R+1.0; mushroom(A, s*r*math.sin(a), on(r*math.sin(a), z), r*math.cos(a), .26, h)


# ---- the walls off her upper deck, her shelter deck's wings ---------------------------------------------------------------------
def lobe(cx, cz, r, a, b, n=20): return [(cx+r*math.cos(t), cz+r*math.sin(t)) for t in [lerp(a, b, i/n) for i in range(n+1)]]
WF = [(8.85, -6.3), (9.9, -6.3), (11.0, -4.9)]+lobe(12.9, -2.2, 2.62, -1.95, .75)+[(13.1, 2.0), (11.4, 4.3), (8.85, 5.2)]         # the wing her fore upper 5.25-inch stands on, abreast her fore funnel
WA = [(9.1, -34.7), (10.6, -34.1), (12.2, -30.8), (14.1, -28.9)]+lobe(12.8, -26.4, 2.62, -.95, 1.95)+[(10.6, -23.1), (9.1, -23.1)]                          # and her after one


def lower(out):
    A = P('Shelter_Deck'); OZ[0] = 0.0; out.append(A); A.crease = 28
    for W, sec, zc in ((WF, .4, S5[0]), (WA, -22.3, S5[2])):
        for sg in (1, -1):
            o = side(W, sg); A.prism(o, lambda x, z: on(x, z)-.06, S-.06, 'grey', bottom=False, top=False); footband(A, o, on); lip = side(outset(W, .16) if False else [(x+(.16 if x > 9.2 else 0), z) for x, z in W], sg); deck_plate(A, lip, S, .1)
            A.lathe([(2.5, -.02), (2.5, .05), (0, .05)], sg*zc[0], S, zc[1], 'y', 56, 'grey')
            rails(A, [(sg*(x+.05), z) for x, z in W[1:-1]], S, closed=False, every=1.4, holes=[(sg*zc[0], zc[1], 3.0)])
    r = random.Random(3); n = len(WF)
    fit(A, WF, on, S-.1, [(0, .5, 's'), (6, .5, 's'), (10, .5, 's'), (14, .5, 's'), (18, .5, 's'), (n-4, .3, 's'), (n-4, .72, 'd'), (n-3, .5, 's'), (n-2, .5, 'g')]); n = len(WA)
    fit(A, WA, on, S-.1, [(0, .5, 'g'), (1, .3, 's'), (1, .72, 'd'), (2, .5, 's'), (8, .5, 's'), (12, .5, 's'), (16, .5, 's'), (20, .5, 's')])
    for sg in (1, -1):
        # the round drums under her two lower mountings
        for x, z, _, a in (S5[1], S5[3]): b = on(x, z); A.lathe([(2.5, b-.2), (2.5, b+.1), (0, b+.1)], sg*x, 0, z, 'y', 56, 'grey')
        # carley floats laid on the wings, lockers, vents, the ladders up
        raft_(A, sg*11.2, S, 2.2, 3)
        A.whaleboat(sg*11.4, S+.3, -31.4, 4.2, 1.5, .7, yaw=sg*.1); [A.box(1.0, .25, .16, sg*11.4, S+.13, z, .02, 'wood') for z in (-32.4, -30.4)]
        for x, z, a in ((9.7, 4.1, 0), (9.5, -.6, sg*pi/2), (10.0, -33.3, 0), (9.7, -31.4, sg*pi/2)): ready_box(A, sg*x, S, z, 1.0, .85, .5, a)
        for x, z in ((9.7, -29.6),): mushroom(A, sg*x, S, z, .26, .8)
        A.push(T(sg*9.9, 0, 4.83) @ RY(sg*.339)); A.rungs(0, on(9.9, 8)+.3, S-.1, 0, 'z+', .42, .33, .12); A.pop(); A.push(T(sg*9.85, 0, -34.4) @ RY(pi-sg*.38)); A.rungs(0, on(9.9, -30)+.3, S-.1, 0, 'z+', .42, .33, .12); A.pop()
        A.stairs((sg*10.9, on(11, -9.5), -9.6), (sg*10.4, S, -6.5), .7); A.stairs((sg*10.9, on(11, -19.8), -19.8), (sg*10.8, S, -22.9), .7)


def raft_(p, x, y, z, k=2, w=1.5, l=2.7):
    from usn_cruiser import raft_flat
    for i in range(k): raft_flat(p, x, y+.24+.4*i, z, w, l, .18)


def raft_wall(B, M_, w=1.35, l=2.5, up=True):
    """A carley float hung flat on a wall, on its two rails."""
    a, b = (w/2, l/2) if up else (l/2, w/2)
    with B.at(M_ @ T(0, 0, .26)):
        B.tube([(x, y, 0) for x, y in rrect(-a, -b, a, b, w*.46, 5)], .19, 10, 'canvas', closed=True); L_ = max(a, b)
        for e in (-.72, -.36, 0, .36, .72): B.beam((-a*.9, e*b, 0), (a*.9, e*b, 0), .05, .1, 'wood') if up else B.beam((e*a, -b*.9, 0), (e*a, b*.9, 0), .1, .05, 'wood')
        for e in (-.6, .6): B.beam((-a-.16, e*b, -.22), (a+.16, e*b, -.22), .08, .1, 'grey') if up else B.beam((e*a, -b-.16, -.22), (e*a, b+.16, -.22), .08, .1, 'grey')


# ---- her two hangars, either side of her fore funnel, the pom-poms over them --------------------------------------------------------
HA = [(8.85, -3.1), (8.85, 8.9), (7.4, 11.12)]


def hangar(out):
    A = Q_('Hangars', FWD); k_ = (HR-.12-on(5, -3.2))/7.1; out.append(A); A.crease = 26; o = HA+[(-x, z) for x, z in HA[::-1]]; A.prism(o, lambda x, z: on(x, z)-.06, HR-.06, 'grey', bottom=False, top=False); footband(A, o, on); deck_plate(A, [(x*1.02, z-(.12 if z < 0 else 0)) for x, z in o], HR, .11)
    A.tube([(x*1.002, S, z) for x, z in o], .035, 4, 'grey', closed=True); q = HA
    fit(A, q, S, HR-.1, [(0, .06, 's'), (0, .52, 'g'), (0, .93, 's'), (1, .5, 's')]); fit(A, q, on, S-.1, [(0, .97, 's')])
    for sg in (1, -1):
        for t in (.2, .36, .68, .82): raft_wall(A, wall_at(A, 10.9, q, 0, t, sg), 1.5, 2.7)
        # the hangar's mouth, looking aft on to her catapult: its shutter in leaves, the rail it runs on, rails in the deck
        x0, x1 = sg*2.75, sg*8.35; c = (x0+x1)/2; w = abs(x1-x0); b = on(5, -3.2); A.box(w+.5, 6.0*k_, .1, c, b+3.0*k_, -3.14, .03, 'grey'); A.box(w, 5.7*k_, .06, c, b+2.9*k_, -3.2, .02, 'grey')
        for i in range(1, 19): A.beam((x0, b+.12+.3*i*k_, -3.24), (x1, b+.12+.3*i*k_, -3.24), .05, .04, 'grey')
        for i in range(5): A.beam((lerp(x0, x1, i/4), b+.05, -3.26), (lerp(x0, x1, i/4), b+5.8*k_, -3.26), .08, .1, 'grey')
        A.box(w+.7, .3, .4, c, b+6.05*k_, -3.3, .05, 'grey'); [A.cyl(.12, .3, x, b+6.05*k_, -3.5, 'x', 12, .01, 'dark') for x in (x0+sg*.6, x1-sg*.6)]
        for e in (4.4, 6.6): A.beam((sg*e, on(5, -7)+.03, -3.2), (sg*e, on(5, -7)+.03, -10.0), .12, .07, 'dark')
        # her pom-poms: the after one up on a drum abreast the funnel, the fore one on her hangar's roof, each inside its screen
        x, z, v, _ = PM[1]; v -= .03; A.lathe([(1.9, HR-.02), (1.9, v-1.0), (2.7, v-.12), (2.7, v), (0, v)], sg*x, 0, z, 'y', 52, 'grey'); A.lathe([(2.0, HR), (2.0, HR+.24), (1.9, HR+.26)], sg*x, 0, z, 'y', 44, 'dark')
        o2 = side([(3.0, -2.2), (3.6, -3.4), (6.6, -3.4), (8.6, -1.6), (8.8, 1.4), (7.4, 3.8), (3.2, 3.8)], sg); A.prism(o2, v-.12, v+.006, 'grey', top=False); A.prism(o2, v+.004, v+.01, 'deck', bottom=False); shield(A, side([(3.3, -2.8), (3.6, -3.4), (6.6, -3.4), (8.6, -1.6), (8.8, 1.4), (7.4, 3.8), (4.2, 3.8)], sg), v-.12, v+.8, every=1.1)
        for a, b_ in ((8.2, -1.0), (8.2, 1.4), (6.4, -3.0), (3.6, -3.0)): pillar(A, sg*a, HR, v-.1, b_, .08)
        for i in range(14): a = 2*pi*i/14; r = 3.0; A.beam((sg*x+1.9*math.cos(a), v-1.0, z+1.9*math.sin(a)), (sg*x+r*math.cos(a), v-.12, z+r*math.sin(a)), .05, .1, 'grey')
        x, z, v, _ = PM[0]; v -= .03; A.lathe([(1.9, HR-.02), (1.9, v), (0, v)], sg*x, 0, z, 'y', 48, 'grey')
        c = lobe(x, z, 3.05, -.7, 2.3, 24); lip = [(x_, z_) for x_, z_ in c]; o3 = side([(8.6, 5.2)]+lip+[(4.0, 9.9), (4.0, 5.2)], sg); A.prism(o3, HR-.12, HR+.012, 'grey', top=False); A.prism(o3, HR+.01, HR+.016, 'deck', bottom=False); shield(A, side([(8.75, 5.1)]+lip+[(3.9, 9.95)], sg), HR-.12, HR+1.05, every=1.1)
        for t in (.0, .4, .8, 1.2): a_, b_ = x+3.0*math.cos(t), z+3.0*math.sin(t); bracket(A, (sg*min(8.7, a_-.5), b_), (sg*a_, b_), HR-.12, 1.3, .06) if a_ > 8.95 else None
        for x, z, a in ((8.0, 4.6, 0), (3.9, 4.5, 0)): ready_box(A, sg*x, HR, z, 1.0, .85, .5, a)
        A.stairs((sg*2.9, HR, 6.9), (sg*2.9, 15.2, 4.0), .62); mushroom(A, sg*7.8, HR, -2.4, .26, .7); A.rungs(sg*8.85, S+.3, HR-.1, 3.6, X_(sg), .42, .33, .12)
    rails(A, [(x*1.01, z) for x, z in HA]+[(-x*1.01, z) for x, z in HA[::-1]], HR, closed=False, every=1.6, holes=[(s*6.3, 7.5, 3.9) for s in (1, -1)])


# ---- her tower ------------------------------------------------------------------------------------------------------------------
T1 = [(7.4, 11.15), (7.4, 14.0), (8.9, 14.4), (8.9, 20.4), (3.75, 25.7), (3.6, 26.9)]
T2 = [(5.6, 11.15), (5.6, 20.8), (2.5, 26.9)]
P2 = [(1.7, 5.7), (5.9, 10.9), (6.75, 13.6), (6.95, 19.6), (2.75, 27.05)]
T3 = [(4.6, 11.4), (4.6, 21.3), (2.5, 26.9)]
P3 = [(4.6, 10.95), (5.3, 11.4), (5.3, 19.6), (4.6, 22.0), (4.0, 24.2)]
T4 = [(3.55, 12.1), (3.55, 24.4), (2.7, 28.6)]
P4 = [(4.4, 12.6), (4.7, 13.4), (4.75, 19.4), (4.0, 24.0)]
CB = [(3.15, 23.0), (3.45, 24.5), (2.7, 28.62)]
both = lambda h: h+[(-x, z) for x, z in h[::-1]]


def slab(B, half, y, mat='deck', th=.1): deck_plate(B, both(half), y, th, mat)


def panes(B, o, v, rows, w=.56, h=.6):
    """Windows let into a wall, `rows`: (wall, how many), each under its own eyebrow, every other one with its clear view screen."""
    for i, n in rows:
        for k in range(n):
            for sg in (1, -1):
                with B.at(wall_at(B, v, o, i, (k+.5)/n, sg)): B.box(w+.12, h+.12, .05, 0, 0, .01, .02, 'grey'); B.cube(w, h, .03, 0, 0, .03, 'glass'); B.cube(w+.2, .04, .16, 0, h/2+.12, .08, 'grey'); B.lathe([(.14, .046), (.12, .06), (0, .06)], 0, .02, 0, 'z', 16, 'glass') if k % 2 == 0 and h > .5 else None


def front(B, z, v, xs, w, h, yaw=0):
    for x in xs: B.push(T(x, v, z)); B.box(w+.12, h+.12, .05, 0, 0, .01, .02, 'grey'); B.cube(w, h, .03, 0, 0, .03, 'glass'); B.cube(w+.2, .04, .16, 0, h/2+.12, .08, 'grey'); B.pop()


def tower(out):
    B = Q_('Tower', FWD); out.append(B); B.crease = 24; o = both(T1)
    B.prism(o, lambda x, z: on(x, z)-.06, N1-.06, 'grey', bottom=False, top=False); footband(B, o, on); slab(B, [(x*1.015, z+(.05 if z > 26 else -.0)) for x, z in T1], N1); [B.tube([(x*1.002, v, z) for x, z in o], .03, 4, 'grey', closed=True) for v in (S,)]
    fit(B, T1, on, S-.1, [(0, .5, 's'), (2, .08, 's'), (2, .24, 'd'), (2, .4, 's'), (2, .58, 'd'), (2, .74, 's'), (2, .92, 'h'), (3, .12, 's'), (3, .3, 's'), (3, .5, 'g'), (3, .7, 's'), (3, .88, 's'), (4, .5, 's')]); fit(B, T1, S, N1-.1, [(0, .5, 's'), (2, .1, 's'), (2, .5, 's'), (2, .9, 's'), (3, .1, 's'), (3, .92, 's')])
    for sg in (1, -1):
        for t in (.3, .62): raft_wall(B, wall_at(B, 9.9, T1, 3, t, sg), 1.5, 2.6)
        # lashed hammocks in their netting along her side's rail
        for i in range(17): x, z, w_ = wallspot(T1[2], T1[3], .06+.055*i); B.push(T(sg*(x-.02), N1+.72, z) @ RY(sg*w_)); B.cyl(.13, .62, 0, 0, 0, 'y', 9, .03, 'canvas'); B.pop()
        for v in (N1+.5, N1+1.0): B.tube([(sg*8.98, v, 14.8), (sg*8.98, v, 20.0)], .022, 5, 'rail')
        for x, z in (): B.lathe([(.55, -.02), (.55, .03), (0, .03)], sg*x, N1, z, 'y', 24, 'grey')
        lines_on(B, [(sg*x, z) for x, z in ((7.3, 11.3), (7.3, 14.0), (8.8, 14.45), (8.8, 20.35), (3.7, 25.65), (3.55, 26.85))], N1, every=1.4)
        for x, z, a in ((6.3, 17.4, sg*pi/2), (6.3, 12.6, sg*pi/2), (6.2, 21.2, sg*.8)): ready_box(B, sg*x, N1, z, .95, .85, .48, a)
        B.stairs((sg*8.35, S if False else on(8, 11.6), 9.0+1.6), (sg*8.35, S, 13.6), .7) if False else B.rungs(sg*8.9, on(8.9, 17)+.3, N1-.1, 16.6, X_(sg), .42, .33, .12)
        paravane_(B, sg*8.0, N1+.55, 22.0-.4, -sg*.72, 3.0) if False else None
    # the tower itself
    o = both(T2); B.prism(o, N1-.01, SG-.06, 'grey', bottom=False, top=False); footband(B, o, N1); [B.tube([(x*1.003, v, z) for x, z in o], .03, 4, 'grey', closed=True) for v in (14.33,)]
    fit(B, T2, N1, 14.2, [(0, .07, 's'), (0, .18, 'd'), (0, .3, 's'), (0, .42, 's'), (0, .54, 'g'), (0, .66, 's'), (0, .78, 'd'), (0, .9, 's'), (1, .12, 's'), (1, .32, 's'), (1, .55, 's'), (1, .78, 's')]); fit(B, T2, 14.4, SG-.1, [(0, .08, 's'), (0, .24, 's'), (0, .42, 's'), (0, .58, 'g'), (0, .74, 's'), (0, .9, 's'), (1, .85, 'g')])
    panes(B, T2, 15.7, ((1, 0),))
    for t in (.2, .42, .62):
        for sg in (1, -1):
            with B.at(wall_at(B, 15.75, T2, 1, t, sg)): B.box(1.05, .5, .05, 0, 0, .01, .02, 'grey'); B.cube(.9, .36, .03, 0, 0, .03, 'black'); B.cube(1.15, .04, .2, 0, .3, .1, 'grey')
    for x in (-1.2, 1.2): B.port(x, 13.4, 26.9, 'z+', .16); B.port(x, 15.6, 26.9, 'z+', .16)
    for sg in (1, -1):
        # the big rounded sponson that stands off the tower before the signal deck, a lamp's platform on it
        x, z = sg*4.5, 22.4; B.lathe([(.02, 13.6), (.55, 14.1), (.95, 14.9), (.95, SG-.1), (0, SG-.1)], x, 0, z, 'y', 28, 'grey')
        B.rungs(sg*5.6, N1+.3, SG-.1, 14.2, X_(sg), .42, .33, .12); trunk_(B, sg, 5.6, 18.6, N1, SG-.3); trunk_(B, sg, 5.6, 12.0, N1, 15.4)


def trunk_(B, sg, x, z, y0, y1, w=.5, d=.36):
    B.box(d, y1-y0, w, sg*(x+d/2), (y0+y1)/2, z, .04, 'grey'); [B.cube(d+.04, .05, w+.06, sg*(x+d/2), lerp(y0, y1, t), z, 'grey') for t in (.2, .5, .8)]; B.box(d+.1, .3, w+.12, sg*(x+d/2), y1-.1, z, .05, 'grey')


def bridge(out):
    B = Q_('Bridge', FWD); out.append(B); B.crease = 24
    # her signal deck, right aft round the foot of her foremast, screened to a man's chest
    slab(B, P2, SG); r = lambda h, d=.05: [(x-d, z) for x, z in h]; f = both(P2); shield(B, P2[::-1][0:0]+[(-x, z) for x, z in P2[::-1]][0:0]+P2, SG-.35, SG+1.15, every=1.15); shield(B, [(-x, z) for x, z in P2], SG-.35, SG+1.15, every=1.15); shield(B, [(1.7, 5.7), (-1.7, 5.7)], SG-.35, SG+1.15, every=1.1); shield(B, [(2.75, 27.05), (-2.75, 27.05)], SG-.35, SG+1.15, every=1.1)
    for sg in (1, -1):
        for a, b in (((5.6, 13.2), (6.6, 13.2)), ((5.6, 15.6), (6.75, 15.6)), ((5.6, 18.0), (6.85, 18.0)), ((5.4, 20.4), (6.3, 20.6)), ((4.4, 10.95), (4.7, 9.9)), ((2.4, 11.1), (2.6, 8.2))): bracket(B, (sg*a[0], a[1]), (sg*b[0], b[1]), SG-.1, 1.5, .07)
        signal12(B, sg*6.0, SG, 20.0, sg*1.2, 1.35); signal12(B, sg*6.0, SG, 12.4, sg*1.8, 1.35); flagbag(B, sg*3.0, SG, 9.6, 1.9)
        for z, a in ((17.4, sg*1.5), (22.6, sg*.9)): target_post(B, sg*(6.2 if z < 20 else 4.6), SG, z, a)
        pomdir(B, sg*5.75, SG+.0, 15.6, sg*pi/2); lookout(B, sg*3.3, SG, 25.0, sg*.5); ready_box(B, sg*5.0, SG, 11.8, .9, .8, .45, 0)
        B.rungs(sg*4.6, SG+.3, LB-.1, 13.4, X_(sg), .42, .33, .12)
    o = both(T3); B.prism(o, SG-.01, LB-.06, 'grey', bottom=False, top=False); footband(B, o, SG); fit(B, T3, SG, LB-.1, [(0, .08, 's'), (0, .2, 'd'), (0, .34, 's'), (0, .48, 's'), (0, .6, 'g'), (0, .74, 's'), (0, .88, 'd'), (1, .15, 's'), (1, .4, 's'), (1, .65, 's'), (1, .88, 's')]); [B.port(x, SG+1.6, 26.9, 'z+', .16) for x in (-1.4, 0, 1.4)]
    # the lower bridge: its galleries, a round stand each side for an Oerlikon, the great wedge of her bridge's front leaning out over the tower
    slab(B, P3, LB); [shields(B, [(q*x, z) for x, z in P3], LB-.3, LB+1.15, [(q*5.7, 14.6, 1.42)], False, every=1.1) for q in (1, -1)]; lines_on(B, [(-4.5, 11.0), (4.5, 11.0)], LB, every=1.3)
    for sg in (1, -1):
        x, z = sg*5.7, 14.6; v = LB+.75; B.lathe([(.55, v-1.35), (1.0, v-.95), (1.45, v-.55), (1.45, v), (0, v)], x, 0, z, 'y', 36, 'grey'); B.lathe([(1.4, .004), (0, .004)], x, v, z, 'y', 30, 'deck'); shield(B, ring_of(x, z, 1.45, -.2 if sg > 0 else pi-.2+.4-.0, 0, 20) if False else [(x+1.45*math.cos(t), z+1.45*math.sin(t)) for t in [lerp(-1.9, 1.9, i/20) if sg > 0 else pi+lerp(-1.9, 1.9, i/20) for i in range(21)]], v-.1, v+1.05, every=1.0)
        lookout(B, sg*4.7, LB, 21.0, sg*1.2); lookout(B, sg*4.2, LB, 23.2, sg*.8); target_post(B, sg*4.9, LB, 18.6, sg*1.5); target_post(B, sg*4.6, LB, 12.4, sg*2.2); ready_box(B, sg*4.0, LB, 16.8, .8, .8, .42, sg*pi/2)
        for z in (12.6, 17.0, 19.0): bracket(B, (sg*4.6, z), (sg*5.2, z), LB-.1, 1.0, .06)
    o = both(T4); B.prism(o, LB-.01, UB-.06, 'grey', bottom=False, top=False); footband(B, o, LB)
    w = lambda k: [(2.7*k[0], k[1], k[2]), (-2.7*k[0], k[1], k[2])]; a, b, c, d = (2.5, SG+1.3, 26.9), (2.7, LB+.05, 28.6), (3.55, LB+.05, 24.4), (3.45, SG+1.3, 24.2)
    B.add([a, b, c, d]+[(-x, y, z) for x, y, z in (a, b, c, d)], [(0, 1, 5, 4), (0, 3, 2, 1), (4, 5, 6, 7), (1, 2, 6, 5), (0, 4, 7, 3), (3, 7, 6, 2)], 'grey'); B.tube([(-2.7, LB+.05, 28.6), (2.7, LB+.05, 28.6)], .035, 5, 'grey'); [B.tube([(sg*2.7, LB+.05, 28.6), (sg*3.55, LB+.05, 24.4)], .03, 5, 'grey') for sg in (1, -1)]
    fit(B, T4, LB, UB-.1, [(0, .08, 's'), (0, .18, 'd'), (0, .3, 's'), (0, .42, 'g'), (0, .55, 's'), (0, .68, 'd'), (0, .82, 's'), (0, .94, 's')]); panes(B, T4, LB+1.55, ((1, 4),), .56, .46); front(B, 28.6, LB+1.55, [-2.0, -1.0, 0, 1.0, 2.0], .56, .46)
    B.beam((0, LB+.35, 28.6), (0, LB+.35, 30.4), .1, .1, 'grey'); B.lathe([(.12, 0), (.12, .26), (0, .32)], 0, LB+.4, 30.2, 'y', 12, 'dark'); B.rod((0, LB-.6, 28.2), (0, LB+.3, 30.1), .035, 6, 'grey')
    # the upper bridge deck: screened galleries abaft the closed compass platform, the captain's cabin, the air defence officers' sights
    slab(B, P4, UB); shield(B, P4, UB-.3, UB+1.2, every=1.1); shield(B, [(-x, z) for x, z in P4], UB-.3, UB+1.2, every=1.1); lines_on(B, [(-4.3, 12.65), (4.3, 12.65)], UB, every=1.2)
    o = both(CB); B.prism(o, UB-.08, CR-.05, 'grey', bottom=False, top=False); deck_plate(B, [(x*.98, z) for x, z in o], CP, .05); lid = [(x*1.05, z+(.18 if z > 25 else -.1)) for x, z in o]; deck_plate(B, lid, CR+.05, .12)
    B.loft([[(x*k, v, 25.9+(z-25.9)*k) for x, z in lid] for v, k in ((CR+.05, .98), (CR+.3, .9))], 'grey'); [B.beam((x, CR+.33, 23.3), (x, CR+.33, 28.2), .1, .06, 'grey') for x in (-2.2, -.75, .75, 2.2)]
    B.tube([(x*1.004, CP+.72, z) for x, z in CB[1:]]+[(-x*1.004, CP+.72, z) for x, z in CB[1:][::-1]], .035, 5, 'grey'); panes(B, CB, CP+1.5, ((0, 1), (1, 5)), .66, .82); front(B, 28.62, CP+1.5, [-2.15, -1.29, -.43, .43, 1.29, 2.15], .66, .82); [B.door(s*1.9, UB+.2, 23.0, 'z-', .66, 1.65) for s in (1, -1)]
    h = [(1.8, 14.6), (1.8, 18.3)]; o = both(h); B.prism(o, UB-.01, UB+2.3, 'grey', bottom=False); deck_plate(B, [(x*1.06, 16.45+(z-16.45)*1.05) for x, z in o], UB+2.35, .08); footband(B, o, UB, .18); [B.port(s*1.8, UB+1.5, z, X_(s), .15) for s in (1, -1) for z in (15.4, 17.4)]; B.door(0, UB+.15, 14.6, 'z-', .62, 1.6); B.locker(0, UB+2.35, 16.5, 1.6, 1.2, .8, 0, 'grey')
    for sg in (1, -1):
        for x, z, a in ((3.7, 15.0, 1.6), (3.7, 17.6, 1.5), (3.8, 21.2, 1.1)): target_post(B, sg*x, UB, z, sg*a)
        lookout(B, sg*3.8, UB, 19.4, sg*1.4); voicepipes(B, sg*2.0, UB, 19.0, sg*.3, 3); phone(B, sg*1.82, UB+1.3, 16.4, sg*pi/2); speaker(B, sg*1.85, UB+2.0, 14.9, sg*pi/2); duckboard(B, sg*3.1, UB, 17.0, 1.1, 3.0); ready_box(B, sg*2.6, UB, 22.4, .8, .8, .42, 0)


# ---- her directors -----------------------------------------------------------------------------------------------------------------
def dct(p, y, z, fd=1, radar=True):
    """The 14-inch's director tower: a stepped armoured cab on its ring, the fifteen-foot rangefinder through its back, the two long troughs of the gunnery radar over it."""
    with p.at(T(0, y, z) @ RY(0 if fd > 0 else pi)):
        p.lathe([(1.5, -.35), (1.5, 0), (1.62, .06), (1.62, .2), (0, .2)], 0, 0, 0, 'y', 44, 'grey'); p.bolts(24, 1.56, 0, .2, 0, r=.02)
        q = [(-1.7, .2), (1.5, .2), (1.72, .5), (1.72, 1.75), (.75, 2.25), (.1, 2.95), (-1.7, 2.95)]; p.loft([[(x, a, b) for b, a in q] for x in (-1.45, 1.45)], 'grey'); [p.tube([(x, a, b) for b, a in q], .03, 5, 'grey', closed=True) for x in (-1.45, 1.45)]
        for x in (-.85, 0, .85): p.push(T(x, 1.25, 1.73)); p.box(.5, .3, .06, 0, 0, 0, .02, 'grey'); p.cube(.36, .15, .02, 0, 0, .035, 'black'); p.box(.56, .04, .16, 0, .2, .05, .01, 'grey'); p.pop()
        for x in (-.55, .55): p.push(T(x, 2.6, .43) @ RX(-.75)); p.box(.44, .3, .05, 0, 0, .02, .02, 'grey'); p.cube(.3, .15, .02, 0, 0, .05, 'black'); p.pop()
        p.lathe([(.3, -2.85), (.38, -2.8), (.38, -2.2), (.3, -2.1), (.3, 2.1), (.38, 2.2), (.38, 2.8), (.3, 2.85), (0, 2.85)], 0, 2.05, -.95, 'x', 24, 'grey'); [p.box(.42, .4, .1, s*2.5, 2.05, -.55, .03, 'grey') for s in (-1, 1)]; [p.box(.26, .22, .04, s*2.5, 2.05, -.49, .01, 'glass') for s in (-1, 1)]
        for s in (-1, 1): p.rungs(s*1.45, .4, 2.8, -.4, X_(s), .38, .3, .1); p.door(s*.0, .3, -1.7, 'z-', .6, 1.45) if s > 0 else None; p.box(.5, .06, .5, s*.7, 2.99, -.9, .02, 'grey')
        if radar:
            for v in (3.3, 3.72):
                p.tube([(-2.6, v, .3), (2.6, v, .3)], .05, 6, 'grey'); R = [[(x, v+.19*math.sin(t), .36+.2*(1-math.cos(t))) for t in [lerp(-1.4, 1.4, i/8) for i in range(9)]]+[(x, v+.18*math.sin(t), .38+.2*(1-math.cos(t))) for t in [lerp(1.4, -1.4, i/8) for i in range(9)]] for x in (-2.6, 2.6)]; p.loft(R, 'dark'); [p.beam((x, v, .2), (x, v, .5), .04, .3, 'grey') for x in (-1.7, -.6, .6, 1.7)]
            [p.rod((s*1.1, 2.9, -.1), (s*1.1, 3.95, .28), .045, 6, 'grey') for s in (1, -1)]
        p.lathe([(.2, 0), (.2, .3), (.28, .34), (.28, .5), (0, .56)], -.9, 2.95, -1.3, 'y', 14, 'grey')


def hacs4(p, x, y, z, yaw=0.0, r=1.6):
    """The high-angle director, Mark IV: a deep tub flared from its trunk, its canvas roof on hoops, the fifteen-foot rangefinder through it, the fishbones of its radar over all."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(0, 0), (r*.66, 0), (r*.66, .22), (r*.95, .5), (r, .56), (r, 1.62), (r-.04, 1.66), (r-.06, 1.6), (0, 1.6)], ax='y', seg=44, mat='grey'); [p.ring(r+.004, .022, 0, v, 0, 'y', 44, 5, 'grey') for v in (.62, 1.05, 1.62)]
        dome = [(r*.985*math.cos(t), 1.62+.72*math.sin(t)) for t in [pi/2*i/6 for i in range(7)]]; p.lathe(dome[:-1]+[(0, 2.34)], ax='y', seg=36, mat='canvas')
        for i in range(9): a = pi*i/9; p.tube([(math.cos(a)*r*math.cos(t), 1.63+.735*math.sin(t), math.sin(a)*r*math.cos(t)) for t in [pi*j/14 for j in range(15)]], .02, 4, 'grey')
        p.lathe([(.17, -2.3), (.22, -2.28), (.22, -1.95), (.17, -1.86), (.17, 1.86), (.22, 1.95), (.22, 2.28), (.17, 2.3), (0, 2.3)], 0, 1.28, .15, 'x', 20, 'grey'); [p.cyl(.12, .1, q*2.12, 1.28, .34, 'z', 16, .01, 'grey') for q in (-1, 1)]; [p.cyl(.09, .03, q*2.12, 1.28, .4, 'z', 14, .004, 'glass') for q in (-1, 1)]
        for q in (-.7, 0, .7): p.push(T(q, 1.2, math.sqrt(r*r-q*q)-.0)); p.box(.42, .34, .1, 0, 0, 0, .03, 'grey'); p.cube(.3, .2, .02, 0, 0, .055, 'black'); p.pop()
        for q in (-.72, -.36, 0, .36, .72):                                        # the five fishbones of its radar, laid along its line of sight
            p.rod((q, 2.62, -.5), (q, 2.62, 1.5), .02, 5, 'dark'); [p.rod((q, 2.62-.17*k, e), (q, 2.62+.17*k, e), .012, 4, 'dark') for e, k in ((1.45, .8), (1.15, .85), (.85, .9), (.55, .95), (.25, 1.0), (-.05, 1.05), (-.35, 1.2))]
        [p.rod((-.8, 2.62, e), (.8, 2.62, e), .024, 5, 'grey') for e in (-.2, .7)]; [p.rod((q, 2.1, e*.6), (q, 2.62, e), .024, 5, 'grey') for q in (-.55, .55) for e in (-.2, .7)]
        for i in range(4): p.rod((-.2, .2+.33*i, -r-.12), (.2, .2+.33*i, -r-.12), .014, 5, 'rail')


def tops(out):
    B = Q_('Directors', FWD); out.append(B); B.crease = 28
    B.lathe([(1.75, UB), (1.75, 23.9), (1.62, 24.0), (1.62, 24.35), (0, 24.35)], 0, 0, 20.9, 'y', 48, 'grey'); B.lathe([(1.85, UB), (1.85, UB+.22), (1.75, UB+.24)], 0, 0, 20.9, 'y', 44, 'dark'); [B.ring(1.76, .024, 0, v, 20.9, 'y', 44, 4, 'grey') for v in (22.9,)]; B.push(T(0, 0, 20.9) @ RY(pi)); B.door(0, UB+.15, 1.73, 'z+', .62, 1.5); B.pop(); dct(B, 24.5, 20.9)
    # the block her two high-angle directors stand on, their round trunks let into its shoulders
    h = [(2.6, 12.15), (2.6, 14.35)]; o = both(h); B.prism(o, UB-.02, 25.6, 'grey', bottom=False); B.tube([(x, 25.6, z) for x, z in o], .035, 5, 'grey', closed=True); [B.port(s*x, 23.4, 12.15, 'z-', .15) for s in (1, -1) for x in (.8, 1.9)]; [B.port(s*1.4, 24.6, 14.35, 'z+', .15) for s in (1, -1)]; B.door(0, UB+.15, 12.15, 'z-', .62, 1.6)
    for sg in (1, -1):
        x = sg*3.4; B.lathe([(.1, 22.1), (.6, 22.5), (1.0, 23.3), (1.12, 24.2), (1.12, 27.0), (1.24, 27.1), (1.24, 27.3), (0, 27.3)], x, 0, 13.35, 'y', 40, 'grey'); [B.ring(1.13, .022, x, v, 13.35, 'y', 40, 4, 'grey') for v in (24.4, 25.8)]; hacs4(B, x, 27.3, 13.35); B.push(T(x, 0, 13.35) @ RY(sg*pi/2)); B.rungs(0, 24.2, 27.0, 1.12, 'z+', .4, .33, .12); B.pop()
    lines_on(B, [(2.5, 12.25), (-2.5, 12.25)], 25.6, h=.95, every=1.1); lines_on(B, [(2.2, 14.25), (-2.2, 14.25)], 25.6, h=.95, every=1.1); B.lathe([(.9, 25.6), (.9, 26.6), (1.05, 26.7), (1.05, 27.4), (0, 27.4)], 0, 0, 13.2, 'y', 32, 'grey'); [B.rod((s*.35, 27.4, 13.2), (s*.35, 28.0, 13.2), .03, 5, 'grey') for s in (-1, 1)]; B.cyl(.1, 1.0, 0, 28.0, 13.2, 'x', 12, .01, 'dark')


# ---- her foremast: a tripod ------------------------------------------------------------------------------------------------------------
FM, ST = 7.2, 32.9
def leg(q, v): t = (v-HR)/(29.4-HR); return (q*lerp(3.55, .4, t), v, lerp(2.6, 6.7, t))


def starfish(M_, z, y, o, fd=1):
    o = mirror(o); deck_plate(M_, o, y, .09, 'deck'); lines_on(M_, o+[o[0]], y, h=1.0, every=1.0)
    for x, zz in o: r = math.hypot(x, zz-z); M_.push(T(0, y-.08, z) @ RY(math.atan2(x, zz-z))); M_.side([(.3, 0), (r, 0), (r, -.1), (.4, -min(1.7, r*.55))], .05, 0, mat='grey'); M_.pop()


def ladder(M_, at, y0, y1, r, fd=1):
    v = y0
    while v < y1: x, z = at(v); M_.tube([(x-.18, v, z+fd*r), (x-.18, v, z+fd*(r+.15)), (x+.18, v, z+fd*(r+.15)), (x+.18, v, z+fd*r)], .013, 4, 'rail'); v += .35


def foremast(out):
    M_ = Q_('Foremast', FWD); out.append(M_); M_.crease = 28; M_.tube([(0, HR, FM), (0, ST+1.6, FM)], .42, 26, 'grey'); M_.lathe([(.8, 0), (.8, .12), (.5, .24), (0, .24)], 0, HR, FM, 'y', 28, 'grey')
    for q in (1, -1):
        M_.tube([leg(q, HR), leg(q, 29.4)], .3, 20, 'grey'); M_.lathe([(.6, 0), (.6, .1), (.38, .2), (0, .2)], leg(q, HR)[0], HR, 2.6, 'y', 22, 'grey'); ladder(M_, lambda v: (leg(q, v)[0], leg(q, v)[2]), 19.0, 29.0, .28, -1)
        for v in (20.6, 25.0): x, y, z = leg(q, v); M_.tube([(x, y, z), (0, y, FM)], .06, 8, 'grey')
    ladder(M_, lambda v: (0, FM), SG+.4, ST-.2, .4); starfish(M_, FM, ST, [(1.0, FM-3.2), (2.0, FM-2.2), (2.3, FM+.6), (1.3, FM+2.6), (0, FM+3.1)])
    # her topmast fidded abaft her lower mast, its yards, the wireless on its head
    zt = FM-.95; r = table([(ST-1.8, .24), (40, .17), (49.2, .07)]); pole(M_, (0, ST-2.0, zt), (0, 49.2, zt), r); [M_.box(.8, .4, 1.6, 0, v, FM-.4, .06, 'grey') for v in (ST-1.6, ST+1.2)]; ladder(M_, lambda v: (0, zt), ST+1.6, 47, .2, -1)
    yard_on(M_, ST-.35, FM+1.5, 6.2, .09); yard_on(M_, 36.6, zt-.2, 3.4, .06); yard_on(M_, 42.8, zt-.2, 2.6, .05); M_.rod((0, 49.2, zt), (0, 50.6, zt), .03, 5, 'dark')
    for q in (1, -1): M_.rod((q*3.6, ST-.35, FM+1.5), (q*.4, ST-2.4, FM), .035, 6, 'grey'); [M_.rod((q*e, 48.6, zt-.6), (q*e, 48.6, zt+.6), .02, 4, 'dark') for e in (.5, 1.0)]
    M_.rod((-1.2, 48.6, zt), (1.2, 48.6, zt), .03, 5, 'dark'); deck_plate(M_, mirror([(.75, zt-1.0), (.75, zt+.9)]) if False else [(.75, zt-1.0), (.75, zt+.9), (-.75, zt+.9), (-.75, zt-1.0)], 38.8, .07); lines_on(M_, [(.7, zt-.95), (.7, zt+.85), (-.7, zt+.85), (-.7, zt-.95), (.7, zt-.95)], 38.8, h=.9, every=.9)
    M_.lathe([(.32, 0), (.36, .3), (.32, .7), (0, .78)], 0, 38.85, zt+.42, 'y', 18, 'dark')


# ---- her funnels ------------------------------------------------------------------------------------------------------------------------
FU = [(.45, 2.02, 3.05, HR), (-24.0, 2.02, 3.35, BD)]; FT1 = 25.3; FS = (-2.55, -1.8)          # how far each has moved


def funnels(out):
    B = P('Funnels'); out.append(B); B.crease = 30
    for k, (z, w, l, y0) in enumerate(FU):
        OZ[0] = FS[k]; B.stack[1:] = []; B.push(T(0, 0, FS[k]))
        o = lambda g, v, d=0.0: [(x, v, zz) for x, zz in capsule(w*1+d, l*1+d, z)] if g is None else [(x*g, v, z+(zz-z)*g) for x, zz in capsule(w, l, z)]; n = len(o(1, 0)); O = lambda d, v: o(None, v, d)
        # its casing: broader, up to the lamps' platform; the funnel, its two straps, its heavy lip, black inside
        yc = 15.9 if k == 0 else y0+2.0; c0 = O(.42, 0); B.loft([O(.42, y0-.02), O(.42, yc), O(.04, yc+.45)], 'grey', caps=False); footband(B, [(x, zz) for x, _, zz in c0], y0); B.tube(O(.43, yc), .035, 5, 'grey', closed=True)
        B.loft([O(0, yc+.3), O(0, FT1-.45), O(.12, FT1-.38), O(.12, FT1-.2), O(.2, FT1-.16), O(.2, FT1), O(-.12, FT1), O(-.14, FT1-2.6)], 'grey', caps=False); c = O(-.13, FT1-2.5); B.add(c, [tuple(range(n))[::-1]], 'black'); B.add(c, [tuple(range(n))], 'black'); B.tube(O(.21, FT1-.08), .05, 6, 'dark', closed=True)
        for v in ((17.6, 21.2) if k == 0 else (15.6, 21.2)): B.tube(O(.02, v), 1, mat='grey', closed=True, sq=(.16, .07))
        for i in range(0, n, 5): q = O(.006, 0)[i]; B.beam((q[0], yc+.5, q[2]), (q[0], FT1-.5, q[2]), .08, .02, 'grey')
        B.tube(O(.16, FT1-1.3), .02, 5, 'rail', closed=True); [B.rod(O(0, FT1-1.3)[i], O(.16, FT1-1.3)[i], .015, 4, 'rail') for i in range(0, n, 4)]
        # its cage, a long low vault of ribs, a pipe up through it
        for e in (-.96, -.6, -.2, .2, .6, .96):
            zz = z+e*l; h = 1.15*math.sqrt(max(0, 1-(e*.97)**2)); ww = math.sqrt(max(.05, w*w-max(0, abs(e*l)-(l-w))**2)); B.tube([(ww*math.cos(t), FT1+h*math.sin(t), zz) for t in [pi*j/10 for j in range(11)]], .035, 5, 'dark')
        for x in (-1.1, 0, 1.1): B.tube([(x, FT1+1.15*math.sqrt(max(0, 1-(e*.97)**2))*math.sqrt(max(0, 1-(x/2.02)**2)), z+e*l) for e in [lerp(-1, 1, i/16) for i in range(17)]], .03, 5, 'dark')
        B.cyl(.13, 2.2, 0, FT1+.4, z+(l*.62 if k == 0 else 0), 'y', 14, .01, 'dark')
        for s in (1, -1):
            B.lathe([(.3, -.02), (.3, .05), (.24, .06), (0, .06)], s*w, 22.8, z-.3, 'x' if s > 0 else '-x', 20, 'grey') if False else B.port(s*w, 22.7, z-.3, X_(s), .24); B.rungs(s*w, yc+.6, FT1-.5, z+.9, X_(s), .42, .34, .13)
            x, zz = s*1.25, z-l*.92-.2 if k else z+l*.86+.2; B.tube([(x, y0+.3, zz), (x, 22.6, zz), (x+s*.05, 23.1, zz)], .13, 12, 'grey'); B.lathe([(.13, 0), (.2, .16), (.2, .4), (.14, .42)], x+s*.05, 23.05, zz, 'y', 14, 'grey')
        # the platform for its two forty-four inch lamps
        if k == 0: v, half, lamp = 18.35, [(2.1, -.4), (3.55, -1.6), (3.6, -3.4), (2.9, -4.4), (0, -4.6)], (2.5, -3.05)
        else: v, half, lamp = 18.95, [(0, -19.7), (1.5, -19.9), (4.35, -22.6), (4.5, -24.6), (3.3, -26.6), (1.6, -28.0), (0, -28.1)], (3.15, -24.05)
        h = half[::-1]; pl = [(x, zz) for x, zz in half]+[(-x, zz) for x, zz in half[::-1] if x > 0]
        if k == 0: pl = half+[(-x, zz) for x, zz in half[:-1][::-1]]
        else: pl = half+[(-x, zz) for x, zz in half[1:-1][::-1]]
        deck_plate(B, pl, v, .1); shield(B, pl, v-.25, v+1.05, closed=(k == 1), every=1.1)
        for s in (1, -1):
            for (x, zz) in half[1:-1]: r = math.hypot(x, zz-z); a = math.atan2(s*x, zz-z); B.push(T(0, v-.1, z) @ RY(a)); B.side([(1.6, 0), (r, 0), (r, -.12), (1.7, -1.4)], .07, 0, mat='grey'); B.pop()
            LAMPS.append((lamp[0], v, round(lamp[1]+FS[k], 2), 1)) if s > 0 else None; ready_box(B, s*(1.0 if k == 0 else 1.2), v, -4.1 if k == 0 else -27.3, .8, .8, .42, 0)
        if k == 0: B.prism([(2.3, -1.2), (2.3, -3.6), (-2.3, -3.6), (-2.3, -1.2)], HR-.02, 15.9, 'grey', bottom=False); B.tube([(2.3, 15.9, -3.6), (-2.3, 15.9, -3.6)], .035, 5, 'grey'); B.door(0, HR+.15, -3.6, 'z-', .66, 1.6); B.rungs(1.5, HR+.3, v-.1, -3.6, 'z-', .42, .33, .13); [B.beam((s*2.0, 15.9, -3.3), (s*2.6, v-.12, -3.9), .1, .12, 'grey') for s in (1, -1)]
        else: B.rungs(0, y0+.3, v-.1, z-l-.42, 'z-', .42, .33, .13)
        for s in (1, -1): B.lathe([(.07, 0), (.1, .3), (.24, .8), (.26, .84), (.2, .84), (.05, .3)], s*1.0, 21.9, z+l*.92, 'z', 16, 'brass') if k == 0 else None


def capsule(w, l, z, n=12):
    r = w; a = [(r*math.cos(t), z+(l-r)+r*math.sin(t)) for t in [pi*i/n for i in range(n+1)]]; b = [(r*math.cos(t), z-(l-r)+r*math.sin(t)) for t in [pi+pi*i/n for i in range(n+1)]]; return a+b


# ---- her catapult, built across her ---------------------------------------------------------------------------------------------------------
def catapult(out):
    K = Q_('Catapult_Track', FWD); out.append(K); cat_track(K, on(0, -11.3)-.02, -11.3, 17.2, 1.0)
    for sg in (1, -1):                                                        # the shelves it runs out on over her side, the hatches and winches by it
        o = side([(15.6, -13.2), (15.6, -9.4), (17.4, -10.0), (17.4, -12.6)], sg); K.prism(o, on(15.3, -11.3)-.35, on(15.3, -11.3)-.04, 'grey'); [bracket(K, (sg*15.8, z), (sg*17.2, z), on(15.3, -11.3)-.3, 1.5, .08) for z in (-12.6, -11.3, -10.0)]
        for x, z in ((12.2, -16.2), (12.2, -6.6)): hatch(K, sg*x, on(x, z), z, 1.5, 1.6)
        K.box(1.2, .8, .9, sg*10.4, on(10, -14.4)+.4, -14.4, .06, 'grey'); [K.cyl(.32, .3, sg*10.4+e, on(10, -14.4)+.7, -14.4, 'x', 18, .02, 'grey') for e in (-.75, .75)]
        for x, z in ((14.2, -7.4), (13.6, -5.2), (9.2, -17.4), (14.0, -17.0)): mushroom(K, sg*x, on(x, z), z, .26, .7)
        K.beam((sg*8.6, on(8, -14)+.03, -13.0), (sg*8.6, on(8, -14)+.03, -9.6), 1.6, .05, 'grey')


# ---- her after superstructure ----------------------------------------------------------------------------------------------------------------
AF = [(3.2, -52.3), (6.4, -50.7), (9.1, -44.6), (9.1, -19.9)]          # its after end two-lobed under the pom-poms


def after(out):
    B = Q_('After_Superstructure', AFT); out.append(B); B.crease = 26; o = both(AF); B.prism(o, lambda x, z: on(x, z)-.06, BD-.06, 'grey', bottom=False, top=False); footband(B, o, on); deck_plate(B, [(x*1.02, z-(.1 if z < -50 else -.1 if z > -21 else 0)) for x, z in o], BD, .11, 'wood'); B.tube([(x*1.002, S, z) for x, z in o], .03, 4, 'grey', closed=True)
    fit(B, AF, on, S-.1, [(0, .5, 's'), (1, .12, 's'), (1, .3, 'd'), (1, .52, 's'), (1, .7, 's'), (1, .9, 'g'), (2, .04, 's'), (2, .1, 'd'), (2, .17, 's'), (2, .24, 's'), (2, .3, 'g')]); fit(B, AF, S, BD-.1, [(2, .06, 's'), (2, .28, 's'), (2, .55, 'd'), (2, .62, 'g'), (2, .74, 's'), (2, .92, 's'), (1, .2, 's'), (1, .5, 's'), (1, .8, 's')])
    for sg in (1, -1):
        for i, t in ((1, .4), (2, .05), (2, .4)): raft_wall(B, wall_at(B, 10.3, AF, i, t, sg), 1.4, 2.2, i == 1)
        for x in (2.2, 6.4): B.push(T(sg*x, 8.3, -19.9)); B.door(0, -1.3, 0, 'z+', .7, 1.6) if x < 3 else B.box(2.6, 2.6, .1, 0, 0, .02, .03, 'grey'); [B.beam((-1.25, -1.1+.28*i, .09), (1.25, -1.1+.28*i, .09), .05, .04, 'grey') for i in range(9)] if x > 3 else None; B.pop()
        for x in (3.0, 6.2): B.port(sg*x, 10.7, -19.9, 'z+', .16)
        B.rungs(sg*9.1, on(9, -41)+.3, BD-.1, -41.6, X_(sg), .42, .33, .12)
        for x, z, a in ((7.4, -44.6, sg*.7), (7.9, -41.0, 0), (5.6, -38.6, sg*pi/2)): ready_box(B, sg*x, BD, z, 1.0, .85, .5, a)
        for x, z in ((8.2, -21.0), (5.0, -36.6), (7.4, -47.2)): mushroom(B, sg*x, BD, z, .28, .8)
        # her after pom-poms, each on its drum, in a round tub with a man-high screen
        x, z, v = PA; x *= sg; v -= .03; B.lathe([(1.9, BD-.02), (1.9, v-.75), (2.75, v-.1), (2.95, v-.1), (2.95, v), (0, v)], x, 0, z, 'y', 60, 'grey'); B.lathe([(2.0, BD), (2.0, BD+.24), (1.9, BD+.26)], x, 0, z, 'y', 48, 'dark')
        c = [(x+2.95*math.sin(t), z-2.95*math.cos(t)) for t in [sg*lerp(-.55, 2.75, i/30) for i in range(31)]]; shield(B, c, v-.1, v+.85, every=1.1)
        for i in range(16): a = 2*pi*i/16; B.beam((x+1.9*math.cos(a), v-.7, z+1.9*math.sin(a)), (x+2.9*math.cos(a), v-.12, z+2.9*math.sin(a)), .05, .1, 'grey')
        B.stairs((x-sg*.4, BD, z+5.2), (x-sg*.4, v, z+2.9), .62)
    # the block before them, her after high-angle directors on its shoulders, the pom-poms' own directors behind
    h = [(2.3, -45.4), (2.3, -38.4)]; o = both(h); TP = 16.5; B.prism(o, BD-.02, TP-.05, 'grey', bottom=False, top=False); footband(B, o, BD); [B.tube([(x*1.004, v, z) for x, z in o], .028, 4, 'grey', closed=True) for v in (14.1,)]
    fit(B, h, BD, 14.0, [(0, .1, 's'), (0, .26, 'd'), (0, .42, 's'), (0, .6, 'g'), (0, .76, 's'), (0, .9, 's')]); fit(B, h, 14.2, TP-.1, [(0, .12, 's'), (0, .3, 'g'), (0, .85, 's')]); B.door(0, BD+.15, -38.4, 'z+', .66, 1.6); [B.port(e, v, -38.4, 'z+', .16) for e in (-1.4, 1.4) for v in (13.2, 15.3)]; [B.port(e, 15.3, -45.4, 'z-', .16) for e in (-1.4, 0, 1.4)]; B.door(0, BD+.15, -45.4, 'z-', .66, 1.6)
    pl = [(2.7, -45.9), (3.4, -43.4), (4.9, -42.6), (5.3, -40.8), (4.9, -39.0), (3.4, -38.2)]; deck_plate(B, both(pl), TP, .1); rails(B, [(x*.98, z) for x, z in both(pl)], TP, every=1.2)
    for sg in (1, -1):
        x = sg*3.7; B.lathe([(.1, 13.9), (.6, 14.4), (1.0, 15.3), (1.05, TP-.05)], x, 0, -40.8, 'y', 36, 'grey'); B.lathe([(1.2, TP-.02), (1.12, TP+.1), (1.12, TP+.9), (1.24, TP+1.0), (1.24, TP+1.1), (0, TP+1.1)], x, 0, -40.8, 'y', 40, 'grey'); hacs4(B, x, TP+1.1, -40.8, pi); B.push(T(x, 0, -40.8) @ RY(sg*pi/2)); B.rungs(0, TP+.15, TP+1.0, 1.13, 'z+', .4, .3, .1); B.pop()
        for z in (-43.6, -39.2): bracket(B, (sg*2.3, z), (sg*4.6 if z > -41 else sg*3.3, z), TP-.1, 1.4, .07)
        pomdir(B, sg*1.55, TP, -44.9, pi+sg*.3); B.rungs(sg*2.3, BD+.3, TP-.1, -44.4, X_(sg), .42, .33, .12); target_post(B, sg*2.9, TP, -43.6, sg*2.2)
    B.tube([(0, TP-.1, -43.2), (0, 22.6, -43.2)], .24, 14, 'grey'); B.lathe([(.24, 0), (.36, .1), (.36, .8), (.24, .9), (0, .9)], 0, 22.5, -43.2, 'y', 18, 'dark')          # her galley's funnel
    rails(B, [(x*1.005, z) for x, z in both(AF)], BD, every=1.6, holes=[(s*7.75, -20.4, 3.4) for s in (1, -1)]+[(s*3.07, -51.9, 3.0) for s in (1, -1)])

# ---- her boats --------------------------------------------------------------------------------------------------------------------------
def boats(out):
    B = Q_('Boats', AFT); out.append(B); D = BD
    for x, z, l, b, h, yw, kind in ((7.35, -33.2, 12.6, 3.2, 1.65, 0, 'open'), (-7.35, -33.2, 12.6, 3.2, 1.65, 0, 'open'), (3.95, -32.6, 12.8, 3.0, 1.45, 0, 'cabin'), (-3.95, -32.6, 12.8, 3.0, 1.45, 0, 'cabin'), (1.05, -31.6, 7.6, 1.9, 1.0, 0, 'cabin'), (-1.05, -31.6, 7.6, 1.9, 1.0, 0, 'open')):
        v = D+.52; launch(B, x, v, z, l, b, h, yw, cover=False, cabin=kind == 'cabin')
        with B.at(T(x, 0, z) @ RY(yw)):                                                          # chocks
            for e in (-.3, 0, .3): B.box(b*.86, .2, .24, 0, D+.1, l*e, .02, 'wood'); [B.beam((s*b*.42, D+.05, l*e), (s*b*.47, D+.95 if h > 1.2 else D+.7, l*e), .13, .13, 'wood') for s in (1, -1)]
    # her cutters on her forecastle deck, abreast her bridge
    B.stack[1:] = []; OZ[0] = 0.0
    for s, x, z, l, b, cov in ((1, 12.2, 21.4, 9.1, 2.6, True), (-1, 12.2, 21.4, 9.1, 2.6, False)):
        v = on(x, z)+.55; B.whaleboat(s*abs(x), v, z, l, b, 1.15, cover=cov, gripes=(-2.6, 2.6)); [B.box(1.9, .42, .24, s*abs(x), v-.32, z+e, .02, 'wood') for e in (-2.6, 2.6)]
        for e in (-3.6, 3.6):
            a = s*(ME(z+e)-.7); d = on(14, z+e); B.lathe([(.26, 0), (.26, .1), (.16, .3), (.15, .9), (0, .9)], a, d, z+e, 'y', 14, 'grey'); t = s*(ME(z+e)-3.0); B.tube([(a, d+.2, z+e), (a, d+2.7, z+e), (a-s*.14, d+3.3, z+e), (a-s*.6, d+3.75, z+e), (t, d+3.9, z+e)], .1, 10, 'grey'); B.cube(.14, .26, .14, t, d+3.74, z+e, 'dark'); [B.rod((t+o_, d+3.7, z+e), (t+o_, d+2.0, z+e), .014, 4, 'rail') for o_ in (-.05, .05)]


# ---- her two cranes, for her aeroplanes and her boats --------------------------------------------------------------------------------------
def crane_rn(C, x, y, z, luff=0.0):
    """One of them: the house on its pivot, the lattice jib laid forward, or luffed up by `luff`."""
    with C.at(T(x, y, z)):
        C.lathe([(1.25, 0), (1.25, .14), (1.05, .22), (1.0, .9), (1.12, 1.0), (1.12, 1.16), (0, 1.16)], ax='y', seg=40, mat='grey'); C.bolts(22, 1.17, 0, .14, 0, r=.028); C.box(2.2, .3, 2.4, 0, 1.3, -.1, .05, 'grey'); C.box(1.7, 1.5, 1.2, 0, 2.2, -.75, .06, 'grey'); [C.port(s_*.85, 2.4, -.75, X_(s_), .15) for s_ in (1, -1)]; C.door(0, 1.45, -1.35, 'z-', .6, 1.3)
        for q in (1, -1): C.side([(-.9, 1.4), (1.2, 1.4), (1.35, 2.2), (.2, 3.9), (-.35, 3.9)], .1, q*.95, mat='grey'); C.cyl(.2, .16, q*1.02, 1.95, 1.05, 'x', 18, .015, 'dark'); C.cyl(.3, .12, q*.7, 3.8, -.1, 'x', 20, .02, 'dark')
        C.cyl(.34, 1.5, 0, 2.0, .45, 'x', 20, .02, 'dark'); C.cyl(.1, 1.9, 0, 3.8, -.1, 'x', 12, .01, 'dark')
        # its jib, laid forward along her: a lattice that rises to an elbow and falls to its head
        J = [((0, 1.95, 1.05), .8, .22), ((0, 3.55, 6.0), .78, .62), ((0, 4.65, 11.2), .62, .85), ((0, 3.95, 15.6), .46, .55), ((0, 3.35, 19.0), .26, .2)]; n = 20; at = lambda t: next((tuple(lerp(a[0][k], b[0][k], u) for k in range(3))+(lerp(a[1], b[1], u), lerp(a[2], b[2], u)) for a, b, z0, z1 in ((J[i], J[i+1], J[i][0][2], J[i+1][0][2]) for i in range(4)) for u in ((lerp(1.05, 19.0, t)-z0)/(z1-z0),) if -1e-6 <= u <= 1+1e-6))
        c_, s_ = math.cos(luff), math.sin(luff); up_ = lambda y, z: (1.95+(y-1.95)*c_+(z-1.05)*s_, 1.05+(z-1.05)*c_-(y-1.95)*s_)         # a point of the jib, luffed
        N = [at(i/n) for i in range(n+1)]; C.push(T(0, 1.95, 1.05) @ RX(-luff) @ T(0, -1.95, -1.05)); c = lambda i, q, e: (q*N[i][3], N[i][1]+e*N[i][4], N[i][2])
        for q in (1, -1):
            for e in (1, -1): C.tube([c(i, q, e) for i in range(n+1)], .075, 8, 'grey')
            for i in range(n): C.beam(c(i, q, -1), c(i, q, 1), .06, .06, 'grey'); C.beam(c(i, q, 1 if i % 2 else -1), c(i+1, q, -1 if i % 2 else 1), .05, .05, 'grey')
        for i in range(0, n+1, 1):
            for e in (1, -1): C.beam(c(i, 1, e), c(i, -1, e), .05, .05, 'grey')
            if i < n: C.beam(c(i, 1 if i % 2 else -1, 1), c(i+1, -1 if i % 2 else 1, 1), .04, .04, 'grey')
        for z, y in ((11.2, 5.75), (11.2, 3.6), (19.1, 3.35)): [C.lathe([(.38, -.035), (.38, .035), (.31, .03), (.31, -.03), (.38, -.035)], q*.18, y, z, 'x', 20, 'dark') for q in (1, -1)]
        for q in (1, -1): C.rod((q*.18, 6.05, 11.3), (q*.18, 3.7, 19.1), .018, 5, 'rail')
        C.pop(); e = up_(6.05, 11.2); f = up_(5.5, 11.0); hy, hz = up_(3.2, 19.45)
        for q in (1, -1): C.rod((q*.18, 3.95, -.1), (q*.18, *e), .018, 5, 'rail'); C.rod((q*.5, 3.95, 0), (q*.6, *f), .018, 5, 'rail')
        C.rod((0, hy, hz), (0, hy-1.3, hz), .02, 5, 'rail'); C.box(.26, .42, .2, 0, hy-1.45, hz, .04, 'dark'); C.tube([(0, hy-1.65, hz), (.1, hy-1.8, hz), (0, hy-1.93, hz), (-.11, hy-1.82, hz)], .03, 6, 'dark')


def cranes(out):
    for sg, s in ((1, 'Port'), (-1, 'Starboard')): C = Q_(f'Crane_{s}', AFT); out.append(C); C.crease = 28; crane_rn(C, sg*7.75, BD, -22.6)


# ---- her mainmast ----------------------------------------------------------------------------------------------------------------------------
MM, MS = -37.0, 28.9


def mainmast(out):
    M_ = Q_('Mainmast', AFT); out.append(M_); M_.crease = 28; Y0 = 16.5; M_.tube([(0, BD, MM), (0, MS+1.5, MM)], .36, 24, 'grey'); M_.lathe([(.7, 0), (.7, .12), (.45, .24), (0, .24)], 0, BD, MM, 'y', 26, 'grey'); lg = lambda q, v: (q*lerp(1.9, .3, (v-Y0)/(27.2-Y0)), v, lerp(-41.7, -37.4, (v-Y0)/(27.2-Y0)))
    for q in (1, -1): M_.tube([lg(q, Y0), lg(q, 27.2)], .24, 18, 'grey'); M_.lathe([(.5, 0), (.5, .1), (.32, .2), (0, .2)], lg(q, Y0)[0], Y0, -41.7, 'y', 20, 'grey'); [M_.tube([lg(q, v), (0, v, MM)], .05, 8, 'grey') for v in (20.4, 24.0)]
    ladder(M_, lambda v: (0, MM), BD+.4, MS-.2, .34, 1); starfish(M_, MM, MS, [(.9, MM-2.1), (1.7, MM-1.1), (1.7, MM+.9), (.9, MM+1.9)])
    zt = MM-.8; r = table([(MS-1.6, .2), (34, .13), (39.0, .06)]); pole(M_, (0, MS-1.8, zt), (0, 39.0, zt), r); [M_.box(.7, .36, 1.4, 0, v, MM-.35, .05, 'grey') for v in (MS-1.4, MS+1.1)]; ladder(M_, lambda v: (0, zt), MS+1.6, 37.6, .17, -1); yard_on(M_, MS-.3, MM+1.0, 4.4, .07); yard_on(M_, 34.6, zt-.2, 2.6, .05)
    M_.tube([(0, 24.2, MM-.4), (0, 27.4, MM-5.3)], .1, 10, 'grey'); M_.rod((0, 27.4, MM-5.2), (0, 33.6, zt-.1), .014, 4, 'rail'); M_.lathe([(.1, 0), (.15, .1), (.1, .26), (0, .3)], 0, 39.0, zt, 'y', 14, 'dark')
    # the frame of her direction finder, two crossed loops
    [M_.ring(.62, .035, 0, 37.0, zt+.75, ax, 24, 5, 'dark') for ax in ('x', 'z')]; M_.beam((0, 36.3, zt), (0, 36.3, zt+.85), .06, .06, 'grey'); M_.rod((0, 36.3, zt+.75), (0, 37.0, zt+.75), .03, 5, 'grey')

# ---- her quarterdeck ---------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    Q = Q_('Quarterdeck', QD); out.append(Q)
    for sg in (1, -1):
        for x, z, r, h in ((12.6, -40.4, .34, .8), (10.8, -52.6, .36, .85), (9.6, -57.6, .4, .85), (11.8, -64.0, .36, .85), (8.0, -72.0, .4, .85), (6.4, -76.6, .36, .85), (8.0, -84.6, .36, .85), (4.6, -88.0, .34, .8), (3.2, -96.0, .3, .8), (5.0, -98.6, .3, .8), (2.4, -105.0, .28, .75)): mushroom(Q, sg*x, on(x, z), z, r*.85, h)
        for x, z, a in ((8.3, -66.8, 0), (9.0, -74.4, 0), (6.6, -87.0, 0), (11.0, -48.6, sg*.7), (10.2, -39.4, sg*pi/2)): ready_box(Q, sg*x, on(x, z), z, 1.2, .9, .55, a)
        for x, z in ((4.2, -82.6), (5.4, -93.4), (3.4, -72.8), (9.2, -60.8), (11.0, -56.0)): hatch(Q, sg*x, on(x, z), z, 1.0, 1.5)
        x, z = sg*(me(-83)-.7), -83.0; v = on(7, z); Q.lathe([(.2, 0), (.2, .08), (.12, .3), (.11, .9), (0, .9)], x, v, z, 'y', 14, 'grey'); Q.tube([(x, v+.2, z), (x, v+2.6, z), (x+sg*.2, v+3.1, z), (x+sg*.9, v+3.3, z), (x+sg*1.4, v+3.2, z)], .085, 9, 'grey')
        hosereel(Q, sg*9.6, on(9.4, -68), -68.0, sg*pi/2, .34, .5); cable_drum(Q, sg*6.2, on(5.2, -90), -90.0-.6, 0, .6, .9); paravane_(Q, sg*(me(-50)-1.7), on(12, -50)+.62, -50.0, 0.0)
        # depth-charge like smoke floats in their racks right aft
        for i in range(3): Q.cyl(.3, 1.0, sg*2.2, on(2, -108)+.42, -107.0-.72*i, 'x', 16, .03, 'grey')
        Q.beam((sg*1.75, on(2, -108)+.08, -106.4), (sg*1.75, on(2, -108)+.08, -109.0), .1, .12, 'grey'); Q.beam((sg*2.65, on(2, -108)+.08, -106.4), (sg*2.65, on(2, -108)+.08, -109.0), .1, .12, 'grey')
        x, z = sg*3.0, -80.0+1.2; Q.box(1.6, .9, 1.2, x, on(3, z)+.45, z, .06, 'grey'); [Q.cyl(.34, .3, x+e, on(3, z)+.8, z, 'x', 18, .02, 'grey') for e in (-.95, .95)]
    capstan(Q, 0, -99.6, .85); hatch(Q, 0, on(0, -91.0), -91.0, 1.3, 1.6); hatch(Q, 0, on(0, -79.4), -84.4, 1.3, 1.6)
    a, b = -114.6, on(0, -114.6); e = .34; Q.tube([(e, b, a), (e, b+6.4, a-.5)], .065, 8, 'grey'); [Q.rod((e+q*.6, b, a+1.3), (e, b+2.9, a-.2), .03, 5, 'grey') for q in (1, -1)]; Q.lathe([(.1, 0), (.14, .08), (0, .16)], e, b+6.4, a-.5, 'y', 12, 'grey')
    K_.gear(Q, [FR_(z) for z in (-115, -104, -88, -70, -52)], [FR_(z) for z in (-109, -92, -62)])
    zz = [lerp(-115.35, -20.0, i/62) for i in range(63)]
    for sg in (1, -1): rails(Q, [(sg*(me(z)-.14), z) for z in zz], lambda x, z: on(x, z)-.01, closed=False, every=1.8, holes=[(sg*me(-57.8), -57.8, 1.0)])
    rails(Q, [(lerp(-me(-115.35)+.14, me(-115.35)-.14, i/8), -115.4) for i in range(9)], lambda x, z: on(x, z)-.01, closed=False, every=1.6)          # and across her transom


# ---- her rigging -------------------------------------------------------------------------------------------------------------------------
FM_, MM_ = FM, MM          # her masts where they are drawn, before they are moved


def rigging(out):
    w = P('Rigging'); OZ[0] = 0.0; FM, MM = FM_+FWD, MM_+AFT; out.append(w)
    def span(A, B, sag=.5, r=.012, n=10):
        A, B = Vector(A), Vector(B); w.tube([A+(B-A)*(i/n)-Vector((0, 4*sag*(i/n)*(1-i/n), 0)) for i in range(n+1)], r, 4, 'rail')
        for t in (.06, .94): c = A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.26), (.05, -.2), (.03, -.1), (.05, 0), (.03, .1), (.05, .2), (0, .26)], ax='y', seg=7, mat='dark'); w.pop()
    f, m = FM-.95, MM-.8
    for q in (1, -1):
        for a, b in ((3.0, 2.4), (1.6, 1.2)): span((q*a, 36.65, f-.2), (q*b, 34.65, m-.2), 1.2)
        span((q*2.2, 42.85, f-.2), (q*.4, 38.6, m-.2), 1.3)
        for t in (.4, .55, .7, .85): w.rod((q*6.2*t, ST-.45, FM+1.5), (q*(2.5+2.2*(t-.4)), SG+1.0, 9.6+FWD), .008, 3, 'rail')
        w.rod((q*.2, 41.0, f), (q*1.9, ST+.05, FM-2.2), .014, 4, 'rail'); w.rod((q*.2, 37.0, m), (q*1.6, MS+.05, MM-1.0), .014, 4, 'rail'); w.rod((q*.35, MS-.2, MM), (q*8.6, BD+.05, -39.0), .016, 4, 'rail')
        for z0, y0 in ((.45+FS[0], HR), (-24.0+FS[1], BD)):                                                                 # her funnels' stays
            for e in (-1, 1): w.rod((q*1.9, FT1-.6, z0+e*1.4), (q*8.5, y0+.05, z0+e*2.6), .012, 3, 'rail')
    span((0, 49.0, f), (0, 38.9, m), 1.6); span((0, 38.7, m), (.0, on(0, -110)+2.2, -110.0), 1.0); w.rod((0, on(0, -110), -110.0), (0, on(0, -110)+2.3, -110.0), .04, 6, 'grey')
