"""Steel Currents: Naval Battles. HMS Vanguard, the last battleship to be launched, as she was completed in 1946: the four
15-inch twins that the Courageous and the Glorious had carried, sixteen 5.25-inch in eight twins, ten six-barrelled Bofors, a
twin that aims itself on the roof of B turret and eleven singles, on a hull that climbs and flares to her bow.

*Measured* off a sheet of her in three views with her body plan, all to one scale (Dr Dan Saranga's, 1946), and off the plan of
her decks with every mounting named in the building sheets of a 1:450 kit of her (Hasegawa). *Looked at*: those sheets and the
sheets of a 1:700 kit for how each house stands on the next and for her turrets, her directors, her light guns and her masts.
*Worked out*: the fittings of her walls. Her kit is her navy's (royalnavy.py). Metres: z from her middle, y from her waterline.
Her big searchlights are the game's own (shared/lampSeats.js)."""
from common import *
from hullform import FT
from vanguard_lines import L, STATIONS, STERN, DR
from parts import bilge_keel, rudder
from usn_cruiser import pole, yard_on, launch
from usn_battleship import side
from decks import Deck, tube_house
from kriegsmarine import *
from royalnavy import *
import guns as light
import royalnavy as rn
import bismarck as bk
from bismarck import fit, footband, knees, wall_at, capstan, shield
from kgv import breakwater, dct, starfish, ladder, raft_wall, raft_, panes, front, both, slab, trunk_, lobe, X_

K_ = Deck(L, .02); MD, ME = K_.MD, K_.ME
def on(x, z): return MD(x, z)
bk.on = on
SH = lambda z: MD(ME(z), z)
FR = lambda z: L.f(z)
zz_ = lambda a, b, n: [lerp(a, b, i/n) for i in range(n+1)]
S1, S2, S3, B1, B2, OB = 9.4, 11.8, 14.5, 16.8, 19.5, 22.1          # her superstructure's three decks; the bridge tower's galleries; her open bridge


# ---- her mountings ------------------------------------------------------------------------------------------
def turret15v(b, g):
    """B's: the same house with the stand for the self-aiming twin on its roof."""
    r = turret15m(b, g, True); b.lathe([(1.35, 2.5), (1.35, 2.9), (1.42, 2.95), (1.42, 3.02), (0, 3.02)], 0, 0, -2.35, 'y', 40, 'grey'); b.bolts(20, 1.38, 0, 3.02, -2.35, r=.02); return r


KINDS = {**rn.KINDS, 'bl15v': (turret15v, 2)}
TT = [('A', 55.0, 7.5, 0), ('B', 42.0, 11.55, 0), ('X', -56.9, 11.4, pi), ('Y', -70.3, 7.65, pi)]
S5 = [(12.2, 17.4, None, 0), (12.55, 6.4, 8.95, 0), (12.55, -21.3, 8.95, pi), (12.2, -32.2, None, pi)]
BX = [(6.85, 14.9, S3, 0), (7.35, 4.9, 18.0, 0), (7.9, -15.8, S3, 0), (4.95, -28.3, S3, pi)]
B1S = [(6.75, 37.7, None, pi/2), (5.36, -37.4, S2, pi/2), (5.36, -41.2, S2, pi/2), (6.6, -54.0, None, pi/2), (7.3, -98.6, None, pi/2)]
SEATS = [('bl15v' if n == 'B' else 'bl15mu', f'Turret_{n}', 0, y, z, r) for n, z, y, r in TT]+[('staag', 'Twin_B', 0, TT[1][2]+3.03, TT[1][1]-2.35, 0), ('bof6', 'Six_Q', 0, 8.45, -119.2, pi), ('bof6', 'Six_X', 0, 17.5, -39.6, pi), ('bof1', 'Bof_Q', 0, on(0, -91.5)+.03, -91.5, pi)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, y, a) in enumerate(S5): SEATS.append(('qf525', f'Five_{s}{i+1}', sg*x, y+.06 if y else on(x, z)+.1, z, a))
    for i, (x, z, y, a) in enumerate(BX): SEATS.append(('bof6', f'Six_{s}{i+1}', sg*x, y+.03, z, sg*pi/2))
    for i, (x, z, y, a) in enumerate(B1S): SEATS.append(('bof1', f'Bof_{s}{i+1}', sg*x, (y if y else on(x, z))+.03, z, sg*a))
SEATS.sort(key=lambda s: s[1])
SHEET = {'main': ['bl15mu', 'bl15v'], 'sec': ['qf525'], 'names': ['A', 'B', 'X', 'Y'], 'on': {'Twin_B': 'B'}, 'aa': [
    ('bof6', '40 mm Bofors Mk VI sextuple', 40, .26, 3400, 'aa2', (-.17, 1.40), ['Her ten sextuple Bofors: four a side abreast her funnels, one over her after superstructure and one', 'right aft on her quarterdeck.']),
    ('staag', '40 mm Bofors STAAG twin', 40, .3, 3600, 'aa3', (-.17, 1.40), ['The twin that aims itself by the dish it carries, on the roof of B turret, which takes it round.']),
    ('bof1', '40 mm Bofors Mk VII', 40, .5, 3400, 'aa1', (-.17, 1.45), ['Her eleven power-worked singles: abreast B and X, on her after superstructure and along her quarterdeck.'])]}
VIEWS = {'skfb': ((62, 9, 205), (0, 8, 30), 30), 'skfc': ((44, 22, 92), (0, 20, 14), 30), 'plan': ((-900, 14, -2), (0, 18, -2), 6.4), 'bow': ((100, 34, 190), (0, 9, 32), 32), 'quarter': ((-104, 42, -192), (0, 9, -30), 32), 'port': ((350, 20, 0), (0, 14, 0), 42), 'top': ((0, 360, 0), (0, 0, .01), 40), 'bridge': ((38, 32, 74), (0, 18, 22), 36), 'brsd': ((50, 24, 24), (0, 18, 16), 42), 'brbk': ((-36, 42, -18), (0, 19, 14), 40), 'brfr': ((6, 22, 74), (0, 18, 28), 30),
         'mid': ((52, 36, -4), (0, 11, -8), 46), 'mid2': ((-46, 36, -50), (0, 12, -20), 46), 'after': ((36, 32, -90), (0, 12, -40), 40), 'aftp': ((44, 18, -46), (0, 13, -38), 42), 'side': ((72, 12, 8), (12, 8, 0), 50), 'under': ((46, -20, -164), (0, -5, -100), 34), 'fcsl': ((28, 26, 134), (0, 8, 92), 40), 'stern': ((36, 20, -162), (0, 6, -106), 34), 'nose': ((30, 10, 158), (0, 4, 112), 36), 'tops': ((24, 44, 44), (0, 30, 16), 34), 'five': ((36, 16, 26), (12, 8, 10), 34)}
LAMPS = [(5.35, 19.75, 11.6, 1)]


def build():
    out = []; H = P('Hull'); H.crease = 40; out.append(H); L.shell(H, STATIONS, STERN, rows=46, across=12, camber=.02, paint=lambda z: 'wood' if z < 78 else 'deck'); transom(H)
    underwater(out); sides(out); forecastle(out); barbettes(out); lower(out); tower(out); bridge(out); directors(out); foremast(out); funnels(out); midships(out); cranes(out); after(out); mainmast(out); quarterdeck(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'bl15mu': 28, 'bl15v': 28, 'qf525': 28, 'bof6': 30, 'staag': 30, 'bof1': 32})


def transom(H):
    """Her stern's flat end: what the shell leaves open is closed here, and framed."""
    z = min(v[2] for v in H.V)+.0; ys = zz_(L.base+7.35/1.0*1.0-.6, SH(z), 24); r = [(L.half(z+.05, y), y) for y in ys if L.half(z+.05, y) > .05]
    H.tube([(x, y, z-.02) for x, y in r]+[(-x, y, z-.02) for x, y in r[::-1]], .05, 6, 'hull', closed=True)


# ---- below her waterline -------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); m = 1/FT; q = lambda y: (y-L.base)/FT; K_Z = Deck(L, .02); K_Z.Z = lambda z: z; K_Z.y = lambda h: h*FT+L.base
    K_Z.screws(K, [(9.2*m, -66.0, q(-6.6), 9.3*m, -88.6, q(-6.55), ((-86.4, 5.6*m, 9.0*m),), -8.0), (5.1*m, -82.0, q(-7.0), 5.3*m, -104.6, q(-6.5), ((-102.6, 1.4*m, 4.9*m),), -8.0)])
    K.box(.62, 1.1, 8.0, 0, -4.3, -107.2, .1, 'hull')
    rudder(K, [(-9.3, -108.8), (-6.9, -108.6), (-3.7, -110.6)], [(-9.3, -115.6), (-6.2, -116.7), (-3.4, -116.9)], .85, x=0); K.lathe([(.6, -4.4), (.6, -2.6)], 0, 0, -112.6, 'y', 22, 'hull')
    bilge_keel(K, L, -52, 34, y=lambda z: -8.3+.0011*abs(z+8)**1.72, d=.9)


# ---- on her side ---------------------------------------------------------------------------------------------------------
def sides(out):
    F = P('Hull_Fittings'); out.append(F); zz = zz_(-123.8, 122.8, 170); stem = lambda y: L.z(L.stem((y-L.base)/FT)); tip = SH(123)
    F.tube([(0, y, stem(y)+.02) for y in zz_(-8.6, tip-.1, 26)], .1, 8, 'hull')
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.015), SH(z)+.012, z) for z in zz], .055, 6, 'grey'); F.tube([(sg*(ME(z)-.3), MD(ME(z)-.3, z)+.05, z) for z in zz[2:-3]], 1, mat='grey', sq=(.06, .1))
        # the top of her belt, its butts, a rubbing strake forward and aft of it, her degaussing cable in its casing
        F.tube([(sg*(L.half(z, SH(z)-1.5)+.05), SH(z)-1.5, z) for z in zz[3:-6]], 1, mat='grey', sq=(.18, .1))
        for z in range(-114, 116, 3): v = SH(z)-1.5; F.beam((sg*(L.half(z, v)+.06), v-.15, z), (sg*(L.half(z, v)+.06), v+.15, z), .1, .14, 'grey')
        for z0, z1, n, d in ((-116, -62, 24, 1.0), (-58, 48, 44, .95), (52, 108, 24, 1.05), (-116, -80, 16, 3.3), (66, 104, 16, 3.5)): [side_port(F, L, sg, z, SH(z)-d, .16) for z in zz_(z0, z1, n-1)]
        for z in (100, 66, 27, -4, -30, -58, -96):                                                        # rungs up her side
            v = .8
            while v < SH(z)-.3: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.11), v, z-.2), (sg*(x+.11), v, z+.2), (sg*(x-.02), v, z+.2)], .017, 4, 'rail'); v += .36
        for z in range(-110, 110, 12): F.tube([(sg*(L.half(z, 3.1)-.05), 3.1, z), (sg*(L.half(z, 3.1)+.12), 3.0, z), (sg*(L.half(z, 1.2)+.12), 1.2, z)], .05, 6, 'grey')
        for z in (36.8, 25.6, -29.6, -52.4): F.beam((sg*(L.half(z, 5.4)+.14), 5.6, z), (sg*(L.half(z, 1.4)+.14), 1.3, z), .28, .5, 'grey')      # the uprights of her boat booms and her ladders' stages
        for z0, z1 in ((24.8, 17.0), (-53.6, -61.4)):                                                    # her accommodation ladders, down
            v = SH(z0)-.1; F.stairs((sg*(L.half(z1, 1.2)+.62), 1.1, z1), (sg*(ME(z0)+.62), v, z0), .75); o = side([(ME(z0)-.02, z0-.1), (ME(z0)+1.1, z0-.1), (ME(z0)+1.1, z0+1.3), (ME(z0)-.02, z0+1.3)], sg); deck_plate(F, o, v+.03, .07); lines_on(F, [(sg*(ME(z0)+1.05), z0-.1), (sg*(ME(z0)+1.05), z0+1.25)], v+.03, h=.95, every=1.2)
        for z0, z1 in ((70, 53), (-70, -86)): F.tube([(sg*(L.half(z, 5.2)+.24), 5.2, z) for z in zz_(z0, z1, 8)], .13, 10, 'wood'); [F.cube(.42, .12, .14, sg*(L.half(z, 5.2)+.1), 5.02, z, 'grey') for z in zz_(z0-1.5, z1+1.5, 3)]
        for z in ((110.4,) if sg > 0 else (112.4, 107.6)):                                                 # her anchors: one to port, two to starboard
            v = SH(z)-3.0; x = L.half(z, v); a = math.atan2(L.half(z-.6, v)-L.half(z+.6, v), 1.2); b = math.atan2(L.half(z, v+.5)-L.half(z, v-.8), 1.3)
            with F.at(T(sg*(x+.1), v, z) @ RY(sg*(pi/2-a)) @ RX(b)):
                F.lathe([(.8, -.3), (.98, -.1), (.98, .05), (.76, .16), (.64, .02), (.64, -.2)], 0, .1, 0, 'z', 26, 'grey'); F.lathe([(.64, 0), (0, 0)], 0, .1, 0, 'z', 20, 'black'); F.beam((0, .1, .14), (0, -1.75, .22), .32, .3, 'dark'); F.box(2.0, .44, .38, 0, -1.82, .24, .06, 'dark')
                for q in (-1, 1): F.side([(.06, -1.76), (.44, -1.76), (.39, -.85), (.25, -.5), (.09, -.85)], .32, q*.78, mat='dark')


# ---- her forecastle ---------------------------------------------------------------------------------------------------------
def forecastle(out):
    F = P('Forecastle'); out.append(F); X, Z = 2.7, 91.0
    def cable(x0, z0, x1, z1): n = 36; F.cable([(lerp(x0, x1, i/n), on(lerp(x0, x1, i/n), lerp(z0, z1, i/n))+.14, lerp(z0, z1, i/n)) for i in range(n+1)], .11)
    for x0, z0, x1 in ((3.35, 109.4, 2.95), (-3.35, 111.4, -1.5), (-4.1, 106.4, -3.9)):                                # three cables: one to port, two to starboard
        cable(x0, z0, x1, Z+1.0); capstan(F, x1, Z, .92); F.lathe([(.7, 0), (.7, .18), (.5, .33), (.32, .33), (.32, .02), (0, .02)], x1*.92, on(x1, Z-2.9), Z-2.9, 'y', 24, 'grey')
        F.lathe([(1.0, -.02), (1.05, .1), (.85, .22), (.6, .22), (.55, .02), (0, .02)], x0, on(x0, z0+.6), z0+.6, 'y', 28, 'grey')
        for t in (.25, .62): z = lerp(z0, Z, t); xx = lerp(x0, x1, t); F.box(.56, .36, 1.1, xx, on(xx, z)+.2, z, .04, 'grey'); F.beam((xx, on(xx, z)+.34, z), (xx, on(xx, z)+.74, z-.44), .09, .09, 'dark')
    for sg in (1, -1):
        for x, z, r, hh in ((1.1, 116.0, .28, .85), (2.6, 113.6, .28, .85), (5.8, 95.4, .4, .95), (6.6, 87.4, .42, 1.0), (4.6, 80.4, .36, .9), (7.4, 74.0, .42, .95), (5.0, 70.6, .4, .95), (9.6, 66.0, .4, .95), (10.4, 57.6, .4, .95), (6.8, 49.6, .4, .95), (12.6, 47.0, .4, .95), (9.0, 42.0, .4, .95), (13.0, 35.4, .36, .9), (10.4, 31.0, .4, .95)): mushroom(F, sg*x, on(x, z), z, r*.85, hh)
        for x, z in ((3.6, 77.6), (6.8, 66.8), (11.0, 52.4), (8.6, 33.6)): hatch(F, sg*x, on(x, z), z, 1.0, 1.4)
        for x, z, a in ((7.0, 79.0, 0), (3.4, 67.4, 0), (9.8, 61.6, sg*pi/2), (11.6, 42.6, sg*pi/2), (9.0, 45.4, 0), (8.2, 35.8, 0), (12.6, 30.0, 0)): ready_box(F, sg*x, on(x, z), z, 1.2, .9, .55, a)
        for x, z, a in ((8.0, 69.6, sg*.35), (6.4, 63.4, sg*.4)): cable_drum(F, sg*x, on(x, z), z, a, .6, .9)
        x, z = sg*(ME(98.0)-.65), 98.0; v = on(5, z); F.lathe([(.2, 0), (.2, .08), (.12, .3), (.11, .9), (0, .9)], x, v, z, 'y', 14, 'grey'); F.tube([(x, v+.2, z), (x, v+2.3, z), (x+sg*.2, v+2.8, z), (x+sg*.8, v+3.0, z), (x+sg*1.3, v+2.9, z)], .08, 9, 'grey')
        for k in range(4): z0, z1 = 45.6+.5*(k % 2), 58.6-.4*(k % 3); F.tube([(sg*(7.55+.32*k), on(8, z)+.3+.14*(k % 2), z) for z in (z0, z1)], .12, 9, 'wood')          # spare spars lashed either hand of A
        for z in (47.4, 52.0, 56.6): F.box(1.5, .2, .2, sg*8.05, on(8, z)+.1, z, .03, 'grey')
        paravane_(F, sg*(ME(30)-1.7), on(13, 30)+.62, 30.0, 0.0); paravane_(F, sg*(ME(26)-1.7), on(13, 26)+.62, 26.0, 0.0); hosereel(F, sg*9.4, on(9.4, 64.6), 64.6, sg*pi/2, .34, .5)
        # her breakwaters: the great V before the turrets, a lower pair abreast A, a plate abreast B
        breakwater(F, [(11.0, 76.4), (3.9, 83.0), (1.4, 86.0), (0, 86.6)], 1.25, sg); breakwater(F, [(9.0, 59.9), (3.7, 64.2)], 1.05, sg); breakwater(F, [(13.6, 56.9), (10.6, 58.9)], .95, sg); breakwater(F, [(11.9, 41.6), (9.0, 43.0), (5.4, 46.2)], .9, sg)
        # the frame she streams her paravanes from, housed on her deck's edge
        z = 67.0; x = ME(z)-.8; v = on(x, z); F.tube([(sg*x, v, z), (sg*(x-.2), v+4.4, z)], .11, 10, 'grey'); F.rod((sg*(x-.18), v+4.2, z), (sg*x, v+.1, z-5.6), .03, 5, 'rail'); F.rod((sg*(x-.18), v+4.2, z), (sg*x, v+.1, z+5.6), .03, 5, 'rail')
    capstan(F, 0, 97.6, .7)
    for x, z, w, l in ((.2, 101.6, 1.3, 1.9), (0, 79.4, 1.4, 1.8), (0, 93.6, .9, 1.2)): hatch(F, x, on(x, z), z, w, l)
    a, b = 122.6, on(0, 122.6); F.tube([(0, b, a), (0, b+7.2, a+.35)], .06, 8, 'grey'); [F.rod((q*.4, b, a-1.0), (0, b+2.6, a+.12), .025, 5, 'grey') for q in (1, -1)]
    K_.gear(F, [FR(z) for z in (118.4, 107, 93, 72, 50)], [FR(z) for z in (114.6, 96, 75, 47.6)])
    for sg in (1, -1): rails(F, [(sg*(ME(z)-.14), z) for z in zz_(-4.0, 122.0, 90)], lambda x, z: MD(x, z)-.01, closed=False, every=1.8, holes=[(sg*15.8, 25.4, 1.0)])


# ---- the rings under her turrets ----------------------------------------------------------------------------------------------
def barbettes(out):
    A = P('Barbettes'); out.append(A); R = 4.72
    for _, z, y1, _r in TT:
        b = on(0, z); y = y1-.17; A.lathe([(R, b-.4), (R, y-.1), (R+.04, y-.08), (R+.04, y-.02), (R-.1, y), (0, y)], 0, 0, z, 'y', 80, 'grey'); A.lathe([(R+.06, b-.3), (R+.06, b+.26), (R, b+.28)], 0, 0, z, 'y', 80, 'dark')
        for k in range(8): a = 2*pi*(k+.5)/8; A.beam(((R+.004)*math.cos(a), b, z+(R+.004)*math.sin(a)), ((R+.004)*math.cos(a), y-.1, z+(R+.004)*math.sin(a)), .16, .02, 'grey')
        if y1-b < 3: continue
        with A.at(T(0, 0, z) @ RY(0 if z > 0 else pi)):
            for v in (.36, .72): A.ring(R+.02, .026, 0, lerp(b, y1, v), 0, 'y', 80, 4, 'grey')
            for s in (1, -1):
                for a in (.42, .8, 1.25, 1.9): trunk(A, R, b, y1-(.9 if a < 1 else 1.4), s*a, .62, .5)
                A.push(RY(s*1.6)); A.rungs(0, b+.3, y1-.5, R, 'z+', .42, .33, .11); A.pop(); A.push(RY(s*2.2)); A.door(0, b+.22, R-.02, 'z+', .68, 1.55); A.pop()
                for a in (.15, 1.02): A.push(RY(s*a)); A.port(0, b+2.9, R, 'z+', .15); A.pop()


# ---- her superstructure's lower decks, forward ---------------------------------------------------------------------------------------
F1 = [(8.0, 1.7), (8.0, 12.0), (8.6, 19.0), (9.0, 24.0), (8.6, 27.0), (6.2, 32.0), (3.6, 35.6)]
F2 = [(7.4, 2.0), (7.4, 12.0), (8.3, 18.6), (8.6, 24.0), (8.2, 26.6), (5.9, 31.6), (3.4, 34.6)]
F3 = [(5.2, 2.4), (5.2, 10.2), (5.6, 14.0), (6.2, 20.0), (7.2, 22.0), (7.2, 27.0), (5.2, 31.2), (3.2, 33.7)]
A1 = [(4.6, -48.6), (7.8, -44.0), (7.8, -31.0), (8.6, -28.0), (8.6, -11.7)]
A2 = [(4.4, -47.9), (7.2, -43.8), (7.2, -31.0), (8.1, -27.6), (8.1, -12.0)]
A3 = [(2.0, -43.0), (3.55, -41.4), (3.55, -32.6), (6.2, -31.0), (6.6, -12.3)]
W5F = [(8.0, 2.6), (10.4, 2.6)]+lobe(12.55, 6.4, 2.75, -2.2, 1.7, 22)+[(11.6, 11.0), (9.4, 11.8), (8.0, 11.8)]          # the low house her inner 5.25-inch stands on, forward
W5A = [(8.6, -26.8), (9.6, -26.8), (11.6, -26.0)]+lobe(12.55, -21.3, 2.75, -1.7, 2.2, 22)+[(10.4, -17.5), (8.6, -17.5)]


def held(B, M, f):
    """Something drawn in a frame of its own."""
    B.push(M); f(); B.pop()


def tier(B, h, y0, y1, dk='deck', over=.12, foot=True):
    """One deck of a house: its wall, the band round its foot, the deck on it with its lip."""
    o = both(h); B.prism(o, (lambda x, z: on(x, z)-.06) if callable(y0) else y0-.02, y1-.06, 'grey', bottom=False, top=False); footband(B, o, y0) if foot else None
    zc = (h[0][1]+h[-1][1])/2; q = [(x+over if x > .1 else x, z+(over*.6 if z > zc else -over*.6 if z < zc and z <= h[0][1]+.01 else 0)) for x, z in h]; deck_plate(B, both(q), y1, .11, dk); B.tube([(x*1.002, y1-.32, z) for x, z in o], .026, 4, 'grey', closed=True); return o


def lower(out):
    B = P('Superstructure_Fore'); out.append(B); B.crease = 26
    tier(B, F1, on, S1); tier(B, F2, S1, S2); tier(B, F3, S2, S3)
    fit(B, F1, on, S1-.1, [(2, .12, 's'), (2, .32, 'd'), (2, .55, 's'), (2, .8, 'g'), (3, .3, 's'), (3, .72, 's'), (4, .5, 's'), (5, .14, 's'), (5, .36, 'd'), (5, .6, 's'), (5, .85, 's'), (1, .3, 's'), (1, .7, 'g')])
    fit(B, F2, S1, S2-.1, [(0, .12, 's'), (0, .3, 'g'), (0, .5, 's'), (0, .7, 'd'), (0, .9, 's'), (1, .2, 's'), (1, .45, 'd'), (1, .7, 's'), (2, .2, 's'), (2, .6, 's'), (3, .5, 'g'), (4, .2, 's'), (4, .5, 's'), (4, .8, 's'), (5, .5, 's')])
    fit(B, F3, S2, S3-.1, [(0, .1, 's'), (0, .45, 'd'), (0, .8, 's'), (1, .3, 's'), (1, .7, 'g'), (2, .12, 's'), (2, .4, 'd'), (2, .75, 's'), (4, .2, 's'), (4, .5, 's'), (4, .8, 's'), (5, .3, 's'), (5, .7, 's'), (6, .5, 's')])
    [B.port(x, S1+1.4, 34.6, 'z+', .16) for x in (-2.2, -.75, .75, 2.2)]; [B.port(x, S2+1.5, 33.7, 'z+', .16) for x in (-2.0, 0, 2.0)]; [B.door(s*1.6, on(0, 35.6)+.16, 35.6, 'z+', .7, 1.6) for s in (1, -1)]
    for sg in (1, -1):
        lines_on(B, [(sg*x, z) for x, z in ((7.9, 2.0), (7.9, 11.9), (8.5, 19.0), (8.9, 24.0), (8.5, 27.0), (6.1, 32.0), (3.6, 35.4), (.1, 35.4))], S1, every=1.5); lines_on(B, [(sg*x, z) for x, z in ((8.2, 18.6), (8.5, 24.0), (8.1, 26.6), (5.8, 31.6), (3.4, 34.4), (.1, 34.4))], S2, every=1.5)
        lines_on(B, [(sg*x, z) for x, z in ((6.2, 19.0), (7.2, 22.0), (7.2, 27.0), (5.2, 31.2), (3.2, 33.6), (.1, 33.6))], S3, every=1.4)
        for t in (.22, .5, .78): raft_wall(B, wall_at(B, 10.6, F2, 4, t, sg), 1.3, 2.3) if t == .5 else None
        for t in (.3, .72): raft_wall(B, wall_at(B, 8.1, F1, 2, t, sg), 1.35, 2.4) if t > .5 else None
        for x, z, a in ((8.0, 22.0, sg*pi/2), (4.6, 33.0, sg*.9)): ready_box(B, sg*x, S1 if z > 30 else S1, z, .9, .85, .45, a)
        for x, z, a in ((7.9, 21.0, sg*pi/2), (6.2, 29.6, sg*.7)): ready_box(B, sg*x, S2, z, .9, .85, .45, a)
        B.stairs((sg*8.9, on(9, 12.4), 12.4-.2), (sg*8.5, S1, 15.4), .7); B.rungs(sg*6.7, S2+.3, S3-.1, 21.0, X_(sg), .42, .33, .12); B.push(T(sg*7.4, 0, 29.4) @ RY(sg*.62)); B.pop()
        # the low houses out to her side: each 5.25-inch nearest her middle stands on one, its turret's ring let into it
        for W, (x, z, y, a) in ((W5F, S5[1]), (W5A, S5[2])):
            o = side(W, sg); B.prism(o, lambda x_, z_: on(x_, z_)-.06, y-.06, 'grey', bottom=False, top=False); footband(B, o, on); deck_plate(B, side([(x_+(.12 if x_ > 9 else 0), z_) for x_, z_ in W], sg), y, .1); B.lathe([(2.5, -.02), (2.5, .05), (0, .05)], sg*x, y, z, 'y', 56, 'grey')
        n = len(W5F); fit(B, W5F, on, S5[1][2]-.1, [(0, .5, 's'), (5, .5, 's'), (10, .5, 'g'), (16, .5, 's'), (n-3, .5, 'd'), (n-4, .5, 's')], sg=(sg,)); fit(B, W5A, on, S5[2][2]-.1, [(1, .5, 'd'), (6, .5, 's'), (12, .5, 'g'), (18, .5, 's')], sg=(sg,))
        for i in (0, 3): x, z = S5[i][:2]; b = on(x, z); B.lathe([(2.5, b-.25), (2.5, b+.09), (0, b+.09)], sg*x, 0, z, 'y', 56, 'grey')
        raft_(B, sg*9.6, S5[1][2], 10.6, 2, 1.3, 2.0) if False else None
        ready_box(B, sg*9.3, S5[1][2], 10.6, 1.0, .85, .5, 0); ready_box(B, sg*9.6, S5[2][2], -25.6, 1.0, .85, .5, 0); mushroom(B, sg*9.0, S5[1][2], 3.6, .24, .7); mushroom(B, sg*9.4, S5[2][2], -18.4, .24, .7)
        # the stand of the upper sextuple beside her funnel: a trunk off the deck below, flared out to its tub; the lower one's tub on the deck itself, its outer side on a corbel
        x, z = sg*BX[1][0], BX[1][1]; B.lathe([(1.75, S2-.02), (1.75, 16.0), (2.8, 17.75), (2.88, 17.8), (2.88, 18.0), (0, 18.0)], x, 0, z, 'y', 48, 'grey'); [B.ring(1.77, .024, x, v, z, 'y', 44, 4, 'grey') for v in (13.0, 14.6)]; B.push(T(x, 0, z) @ RY(sg*1.9)); B.door(0, S2+.15, 1.73, 'z+', .62, 1.55); B.pop(); B.push(T(x, 0, z) @ RY(sg*2.8)); B.rungs(0, S2+.3, 17.0, 1.75, 'z+', .4, .33, .12); B.pop()
        six_tub(B, x, 18.0, z); six_stand(B, sg, *BX[0][:3], 5.6, S2)
        for q in (-.55, .55): B.beam((sg*5.3, S2+.9, z+q*2.2), (sg*5.9, 16.4, z+q*2.2), .1, .16, 'grey')


def six_tub(B, x, y, z, r=2.9, a0=0.0, a1=2*pi):
    o = ring_of(x, z, r, a0, a1, 32); B.lathe([(r, .004), (0, .004)], x, y, z, 'y', 40, 'deck'); shield(B, o if a1-a0 < 6 else o[:-1] if math.dist(o[0], o[-1]) < .01 else o, y-.12, y+.95, closed=a1-a0 > 6, every=1.2)


def six_stand(B, sg, x, z, y, xi, foot):
    """A sextuple's tub half on a deck and half out over its edge: the plate, the corbel under it, a post."""
    X = sg*x; B.lathe([(1.2, y-2.2), (2.75, y-.35), (2.9, y-.3), (2.9, y), (0, y)], X, 0, z, 'y', 48, 'grey'); B.lathe([(1.2, foot-.02), (1.2, y-2.15)], X, 0, z, 'y', 32, 'grey'); B.lathe([(1.26, foot), (1.26, foot+.2), (1.2, foot+.22)], X, 0, z, 'y', 32, 'dark')
    B.push(T(X, 0, z) @ RY(sg*pi/2)); B.port(0, (foot+y-2.2)/2+.3, 1.2, 'z+', .14); B.pop(); six_tub(B, X, y, z)


# ---- the tower of her bridge ----------------------------------------------------------------------------------------------------
T1 = [(2.9, 9.9), (2.9, 19.6), (4.9, 21.6), (5.2, 22.6), (5.2, 29.8), (3.6, 33.0)]
P5 = [(3.1, 9.75), (3.1, 19.4), (5.2, 21.3), (5.6, 22.4), (5.6, 30.0), (3.85, 33.5)]


def tower(out):
    B = P('Bridge_Tower'); out.append(B); B.crease = 24; o = both(T1); B.prism(o, S3-.02, OB-.06, 'grey', bottom=False, top=False); footband(B, o, S3); [B.tube([(x*1.003, v, z) for x, z in o], .03, 4, 'grey', closed=True) for v in (B1, B2)]
    fit(B, T1, S3, B1-.1, [(0, .12, 's'), (0, .3, 'd'), (0, .5, 's'), (0, .72, 'g'), (0, .9, 's'), (3, .12, 's'), (3, .32, 'd'), (3, .55, 's'), (3, .8, 's'), (4, .3, 's'), (4, .7, 's')]); fit(B, T1, B1, B2-.1, [(0, .1, 's'), (0, .35, 's'), (0, .6, 's'), (0, .85, 'g'), (3, .15, 's'), (3, .4, 's'), (3, .65, 'd'), (3, .88, 's'), (4, .3, 's'), (4, .7, 's')]); fit(B, T1, B2, OB-.1, [(0, .15, 's'), (0, .5, 's'), (0, .85, 's'), (3, .12, 's'), (3, .3, 's')])
    for v, xs in ((S3+1.5, (-2.4, -.8, .8, 2.4)), (B1+1.6, (-2.4, -.8, .8, 2.4))): [B.port(x, v, 33.0, 'z+', .17) for x in xs]
    # the lower bridge under the open one: a row of windows right round her front
    panes(B, T1, B2+1.45, ((3, 0), (4, 4)), .56, .56); front(B, 33.0, B2+1.45, [-3.0, -2.14, -1.28, -.43, .43, 1.28, 2.14, 3.0], .56, .56)
    for t in (.5, .62, .74, .86):
        for sg in (1, -1):
            with B.at(wall_at(B, B2+1.45, T1, 3, t+.04, sg)): B.box(.68, .68, .05, 0, 0, .01, .02, 'grey'); B.cube(.56, .56, .03, 0, 0, .03, 'glass'); B.cube(.76, .04, .16, 0, .4, .08, 'grey')
    for sg in (1, -1):
        # galleries at two levels along the tower's side, each on knees; the lamp's stand; lockers and signal gear on them
        for y, h in ((B1, [(2.85, 18.4), (4.4, 18.4), (6.4, 21.0), (6.8, 22.4), (6.8, 28.6), (5.15, 30.0)]), (B2, [(2.85, 19.0), (4.2, 19.0), (6.0, 21.2), (6.3, 22.4), (6.3, 27.0), (5.15, 28.2)])):
            deck_plate(B, side(h, sg), y, .09); lines_on(B, [(sg*(x-.06), z) for x, z in h[1:-1]], y, h=1.0, every=1.2) if y == B2 else shield(B, side(h[1:-1], sg), y-.2, y+1.05, every=1.1)
            for z in (23.0, 25.0, 27.0): bracket(B, (sg*5.2, z), (sg*(6.7 if y == B1 else 6.2), z), y-.08, 1.2, .06)
        ready_box(B, sg*5.6, B1, 26.0, .9, .85, .42, sg*pi/2); lookout(B, sg*6.2, B1, 23.2, sg*1.4); lookout(B, sg*6.0, B1, 27.6, sg*.9); signal12(B, sg*5.8, B2, 23.0, sg*1.4, 1.35); target_post(B, sg*5.7, B2, 25.6, sg*1.3); target_post(B, sg*6.1, B1, 25.4-.8, sg*1.5)
        B.rungs(sg*2.9, S3+.3, OB-.1, 17.6, X_(sg), .42, .33, .12); B.rungs(sg*5.2, B1+.3, B2-.1, 27.9, X_(sg), .42, .33, .12); trunk_(B, sg, 2.9, 13.4, S3, B2-.3); trunk_(B, sg, 2.9, 19.0, S3, 18.6) if False else None
        x, z = sg*LAMPS[0][0], LAMPS[0][2]; v = LAMPS[0][1]; B.lathe([(.4, v-1.6), (1.2, v-.3), (1.25, v-.1), (1.25, v), (0, v)], x, 0, z, 'y', 36, 'grey'); B.lathe([(1.2, .004), (0, .004)], x, v, z, 'y', 30, 'deck'); shield(B, ring_of(x, z, 1.25, n=26)[:-1], v-.1, v+.42, closed=True, every=1.0); B.prism(side([(2.8, z-.8), (4.6, z-1.0), (4.6, z+1.0), (2.8, z+.8)], sg), v-.12, v-.01, 'grey'); [B.rod((sg*4.6, v-.3, z+e), (sg*2.88, v-2.0, z+e*.8), .05, 6, 'grey') for e in (-.7, .7)]
        flagbag(B, sg*4.9, S3, 19.4+.8, 1.6)


def bridge(out):
    B = P('Open_Bridge'); out.append(B); B.crease = 24; slab(B, P5, OB, 'deck'); knees(B, [T1[0], T1[1]], OB-.1, .2, 1.6, .5)
    r = lambda h, d: [(x-d, z) for x, z in h]
    # her open bridge: a high screen round its fore part, glass let into it and a wind deflector along its lip; a lower one round the after part
    fr = P5[2:]; [shield(B, side(h, sg), OB-.35, y, every=1.1) for sg in (1, -1) for h, y in ((P5[:3], OB+1.2), (fr, OB+1.75))]; shield(B, [(3.85, 33.5), (-3.85, 33.5)], OB-.35, OB+1.75, every=1.1); shield(B, [(-3.1, 9.75), (3.1, 9.75)], OB-.2, OB+1.2, every=1.1)
    w = P5[3:]+[(-x, z) for x, z in P5[3:][::-1]]; windscreen(B, w, OB+1.75, .2, .3)
    deck_plate(B, both([(5.2, 27.4), (5.2, 30.0), (3.6, 33.1)]), OB+.42, .08); B.beam((-5.2, OB+.21, 27.4), (5.2, OB+.21, 27.4), .04, .42, 'grey')
    n = 9
    for i in range(n): x = lerp(-3.3, 3.3, i/(n-1)); B.push(T(x, OB+2.0, 33.42)); B.box(.66, .5, .04, 0, 0, 0, .015, 'grey'); B.cube(.56, .4, .02, 0, 0, .02, 'glass'); B.pop()
    B.box(1.5, 1.1, .9, 0, OB+.97, 30.2, .05, 'grey'); B.box(1.3, .06, .8, 0, OB+1.56, 30.2, .02, 'dark'); [voicepipes(B, sg*1.6, OB+.42, 32.4, 0, 4) for sg in (1, -1)]; [phone(B, sg*2.6, OB+1.4, 33.3, pi) for sg in (1, -1)]
    for sg in (1, -1):
        for x, z, a in ((4.3, 30.6, sg*.8), (3.0, 31.9, sg*.35), (4.7, 28.3, sg*1.4)): target_post(B, x*sg, OB+.42, z, a)
        lookout(B, sg*4.9, OB, 25.4, sg*1.5); lookout(B, sg*4.7, OB, 23.0, sg*1.8); ready_box(B, sg*4.2, OB, 21.8, .8, .8, .42, sg*2.2); speaker(B, sg*5.4, OB+1.4, 26.4, -sg*pi/2); duckboard(B, sg*4.1, OB, 25.2, 1.2, 2.8); duckboard(B, sg*2.0, OB+.42, 31.4, 1.6, 2.2)
        # a signal lamp's little stand off either fore corner
        x, z = sg*4.8, 32.35; B.lathe([(.15, OB-1.1), (.6, OB-.12), (.62, OB), (0, OB)], x, 0, z, 'y', 24, 'grey'); shield(B, [(x+.62*math.cos(t), z+.62*math.sin(t)) for t in zz_(-.75 if sg > 0 else pi/2-.9+.33, pi/2+.9-.33 if sg > 0 else pi+.75, 12)], OB-.1, OB+.9, every=.8); signal12(B, x, OB, z, sg*.5, 1.2)
        flagbag(B, sg*2.0, OB, 12.6, 1.4); mushroom(B, sg*2.2, OB, 16.6, .2, .7)


# ---- her directors ----------------------------------------------------------------------------------------------------------------------------
def mk37rn(p, x, y, z, yaw=0.0):
    """The high-angle director with its two headlamps of radar: a slab-sided cab, its rangefinder through it, a small dish over all."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(1.25, 0), (1.25, .08), (1.12, .14), (1.12, .34), (0, .34)], ax='y', seg=40, mat='grey'); p.bolts(18, 1.19, 0, .08, 0, r=.02)
        q = [(-1.5, .34), (1.0, .34), (1.35, .85), (1.2, 1.9), (.75, 2.3), (-1.2, 2.3), (-1.5, 2.0)]; p.loft([[(e, b, a) for a, b in q] for e in (-1.3, 1.3)], 'grey'); [p.tube([(e, b, a) for a, b in q], .028, 5, 'grey', closed=True) for e in (-1.3, 1.3)]; [p.tube([(-1.3, b, a), (1.3, b, a)], .022, 5, 'grey') for a, b in q[2:6]]
        for e in (-.8, 0, .8): p.push(T(e, 1.42, 1.285) @ RX(-.14)); p.box(.46, .4, .05, 0, 0, 0, .02, 'grey'); p.cube(.34, .28, .02, 0, 0, .03, 'glass'); p.box(.52, .035, .16, 0, .25, .06, .01, 'grey'); p.pop()
        p.lathe([(.2, -2.4), (.26, -2.36), (.26, -1.95), (.2, -1.86), (.2, 1.86), (.26, 1.95), (.26, 2.36), (.2, 2.4), (0, 2.4)], 0, 1.35, -.15, 'x', 22, 'grey'); [p.cyl(.13, .12, s*2.16, 1.35, .12, 'z', 16, .01, 'grey') for s in (1, -1)]; [p.cyl(.095, .03, s*2.16, 1.35, .19, 'z', 14, .004, 'glass') for s in (1, -1)]
        for s in (1, -1):
            p.lathe([(0, -.42), (.3, -.36), (.56, -.1), (.62, .08), (.62, .16), (.5, .38), (.28, .52), (0, .57)], s*.78, 2.95, .35, 'z', 28, 'grey'); p.ring(.63, .02, s*.78, 2.95, .47, 'z', 28, 5, 'grey'); p.beam((s*.78, 2.28, .1), (s*.78, 2.6, .2), .16, .22, 'grey')
            p.door(0, .5, -1.5, 'z-', .6, 1.4) if s > 0 else None; p.rungs(s*1.3, .5, 2.2, -.7, X_(s), .36, .3, .1); p.lathe([(.12, 0), (.12, .14), (.2, .17), (.2, .26), (0, .3)], s*.85, 2.3, -1.0, 'y', 14, 'grey')
        p.beam((-.8, 2.95, .1), (.8, 2.95, .1), .1, .12, 'grey'); p.rod((0, 2.28, -.35), (0, 3.55, -.35), .07, 10, 'grey'); p.lathe([(0, 0), (.24, .03), (.46, .12), (.5, .18), (.5, .2), (.24, .08), (0, .05)], 0, 3.75, -.3, 'z', 24, 'dark'); p.rod((0, 3.75, -.28), (0, 3.75, .1), .02, 5, 'dark')


def domed(p, x, y, z, yaw=0.0, r=1.12):
    """The barrage director under its folding hood: a drum with a round port ahead, a ribbed dome that lies back."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(r*.8, 0), (r*.8, .15), (r, .2), (r, 1.25), (r+.04, 1.28), (r+.04, 1.36), (r-.03, 1.36)], ax='y', seg=40, mat='grey'); p.lathe([(r*.98*math.cos(t), 1.34+r*.98*math.sin(t)) for t in [pi/2*i/8 for i in range(9)]], ax='y', seg=36, mat='grey')
        for i in range(7): a = lerp(-1.2, 1.2, i/6); p.tube([(r*math.cos(t), 1.36+r*math.sin(t)*math.cos(a), r*math.sin(t)*math.sin(a)) for t in [pi*j/16 for j in range(17)]], .022, 5, 'grey')
        p.push(T(0, .95, r)); p.lathe([(.46, -.2), (.46, .06), (.36, .1), (.34, .04), (0, .04)], ax='z', seg=26, mat='grey'); p.lathe([(.33, .05), (0, .05)], ax='z', seg=22, mat='glass'); p.pop(); p.push(RY(pi)); p.door(0, .25, r-.02, 'z+', .56, 1.0); p.pop(); [p.box(.14, .34, .3, s*(r+.03), .8, .1, .03, 'grey') for s in (1, -1)]


def directors(out):
    B = P('Directors'); out.append(B); B.crease = 28
    tube_house(B, 25.0, OB, 25.1, 1.78, rings=(23.2, 24.2), door=pi, rungs=2.4, ports_=((1.5, 24.0), (-1.5, 24.0))); dct(B, 25.1, 25.0)
    B.lathe([(1.95, OB), (1.95, OB+.22), (1.8, OB+.24)], 0, 0, 25.0, 'y', 44, 'dark')
    h = [(1.75, 16.5), (1.45, 19.8)]; o = both(h); B.loft([[(x, OB-.02, z) for x, z in o], [(x*.88, 25.6, 18.2+(z-18.2)*.86) for x, z in o]], 'grey'); footband(B, o, OB, .2); B.lathe([(1.15, 25.55), (1.3, 25.9), (1.3, 26.35), (0, 26.35)], 0, 0, 18.2, 'y', 40, 'grey'); B.door(0, OB+.15, 16.45, 'z-', .62, 1.55); [B.port(s*1.52, 23.9, 18.2, X_(s), .15) for s in (1, -1)]; [B.rod((-.2, OB+.5+.33*k, 19.9-.09*k*.33), (.2, OB+.5+.33*k, 19.9-.09*k*.33), .014, 5, 'rail') for k in range(10)]; mk37rn(B, 0, 26.35, 18.2)
    lines_on(B, [(1.1, 16.6), (-1.1, 16.6)], 25.6, h=.7, every=1.0)
    # her after ones: the main battery's over X, the barrage one and the high-angle one on the house by her mainmast, a pair on posts before her after funnel
    B.lathe([(2.15, S2-.02), (2.15, 14.6), (1.85, 14.75), (1.85, 15.2), (0, 15.2)], 0, 0, -45.4, 'y', 48, 'grey'); B.lathe([(2.25, S2), (2.25, S2+.24), (2.15, S2+.26)], 0, 0, -45.4, 'y', 44, 'dark'); B.push(T(0, 0, -45.4) @ RY(1.2)); B.door(0, S2+.15, 2.13, 'z+', .62, 1.5); B.pop(); dct(B, 15.25, -45.4, -1)
    domed(B, 0, 18.5, -34.4, pi); tube_house(B, -28.6, 18.5, 21.0, 1.3, rings=(19.7,), door=pi/2, rungs=pi); mk37rn(B, 0, 21.0, -28.6, pi)
    for sg in (1, -1):
        x, z = sg*7.6, -10.9; tube_house(B, z, S1, 19.8, 1.0, rings=(11.8, 14.2, 16.8), door=sg*pi/2, rungs=sg*2.4, ports_=((sg*pi/2, 13.4), (sg*pi/2, 16.0)), x=x); mk37rn(B, x, 19.8, z, sg*pi/2)
        o = ring_of(x, z, 1.75, n=26)[:-1]; deck_plate(B, o, 19.55, .08); lines_on(B, o+[o[0]], 19.55, h=.95, every=1.1); [held(B, T(x, 0, z) @ RY(a), lambda: B.side([(1.0, 19.5), (1.72, 19.5), (1.72, 19.4), (1.0, 18.6)], .05, 0, mat='grey')) for a in [2*pi*k/6 for k in range(6)]]
        [B.beam((sg*6.6, 14.0, z-1.0), (sg*6.9, 14.0, z-.7), .14, .2, 'grey')]


# ---- her foremast -----------------------------------------------------------------------------------------------------------------------------------
FM, FS = 10.9, 31.0


def foremast(out):
    M_ = P('Foremast'); out.append(M_); M_.crease = 28; M_.tube([(0, OB, FM), (0, 40.3, FM)], .42, 26, 'grey'); M_.lathe([(.8, 0), (.8, .12), (.5, .24), (0, .24)], 0, OB, FM, 'y', 28, 'grey'); leg = lambda q, v: (q*lerp(2.35, .34, (v-OB)/16.4), v, lerp(14.6, 11.4, (v-OB)/16.4))
    for q in (1, -1):
        M_.tube([leg(q, OB), leg(q, 38.5)], .27, 20, 'grey'); M_.lathe([(.55, 0), (.55, .1), (.36, .2), (0, .2)], leg(q, OB)[0], OB, 14.6, 'y', 22, 'grey'); ladder(M_, lambda v: (leg(q, v)[0], leg(q, v)[2]), OB+.5, 34.0, .25, 1)
        for v in (25.4, 28.4, 35.4): x, y, z = leg(q, v); M_.tube([(x, y, z), (0, y, FM)], .06, 8, 'grey')
    [M_.tube([leg(1, v), leg(-1, v)], .05, 8, 'grey') for v in (25.4, 28.4)]; ladder(M_, lambda v: (0, FM), OB+.4, 39.8, .4, -1)
    starfish(M_, FM, FS, [(1.3, 8.6), (2.3, 9.8), (2.4, 12.4), (1.7, 14.4), (0, 15.0)])
    # the platform ahead of her with the height-finder's dish; the offices on the starfish
    o = [(2.1, 11.2), (2.1, 13.8), (1.2, 15.2)]; deck_plate(M_, both(o), 33.4, .09, 'deck'); lines_on(M_, both(o)+[o[0]], 33.4, h=.95, every=1.0); [held(M_, T(0, 33.32, FM) @ RY(a), lambda: M_.side([(.3, 0), (3.4, 0), (3.4, -.1), (.4, -1.5)], .06, 0, mat='grey')) for a in (-.4, 0, .4)]
    M_.lathe([(.5, 0), (.5, .5), (.35, .6), (.35, 1.0), (0, 1.0)], 0, 33.4, 13.7, 'y', 24, 'grey'); M_.box(.5, .6, .5, 0, 34.7, 13.7, .05, 'grey')
    with M_.at(T(0, 34.75, 14.05)):
        M_.lathe([(0, 0), (.4, .05), (.8, .2), (1.12, .42), (1.16, .42), (.82, .16), (.4, 0), (0, -.05)], ax='z', seg=36, mat='dark'); M_.rod((0, 0, 0), (0, 0, .75), .03, 6, 'dark'); [M_.rod((1.0*math.cos(a), 1.0*math.sin(a), .34), (0, 0, .75), .014, 4, 'dark') for a in (.6, 2.5, 4.7)]
    M_.box(1.7, 1.9, 1.6, 0, FS+1.0, 9.4, .05, 'grey'); [M_.port(s*.85, FS+1.3, 9.4, X_(s), .14) for s in (1, -1)]
    # her topmast, its yards, her lattice arms fore and aft, the cheese at her head
    o = [(1.5, 9.3), (1.5, 12.2)]; deck_plate(M_, both(o), 40.0, .08, 'deck'); lines_on(M_, both(o)+[o[0]], 40.0, h=.95, every=.9); [M_.beam((0, 38.8, FM), (q*1.35, 39.95, FM+e), .06, .1, 'grey') for q in (1, -1) for e in (-1.2, 1.0)]
    r = table([(39, .3), (43, .22), (47.2, .13)]); pole(M_, (0, 39.6, FM), (0, 47.2, FM), r); ladder(M_, lambda v: (0, FM), 40.4, 46.6, .24, -1)
    for v, h in ((37.6, 6.6), (41.6, 5.4), (44.6, 3.4)): yard_on(M_, v, FM-.4, h, .08); [M_.rod((q*h*.55, v, FM-.4), (0, v-1.5, FM), .03, 6, 'grey') for q in (1, -1)]
    for v, f in ((37.9, -5.6), (41.2, -5.2), (45.2, 4.9), (41.4, 4.9)): M_.beam((0, v, FM), (0, v+.35, FM+f), .07, .12, 'grey'); M_.rod((0, v-1.2, FM), (0, v+.2, FM+f*.7), .025, 5, 'grey'); [M_.rod((q*.5, v+.3, FM+f*.94), (-q*.0, v+.3, FM+f*.94), .02, 4, 'dark') for q in (1, -1)]; M_.lathe([(.05, -.4), (.07, 0), (.05, .4), (0, .44)], 0, v+.5, FM+f, 'y', 10, 'dark')
    y = 47.5; M_.lathe([(.4, -.35), (.4, -.1), (0, -.1)], 0, y, FM, 'y', 20, 'grey'); c = [(1.25*math.cos(t), .1+.75*math.sin(t)) for t in zz_(pi, 2*pi, 14)]; [deck_plate(M_, [(x, FM+.35+z) for x, z in c], y+e, .03, 'dark') for e in (0, .42)]; M_.wall([(x, FM+.35+z) for x, z in c], y, y+.42, .03, 'dark'); M_.rod((0, y+.1, FM), (0, y+1.3, FM-.25), .03, 5, 'dark')


# ---- her funnels ----------------------------------------------------------------------------------------------------------------------------------
FU = [(6.35, S3), (-16.0, S3)]; FW, FL = 2.25, 2.95


def eggs(w, l, z, n=30): return [(w*abs(math.cos(t))**.86*(1 if math.cos(t) > 0 else -1), z+l*abs(math.sin(t))**.92*(1 if math.sin(t) > 0 else -1)) for t in [2*pi*i/n for i in range(n)]]


def funnels(out):
    B = P('Funnels'); out.append(B); B.crease = 34; TOP = table([(-1.0, 28.1), (-.6, 28.45), (0, 29.5), (.55, 30.6), (.72, 30.6), (.9, 29.4), (1.0, 28.9)])
    for k, (z, y0) in enumerate(FU):
        o = lambda d: eggs(FW+d, FL+d, z); lv = lambda d, v: [(x, v, zz) for x, zz in o(d)]; n = len(o(0)); top = lambda d, e=0.0: [(x, TOP(max(-1, min(1, (zz-z)/FL)))+e, zz) for x, zz in o(d)]
        B.loft([lv(.36, y0-.02), lv(.36, y0+1.9), lv(.04, y0+2.3)], 'grey', caps=False); footband(B, o(.36), y0); B.tube(lv(.37, y0+1.9), .035, 5, 'grey', closed=True)
        B.loft([lv(0, y0+2.2), lv(0, 27.6), top(0, -.35), top(.1, -.28), top(.1, 0), top(-.12, 0), lv(-.14, 27.4), lv(-.14, 26.2)], 'grey', caps=False); c = lv(-.13, 26.25); B.add(c, [tuple(range(n))], 'black'); B.add(c, [tuple(range(n))[::-1]], 'black'); B.tube(top(.11, -.04), .05, 6, 'dark', closed=True)
        for v in (18.4, 21.6, 24.8): B.tube(lv(.02, v), 1, mat='grey', closed=True, sq=(.14, .06))
        for i in range(0, n, 3): x, _, zz = lv(.006, 0)[i]; B.beam((x, y0+2.4, zz), (x, 27.5, zz), .07, .02, 'grey')
        B.tube(lv(.16, 26.7), .02, 5, 'rail', closed=True); [B.rod(lv(0, 26.7)[i], lv(.16, 26.7)[i], .015, 4, 'rail') for i in range(0, n, 3)]
        for e in (-.7, -.35, 0, .35): zz = z+e*FL; w = FW*math.sqrt(1-e*e)-.12; B.tube([(-w, TOP(e)-.1, zz), (0, TOP(e)+.12, zz), (w, TOP(e)-.1, zz)], .04, 6, 'dark')
        for s in (1, -1):
            B.push(T(s*(FW+.0), 0, z+.6)); B.rungs(0, y0+2.5, 27.6, 0, X_(s), .42, .34, .13); B.pop(); B.lathe([(.3, -.02), (.3, .07), (.22, .09), (0, .09)], s*(FW-.02), 23.2, z-.6, 'x' if s > 0 else '-x', 20, 'grey')
            zz = z-FL-.12 if k == 0 else z+FL+.12; B.tube([(s*.85, y0+.2, zz), (s*.85, 27.0, zz), (s*.85, 27.6, zz)], .13, 12, 'grey'); B.lathe([(.13, 0), (.2, .16), (.2, .4), (.14, .42)], s*.85, 27.5, zz, 'y', 14, 'grey')
        # the siren platforms before each: gratings on brackets, the horns on the upper
        f = 1
        for v, w in ((20.4, 1.5), (23.6, 1.3)) if k else ((24.4, 1.3),):
            h = [(w, z+FL*.62), (w, z+FL+1.2)]; deck_plate(B, both(h), v, .07, 'dark'); lines_on(B, [(w-.05, z+FL*.8), (w-.05, z+FL+1.15), (-w+.05, z+FL+1.15), (-w+.05, z+FL*.8)], v, h=.95, every=.9); [B.beam((q*w*.8, v-1.1, z+FL*.72), (q*w*.8, v-.05, z+FL+1.0), .06, .1, 'grey') for q in (1, -1)]
        for s in (1, -1): B.lathe([(.07, 0), (.1, .3), (.24, .8), (.26, .84), (.2, .84), (.05, .3)], s*.55, (24.4 if not k else 23.6)+.75, z+FL+.25, 'z', 16, 'brass')


# ---- between her funnels: her boats on their deck ----------------------------------------------------------------------------------------------------
def midships(out):
    B = P('Boat_Deck'); out.append(B); B.crease = 28; h = [(10.7, -11.9), (10.7, 1.9)]; o = both(h); B.prism(o, lambda x, z: on(x, z)-.06, S1-.07, 'grey', bottom=False, top=False); footband(B, o, on); deck_plate(B, both([(10.85, -11.9), (10.85, 1.9)]), S1-.01, .1)
    fit(B, h, on, S1-.1, [(0, .08, 's'), (0, .2, 'd'), (0, .32, 's'), (0, .44, 'G'), (0, .58, 's'), (0, .7, 'd'), (0, .82, 's'), (0, .94, 'g')])
    t = [(4.9, -11.8), (3.6, 1.9)]; q = both(t); B.prism(q, S1-.02, S2-.06, 'grey', bottom=False, top=False); footband(B, q, S1); deck_plate(B, both([(x+.1, z) for x, z in t]), S2, .1); fit(B, t, S1, S2-.1, [(0, .15, 's'), (0, .35, 'd'), (0, .55, 's'), (0, .75, 'g'), (0, .92, 's')])
    def boat(x, v, z, l, b, hh, yw, kind, cover=False):
        launch(B, x, v+.5, z, l, b, hh, yw, cover=cover, cabin=kind == 'cabin')
        with B.at(T(x, 0, z) @ RY(yw)):
            for e in (-.3, 0, .3): B.box(b*.86, .2, .24, 0, v+.1, l*e, .02, 'wood'); [B.beam((s*b*.42, v+.05, l*e), (s*b*.47, v+(.95 if hh > 1.2 else .7), l*e), .13, .13, 'wood') for s in (1, -1)]
    for sg in (1, -1):
        boat(sg*1.75, S2, -4.8, 11.0, 2.7, 1.5, 0, 'cabin'); boat(sg*7.6, S1, -4.4, 12.2, 3.2, 1.65, -sg*.05, 'open', True)
        # the low bed at her side with a whaler and a motor boat on it
        w = [(12.0, -10.6), (15.5, -10.6), (15.5, .9), (12.0, .9)]; o = side(w, sg); B.prism(o, lambda x, z: on(x, z)-.06, 8.0, 'grey', bottom=False, top=False); footband(B, o, on); deck_plate(B, o, 8.05, .1); [B.port(sg*15.5, 7.4, z, X_(sg), .13) for z in (-9, -6, -3, -.4)]
        boat(sg*14.35, 8.05, -5.9, 8.6, 2.1, 1.05, 0, 'open'); boat(sg*12.95-0*sg, 8.05, -1.0+.0, 3.4, 1.0, .6, 0, 'open') if False else None
        B.whaleboat(sg*12.6-sg*.05, 8.05+.55, -4.6, 8.2, 1.35, .9, cover=True, gripes=(-2.4, 2.4)); [B.box(1.1, .4, .2, sg*12.55, 8.25, -4.6+e, .02, 'wood') for e in (-2.4, 2.4)]
        lines_on(B, [(sg*x, z) for x, z in ((8.9, -11.8), (10.7, -11.8), (10.7, 1.8), (8.1, 1.8))], S1, every=1.6); raft_(B, sg*9.7, S1, 1.0-.6, 2, 1.2, 1.8) if False else None
        for x, z in ((5.9, 1.0), (9.9, -10.6)): mushroom(B, sg*x, S1, z, .26, .8)
        ready_box(B, sg*9.7, S1, .9, 1.0, .85, .5, 0); B.stairs((sg*11.6, on(11, -12.6), -15.6), (sg*11.0-sg*.8, S1, -12.4), .7)
    hatch(B, 0, S2, .6, 1.2, 1.4); [mushroom(B, x, S2, z, .28, .8) for x, z in ((0, -10.6), (0, -1.2))]


def cranes(out):
    """Her two boat cranes: a pivot by her fore funnel, a plated jib that climbs aft, bends and reaches in over her boats."""
    for sg, s in ((1, 'Port'), (-1, 'Starboard')):
        C = P(f'Crane_{s}'); out.append(C); C.crease = 28; A, E, H = Vector((sg*6.3, 14.3, .2)), Vector((sg*4.5, 20.9, -6.4)), Vector((sg*2.75, 22.3, -11.2))
        C.lathe([(1.0, S1-.02), (1.0, 13.0), (1.14, 13.1), (1.14, 13.3), (0, 13.3)], A.x, 0, A.z, 'y', 36, 'grey'); [C.ring(1.01, .024, A.x, v, A.z, 'y', 36, 4, 'grey') for v in (10.6, 11.9)]; C.push(T(A.x, 0, A.z) @ RY(sg*1.2)); C.door(0, S1+.15, .98, 'z+', .6, 1.45); C.rungs(.7, S1+.3, 13.0, .74, 'z+', .3, .33, .1); C.pop()
        yw = math.atan2(E.x-A.x, E.z-A.z)
        with C.at(T(A.x, 13.3, A.z) @ RY(yw)): C.box(1.5, .3, 1.8, 0, .15, 0, .04, 'grey'); [C.side([(-.8, .3), (.6, .3), (.35, 1.35), (-.3, 1.35)], .1, q*.55, mat='grey') for q in (1, -1)]; C.cyl(.3, .95, 0, .75, -.55, 'x', 20, .02, 'dark'); C.cyl(.14, 1.35, 0, 1.0, .05, 'x', 14, .01, 'dark'); C.box(1.0, .8, .6, 0, .7, -1.1, .05, 'grey')
        sec = [(A, .34, .3), (A.lerp(E, .3), .36, .55), (A.lerp(E, .75), .32, .62), (E, .3, .72), (E.lerp(H, .5), .24, .5), (H, .16, .24)]; X_a = Vector((math.cos(yw), 0, -math.sin(yw)))
        R = []
        for i, (c, w, h) in enumerate(sec): d = ((sec[min(i+1, 5)][0]-sec[max(i-1, 0)][0])).normalized(); up = X_a.cross(d)*-1; up = up if up.y > 0 else -up; R.append([tuple(c+X_a*w*a+up*h*b) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
        C.loft(R, 'grey'); [C.tube([r[j] for r in R], .035, 5, 'grey') for j in range(4)]; [C.tube(r, .03, 5, 'grey', closed=True) for r in R]
        for a, b, n in ((A, E, 5), (E, H, 3)):                                                             # the holes that lighten its webs
            for i in range(n): c = a.lerp(b, (i+.6)/(n+.2)); w = .37 if a is A else .3; [C.lathe([(.2 if a is A else .13, 0), (0, 0)], *(c+X_a*q*w), 'y', 16, 'dark', r=RY(yw) @ RZ(-q*pi/2)) if False else None for q in (1, -1)]
        [C.lathe([(.3, -.03), (.3, .03), (.24, .02), (.24, -.02), (.3, -.03)], 0, 0, 0, 'x', 20, 'dark', r=T(*(H+Vector((0, -.05, -.1)))) @ RY(yw) @ T(q*.1, 0, 0)) for q in (1, -1)]
        for q in (-.12, .12): C.rod(tuple(A+X_a*q+Vector((0, .9, 0))), tuple(E+X_a*q+Vector((0, .95, 0))), .016, 5, 'rail'); C.rod(tuple(E+X_a*q+Vector((0, .95, 0))), tuple(H+X_a*q+Vector((0, .25, 0))), .016, 5, 'rail')
        C.rod(tuple(H+Vector((0, -.2, -.15))), tuple(H+Vector((0, -1.7, -.15))), .02, 5, 'rail'); C.box(.24, .4, .2, H.x, H.y-1.85, H.z-.15, .04, 'dark'); C.tube([(H.x, H.y-2.05, H.z-.15), (H.x+.1, H.y-2.2, H.z-.15), (H.x, H.y-2.33, H.z-.15), (H.x-.11, H.y-2.22, H.z-.15)], .03, 6, 'dark')


# ---- her after superstructure ----------------------------------------------------------------------------------------------------------------
def after(out):
    B = P('After_Superstructure'); out.append(B); B.crease = 26; tier(B, A1, on, S1); tier(B, A2, S1, S2); tier(B, A3, S2, S3)
    fit(B, A1, on, S1-.1, [(0, .2, 's'), (0, .5, 'd'), (0, .8, 's'), (1, .08, 's'), (1, .24, 'd'), (1, .4, 's'), (1, .56, 'g'), (1, .72, 's'), (1, .9, 's'), (3, .04, 's'), (3, .72, 's'), (3, .84, 'd'), (3, .94, 's')]); fit(B, A2, S1, S2-.1, [(0, .3, 's'), (0, .7, 's'), (1, .1, 's'), (1, .3, 'd'), (1, .5, 's'), (1, .7, 'g'), (1, .9, 's'), (3, .1, 's'), (3, .25, 'd'), (3, .42, 's'), (3, .6, 'g'), (3, .8, 's'), (3, .94, 's')])
    fit(B, A3, S2, S3-.1, [(1, .15, 's'), (1, .4, 'd'), (1, .65, 's'), (1, .88, 'g'), (3, .12, 's'), (3, .3, 'd'), (3, .48, 's'), (3, .7, 'g'), (3, .9, 's')]); [B.port(s*x, S1-1.4, -48.6, 'z-', .16) for s in (1, -1) for x in (1.2, 3.2)]; B.door(0, on(0, -48.6)+.16, -48.6, 'z-', .72, 1.6)
    # the house on it that her barrage director, her high-angle one and her mainmast stand on; the drum of the sextuple over all
    h = [(1.85, -36.6), (1.85, -25.2)]; o = tier(B, h, S3, 18.5, over=.05); fit(B, h, S3, 17.0, [(0, .3, 'd'), (0, .12, 's'), (0, .85, 's')]); rails(B, [(x*.98, z) for x, z in o], 18.5, every=1.2)
    B.lathe([(1.9, S3-.02), (1.9, 15.9), (2.8, 17.2), (2.9, 17.25), (2.9, 17.47), (0, 17.47)], 0, 0, -39.6, 'y', 48, 'grey'); B.lathe([(1.98, S3), (1.98, S3+.2), (1.9, S3+.22)], 0, 0, -39.6, 'y', 44, 'dark'); six_tub(B, 0, 17.47, -39.6); B.push(T(0, 0, -39.6) @ RY(1.7)); B.rungs(0, S3+.3, 16.4, 1.9, 'z+', .4, .33, .12); B.pop()
    for sg in (1, -1):
        for i in (2, 3): six_stand(B, sg, BX[i][0], BX[i][1], S3, 6.0, S2 if i == 3 else S1) if i == 2 else six_low(B, sg)
        lines_on(B, [(sg*x, z) for x, z in ((.2, -48.5), (4.6, -48.5), (7.75, -44.0), (7.75, -31.0), (8.5, -28.0), (8.5, -26.9))], S1, every=1.5); lines_on(B, [(sg*x, z) for x, z in ((2.4, -47.8), (4.4, -47.8), (7.15, -43.8), (7.15, -31.0), (8.0, -27.6), (8.0, -19.2))], S2, every=1.5); lines_on(B, [(sg*x, z) for x, z in ((1.9, -42.9), (3.5, -41.3), (3.5, -32.6), (4.0, -32.0))], S3, every=1.3)
        for x, z, a in ((6.6, -33.6, sg*pi/2), (6.7, -24.0, sg*pi/2), (2.9, -46.0+.0, sg*pi)): ready_box(B, sg*x, S2, z, .95, .85, .45, a) if x > 3 else None
        for t in (.3, .62): raft_wall(B, wall_at(B, 8.1, A1, 1, t, sg), 1.35, 2.4) if t < .5 else None
        for x, z in ((5.6, -21.6), (5.2, -12.9)): mushroom(B, sg*x, S3, z, .26, .8)
        for x, z in ((5.36, -37.4), (5.36, -41.2)): B.lathe([(.85, -.02), (.85, .03), (0, .03)], sg*x, S2, z, 'y', 28, 'grey')
        B.rungs(sg*7.8, on(8, -34)+.3, S1-.1, -33.2, X_(sg), .42, .33, .12); B.rungs(sg*7.2, S1+.3, S2-.1, -35.2, X_(sg), .42, .33, .12); B.rungs(sg*3.55, S2+.3, S3-.1, -34.2, X_(sg), .42, .33, .12); trunk_(B, sg, 8.1, -14.0, S1, 13.4)
        # the wing her upper lamp stands on once was here; now a wireless office before the mast
        lines_on(B, [(sg*6.5, -19.4), (sg*6.35, -25.2)], S3, every=1.3); signal12(B, sg*5.7, S3, -23.6, sg*1.6, 1.3)


def six_low(B, sg):
    x, z = BX[3][:2]; B.lathe([(2.9, S3-.3), (2.9, S3), (0, S3)], sg*x, 0, z, 'y', 48, 'grey'); B.lathe([(1.3, S2), (2.8, S3-.35)], sg*x, 0, z, 'y', 44, 'grey'); six_tub(B, sg*x, S3, z)


# ---- her mainmast ------------------------------------------------------------------------------------------------------------------------------------
MM = -22.2


def mainmast(out):
    M_ = P('Mainmast'); out.append(M_); M_.crease = 28; M_.tube([(0, S3, MM), (0, 41.0, MM)], .42, 26, 'grey'); M_.lathe([(.8, 0), (.8, .12), (.5, .24), (0, .24)], 0, S3, MM, 'y', 28, 'grey'); lg = lambda q, v: (q*lerp(3.7, .34, (v-S3)/21), v, lerp(-24.6, -22.6, (v-S3)/21))
    for q in (1, -1):
        M_.tube([lg(q, S3), lg(q, 35.5)], .26, 20, 'grey'); M_.lathe([(.52, 0), (.52, .1), (.34, .2), (0, .2)], lg(q, S3)[0], S3, -24.6, 'y', 20, 'grey'); [M_.tube([lg(q, v), (0, v, MM)], .055, 8, 'grey') for v in (19.8, 24.6, 29.6)]
    [M_.tube([lg(1, v), lg(-1, v)], .05, 8, 'grey') for v in (19.8, 24.6, 29.6)]; ladder(M_, lambda v: (0, MM), S3+.4, 40.6, .4, -1)
    starfish(M_, MM, 26.0, [(1.0, -25.0), (1.7, -24.0), (1.7, -21.8), (1.0, -20.9)]); starfish(M_, MM, 34.5, [(1.3, -25.0), (2.0, -24.0), (2.0, -21.4), (1.3, -20.3)]); M_.beam((0, 33.4, MM-.3), (0, 34.4, -27.6), .1, .14, 'grey'); M_.rod((0, 34.3, -27.4), (0, 26.2, -24.9), .02, 5, 'rail'); M_.box(1.4, 1.5, 1.3, 0, 35.3, -23.6, .05, 'grey')
    o = [(1.5, -23.8), (1.5, -20.8)]; deck_plate(M_, both(o), 43.6, .08, 'deck'); lines_on(M_, both(o)+[o[0]], 43.6, h=.95, every=.9); r = table([(40, .32), (44, .24), (48, .16)]); pole(M_, (0, 40.4, MM), (0, 48.0, MM), r); ladder(M_, lambda v: (0, MM), 41.0, 47.4, .26, -1); [M_.beam((0, 42.3, MM), (q*1.35, 43.55, MM+e), .06, .1, 'grey') for q in (1, -1) for e in (-1.3, 1.1)]
    for v, h in ((38.4, 4.6), (45.2, 3.4)): yard_on(M_, v, MM-.4, h, .075); [M_.rod((q*h*.55, v, MM-.4), (0, v-1.5, MM), .03, 6, 'grey') for q in (1, -1)]
    for v, f in ((42.6, -5.0), (47.6, -4.2), (45.4, 6.2), (47.2, 4.6)): M_.beam((0, v, MM), (0, v+.4, MM+f), .07, .12, 'grey'); M_.rod((0, v-1.3, MM), (0, v+.2, MM+f*.7), .025, 5, 'grey'); [M_.lathe([(.05, -.4), (.07, 0), (.05, .4), (0, .44)], q*.4, v+.6, MM+f*.96, 'y', 10, 'dark') for q in (1, -1)]; M_.beam((-.45, v+.38, MM+f*.96), (.45, v+.38, MM+f*.96), .05, .05, 'grey')
    # the frame of her long-range radar right at her head: two bays of rods on a turning post
    M_.lathe([(.34, 0), (.34, .3), (.2, .4), (0, .4)], 0, 48.0, MM, 'y', 20, 'grey'); y = 49.3
    for s in (-1, 1):
        for z in (-.35, .35): M_.tube([(s*.25, y-.85, MM+z), (s*2.1, y-.85, MM+z), (s*2.1, y+.85, MM+z), (s*.25, y+.85, MM+z)], .035, 5, 'dark', closed=True)
        for x in (.7, 1.17, 1.64): M_.beam((s*x, y-.85, MM-.35), (s*x, y+.85, MM-.35), .03, .03, 'dark'); [M_.rod((s*x-.2, y+e, MM+.4), (s*x+.2, y+e, MM+.4), .018, 4, 'dark') for e in (-.55, .55)]; [M_.rod((s*x, y+e, MM-.35), (s*x, y+e, MM+.4), .016, 4, 'dark') for e in (-.55, .55)]
        for v in (-.45, 0, .45): M_.beam((s*.25, y+v, MM-.35), (s*2.1, y+v, MM-.35), .025, .025, 'dark')
    M_.rod((0, 48.3, MM), (0, y+1.0, MM), .07, 10, 'grey'); [M_.beam((-.3, y+e, MM), (.3, y+e, MM), .08, .5, 'grey') for e in (-.6, .6)]


# ---- her quarterdeck -----------------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    Q = P('Quarterdeck'); out.append(Q); z, y = -119.2, 8.45; b = on(0, z)
    Q.lathe([(2.55, b-.3), (2.55, y-.35), (2.95, y-.12), (2.95, y-.02), (0, y-.02)], 0, 0, z, 'y', 52, 'grey'); Q.lathe([(2.62, b-.3), (2.62, b+.24), (2.55, b+.26)], 0, 0, z, 'y', 48, 'dark'); six_tub(Q, 0, y-.02, z, 2.95); [held(Q, T(0, 0, z) @ RY(a), lambda: Q.port(0, b+.75, 2.55, 'z+', .13)) for a in (1.0, 1.9, -1.0, -1.9)]
    # the tub ahead of it, joined to it by a low house, its barrage director in it under the hood
    h = [(1.3, -117.0), (1.3, -113.6)]; o = both(h); Q.prism(o, lambda x, z: on(x, z)-.06, y-.05, 'grey', bottom=False); footband(Q, o, on); Q.lathe([(1.35, b-.3), (1.35, 9.9), (1.42, 9.95), (1.42, 10.1), (0, 10.1)], 0, 0, -113.7, 'y', 40, 'grey'); Q.push(T(0, 0, -113.7)); Q.door(0, b+.15, 1.33, 'z+', .6, 1.5); Q.rungs(.8, b+.3, 9.8, 1.08, 'z+', .36, .33, .12); Q.pop(); domed(Q, 0, 10.1, -113.7, pi)
    for sg in (1, -1):
        for x, z, r, hh in ((13.2, -40.6, .34, .8), (11.6, -50.0, .36, .85), (9.8, -62.6, .4, .85), (12.4, -66.0, .36, .85), (7.4, -78.0, .4, .85), (9.4, -84.4, .36, .85), (5.0, -87.6, .36, .85), (4.0, -95.0, .34, .8), (5.4, -103.0, .3, .8), (3.8, -109.6, .3, .8)): mushroom(Q, sg*x, on(x, z), z, r*.85, hh)
        for x, z, a in ((8.3, -74.0, 0), (10.6, -78.6, 0), (6.4, -90.0, 0), (11.8, -45.6, sg*.7), (10.6, -58.0, sg*pi/2), (8.4, -95.4, 0)): ready_box(Q, sg*x, on(x, z), z, 1.2, .9, .55, a)
        for x, z in ((4.4, -83.4), (3.2, -90.2), (6.6, -69.6), (11.0, -72.0), (12.4, -56.0), (6.0, -106.4)): hatch(Q, sg*x, on(x, z), z, 1.0, 1.5)
        for k in range(3): z0, z1 = -78.4+.5*(k % 2), -64.8-.4*(k % 3); Q.tube([(sg*(5.75+.3*k), on(6, z)+.3+.12*(k % 2), z) for z in (z0, z1)], .1, 9, 'wood')
        for z in (-76.4, -71.6, -66.8): Q.box(1.2, .2, .2, sg*6.05, on(6, z)+.1, z, .03, 'grey')
        breakwater(Q, [(11.6, -49.4), (6.4, -50.4)], .85, sg) if False else None
        x, z = sg*(ME(-92)-.7), -92.0; v = on(7, z); Q.lathe([(.2, 0), (.2, .08), (.12, .3), (.11, .9), (0, .9)], x, v, z, 'y', 14, 'grey'); Q.tube([(x, v+.2, z), (x, v+2.6, z), (x+sg*.2, v+3.1, z), (x+sg*.9, v+3.3, z), (x+sg*1.4, v+3.2, z)], .085, 9, 'grey')
        hosereel(Q, sg*9.8, on(9.8, -80.6), -80.6, sg*pi/2, .34, .5); cable_drum(Q, sg*6.6, on(6.6, -101.6), -101.6, 0, .6, .9)
        x, z = sg*2.4, -103.4; Q.box(1.4, .9, 1.1, x, on(3, z)+.45, z, .06, 'grey'); [Q.cyl(.34, .3, x+e, on(3, z)+.8, z, 'x', 18, .02, 'grey') for e in (-.85, .85)]; [Q.cyl(.3, 1.0, sg*4.1, on(4, -118)+.42, -116.6-.72*i, 'x', 16, .03, 'grey') for i in range(3)]
    capstan(Q, 0, -107.6, .85); hatch(Q, 0, on(0, -87.4), -87.4, 1.3, 1.6); z = -97.8; b = on(0, z); Q.box(2.5, 2.1, 2.5, 0, b+1.0, z, .08, 'grey'); Q.door(0, b+.12, z-1.25, 'z-', .72, 1.6); [Q.port(s*1.25, b+1.4, z, X_(s), .15) for s in (1, -1)]; Q.tube([(.6, b+2.0, z+.5), (.6, b+4.7, z+.5)], .15, 12, 'grey'); Q.lathe([(.15, 0), (.3, .1), (.3, .4), (.18, .5), (0, .52)], .6, b+4.6, z+.5, 'y', 18, 'grey')
    a, b = -123.2, on(0, -123.2); Q.tube([(.0, b, a), (.0, b+8.2, a-.4)], .065, 8, 'grey'); [Q.rod((q*.6, b, a+.5), (0, b+3.0, a-.14), .03, 5, 'grey') for q in (1, -1)]; Q.lathe([(.1, 0), (.14, .08), (0, .16)], 0, b+8.2, a-.4, 'y', 12, 'grey')
    K_.gear(Q, [FR(z) for z in (-121.6, -110, -94, -74, -48)], [FR(z) for z in (-108.6, -97, -62)])
    for sg in (1, -1): rails(Q, [(sg*(ME(z)-.14), z) for z in zz_(-123.4, -4.0, 80)], lambda x, z: MD(x, z)-.01, closed=False, every=1.8, holes=[(sg*ME(-53), -53, 1.0)])
    rails(Q, [(3.6, -123.75), (-3.6, -123.75)], lambda x, z: MD(x, z)-.01, closed=False, every=1.6)


# ---- her rigging -------------------------------------------------------------------------------------------------------------------------
def rigging(out):
    w = P('Rigging'); out.append(w)
    def span(A, B, sag=.5, r=.012, n=10):
        A, B = Vector(A), Vector(B); w.tube([A+(B-A)*(i/n)-Vector((0, 4*sag*(i/n)*(1-i/n), 0)) for i in range(n+1)], r, 4, 'rail')
        for t in (.06, .94): c = A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.26), (.05, -.2), (.03, -.1), (.05, 0), (.03, .1), (.05, .2), (0, .26)], ax='y', seg=7, mat='dark'); w.pop()
    f, m = FM-.4, MM-.4
    for q in (1, -1):
        for a, b in ((4.4, 3.0), (2.4, 1.6)): span((q*a, 41.65, f-.1), (q*b, 45.25, m+.1), .5)
        span((q*2.4, 44.65, f-.1), (q*1.0, 45.25, m+.1), .5); span((q*5.4, 37.65, f-.1), (q*3.4, 38.45, m+.1), .8)
        for t in (.4, .55, .7, .85): w.rod((q*6.6*t, 37.5, f), (q*(3.6+2.0*(t-.4)), S3+1.0, 20.2), .008, 3, 'rail')
        for z0, y0 in FU:
            for e in (-1, 1): w.rod((q*2.0, 26.6, z0+e*1.2), (q*4.4, 14.6, z0+e*3.0), .012, 3, 'rail') if False else None
        w.rod((q*.3, 34.4, MM), (q*6.2, S3+.05, -20.2), .016, 4, 'rail'); w.rod((q*.3, 40.0, FM), (q*2.9, OB+.05, 10.2), .014, 4, 'rail')
    span((0, 43.4, MM-.3), (0, 21.2, -36.4), .8); span((0, 47.0, FM), (0, 47.6, MM+4.6), .5)
