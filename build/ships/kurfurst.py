"""Steel Currents: Naval Battles. KMS Grosser Kurfuerst, the H-41: the last of the German navy's battleship
studies that could have been built, and never was. Twelve 42 cm in four triples, eight 15 cm, twenty 12.8 cm
in ten twins, eight 5.5 cm twins, six 3.7 cm twins, four fourfold 2 cm and eight single.

*Measured* off the general arrangement of the H class as it was settled in 1939 (side and plan), set against
the navy's own sheet, "Schlachtschiff H", 1:500, and stretched to the H-41's 282 m: her decks and houses,
both funnels, her tower, her directors, lamps, boats and cranes, the places of her turrets and of her guns.
*Worked out*: her triple turrets (the design has twins; three to a turret is this game's own ship), the
12.8 cm where the design has 10.5 cm and its foremost 15 cm, the 5.5 cm, 3.7 cm and 2 cm where it has its
light guns, the fittings of her walls. Her Arados fly off the girder that
lies across her between Caesar and Dora, as the owner's pictures have it. Her upperworks are kurfurst_up.py's, traced off those pictures. Metres: z from her middle, y from
her waterline. Her big searchlights are the game's own (shared/lampSeats.js)."""
from common import *
from hullform import FT
from kurfurst_lines import L, STATIONS, STERN, M as FEET, F as FR
from parts import bilge_keel, rudder
from usn_cruiser import pole, yard_on
from usn_battleship import side, light_shield
from decks import Deck, lockers
from kriegsmarine import *
import random
import kriegsmarine as km
import bismarck as bk
import kurfurst_up as up
from bismarck import fit, footband, knees, platform, shield, wall_at, arc_in, capstan

CAM = .018; K_ = Deck(L, CAM); MD, ME = K_.MD, K_.ME
def on(x, z): return MD(x, z)
bk.on = on
D1, D2, D3, D4, D5 = 8.7, 10.9, 13.1, 15.3, 19.6                                      # superstructure deck, boat deck, long deck, her bridge, the roof over it
AB, MB_, TB = 25.1, 28.8, 32.5                                                         # up her tower: the admiral's bridge, the lookouts' platform, the foretop
CZ = -109.0; DRT = 11.1
BW = [(13.6, 82.8), (10.2, 84.8), (6.8, 86.8), (3.4, 88.7), (0, 90.6)]                      # her breakwater
FL, FL2, HR, AH = 19.8, 20.0, 12.0, 16.6                                                # the funnels' platforms, the hangars' roof, the after house's

# ---- her mountings ------------------------------------------------------------------------------------------
KINDS = km.KINDS
TT = [(68.4, 7.65), (48.9, 11.35), (-60.8, 11.5), (-80.9, 7.4)]
S15 = [(15.2, -.9, 0), (15.2, -30.2, pi)]; S15Y = 6.95
S12 = [(9.6, 20.6, 6.95, 0), (11.3, 8.9, up.L1+.3, 0), (11.8, -9.2, up.L1+.3, 0), (11.8, -21.1, up.L1+.3, pi), (8.1, -33.8, up.LA+.3, pi)]
S55 = [(8.4, 37.2, 8.75, .5), (8.6, 10.7, up.L2, pi/2), (5.6, -37.3, 16.2, pi/2)]
S37 = [(5.7, 16.5, up.L3, pi/2), (4.75, 13.5, 29.08, pi/2), (4.0, -7.9, 20.93, pi/2)]
S4 = [(3.4, -12.5, 20.85, 2.2), (3.8, -33.6, 20.65, 2.2)]
S2 = [(12.9, 54.0, None, .6), (4.9, 28.9, up.L2, .8), (13.0, -64.5, None, 2.2), (11.6, -87.6, None, 2.4)]
up.GUNS.update({'dp128': S12, 's15c28': S15, 'aa55': S55, 'aa37d': S37, 'aa20q': S4})
SEATS = [('t42c34a', 'Turret_1', 0, TT[0][1], TT[0][0], 0), ('t42c34', 'Turret_2', 0, TT[1][1], TT[1][0], 0), ('t42c34', 'Turret_3', 0, TT[2][1], TT[2][0], pi), ('t42c34', 'Turret_4', 0, TT[3][1], TT[3][0], pi)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, a) in enumerate(S15): SEATS.append(('s15c28', f'Six_{s}{i+1}', sg*x, S15Y, z, a))
    for i, (x, z, v, a) in enumerate(S12): SEATS.append(('dp128', f'Five_{s}{i+1}', sg*x, v, z, a))
    for i, (x, z, v, a) in enumerate(S55): SEATS.append(('aa55', f'Flak55_{s}{i+1}', sg*x, v+.05, z, sg*a))
    for i, (x, z, v, a) in enumerate(S37): SEATS.append(('aa37d', f'Flak37_{s}{i+1}', sg*x, v+.06, z, sg*a))
    for i, (x, z, v, a) in enumerate(S4): SEATS.append(('aa20q', f'Vierling_{s}{i+1}', sg*x, v+.06, z, sg*a))
    for i, (x, z, v, a) in enumerate(S2): SEATS.append(('aa20', f'Flak20_{s}{i+1}', sg*x, (on(x, z) if v is None else v)+.03, z, sg*a))
RT = 3.62                                                                             # a stand on a turret's roof
SEATS += [('aa55', 'Flak55_B', 0, TT[1][1]+RT, TT[1][0]-1.6, 0), ('aa55', 'Flak55_C', 0, TT[2][1]+RT, TT[2][0]+1.6, pi)]

SHEET = {'main': ['t42c34a', 't42c34'], 'sec': ['s15c28'], 'names': ['Anton', 'Bruno', 'Caesar', 'Dora'], 'on': {'Flak55_B': 'Bruno', 'Flak55_C': 'Caesar'}, 'aa': [
    ('dp128', '12.8 cm SK C/41', 128, 4.5, 6400, 'dp', (-.17, 1.31), ['Ten twin 12.8 cm turrets, five a side, where the design of 1939 has its 10.5 cm and its', 'foremost 15 cm.'], 'dp'),
    ('aa55', '5.5 cm Gerät 58 twin', 55, 1.2, 5500, 'aa55', (-.17, 1.57), ['Eight twin 5.5 cm: on Bruno\'s and Caesar\'s roofs, riding them round, and three a side.'], 'dp'),
    ('aa37d', '3.7 cm SK C/30', 37, .75, 3200, 'aa37', (-.157, 1.484), ['Six 3.7 cm twins, before her funnel and on both funnels\' platforms.']),
    ('aa20q', '2 cm Flakvierling 38', 20, .12, 2000, 'aa20q', (-.17, 1.57), ['Four fourfold 2 cm, between her 12.8 cm and on her hangars.']),
    ('aa20', '2 cm C/38', 20, .12, 1900, 'aa1', (-.192, 1.571), ['And eight single, on her bridge and along her deck.'])]}
VIEWS = {'plan': ((-1000, 14, 0), (0, 20, 0), 16.2), 'top': ((0, 430, 0), (0, 0, .01), 40), 'bow': ((110, 40, 236), (0, 9, 40), 31), 'quarter': ((-112, 46, -240), (0, 9, -38), 31), 'port': ((400, 22, 0), (0, 13, 0), 42), 'bridge': ((44, 36, 80), (0, 17, 22), 36), 'bridge2': ((-40, 44, 66), (0, 20, 20), 34),
         'mid': ((52, 34, 10), (0, 12, -12), 48), 'mid2': ((-50, 34, -52), (0, 12, -22), 44), 'after': ((38, 34, -92), (0, 13, -48), 38), 'side': ((74, 12, 2), (12, 8, -4), 46), 'towr': ((28, 40, 46), (0, 27, 16), 34), 'towr2': ((-28, 42, -12), (0, 26, 12), 38), 'under': ((52, -22, -182), (0, -7, -112), 30),
         'fcsl': ((28, 26, 146), (0, 8, 104), 40), 'bow2': ((28, 9, 186), (0, 5, 126), 34), 'stern': ((36, 18, -186), (0, 6, -120), 32), 'fun': ((30, 36, -34), (0, 18, -14), 44)}
LAMPS = []


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=48, camber=CAM, across=12, paint=lambda z: 'wood' if z < 124 else 'deck'); H.crease = 40; out.append(H)
    up.MD = on; up.LAMPS.clear(); LAMPS.clear(); underwater(out); her_sides(out); bow(out); barbettes_(out); up.deck_one(out); up.house(out); up.tower_(out); up.funnels(out); up.boats(out); up.cranes(out); up.after_house(out); up.mainmast(out); up.fore_stand(out)
    wells_(out); waist_(out); quarter(out); LAMPS.extend(up.LAMPS)
    return out, stand(out, SEATS, KINDS, crease_by={'t42c34': 28, 't42c34a': 28, 's15c28': 28, 'dp128': 28, 'aa55': 30})


# ---- below her waterline -------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); m = FEET
    K_.screws(K, [(6.6*m, FR(-82), 4.0*m, 6.4*m, FR(-107.0), 3.9*m, ((FR(-104.8), 3.4*m, 6.4*m),), 11.0)])
    Y = -7.2; K.tube([Vector((0, Y, -96)), Vector((0, Y, -119.8))], .3, 18, 'hull'); K.lathe([(1.0, 0), (.95, 3.0), (.8, 8.0), (.56, 13.4), (0, 13.4)], 0, Y, -103.6, '-z', 26, 'hull')
    # the deadwood her keel runs aft on, cut up under her middle shaft
    R = []
    for i in range(26):
        z = lerp(-62, -116.6, i/25); b = table([(-116.6, Y), (-112.2, -8.8), (-109.6, -11.05), (-62, -11.05)])(z); t = table([(-116.6, .1), (-112, .45), (-104, .8), (-80, 1.0), (-62, .8)])(z); h = L.y(L.foot(FR(z)))+.4; R.append([(t, b, z), (t*1.25, h, z), (-t*1.25, h, z), (-t, b, z)])
    K.loft(R, 'hull')
    for s in (1, -1):
        with K.at(T(s*3.7, -3.6, 0) @ RZ(s*-.08) @ T(0, 3.6, 0)): rudder(K, [(-7.1, -114.4), (-5.2, -114.0), (-3.0, -113.9)], [(-7.1, -118.0), (-5.2, -118.4), (-2.9, -118.4)], .7, x=0); K.lathe([(.42, -3.6), (.42, -1.8)], 0, 0, -115.2, 'y', 20, 'hull')
    rudder(K, [(-8.4, -121.4), (-6.0, -121.1), (-3.0, -121.0)], [(-8.4, -126.4), (-6.0, -126.9), (-2.7, -127.0)], .95, x=0); K.lathe([(.55, -3.4), (.55, -2.0)], 0, 0, -122.4, 'y', 22, 'hull')
    bilge_keel(K, L, -46, 32, y=lambda z: -9.9+.0009*abs(z+7)**1.75, d=.95)


# ---- on her side ---------------------------------------------------------------------------------------------------------
def sides(out):
    F = P('Hull_Fittings'); out.append(F); F.tube([(0, y, L.z(L.stem((y+DRT)/FT))+.02) for y in [lerp(1.1-DRT, 9.5, i/24) for i in range(25)]], .11, 8, 'hull'); zz = [lerp(-140.2, 140.0, i/150) for i in range(151)]
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.015), L.sheer(z)+.012, z) for z in zz], .06, 6, 'grey'); F.tube([(sg*(ME(z)-.34), MD(ME(z)-.34, z)+.05, z) for z in zz[3:-3]], 1, mat='grey', sq=(.06, .1))
        # the edges of her side armour: its head right along her citadel, the step before Anton, the thinner strake on to her bow
        for q in ([(z, 4.15) for z in [lerp(-96, 80, i/90) for i in range(91)]], [(z, 1.6) for z in [lerp(83.5, 122, i/26) for i in range(27)]], [(z, 2.3) for z in [lerp(-128, -96, i/16) for i in range(17)]]): F.tube([(sg*(L.half(z, v)+.03), v, z) for z, v in q], 1, mat='grey', sq=(.13, .12))
        for z, a, b in ((80, 1.6, 4.15), (-96, 2.3, 4.15)): F.tube([(sg*(L.half(z, v)+.03), v, z) for v in [lerp(a, b, i/6) for i in range(7)]], 1, mat='grey', sq=(.12, .13))
        for z0, z1, n, v in ((-134, -92, 28, 4.4), (86, 122, 25, 5.1), (92, 122, 18, 3.4), (-72, 78, 58, 5.15)): [side_port(F, L, sg, z, v+max(0, (L.sheer(z)-6.3)*.5), .165) for z in [lerp(z0, z1, i/(n-1)) for i in range(n)]]
        for z in (106, 40, 6, -40, -102):
            v = .8
            while v < L.sheer(z)-.3: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.11), v, z-.2), (sg*(x+.11), v, z+.2), (sg*(x-.02), v, z+.2)], .017, 4, 'rail'); v += .36
        for z0, z1 in ((-106, -118), (62, 50)): q = [(sg*(L.half(z, 3.3)+.24), 3.3, z) for z in [lerp(z0, z1, i/6) for i in range(7)]]; F.tube(q, .13, 10, 'wood'); [F.cube(.42, .12, .16, a-sg*.13, b-.17, c, 'grey') for a, b, c in q[::3]]
        for z in range(-112, 112, 14): F.tube([(sg*(L.half(z, 4.6)-.05), 4.6, z), (sg*(L.half(z, 4.6)+.1), 4.5, z), (sg*(L.half(z, 3.0)+.1), 3.0, z)], .05, 6, 'grey')
        z0, z1 = -49.0, -57.0; z = -53; x, v = sg*(ME(z)+.5), 5.0; F.stairs((x, v-.05, z0), (x, v+.03, z1), .85); [F.beam((sg*(ME(e)-.3), v-.18, e), (x+sg*.44, v-.14, e), .09, .11, 'grey') for e in (z0-.5, z, z1+.5)]
        # her anchors, drawn up into the notches cut in the deck's edge
        z = 122.6; v = L.sheer(z)-1.5; x = L.half(z, v); a = math.atan2(L.half(z-.6, v)-L.half(z+.6, v), 1.2); b = math.atan2(L.half(z, v+.5)-L.half(z, v-.8), 1.3)
        with F.at(T(sg*(x+.14), v, z) @ RY(sg*(pi/2-a)) @ RX(b)):
            F.lathe([(.72, -.24), (.84, -.1), (.84, .04), (.66, .13), (.58, .02), (.58, -.2)], 0, .1, 0, 'z', 26, 'grey'); F.lathe([(.58, .0), (0, .0)], 0, .1, 0, 'z', 20, 'black'); F.beam((0, .1, .1), (0, -1.7, .18), .28, .26, 'dark'); F.box(1.8, .4, .34, 0, -1.76, .2, .06, 'dark')
            for q in (-1, 1): F.side([(.06, -1.7), (.4, -1.7), (.35, -.85), (.23, -.5), (.09, -.85)], .28, q*.7, mat='dark')


# ---- her forecastle ---------------------------------------------------------------------------------------------------------
def forecastle(out):
    F = P('Forecastle'); out.append(F); X, Z = 3.1, 98.0
    for sg in (1, -1):
        h, w = (sg*3.6, 122.0), (sg*X, Z+1.6); n = 36; F.cable([(lerp(h[0], w[0], i/n), on(3.2, lerp(h[1], w[1], i/n))+.15, lerp(h[1], w[1], i/n)) for i in range(n+1)]+[(sg*(X-.4), on(2.7, Z-1.7)+.3, Z-1.7), (sg*2.2, on(2, Z-3.0)+.2, Z-3.4)], .11)
        F.cable([(lerp(sg*(ME(122.6)-.25), h[0], i/4), on(4, 122)+.17, 122.5-.1*i) for i in range(5)], .11); F.lathe([(.7, 0), (.7, .18), (.5, .33), (.32, .33), (.32, .02), (0, .02)], sg*2.2, on(2, Z-3.8), Z-3.8, 'y', 24, 'grey'); capstan(F, sg*X, Z, 1.15)
        for z in (119.6, 114.6, 108.4): xx = lerp(h[0], w[0], (h[1]-z)/(h[1]-w[1])); F.box(.56, .36, 1.1, xx, on(3.3, z)+.2, z, .04, 'grey'); F.beam((xx, on(3.3, z)+.34, z), (xx, on(3.3, z)+.74, z-.44), .09, .09, 'dark')
        for z, x in ((111.4, 1.3), (94.6, 6.4)): F.lathe([(.14, 0), (.11, .8), (0, .82)], sg*x, on(x, z), z, 'y', 12, 'grey'); F.handwheel(.3, sg*x, on(x, z)+.92, z, ax='y', mat='dark', knob=False)
        for z, x, r, hh in ((130.4, 1.6, .3, .9), (126.4, 3.0, .3, .9), (106.4, 6.0, .45, 1.1), (100.4, 7.4, .5, 1.15), (93.6, 9.0, .4, 1.0), (80.4, 9.4, .5, 1.15), (76.4, 11.6, .4, 1.0), (62.4, 11.8, .5, 1.15), (58.6, 13.8, .4, 1.0), (88.0, 5.0, .42, 1.05), (117.0, 1.2, .3, .85), (45.4, 12.6, .45, 1.1)): mushroom(F, sg*x, on(x, z), z, r*.72, hh*.66)
        for x, z in ((5.6, 91.4), (9.6, 72.6), (11.0, 49.6)): hatch(F, sg*x, on(x, z), z, 1.1, 1.5)
        paravane_(F, sg*10.6, on(10.6, 66.6)+.62, 66.6, 0.0); F.locker(sg*8.6, on(8.6, 83.0), 82.4, 1.7, 1.0, .62, sg*pi/2, 'grey'); cable_drum(F, sg*11.8, on(11.8, 70.0), 70.4, 0.0, .72, 1.1)
        x, z = sg*(ME(114.0)-.7), 114.0; v = on(6, z); F.lathe([(.2, 0), (.2, .08), (.12, .3), (.11, .9), (0, .9)], x, v, z, 'y', 14, 'grey'); F.tube([(x, v+.2, z), (x, v+2.5, z), (x+sg*.2, v+3.0, z), (x+sg*.85, v+3.2, z), (x+sg*1.45, v+3.1, z)], .085, 9, 'grey')
    # her breakwater, the tall wedge of plate the design draws before Anton, its knees behind it
    q = BW+[(-a, b) for a, b in BW[:-1][::-1]]; top = lambda a, b: on(a, b)+1.6-.03*abs(a); F.wall(q, lambda a, b: on(a, b)-.05, top, .06); F.tube([(a, top(a, b), b) for a, b in q], .06, 6, 'grey')
    for (a, b), (c, d) in zip(q, q[1:]):
        for t in (.1, .3, .5, .7, .9): x, z = lerp(a, c, t), lerp(b, d, t); F.push(T(x, on(x, z), z-.05)); F.side([(0, 0), (0, 1.15), (-.12, 1.15), (-1.05, .06), (-1.05, 0)], .05, 0, mat='grey'); F.pop()
    for x, z, w, l in ((0, 104.4, 1.6, 1.9), (0, 100.6, 1.6, 1.9), (0, 84.4, 1.1, 1.6)):
        b = on(0, z)+.02; F.loft([[(-w*.5, b, z-l*.5), (w*.5, b, z-l*.5), (w*.5, b+.6, z-l*.5), (-w*.5, b+.6, z-l*.5)], [(-w*.5, b, z+l*.3), (w*.5, b, z+l*.3), (w*.5, b+.48, z+l*.3), (-w*.5, b+.48, z+l*.3)], [(-.06, b, z+l*.9), (.06, b, z+l*.9), (.06, b+.08, z+l*.9), (-.06, b+.08, z+l*.9)]], 'grey')
    F.lathe([(.55, -.44), (.63, -.28), (.63, .28), (.55, .44), (.4, .34), (.4, -.34), (.55, -.44)], 0, on(0, 139.0)+.44, 139.4, 'z', 24, 'grey'); a, b = 137.8, on(0, 137.8); F.tube([(0, b, a), (0, b+5.4, a+.2)], .055, 8, 'grey'); [F.rod((q*.45, b, a-.9), (0, b+2.3, a+.08), .025, 5, 'grey') for q in (-1, 1)]; F.lathe([(.08, 0), (.08, .08), (0, .12)], 0, b+5.4, a+.2, 'y', 10, 'grey')
    K_.lines(F, FR(50), FR(138.4), 1.8); K_.gear(F, [FR(z) for z in (133, 118, 103, 84, 60)], [FR(z) for z in (128, 108, 78, 56)])


# ---- the rings under her turrets, the 5.5 cm's stands on two of their roofs ---------------------------------------------------------
def barbettes(out):
    A = P('Barbettes'); out.append(A); r = 6.35
    for i, (z, y1) in enumerate(TT):
        K_.barbette(A, FR(z), y1-.3, r, r+.05); fd = 1 if z > 0 else -1; dk = lambda x, zz: on(x, zz)
        with A.at(T(0, 0, z) @ RY(0 if fd > 0 else pi)):
            if i in (1, 2):
                for s in (1, -1):
                    for a in (.3, .62, .94): trunk(A, r, 7.0, 10.7, s*a)
                    for a in (.12, 1.2): A.push(RY(s*a)); A.port(0, 8.2, r, 'z+', .17); A.pop()
                    A.push(RY(s*1.4)); A.rungs(0, 7.2, 10.9, r, 'z+', .42, .33, .11); A.pop()
                A.ring(r+.04, .03, 0, 9.2, 0, 'y', 72, 4, 'grey')
        A.lathe([(r+.12, on(6, z)-.3), (r+.12, on(6, z)+.3), (r+.07, on(6, z)+.3)], 0, 0, z, 'y', 72, 'dark')
        [ready_box(A, s*4.8, on(4.8, z+fd*8.0), z+fd*8.0, 1.3, .8, .6, 0) for s in (1, -1)]


# ---- her superstructure deck and the walls under it ------------------------------------------------------------------------------
A3 = arc_in(S15[1][0], S15[1][1], 4.4, 200, 350, 14); A2 = arc_in(S15[0][0], S15[0][1], 4.4, 190, 340, 14); A1 = arc_in(S12[0][0], S12[0][1], 4.0, 192, 328, 12)
D1O = [(13.7, -39.3), (13.7, -35.4)]+A3+[(15.5, -24.9), (15.5, -6.2)]+A2+[(14.2, 4.4), (14.2, 15.4), (10.9, 17.4)]+A1+[(7.9, 27.4), (7.9, 35.2), (8.6, 37.2), (8.6, 41.6), (7.3, 43.6), (7.3, 48.4)]
H1O = [(x-.14, z) for x, z in D1O]


def deck_one(out):
    A = P('Superstructure_Deck'); out.append(A); H = mirror(H1O); A.prism(H, lambda x, z: on(x, z)-.06, D1-.06, 'grey', bottom=False, top=False); A.tube([(x*1.002, on(x, z)+.05, z) for x, z in H], .05, 5, 'dark', closed=True); footband(A, H, on); deck_plate(A, mirror(D1O), D1, .1, 'wood')
    w = lambda z0, z1: next(i for i in range(len(H1O)-1) if abs(H1O[i][1]-z0) < .2 and abs(H1O[i+1][1]-z1) < .2); a, b, c, d = w(-24.9, -6.2), w(4.4, 15.4), w(27.4, 35.2), w(43.6, 48.4)
    fit(A, H1O, on, D1-.1, [(0, .3, 's'), (0, .7, 's'), (a, .05, 's'), (a, .12, 'g'), (a, .18, 'g'), (a, .27, 'd'), (a, .36, 's'), (a, .44, 'l'), (a, .53, 's'), (a, .6, 'b'), (a, .68, 'd'), (a, .77, 'g'), (a, .83, 'g'), (a, .93, 's'), (b, .08, 's'), (b, .2, 'd'), (b, .34, 's'), (b, .46, 'g'), (b, .55, 'g'), (b, .68, 's'), (b, .8, 'b'), (b, .92, 's'), (c, .14, 's'), (c, .32, 'd'), (c, .52, 'g'), (c, .66, 's'), (c, .86, 's'), (d, .5, 's')])
    for sg in (1, -1):
        for x, z, v, _ in S12[1:4]: A.lathe([(2.45, -.04), (2.45, .22), (2.3, .3), (0, .3)], sg*x, D1, z, 'y', 48, 'grey'); A.bolts(32, 2.38, sg*x, D1+.22, z, r=.026)
        for z in (-20.4, -11.4, 6.6, 13.4): x = 15.36 if z < 0 else 13.36; bracket(A, (sg*x, z), (sg*(x+.01), z), D1-.1, .01, .01) if False else None
        x, z = sg*S55[0][0], S55[0][1]; A.lathe([(1.3, -.02), (1.3, .05), (0, .05)], x, D1, z, 'y', 36, 'grey'); x, z = sg*S4[0][0], S4[0][1]; A.lathe([(1.1, -.02), (1.1, .06), (0, .06)], x, D1, z, 'y', 32, 'grey'); shield(A, side([(11.7, z-1.55), (15.35, z-1.55), (15.35, z+1.55), (11.7, z+1.55)], sg), D1-.02, D1+1.05, every=1.1)
        A.stairs((sg*14.1, on(14, -38.2), -41.6), (sg*14.1, D1, -39.2), .72) if False else None
        for (x, z0, z1) in ((14.9, 11.6, 14.0), (8.45, 32.4, 30.0)): A.stairs((sg*x, on(x, z0), z0), (sg*x, D1, z1), .72); s_ = 1 if z1 > z0 else -1; x0 = 14.15 if x > 10 else 7.85; o = side([(x0, z1-.05*s_), (x+.42, z1-.05*s_), (x+.42, z1+1.1*s_), (x0, z1+1.1*s_)], sg); deck_plate(A, o, D1-.003, .09); lines_on(A, [(sg*(x+.36), z1), (sg*(x+.36), z1+1.04*s_), (sg*(x0+.2), z1+1.04*s_)], D1, every=1.0)
        for x, z, r, hh in ((9.4, -5.0, .4, 1.0), (9.0, -16.0, .4, 1.0), (11.4, 5.4, .4, 1.0), (12.6, 7.4, .3, .85), (7.2, 34.0, .3, .85), (7.4, 45.4, .36, .95), (12.6, -36.6, .4, 1.0), (14.6, -6.6-.8, .3, .85)): mushroom(A, sg*x, D1, z, r*.8, hh)
        for x, z, a in ((8.2, -14.0, 0), (8.2, -18.6, 0), (14.8, -13.4, sg*pi/2), (14.8, -18.8, sg*pi/2), (7.3, 7.4, 0), (7.4, 15.6, 0), (4.4, 42.4, 0), (8.0, 36.6, sg*pi/2)): ready_box(A, sg*x, D1, z, 1.1, .9, .52, a)
        for x, z, yw in ((8.0, -6.4, 2.2), (8.2, -25.3, .5), (7.4, 5.6, 1.6), (12.4, -38.4, .4)): cowl(A, sg*x, D1, z, sg*yw, .3, 1.6)
        for x, z in ((8.0, -17.2),): hosereel(A, sg*x, D1, z, sg*pi/2, .36, .56) if x > 8 else None
    holes = [(s*x, z, r) for s in (1, -1) for x, z, r in ((14.1, 14.6, 1.5), (7.9, 29.4, 1.5), (13.3, -16.05, 2.6), (13.7, -39.3, 1.6))]+[(0, TT[1][0], 6.7), (0, -39.3, 13.9)]
    rails(A, [(x-.12*(1 if x > 0 else -1), z) for x, z in mirror(D1O)], D1, holes=holes, every=1.8)


# ---- her bridge: the great block from her fore funnel to Bruno -----------------------------------------------------------------------
BL = [(6.4, 3.4), (6.4, 26.6), (7.5, 27.8), (7.5, 33.0), (5.6, 35.6), (0, 36.4)]
BU = [(6.4, 3.4), (6.4, 16.6), (7.6, 17.8), (7.6, 33.0), (5.65, 35.8), (0, 36.6)]
BT = [(6.3, 15.4), (6.4, 16.6), (7.6, 17.8), (7.6, 33.0), (5.65, 35.8), (0, 36.6)]


def bridge(out):
    B = P('Bridge'); out.append(B); B.crease = 24
    B.prism(mirror(BL), D1-.01, D2-.0, 'grey', bottom=False, top=False); B.prism(mirror(BU), D2-.02, D3-.06, 'grey', top=False); B.prism(mirror(BT), D3-.07, D4-.06, 'grey', bottom=False, top=False); B.tube([(x*1.003, D1+.05, z) for x, z in mirror(BL)], .045, 5, 'dark', closed=True); footband(B, mirror(BL), D1)
    B.tube([(x*1.003, D2, z) for x, z in mirror(BU)], .035, 4, 'grey', closed=True); B.tube([(x*1.003, D3, z) for x, z in mirror(BT)], .035, 4, 'grey', closed=True)
    fit(B, BL, D1, D2-.1, [(0, .05, 'd'), (0, .14, 's'), (0, .22, 'g'), (0, .28, 'g'), (0, .38, 's'), (0, .47, 'r'), (0, .56, 's'), (0, .64, 'd'), (0, .73, 's'), (0, .82, 'g'), (0, .92, 's'), (2, .15, 's'), (2, .4, 'd'), (2, .62, 's'), (2, .82, 's'), (3, .3, 's'), (3, .7, 's'), (4, .2, 's'), (4, .5, 'd'), (4, .8, 's')])
    fit(B, BU, D2-.15, D3-.1, [(0, .1, 's'), (0, .24, 's'), (0, .4, 'G'), (0, .6, 's'), (0, .76, 's'), (0, .9, 'g'), (2, .05, 's'), (2, .14, 's'), (2, .24, 'g'), (2, .3, 'g'), (2, .42, 's'), (2, .52, 's'), (2, .62, 's'), (2, .74, 'g'), (2, .86, 's'), (2, .95, 's'), (3, .3, 's'), (3, .7, 's'), (4, .15, 's'), (4, .4, 's'), (4, .65, 's')])
    fit(B, BT, D3-.15, D4-.15, [(2, .06, 's'), (2, .16, 's'), (2, .26, 's'), (2, .38, 'g'), (2, .44, 'g'), (2, .56, 's'), (2, .66, 's'), (2, .76, 's'), (2, .88, 's'), (3, .2, 's'), (3, .5, 's'), (3, .8, 's'), (4, .1, 's'), (4, .3, 's'), (4, .5, 's'), (4, .7, 's')]); [B.port(s*x, D3+1.0, 15.4, 'z-', .16) for s in (1, -1) for x in (1.6, 4.6)]
    # the long deck abaft her bridge, before her funnel
    o = [(6.55, 3.2), (6.55, 15.45)]; deck_plate(B, mirror(o), D3, .11)
    for sg in (1, -1):
        lines_on(B, [(sg*6.45, 15.3), (sg*6.45, 3.3), (sg*3.4, 3.3)], D3, every=1.6); x, z = sg*S37[0][0], S37[0][1]; B.lathe([(.95, -.02), (.95, .06), (0, .06)], x, D3, z, 'y', 32, 'grey'); ready_box(B, sg*2.4, D3, 7.6, 1.0, .8, .45, sg*pi/2); B.locker(sg*5.7, D3, 11.2, 1.3, .85, .5, sg*pi/2, 'grey'); mushroom(B, sg*3.4, D3, 5.2, .3, .85); cowl(B, sg*5.6, D3, 4.6, sg*2.4, .3, 1.6)
        B.stairs((sg*5.4, D3, 12.4), (sg*5.4, D4-.02, 15.2), .7); hosereel(B, sg*3.9, D3, 14.9, pi, .34, .5)
    # her bridge deck: open, screened right round, round bays for the 5.5 cm thrown out over the 12.8 cm
    by = arc_in(S55[1][0], S55[1][1], 2.65, 200, 340, 16); by = [(S55[1][0]+2.65*math.sin(t), S55[1][1]-2.65*math.cos(t)) for t in [lerp(.05, pi-.05, i/16) for i in range(17)]]
    R = [(6.6, 15.3), (7.85, 17.6)]+by+[(7.85, 25.4), (7.85, 33.1), (5.8, 36.05), (0, 36.85)]; deck_plate(B, mirror(R), D4, .11); f = R[1:]; f = f+[(-a, b) for a, b in f[:-1][::-1]]; shield(B, f, D4-.14, D4+1.25, every=1.25); q = [(a, b) for a, b in f if b > 28]; windscreen(B, q, D4+1.25, .18, .3)
    for sg in (1, -1):
        for t in [lerp(.35, pi-.35, i/6) for i in range(7)]: a, b = S55[1][0]+2.6*math.sin(t), S55[1][1]-2.6*math.cos(t); bracket(B, (sg*7.6, b), (sg*a, b), D4-.12, 1.5, .06) if a > 8.2 else None
        B.lathe([(1.3, -.02), (1.3, .05), (0, .05)], sg*S55[1][0], D4, S55[1][1], 'y', 36, 'grey'); ready_box(B, sg*6.6, D4, 19.0, 1.0, .85, .48, sg*pi/2); ready_box(B, sg*7.0, D4, 25.8, 1.0, .85, .48, 0); B.lathe([(.55, -.02), (.55, .03), (0, .03)], sg*S2[1][0], D4, S2[1][1], 'y', 28, 'grey')
        # the wing of her bridge, a gangway run out to her side on pierced webs, that folds in along her wall
        z0, z1 = 26.6, 28.1; o_ = side([(7.7, z0), (13.6, z0), (13.9, z0+.3), (13.9, z1-.3), (13.6, z1), (7.7, z1)], sg); v = D4-.02; deck_plate(B, o_, v, .1); shield(B, side([(7.95, z0+.06), (13.55, z0+.06), (13.83, z0+.33), (13.83, z1-.33), (13.55, z1-.06), (7.95, z1-.06)], sg), v-.1, v+1.15, every=1.1)
        for z in (z0+.2, z1-.2):
            c = [(7.6, v-.1), (13.7, v-.1), (13.7, v-.26), (12.2, v-.4), (10.6, v-.76), (9.2, v-1.4), (8.4, v-2.0), (7.6, v-2.2)]; q = [(sg*a, b) for a, b in c]; hs = [[(sg*a+k*math.cos(t), b+k*math.sin(t)) for t in [2*pi*i/12 for i in range(12)]] for a, b, k in ((8.1, v-1.6, .2), (8.4, v-.85, .28), (9.5, v-.6, .24), (10.6, v-.44, .16))]
            B.push(T(0, 0, z)); B.plate(q if sg > 0 else q[::-1], .05, holes=[h if sg > 0 else h[::-1] for h in hs], c=0, mat='grey'); B.pop()
        for a, b in ((8.6, 1.5), (9.9, .9), (11.2, .56), (12.6, .34)): B.beam((sg*a, v-.16, z0+.2), (sg*a, v-.16, z1-.2), .07, .12, 'grey')
        target_post(B, sg*13.1, v, 27.35, sg*pi/2); pelorus(B, sg*11.4, v, 27.35); duckboard(B, sg*12.2, v, 27.35, 1.6, .8); B.push(T(sg*13.92, v+.5, 27.35) @ RY(sg*pi/2)); B.box(.5, .4, .24, 0, 0, .1, .03, 'dark'); B.cube(.3, .26, .02, 0, 0, .23, 'glass'); B.pop()
        for x, z, a in ((7.1, 29.0, 1.2), (6.7, 33.0, .8), (3.2, 35.8, .4)): target_post(B, sg*x, D4, z, sg*a)
        lookout(B, sg*5.7, D4, 34.4, sg*.7); lookout(B, sg*1.7, D4, 35.9, sg*.2); voicepipes(B, sg*2.4, D4, 36.0, pi-sg*.3, 3); stand_box(B, sg*4.6, D4, 35.4, pi-sg*.6, 0); stand_box(B, sg*.8, D4, 36.3, pi, 1); duckboard(B, sg*6.4, D4, 27.4, .9, 1.4); duckboard(B, sg*2.2, D4, 35.0, 2.2, .7); B.locker(sg*7.2, D4, 32.0, 1.1, .8, .45, sg*pi/2, 'grey'); speaker(B, sg*6.6, D4+1.2, 34.5, sg*.7)
    pelorus(B, 0, D4, 35.6); B.rungs(0, D1+.4, D4-.3, 36.62, 'z+', .42, .33, .12)


# ---- on her bridge deck: the wheelhouse, her conning tower, the forward director ----------------------------------------------------------------
WH = [(4.7, 17.0), (4.9, 17.3), (4.9, 30.2), (3.9, 32.4), (2.0, 33.6), (0, 33.9)]
CT = [(2.4, 21.4), (3.3, 22.4), (3.6, 25.6), (3.2, 28.6), (1.8, 30.6), (0, 31.0)]


def bridge_top(out):
    B = P('Wheelhouse'); out.append(B); B.crease = 24; o = mirror(WH); B.prism(o, D4-.01, D5-.06, 'grey', bottom=False, top=False); B.tube([(x*1.004, D4+.05, z) for x, z in o], .045, 5, 'dark', closed=True); footband(B, o, D4); [B.tube([(x*1.004, v, z) for x, z in o], .026, 4, 'grey', closed=True) for v in (D4+2.35,)]
    fit(B, WH, D4, D4+2.3, [(1, .06, 's'), (1, .14, 'd'), (1, .24, 's'), (1, .33, 'g'), (1, .39, 'g'), (1, .5, 'd'), (1, .6, 's'), (1, .7, 's'), (1, .8, 'b'), (1, .9, 's')]); fit(B, WH, D4+1.9, D5-.15, [(1, .1, 's'), (1, .22, 's'), (1, .34, 'G'), (1, .48, 's'), (1, .6, 's'), (1, .72, 's')])
    for i, n in ((1, 0), (2, 3), (3, 3), (4, 3)):                                                          # her wheelhouse's windows, hooded, right round its fore part
        for k in range(n):
            for sg in (1, -1):
                t = (k+.5)/n
                with B.at(wall_at(B, D4+1.55, WH, i, t, sg)): B.box(.62, .82, .05, 0, 0, .01, .02, 'grey'); B.cube(.47, .65, .03, 0, 0, .03, 'glass'); B.cube(.72, .04, .2, 0, .46, .1, 'grey'); B.cube(.47, .03, .03, 0, 0, .05, 'grey') if k % 2 else B.lathe([(.16, .046), (.14, .062), (0, .062)], 0, .04, 0, 'z', 16, 'glass')
    for i, ts in ((1, (.8, .88, .96)), (2, (.25, .75)), (3, (.25, .75)), (4, (.3, .75))):                       # the slits of the armoured gallery over them
        for t in ts:
            for sg in (1, -1):
                with B.at(wall_at(B, D5-1.15, WH, i, t, sg)): B.box(.72, .22, .15, 0, 0, .02, .03, 'grey'); B.cube(.56, .1, .03, 0, 0, .095, 'black'); B.cube(.8, .05, .2, 0, .16, .06, 'grey')
    deck_plate(B, [(x*.985, z) for x, z in o], D4+2.55, .08)                           # the deck between her wheelhouse and the gallery
    r5 = [(4.9, 16.8), (5.5, 17.3), (5.5, 30.3), (4.35, 32.9), (2.2, 34.2), (0, 34.55)]; deck_plate(B, mirror(r5), D5, .11); f = r5[1:]+[(-a, b) for a, b in r5[1:-1][::-1]]; shield(B, f, D5-.12, D5+1.15, every=1.2); windscreen(B, [(a, b) for a, b in f if b > 28], D5+1.15, .17, .28); knees(B, [(4.9, 17.6), (4.9, 30.0)], D5-.11, .58, 1.9, .5)
    r = lambda k, v: [(x*k, v, 26.0+(z-26.0)*k) for x, z in mirror(CT)]; B.loft([r(1, D5), r(.985, D5+1.1), r(.88, D5+1.28), r(.5, D5+1.34)], 'grey'); B.tube(r(.99, D5+1.08), .04, 5, 'grey', closed=True); B.tube(r(1.005, D5+.06), .05, 5, 'dark', closed=True)
    for i, ts in ((1, (.25, .75)), (2, (.3, .75)), (3, (.3, .75))):
        for t in ts:
            for sg in (1, -1):
                with B.at(wall_at(B, D5+.75, CT, i, t, sg)): B.box(.6, .2, .14, 0, 0, .02, .03, 'grey'); B.cube(.46, .09, .03, 0, 0, .09, 'black'); B.cube(.7, .05, .18, 0, .15, .06, 'grey')
    for x, z in ((1.0, 29.6), (-1.0, 29.6)): B.lathe([(.32, -.12), (.32, .04), (.22, .08), (.18, .4), (.25, .46), (.25, .7), (.18, .78), (0, .8)], x, D5+1.3, z, 'y', 18, 'grey'); B.cube(.28, .14, .04, x, D5+1.88, z+.24, 'glass')
    B.lathe([(1.85, 0), (1.7, .12), (1.7, .6), (0, .6)], 0, D5+1.2, 25.4, 'y', 44, 'grey'); cupola(B, 0, D5+1.5, 25.4, 5.25, True)
    for sg in (1, -1):
        for x, z, a in ((4.7, 19.4, 1.8), (4.7, 28.8, 1.0), (3.0, 32.4, .5)): target_post(B, sg*x, D5, z, sg*a)
        voicepipes(B, sg*1.4, D5, 33.6, pi-sg*.3, 3); lookout(B, sg*1.9+sg*2.1, D5, 31.2, sg*.7); stand_box(B, sg*2.4, D5, 33.2, pi-sg*.6, 0); duckboard(B, sg*1.3, D5, 32.6, 1.8, .7); mushroom(B, sg*4.2, D5, 21.4, .26, .7); B.rungs(sg*4.9, D4+.3, D5-.1, 18.2, 'x+' if sg > 0 else 'x-', .42, .33, .12); flagbag(B, sg*4.5, D5, 23.6+.8, 1.3) if False else None
        signal12(B, sg*4.9, D5, 18.4, sg*pi/2, 1.25)


# ---- her tower ---------------------------------------------------------------------------------------------------------------------
TS = [(2.9, 10.2), (3.3, 10.8), (3.3, 16.6), (2.5, 18.4), (1.1, 19.1), (0, 19.2)]; TA = [(.05, 10.2)]+TS
PA = [(2.3, 8.0), (4.6, 8.0), (5.7, 8.8), (5.7, 15.4), (4.5, 16.4), (3.2, 16.8)]
AHO = [(3.35, 16.2), (4.0, 16.6), (4.0, 18.2), (2.9, 20.1), (0, 20.7)]
PM = [(3.3, 11.2), (4.9, 11.8), (5.2, 12.8), (5.2, 15.8), (4.4, 17.4), (3.0, 18.8), (1.6, 19.9), (0, 20.2)]
PT = [(3.9, 9.4), (4.7, 10.0), (4.9, 12.0), (4.8, 15.4), (4.0, 17.4), (2.7, 19.0), (1.4, 20.2), (0, 20.7)]


def tower_(out):
    B = P('Tower'); out.append(B); B.crease = 24; X = lambda s: 'x+' if s > 0 else 'x-'; rng = random.Random(41); L_ = lambda v, k=1.0: [(x*k, v, 14.2+(z-14.2)*k) for x, z in mirror(TS)]
    B.loft([L_(D3), L_(D5), L_(AB), L_(MB_, .985), L_(TB, .96)], 'grey'); [B.tube(L_(v, 1.002 if v < 26 else .985), .024, 4, 'grey', closed=True) for v in (17.4, 19.6, 21.6, 23.4, 27.0, 30.6)]; B.tube(L_(D3+.05, 1.01), .05, 5, 'dark', closed=True)
    fit(B, TA, D3, D4+.2, [(0, .5, 'd'), (2, .15, 's'), (2, .4, 'd'), (2, .7, 's')]); fit(B, TA, D4+2.2, AB-3.8, [(0, .4, 's'), (2, .14, 's'), (2, .34, 'g'), (2, .56, 's'), (2, .8, 'r'), (3, .5, 's')]); fit(B, TA, AB-3.6, AB-.5, [(0, .55, 's'), (2, .2, 's'), (2, .5, 's'), (3, .5, 's'), (4, .5, 'p')])
    fit(B, TA, MB_-.1, TB-.4, [(0, .4, 's'), (2, .2, 's'), (2, .5, 'd'), (2, .8, 's'), (3, .5, 's')])
    # the admiral's bridge: the windowed house at her front, the long gallery aft of it at either side
    P_ = PA+[(-x, z) for x, z in PA[::-1]]; deck_plate(B, P_, AB, .11)
    for sg in (1, -1):
        s = side(PA[1:], sg); shield(B, s, AB-.35, AB+1.2, every=1.0); windscreen(B, side([(5.7, 11.4), (5.7, 15.4), (4.5, 16.4)], sg), AB+1.2, .16, .26); lines_on(B, [(sg*4.5, 8.1), (sg*2.2, 8.1)], AB, every=1.1)
        for z in (9.4, 11.4, 13.4, 15.2): bracket(B, (sg*(3.2 if z > 10 else 2.6), max(z, 10.4)), (sg*5.5, z), AB-.12, 1.4, .06)
        for z0, z1 in ((11.6, 9.4), (13.8, 13.6)): B.tube([(sg*5.4, D4, z0), (sg*5.3, AB-.2, z1)], .1, 9, 'grey') if False else B.tube([(sg*3.25, D5+1.6, z0), (sg*5.2, AB-.2, z1)], .09, 9, 'grey')
        B.lathe([(.3, 0), (.3, .06), (.16, .12), (.14, .95), (.3, 1.0), (.3, 1.1), (0, 1.1)], sg*4.6, AB, 12.0, 'y', 20, 'grey'); B.push(T(sg*4.6, AB+1.36, 12.0) @ RY(sg*pi/2)); B.box(.5, .42, .5, 0, 0, 0, .05, 'grey'); B.lathe([(0, -1.5), (.19, -1.5), (.19, -1.3), (.15, -1.26), (.15, 1.26), (.19, 1.3), (.19, 1.5), (0, 1.5)], ax='x', seg=16, mat='grey'); B.pop()
        for x, z, a in ((5.0, 14.8, 1.1), (5.0, 9.6, 2.2), (3.3, 8.6, 2.8)): target_post(B, sg*x, AB, z, sg*a)
        voicepipes(B, sg*5.4, AB, 13.8, sg*-pi/2, 3); signal12(B, sg*4.2, AB, 9.2, sg*2.0, 1.25); duckboard(B, sg*4.7, AB, 13.8, 1.0, 1.6); lookout(B, sg*4.1, AB, 15.8, sg*.7); phone(B, sg*3.32, AB+1.4, 14.8, sg*pi/2); speaker(B, sg*3.5, AB+1.9, 12.6, sg*pi/2); B.locker(sg*3.7, AB, 10.6, 1.0, .8, .45, sg*pi/2, 'grey')
        B.push(wall_at(B, AB+.12, TS, 1, .35, sg)); B.door(0, 0, 0, 'z+', .66, 1.6); B.pop()
    W0_, W1 = AB-.8, AB+2.5; B.prism(mirror(AHO), W0_, W1, 'grey', top=False); deck_plate(B, mirror([(3.4, 16.0), (4.15, 16.4), (4.15, 18.3), (3.0, 20.3), (0, 20.9)]), W1+.05, .1); [B.tube([(x*1.003, v, z+.01) for x, z in mirror(AHO)], .03, 5, 'grey', closed=True) for v in (W0_, AB+.95)]
    B.loft([[(x*k, v, 18.0+(z-18.0)*k) for x, z in mirror(AHO)] for v, k in ((W0_-1.5, .62), (W0_, .99))], 'grey')
    for i, n in ((1, 2), (2, 3), (3, 4)):
        for k in range(n):
            for sg in (1, -1):
                t = (k+.5)/n if i != 3 else 1-(k+.5)/n*.97; m = wall_at(B, AB+1.58, AHO, i, t, sg)
                with B.at(m): B.box(.6, .8, .05, 0, 0, .01, .02, 'grey'); B.cube(.45, .63, .03, 0, 0, .03, 'glass'); B.cube(.68, .04, .16, 0, .44, .08, 'grey'); B.cube(.45, .03, .03, 0, .0, .05, 'grey') if k % 2 else B.lathe([(.16, .046), (.14, .062), (0, .062)], 0, .04, 0, 'z', 16, 'glass')
    for sg in (1, -1): lines_on(B, [(sg*4.05, 16.6), (sg*4.05, 18.2), (sg*2.9, 20.15), (sg*.3, 20.8)], W1+.05, h=.8, wires=2, every=1.0); mushroom(B, sg*3.5, W1+.05, 17.2, .2, .5)
    # the lookouts' platform, two small ranging posts on it; the foretop over it, screened right round
    platform(B, PM, MB_, 1.15, 15.0); platform(B, PT, TB, 1.25, 14.0)
    for sg in (1, -1):
        for z in (12.6, 14.4, 16.2): bracket(B, (sg*3.2, z), (sg*5.0, z), MB_-.12, 1.2, .06); bracket(B, (sg*3.15, z-.6), (sg*4.6, z-.6), TB-.12, 1.1, .06)
        bracket(B, (sg*1.6, 10.3), (sg*1.6, 9.6), TB-.12, .7, .06); bracket(B, (sg*1.1, 19.0), (sg*1.1, 20.3), TB-.12, 1.0, .06); bracket(B, (sg*1.2, 19.0), (sg*1.2, 19.9), MB_-.12, 1.0, .06)
        x, z = sg*4.25, 14.4; B.lathe([(.55, 0), (.55, .08), (.4, .14), (.36, .7), (.55, .8), (.55, 1.3), (.42, 1.42), (0, 1.46)], x, MB_, z, 'y', 24, 'grey'); [B.lathe([(.17, 0), (.17, .7), (.21, .74), (.21, .98), (0, 1.0)], x, MB_+1.05, z+q*.42, 'z' if q > 0 else '-z', 14, 'grey') for q in (-1, 1)]
        target_post(B, sg*3.6, MB_, 17.4, sg*.8); target_post(B, sg*1.3, MB_, 19.4, sg*.3); target_post(B, sg*4.1, TB, 15.6, sg*1.0); target_post(B, sg*1.9, TB, 18.8, sg*.3); lookout(B, sg*4.2, TB, 10.8, sg*2.2); voicepipes(B, sg*2.6, TB, 18.5, pi-sg*.7, 2); phone(B, sg*4.75, TB+.6, 12.4, sg*-pi/2); ready_box(B, sg*3.9, TB, 12.6, .7, .6, .36, sg*pi/2)
        for v, z, x0, x1 in ((TB-.4, 11.6, 4.6, 10.4), (AB+.7, 10.6, 5.7, 8.6)):                            # her signal yards
            B.tube([(sg*x0, v, z), (sg*lerp(x0, x1, .5), v+.02, z), (sg*x1, v+.06, z)], .07, 8, 'grey'); B.rod((sg*lerp(x0, x1, .72), v, z), (sg*(x0-.05), v-.8, z), .035, 6, 'grey'); B.rod((sg*lerp(x0, x1, .8), v, z), (sg*(x0-.05), v+.1, z+1.0), .03, 5, 'grey'); [B.box(.05, .12, .05, sg*lerp(x0, x1, k), v-.12, z, .01, 'dark') for k in (.45, .6, .75, .9)]
    T1 = TB+1.35; g = [(1.8, 11.4), (2.5, 12.2), (2.5, 16.0), (1.6, 17.4), (0, 17.6)]; ring = lambda k, v: [(x*k, v, 14.2+(z-14.2)*k) for x, z in mirror(g)]; B.loft([ring(1, TB), ring(1, T1-.25), ring(.92, T1), ring(.6, T1+.05)], 'grey'); B.tube(ring(1.004, T1-.25), .03, 5, 'grey', closed=True); footband(B, mirror(g), TB)
    for i, t in ((1, .25), (1, .7), (2, .5), (3, .4)):
        for sg in (1, -1):
            with B.at(wall_at(B, TB+.95, g, i, t, sg)): B.box(.42, .2, .12, 0, 0, .03, .02, 'grey'); B.cube(.33, .09, .02, 0, 0, .1, 'black')
    zc = 14.0; B.lathe([(1.85, 0), (1.7, .1), (1.7, .45), (0, .45)], 0, T1, zc, 'y', 44, 'grey'); cupola(B, 0, T1+.4, zc, 5.25, True)
    y = T1+.4+2.5; o = [(1.35, zc-1.35), (1.35, zc+.85), (.95, zc+1.25)]; B.prism(mirror(o), y, y+2.7, 'smooth', bottom=False); deck_plate(B, mirror([(a*1.04, b) for a, b in o]), y+2.76, .08); [B.tube([(a*1.004, v, b) for a, b in mirror(o)], .026, 5, 'grey', closed=True) for v in (y+.15, y+1.15, y+2.6)]; mattress(B, 0, y+1.45, zc+1.75, 3.6, 1.9)
    for q in (-1, 1): B.rungs(q*1.35, y+.2, y+2.7, zc-.6, X(q), .4, .3, .12); jbox(B, q*1.35, y+1.4, zc+.3, q*pi/2, .24, .32, .5, 2); lines_on(B, [(q*1.25, zc+.75), (q*1.25, zc-1.25), (q*.1, zc-1.25)], y+2.76, h=.75, wires=2, every=.9); [B.beam((q*.9, y+v, zc+1.2), (q*.9, y+v, zc+1.72), .07, .09, 'grey') for v in (.8, 2.1)]
    # the ball directors on their flared posts, either side of her on the bridge deck
    for sg in (1, -1):
        x, z = sg*6.55, 17.9; B.lathe([(1.15, D3), (1.15, 17.6), (1.4, 18.4), (1.8, 19.0), (1.8, 19.2), (0, 19.2)], x, 0, z, 'y', 40, 'grey'); sphere(B, x, 19.18, z, 1.85, 0, 1.3, 1.1); B.push(T(x, 0, z) @ RY(sg*pi/2)); B.rungs(0, D4+.3, 17.6, 1.15, 'z+', .4, .33, .13); B.pop(); tower_gear(B, x, z, 1.15, D4+.2, 17.6, (sg*.4, sg*2.6), rng)
    # the pole raked aft from her tower's back, her wireless on it
    pole(B, (0, 26.0, 9.6), (0, 44.6, 4.8), table([(26.0, .22), (36, .16), (44.6, .06)]), 14); [B.tube([(q*1.4, 31.6, 10.3), (0, 32.0, lerp(9.6, 4.8, 6/18.6))], .06, 7, 'grey') for q in (-1, 1)]; yard_on(B, 39.0, lerp(9.6, 4.8, 13/18.6)-.1, 2.6, .06)


# ---- her two funnels --------------------------------------------------------------------------------------------------------------------
F1, F2 = (-1.7, 6.4, 3.3), (-27.9, 6.1, 3.1)


def funnel(A, FZ, FHL, FHW, base, cap, top, FL_, plat, lamps, sfx, ups=(-.52, 0, .52), lx=6.7):
    """One of her funnels: the casing, the cap whose lip climbs forward, the platform with its lamps' round bays."""
    n = 60; OV = [(FHW*math.copysign(abs(math.cos(t))**.9, math.cos(t)), FHL*math.copysign(abs(math.sin(t))**.94, math.sin(t))) for t in [2*pi*(i+.5)/n for i in range(n)]]; ring = lambda k, v, tilt=0.0: [(x*k, v+tilt*(q/FHL), FZ+q*(1+(k-1)*FHW/FHL)) for x, q in OV]; tl = .75; fx = lambda z: FHW*math.sqrt(max(.02, 1-((z-FZ)/FHL)**2))
    A.loft([ring(1.1, base), ring(1.05, base+.8), ring(1.0, base+1.3), ring(1.0, 18.0), ring(1.0, cap)], 'grey', caps=False)
    A.loft([ring(1.0, cap-.4), ring(1.035, cap-.3), ring(1.035, cap+.2), ring(1.02, top-tl, tl), ring(1.0, top-tl+.11, tl), ring(.965, top-tl+.11, tl), ring(.945, top-tl-.15, tl), ring(.94, cap+.2, .2)], 'black', caps=False); inn = ring(.945, cap+.3, .2); A.add(inn, [tuple(range(n))], 'black'); A.tube(ring(1.035, (cap+top)/2, tl*.5), .03, 5, 'dark', closed=True)
    for k in range(0, n, 2):
        x, q = OV[k]; W = math.atan2(OV[(k-1) % n][1]-OV[(k+1) % n][1], -(OV[(k-1) % n][0]-OV[(k+1) % n][0]))+pi; W = W if x*math.sin(W)+q*math.cos(W) > 0 else W+pi
        with A.at(T(x, cap-.9, FZ+q) @ RY(W)): A.lathe([(.19, 0), (.19, .06), (.14, .06), (.14, .02), (0, .02)], ax='z', seg=12, mat='grey'); A.lathe([(.14, .03), (0, .03)], ax='z', seg=12, mat='black')
    for q in (-.7, -.35, 0, .35, .7): v = top-tl-.2+tl*q; k = math.sqrt(1-q*q); A.beam((-FHW*.93*k, v, FZ+q*FHL), (FHW*.93*k, v, FZ+q*FHL), .06, .2, 'dark')
    for x in (-1.5, 0, 1.5): k = .9*math.sqrt(1-(x/FHW)**2); A.beam((x, top-tl-.2-tl*k, FZ-FHL*k), (x, top-tl-.2+tl*k, FZ+FHL*k), .06, .2, 'dark')
    # the uptakes inside her cap, as the design's plan draws them
    for q in ups:
        for x in (-1.25, 1.25): A.lathe([(.86, cap+.35), (.86, top-tl+.5*q-.75), (.78, top-tl+.5*q-.7), (.76, cap+.5), (0, cap+.5)], x, 0, FZ+q*FHL, 'y', 24, 'dark')
    for v in [lerp(base+2.6, cap-1.6, i/5) for i in range(6)]: A.tube(ring(1.004, v), .028, 5, 'grey', closed=True)
    m = plat+[(-x, z) for x, z in plat[::-1] if abs(x) > 1e-6]; deck_plate(A, m, FL_, .12, 'dark'); shield(A, m, FL_-.12, FL_+.95, closed=True, every=1.2)
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'
        for z in lamps:
            LAMPS.append((sg*lx, FL_+.02, z, sg)); [bracket(A, (sg*(fx(z+e)-.1), z+e), (sg*7.9, z+e), FL_-.12, 2.2, .05) for e in (-1.1, 1.1)]
        for z, r, tp in ((FZ-FHL*.5, .13, top-.5), (FZ-FHL*.38, .1, top-.8), (FZ+FHL*.45, .12, top+.4)): A.tube([(sg*(fx(z)+.02+r), base+1.4, z), (sg*(fx(z)+.02+r), cap-1.2, z), (sg*(fx(z)+.3+r), cap-.4, z), (sg*(fx(z)+.28+r), tp, z)], r, 9, 'grey'); [A.cube(.18, .07, r*2+.14, sg*(fx(z)+r*.5), v, z, 'grey') for v in (base+2.4, base+4.6, base+6.8)]
        A.rungs(sg*(FHW-.02), base+.6, FL_-.2, FZ+.3, X, .42, .33, .14); A.rungs(sg*(FHW-.02), FL_+.3, cap-1.2, FZ+.3, X, .42, .33, .14)
        for z in (FZ-1.8, FZ+2.0): grille(A, sg*(fx(z)+.005), base+2.6, z, sg*(pi/2), 1.5, 1.0, lid=False)
        jbox(A, sg*fx(FZ+2.6), FL_+1.1, FZ+2.6, sg*1.4, .28, .4, .5, 2); valve(A, sg*fx(FZ-1.4), base+3.0, FZ-1.0, sg*1.6, .15, 1.6, .85)
        for z, x in ((FZ+FHL*.62, 2.2),): A.lathe([(.1, 0), (.1, .25), (.18, .35), (.18, .9), (.12, 1.05), (0, 1.07)], sg*(x+.9), FL_+1.0, z+1.5, 'y', 16, 'brass'); A.box(.5, .06, .5, sg*(x+.9), FL_+.98, z+1.5, .01, 'grey'); A.beam((sg*(x-.4), FL_+.96, z+.4), (sg*(x+.9), FL_+.96, z+1.5), .08, .08, 'grey')
    A.rungs(0, base+1.0, FL_-1.6, FZ-FHL, 'z-', .42, .33, .12); [A.tube([(q*.7, base+1.0, FZ-FHL*.985-.1), (q*.7, cap-.2, FZ-FHL*.985-.12)], .12, 9, 'grey') for q in (-1, 1)]
    for k in range(0, n, 5):
        x, q = OV[k]; W = math.atan2(x/FHW**2, q/FHL**2)
        with A.at(T(x*1.001, 0, FZ+q*1.001) @ RY(W)): A.cube(.09, cap-base-3.4, .02, 0, (cap+base)/2-.4, 0, 'grey') if k % 10 == 0 else [A.lathe([(.014, 0), (0, .016)], 0, v, 0, 'z', 4, 'grey') for v in [base+2+.44*i for i in range(int((cap-base-3.6)/.44))]]


def bay(z, x0, x1=8.1, r=1.35): return [(x0, z-r-.1), (x1-.5, z-r), (x1, z-r+.5), (x1, z+r-.5), (x1-.5, z+r), (x0, z+r+.1)]


def funnels(out):
    A = P('Funnel_Fore'); out.append(A); h = [(3.6, -10.6), (5.2, -9.6), (5.2, 3.38)]; A.prism(mirror(h), D1-.01, D2+.5, 'grey', bottom=False, top=False); deck_plate(A, mirror([(3.7, -10.8), (5.35, -9.7), (5.35, 3.4)]), D2+.55, .1); footband(A, mirror(h), D1)
    fit(A, h, D1, D2+.3, [(1, .06, 's'), (1, .15, 'g'), (1, .23, 'g'), (1, .34, 'd'), (1, .46, 's'), (1, .56, 'G'), (1, .7, 's'), (1, .8, 'd'), (1, .92, 's')]); [lines_on(A, [(s*5.25, 3.2), (s*5.25, -9.6), (s*3.7, -10.7), (s*.2, -10.7)], D2+.55, every=1.7) for s in (1, -1)]
    pl = [(0, -12.0), (3.6, -12.0), (4.9, -11.0), (4.9, -8.6), (3.9, -7.0)]+bay(-4.8, 4.2)+bay(2.1, 4.2)+[(3.2, 4.6), (1.4, 5.3), (0, 5.4)]; funnel(A, *F1, D2+.5, 25.3, 28.3, FL, pl, (-4.8, 2.1), 1)
    for sg in (1, -1):
        A.lathe([(.95, -.02), (.95, .06), (0, .06)], sg*S37[1][0], FL, S37[1][1], 'y', 32, 'grey'); [A.tube([(sg*x, D2+.55, -10.2), (sg*x, FL-.15, -10.4)], .16, 12, 'grey') for x in (3.2,)]; A.rod((sg*3.2, D2+1.0, -10.2), (sg*.4, FL-.4, -8.0), .06, 6, 'grey'); bracket(A, (sg*1.2, -7.9), (sg*1.6, -11.6), FL-.12, 2.4, .06); ready_box(A, sg*1.3, FL, -9.4, .9, .75, .42, 0)
        for x, z in ((4.7, -7.4), (4.7, 1.2)): cowl(A, sg*x, D2+.55, z, sg*1.2, .3, 1.6)
    A = P('Funnel_After'); out.append(A); pl = [(0, -39.0), (4.2, -39.0), (5.1, -38.0), (5.1, -36.0), (4.4, -34.8), (3.6, -33.0), (3.6, -29.0)]+bay(-24.6, 3.6)+[(2.9, -21.9), (1.3, -21.0), (0, -20.9)]; funnel(A, *F2, D2+.1, 23.5, 26.5, FL2, pl, (-24.6,), 2)
    # the trunk abaft it that carries the platform and her mainmast's heel
    t = [(2.0, -38.4), (2.6, -37.8), (2.6, -34.2)]; A.prism(mirror(t), D2-.01, FL2-.1, 'grey', bottom=False, top=False); footband(A, mirror(t), D2); [A.tube([(x*1.004, v, z) for x, z in mirror(t)], .026, 4, 'grey', closed=True) for v in (13.2, 15.4, 17.6)]; fit(A, t, D2, D2+2.2, [(1, .3, 'd'), (1, .75, 's')]); fit(A, t, D2+4.4, D2+6.6, [(1, .3, 's'), (1, .7, 's'), (0, .5, 'p')])
    for sg in (1, -1): A.lathe([(.95, -.02), (.95, .06), (0, .06)], sg*S37[2][0], FL2, S37[2][1], 'y', 32, 'grey'); [bracket(A, (sg*2.6, z), (sg*4.9, z), FL2-.12, 1.7, .06) for z in (-37.6, -35.6)]; A.rungs(sg*2.6, D2+.3, FL2-.2, -36.4, 'x+' if sg > 0 else 'x-', .42, .33, .12); ready_box(A, sg*1.5, FL2, -38.4, .9, .75, .42, pi)


# ---- the boat deck between her funnels, the after ball directors ----------------------------------------------------------------------------------
BD = [(10.5, -39.2), (10.5, -27.6), (7.7, -25.6), (7.7, -13.0), (7.0, -11.6), (0, -11.6)]


def boats(out):
    A = P('Boat_Deck'); out.append(A); o = mirror(BD); w = [(x-.25 if x else 0, z+(.0)) for x, z in BD]; A.prism(mirror(w), D1-.01, D2-.08, 'grey', bottom=False, top=False); deck_plate(A, o, D2, .11); footband(A, mirror(w), D1); A.tube([(x*1.002, D1+.05, z) for x, z in mirror(w)], .045, 5, 'dark', closed=True)
    fit(A, w, D1, D2-.15, [(0, .1, 's'), (0, .3, 'd'), (0, .5, 's'), (0, .7, 'g'), (0, .86, 's'), (2, .06, 's'), (2, .16, 'g'), (2, .24, 'g'), (2, .36, 'd'), (2, .5, 's'), (2, .6, 'b'), (2, .7, 's'), (2, .82, 'd'), (2, .94, 's')]); rails(A, [(x*.985, z) for x, z in o], D2, holes=[(0, -39.2, 10.7)], every=1.8)
    def boat(x, z, l, b, v=.5): seabee(A, x, D2+v, z, l, b, 1.35); cradle(A, x, D2+v-.5, z, l, .55); [A.beam((x-b*.45, D2+v-.52, z+e), (x+b*.45, D2+v-.52, z+e), .16, .16, 'grey') or [A.beam((x+q*b*.42, D2, z+e), (x+q*b*.42, D2+v-.5, z+e), .12, .12, 'grey') for q in (-1, 1)] for e in (-l*.26, l*.26)] if v > .7 else None
    boat(0, -16.4, 8.0, 2.1, 1.7); [boat(sg*2.9, -16.6, 9.2, 2.5) for sg in (1, -1)]
    for sg in (1, -1):
        A.whaleboat(sg*6.25, D2+.95, -17.4, 8.4, 2.1, 1.0, yaw=0, cover=sg < 0, gripes=(-2.4, 2.4)); [A.side([(-17.4+e-.1, D2), (-17.4+e+.1, D2), (-17.4+e+.08, D2+1.1), (-17.4+e-.08, D2+1.1)], 1.6, sg*6.25, mat='grey') for e in (-2.3, 2.3)]
        # her launches in pairs along the deck's edge, under the lee of the house; the ball director abreast the after funnel
        F_ = P('Launches') if sg > 0 else F_; out.append(F_) if sg > 0 else None
        for z in (-20.6, -10.4): x = 17.2; v = on(x, z); F_.whaleboat(sg*x, v+.85, z, 8.8, 2.2, 1.05, yaw=0, cover=z > -15, gripes=(-2.6, 2.6)); [F_.side([(z+e-.1, v), (z+e+.1, v), (z+e+.08, v+1.0), (z+e-.08, v+1.0)], 1.7, sg*x, mat='grey') for e in (-2.5, 2.5)]
        x, z = sg*8.7, -30.6; A.lathe([(1.15, D2), (1.15, 13.0), (1.4, 13.8), (1.8, 14.4), (1.8, 14.6), (0, 14.6)], x, 0, z, 'y', 40, 'grey') if False else None; z = -28.6; A.lathe([(1.15, D2), (1.15, 13.0), (1.4, 13.8), (1.8, 14.4), (1.8, 14.6), (0, 14.6)], x, 0, z, 'y', 40, 'grey'); sphere(A, x, 14.58, z, 1.85, pi, 1.3, 1.1); A.push(T(x, 0, z) @ RY(sg*pi/2)); A.rungs(0, D2+.3, 13.0, 1.15, 'z+', .4, .33, .13); A.pop()
        A.lathe([(2.45, -.04), (2.45, .22), (2.3, .3), (0, .3)], sg*S12[4][0], D2, S12[4][1], 'y', 48, 'grey'); A.bolts(32, 2.38, sg*S12[4][0], D2+.22, S12[4][1], r=.026); ready_box(A, sg*4.4, D2, -30.4, 1.1, .85, .5, sg*pi/2); mushroom(A, sg*4.6, D2, -22.0, .3, .85); mushroom(A, sg*7.0, D2, -23.4, .26, .7); cowl(A, sg*4.7, D2, -25.4, sg*1.4, .3, 1.6); None


def cranes_(out):
    # a pair on the boat deck, their jibs laid aft over her boats
    for sg, nm in ((1, 'Crane_P'), (-1, 'Crane_S')): C = P(nm); out.append(C); C.push(T(sg*6.0, 0, -11.4) @ RY(pi+sg*math.atan2(.9, 9.6))); crane(C, 0, D2+.35, 0, 9.4, 7.8, sg); C.lathe([(1.12, D2-2.2), (1.12, D2+.0), (1.0, D2+.06), (1.0, D2+.35)], 0, 0, 0, 'y', 36, 'grey'); C.pop()


# ---- her hangars, either side of the after house -------------------------------------------------------------------------------------------------------
HG = [(0, -50.4), (3.4, -50.95), (6.2, -52.4), (8.2, -54.4), (8.7, -55.4), (14.2, -55.4), (14.2, -39.4), (0, -39.4)]


def hangars(out):
    A = P('Hangars'); out.append(A); A.crease = 24; o = HG[1:-1]; H = mirror(o); A.prism(H, lambda x, z: on(x, z)-.06, HR-.08, 'grey', bottom=False, top=False); A.tube([(x*1.002, on(x, z)+.05, z) for x, z in H], .045, 5, 'dark', closed=True); footband(A, H, on); deck_plate(A, mirror([(x*1.006, z-(.1 if z < -45 else 0)) for x, z in o]), HR, .1)
    a = o.index((14.2, -55.4)); lo = lambda x, z: on(x, z)
    fit(A, o, lo, 8.6, [(a, .08, 's'), (a, .2, 'd'), (a, .34, 's'), (a, .46, 'g'), (a, .54, 'g'), (a, .68, 's'), (a, .8, 'd'), (a, .92, 's'), (0, .5, 's'), (1, .4, 's')]); fit(A, o, 8.9, HR-.2, [(a, .1, 's'), (a, .24, 'G'), (a, .4, 's'), (a, .55, 'G'), (a, .7, 's'), (a, .86, 's')]); [A.tube([(x*1.002, v, z) for x, z in H], .028, 4, 'grey', closed=True) for v in (8.75, 10.4)]
    for sg in (1, -1):
        # the shutter, in leaves, its rails and hood
        x = sg*11.45; b = on(11.4, -55.5); A.cube(4.7, 4.4, .1, x, b+2.25, -55.42, 'grey'); [A.cube(4.6, .05, .06, x, b+.3+.36*i, -55.49, 'grey') for i in range(12)]; [A.beam((x+e*2.45, b, -55.5), (x+e*2.45, b+4.7, -55.5), .18, .18, 'grey') for e in (-1, 1)]; A.beam((x-2.6, b+4.72, -55.55), (x+2.6, b+4.72, -55.55), .22, .3, 'grey')
        A.stairs((sg*13.0, D1, -36.9), (sg*13.0, HR, -39.6+.1), .7) if False else A.rungs(sg*12.6, D1+.2, HR-.1, -39.4, 'z+', .42, .33, .12)
        lines_on(A, [(sg*13.1, z) if i else (sg*13.1, -39.6) for i, z in ()], HR) if False else None
        lines_on(A, [(sg*14.1, -39.6), (sg*14.1, -55.3), (sg*8.75, -55.3), (sg*8.2, -54.3), (sg*6.2, -52.3), (sg*3.4, -50.85), (sg*.3, -50.4)], HR, every=1.7); x, z = sg*S55[2][0], S55[2][1]; A.lathe([(1.3, -.02), (1.3, .05), (0, .05)], x, HR, z, 'y', 36, 'grey'); x, z = sg*S4[1][0], S4[1][1]; A.lathe([(1.1, -.02), (1.1, .06), (0, .06)], x, HR, z, 'y', 32, 'grey')
        for x, z, r, hh in ((12.8, -42.0, .4, 1.0), (12.8, -46.4, .36, .95), (5.4, -48.8, .3, .85), (7.6, -51.2, .3, .85), (13.2, -53.6, .36, .95)): mushroom(A, sg*x, HR, z, r*.8, hh)
        for x, z, a_ in ((10.6, -44.0, sg*pi/2), (10.8, -47.8, 0), (5.2, -41.0, 0), (12.9, -50.8, sg*pi/2)): ready_box(A, sg*x, HR, z, 1.1, .9, .52, a_)
        cowl(A, sg*10.4, HR, -40.8, sg*1.4, .3, 1.6); hatch(A, sg*9.6, HR, -53.4, 1.0, 1.4); hosereel(A, sg*13.6, HR, -48.6, sg*-pi/2, .34, .5); A.box(1.6, .3, 3.2, sg*11.4, HR+.12, -44.4+.0, .05, 'grey') if False else None


def after_house(out):
    A = P('After_House'); out.append(A); A.crease = 24; a = [(2.0, -50.2), (3.9, -49.0), (4.2, -48.4), (4.2, -39.6)]; A.prism(mirror(a), HR-.01, AH-.08, 'grey', bottom=False, top=False); A.tube([(x*1.003, HR+.05, z) for x, z in mirror(a)], .045, 5, 'dark', closed=True); footband(A, mirror(a), HR); A.tube([(x*1.003, 14.3, z) for x, z in mirror(a)], .028, 4, 'grey', closed=True)
    fit(A, a, HR, 14.2, [(0, .5, 's'), (2, .1, 's'), (2, .24, 'd'), (2, .4, 's'), (2, .52, 'g'), (2, .62, 'g'), (2, .78, 's'), (2, .92, 's')]); fit(A, a, 14.2, AH-.2, [(0, .5, 's'), (2, .12, 's'), (2, .32, 's'), (2, .54, 'G'), (2, .8, 's')])
    d = [(2.3, -51.0), (4.4, -49.8), (5.0, -48.8), (5.0, -39.4)]; deck_plate(A, mirror(d), AH, .11); knees(A, [(4.2, -48.0), (4.2, -39.8)], AH-.11, .75, 1.8, .6); q = [(4.95, -42.6), (4.95, -48.8), (4.36, -49.75), (2.28, -50.95)]; s = q+[(-x, z) for x, z in q[::-1]]; shield(A, s, AH-.11, AH+1.1, every=1.15); [lines_on(A, [(sg*4.9, -42.4), (sg*4.9, -39.5), (sg*.2, -39.5)], AH, every=1.5) for sg in (1, -1)]
    c = [(1.6, -49.2), (2.8, -48.2), (3.1, -46.0), (3.1, -44.0), (2.2, -42.8), (0, -42.6)]; r_ = lambda v, k: [(x*k, v, -45.8+(z+45.8)*k) for x, z in mirror(c)]; A.loft([r_(AH, 1), r_(AH+.7, .985), r_(AH+.95, .84), r_(AH+1.0, .5)], 'grey'); A.tube(r_(AH+.7, .99), .04, 5, 'grey', closed=True); A.tube(r_(AH+.08, 1.01), .05, 5, 'dark', closed=True)
    A.lathe([(1.85, 0), (1.7, .1), (1.7, .4), (0, .4)], 0, AH+.95, -45.5, 'y', 44, 'grey'); cupola(A, 0, AH+1.3, -45.5, 5.25, True, -1)
    for sg in (1, -1):
        target_post(A, sg*4.0, AH, -48.6, sg*2.2); target_post(A, sg*1.6, AH, -50.4, sg*2.9); lookout(A, sg*4.3, AH, -43.8, sg*pi/2); voicepipes(A, sg*3.4, AH, -49.8, sg*.7, 3); ready_box(A, sg*4.3, AH, -41.0, .9, .75, .42, sg*pi/2); stand_box(A, sg*4.7, AH, -47.2, sg*-pi/2, 0); mushroom(A, sg*2.4, AH, -40.8, .3, .85); A.rungs(sg*4.2, HR+.3, AH-.1, -42.0, 'x+' if sg > 0 else 'x-', .42, .33, .12); speaker(A, sg*3.9, AH+1.1, -49.9, sg*2.6)


# ---- her mainmast -----------------------------------------------------------------------------------------------------
ZM = -35.0


def mainmast(out):
    N = P('Mainmast'); out.append(N); pole(N, (0, FL2-1.0, ZM), (0, 39.6, ZM), table([(19, .46), (30, .4), (39.6, .3)]), 22); N.lathe([(.8, 0), (.8, .1), (.55, .2), (.5, .5), (0, .5)], 0, FL2, ZM, 'y', 28, 'grey')
    for q in (-1, 1): N.tube([(q*1.9, FL2, -37.6), (q*.24, 33.0, ZM-.2)], .17, 12, 'grey'); N.lathe([(.36, 0), (.36, .08), (.24, .16), (.22, .4)], q*1.9, FL2, -37.6, 'y', 18, 'grey')
    # the crow's nest, her topmast, the gaff and yards the design gives her
    o = [(0, -37.2), (1.3, -37.0), (1.9, -36.0), (1.9, -34.0), (1.2, -33.3), (0, -33.1)]; m = o+[(-x, z) for x, z in o[1:-1][::-1]]; deck_plate(N, m, 28.2, .1, 'dark'); shield(N, m, 28.1, 29.4, closed=True, every=1.0); N.loft([[(x*k, v, ZM+(z-ZM)*k) for x, z in m] for v, k in ((27.2, .3), (28.1, .97))], 'grey'); target_post(N, .9, 28.2, -36.2, 2.6)
    pole(N, (0, 38.4, ZM-.44), (0, 55.0, ZM-.44), table([(38.4, .26), (48, .17), (55.0, .05)]), 14); [N.cube(.34, .14, .7, 0, v, ZM-.2, 'grey') for v in (38.7, 39.4)]; yard_on(N, 40.2, ZM+.2, 6.0, .09); yard_on(N, 50.6, ZM-.3, 2.0, .05)
    N.tube([(0, 34.4, ZM-.4), (0, 41.6, ZM-9.6)], .1, 9, 'grey'); N.rod((0, 40.0, ZM-.4), (0, 41.6, ZM-9.5), .03, 5, 'rail'); N.rod((0, 40.0, ZM-.4), (0, 38.0, ZM-4.8), .03, 5, 'rail'); [N.lathe([(.42, -.06), (.5, -.05), (.5, .05), (.42, .06)], 0, v, ZM, 'y', 22, 'grey') for v in (24.0, 32.6, 36.4, 39.5)]; N.rungs(0, FL2+.6, 38.4, ZM+.4, 'z+', .4, .34, .14)
    tower_gear(N, 0, ZM, .44, FL2+.6, 27.0, (pi-.5, pi+.5), random.Random(5))


# ---- the 15 cm and foremost 12.8 cm guns' rings, the light guns on her upper deck ----------------------------------------------------------------------
def wells(out):
    A = P('Gun_Rings'); out.append(A)
    for sg in (1, -1):
        for x, z, r in [(a, b, 2.05) for a, b, _ in S15]+[(S12[0][0], S12[0][1], 2.15)]: A.lathe([(r, on(x, z)-.1), (r, S15Y-.3), (r+.13, S15Y-.18), (r+.13, S15Y-.1), (0, S15Y-.1)], sg*x, 0, z, 'y', 48, 'grey'); A.tube([(sg*x+(r+.02)*math.sin(t), on(x+sg*r*math.sin(t), z)+.03, z+(r+.02)*math.cos(t)) for t in [2*pi*k/44 for k in range(44)]], .045, 5, 'grey', closed=True)
        for x, z, v, a in S2:
            if v is None: A.lathe([(.55, -.08), (.55, .03), (0, .03)], sg*x, on(x, z), z, 'y', 28, 'grey'); ready_box(A, sg*(x-1.6), on(x, z), z, .9, .75, .42, sg*pi/2); light_shield(A, side([(x-.7, z-1.25), (x+.7, z-1.25), (x+1.25, z-.6), (x+1.25, z+.6), (x+.7, z+1.25)], sg), on, 1.0)


def waist(out):
    F = P('Lifelines'); out.append(F)
    for a, b in ((50, 6), (-6, -25), (-36, -62)): K_.lines(F, FR(a), FR(b), 1.8)
    K_.gear(F, [FR(z) for z in (36.0, 14.0, -26, -50)], [FR(z) for z in (44.6, 26.4, 8.4, -40.6)])
    for sg in (1, -1):
        for x, z, r, hh in ((12.8, 40.6, .45, 1.05), (14.6, 30.6, .4, 1.0), (16.0, 7.4, .4, 1.0), (15.6, -44.4, .45, 1.1), (15.4, -52.4, .4, 1.0)): mushroom(F, sg*x, on(x, z), z, r*.72, hh*.66)
        for x, z in ((12.4, 34.6), (16.0, -48.0), (17.0, 10.0)): hatch(F, sg*x, on(x, z), z, 1.05, 1.5)
        F.locker(sg*10.0, on(10, 38.0), 37.8, 1.5, .95, .6, sg*pi/2, 'grey'); F.whaleboat(sg*16.6, on(16.6, 21.0)+.75, 21.0+.8, 8.6, 2.3, 1.05, yaw=0, cover=False, gripes=(-2.6, 2.6)); [F.side([(21.8+e-.1, on(14.8, 21)), (21.8+e+.1, on(14.8, 21)), (21.8+e+.08, on(14.8, 21)+.95), (21.8+e-.08, on(14.8, 21)+.95)], 1.8, sg*16.6, mat='grey') for e in (-2.5, 2.5)]
        for e in (-3.4, 3.4): px, pz = sg*(ME(21.8+e)-.45), 21.8+e; v = on(16, pz); F.lathe([(.2, 0), (.2, .08), (.12, .3), (.11, .9), (0, .9)], px, v, pz, 'y', 14, 'grey'); F.tube([(px, v+.2, pz), (px, v+2.4, pz), (px-sg*.3, v+2.95, pz), (px-sg*1.2, v+3.2, pz), (px-sg*2.2, v+3.15, pz)], .085, 9, 'grey')


# ---- her quarterdeck ------------------------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F)
    for sg in (1, -1):
        for x, z, r, hh in ((12.6, -71.6, .5, 1.15), (10.0, -89.6, .45, 1.05), (8.2, -98.4, .4, 1.0), (8.4, -114.2, .45, 1.05), (4.6, -127.4, .36, .95), (12.0, -78.0, .4, 1.0), (10.6, -58.0-.6, .4, 1.0)): mushroom(F, sg*x, on(x, z), z, r*.72, hh*.66)
        for x, z, l in ((2.4, -95.6, 1.6), (7.0, -93.4, 1.4), (3.6, -115.4, 1.5), (9.4, -84.4, 1.4)): hatch(F, sg*x, on(x, z), z, 1.05, l)
        capstan(F, sg*5.6, -119.4, .8); F.locker(sg*11.0, on(11, -97.6), -97.6, 1.6, .95, .6, sg*pi/2, 'grey'); cable_drum(F, sg*6.6, on(6.6, -116.4), -116.0, 0.0, .72, 1.1); ready_box(F, sg*4.4, on(4.4, -92.4), -92.8, 1.1, .85, .5, 0)
        F.lathe([(.14, 0), (.11, .8), (0, .82)], sg*9.6, on(9.6, -94.6), -94.6, 'y', 12, 'grey'); F.handwheel(.3, sg*9.6, on(9.6, -94.6)+.92, -94.6, ax='y', mat='dark', knob=False)
        # the rails her aircraft would have run aft on, let into her planking
        for x in (9.75, 8.55): F.tube([(sg*x, on(x, z)+.03, z) for z in [lerp(-56.0, -88.0, i/16) for i in range(17)]], 1, mat='dark', sq=(.12, .06))
    # the turntable of her catapult, abaft Dora as the design has it; the girder on it trains, and is the game's own
    z = CZ; v = on(0, z); F.lathe([(3.4, v-.1), (3.4, v+.06), (2.3, v+.1), (2.3, v+.62), (2.12, v+.74), (1.95, v+1.05), (0, v+1.05)], 0, 0, z, 'y', 64, 'grey'); F.bolts(40, 2.2, 0, v+.69, z, r=.03); [(F.push(T(0, 0, z) @ RY(t)), F.side([(0, v+.08), (.85, v+.08), (.85, v+.14), (.1, v+.6), (0, v+.6)], .06, 0, mat='grey') if False else F.beam((0, v+.1, 3.2), (0, v+.58, 2.28), .08, .1, 'grey'), F.pop()) for t in [2*pi*k/20 for k in range(20)]]
    for q in (-1, 1): F.lathe([(.3, 0), (.3, .1), (.2, .16), (.18, .8), (.3, .86), (.3, 1.0), (0, 1.0)], q*4.6, on(4.6, z-5.6), z-5.6, 'y', 18, 'grey'); F.handwheel(.24, q*4.6, on(4.6, z-5.6)+1.05, z-5.6, ax='y', mat='dark', knob=False)
    F.cable([(1.6+i*.3, on(2, -122)+.14, -117.6-i*.66) for i in range(11)], .09); F.lathe([(.5, 0), (.5, .14), (.34, .26), (.22, .26), (.22, .02), (0, .02)], 1.6, on(1.6, -117.2), -117.2, 'y', 22, 'grey')
    z = -122.0; v = on(0, z); F.loft([[(-.8, v, z-1.4), (.8, v, z-1.4), (.8, v+.5, z-1.4), (0, v+.95, z-1.4), (-.8, v+.5, z-1.4)], [(-.8, v, z+1.4), (.8, v, z+1.4), (.8, v+.5, z+1.4), (0, v+.95, z+1.4), (-.8, v+.5, z+1.4)]], 'wood')
    for q in (-1, 1):
        for e in (-.9, -.3, .3, .9): F.push(T(q*.4, v+.73, z+e) @ RZ(q*-.512)); F.cube(.52, .03, .48, 0, .0, 0, 'wood'); F.cube(.4, .03, .36, 0, .02, 0, 'glass'); F.pop()
    K_.lines(F, FR(-62), FR(-133), 1.8); K_.gear(F, [FR(z) for z in (-70, -86, -102, -118, -130)], [FR(z) for z in (-78, -95, -124)]); o = [(ME(z)-.12, z) for z in (-133, -135.4, -137.4, -139.0, -140.2)]; lines_on(F, o+[(0, -140.7)]+[(-x, z) for x, z in o[::-1]], lambda x, z: on(x, z)-.01, every=1.6)
    a = -139.2; F.tube([(0, on(0, a), a), (0, on(0, a)+6.0, a-1.5)], .065, 9, 'grey'); [F.rod((q*.7, on(.7, a), a+1.2), (0, on(0, a)+2.1, a-.48), .03, 5, 'grey') for q in (-1, 1)]; F.lathe([(.1, 0), (.1, .1), (0, .15)], 0, on(0, a)+6.0, a-1.5, 'y', 10, 'grey')


def rigging(out):
    w = P('Rigging'); out.append(w); zm = ZM-.44
    def span(A, B, sag=.5, r=.012, n=10):
        A, B = Vector(A), Vector(B); w.tube([A+(B-A)*(i/n)-Vector((0, 4*sag*(i/n)*(1-i/n), 0)) for i in range(n+1)], r, 4, 'rail')
        for t in (.06, .94): c = A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.26), (.05, -.2), (.03, -.1), (.05, 0), (.03, .1), (.05, .2), (0, .26)], ax='y', seg=7, mat='dark'); w.pop()
    zt = lerp(9.6, 4.8, 13/18.6); span((0, 54.8, zm), (0, 44.5, 4.83), .7)
    for q in (-1, 1):
        span((q*1.9, 50.6, ZM-.2), (q*1.3, 39.05, zt-.1), .8); span((q*5.7, 40.2, ZM+.2), (q*2.5, 39.05, zt-.1), .8); span((q*3.8, 40.2, ZM+.2), (q*1.9, 39.05, zt-.1), .8)
        w.rod((q*.2, 38.2, ZM), (q*5.0, FL2+.95, -37.0), .018, 4, 'rail'); w.rod((q*.2, 33.4, ZM), (q*3.5, FL2+.95, -31.6), .018, 4, 'rail'); w.rod((q*.06, 50.4, ZM-.3), (q*5.8, 40.25, ZM+.2), .012, 3, 'rail'); w.rod((q*.3, 38.0, ZM), (q*4.9, AH+1.1, -46.6), .016, 4, 'rail')
        for t in (.5, .65, .8, .94): w.rod((q*10.4*t, TB-.4, 11.6), (q*(4.9+1.6*(t-.5)), AB+1.2, 10.2), .008, 3, 'rail')
        for t in (.5, .7, .9): w.rod((q*6.0*t, 40.1, ZM+.2), (q*(3.0+3.0*(t-.5)), FL2+.95, -34.0), .008, 3, 'rail')


# ---- what she wears of her own now: a plain side, plain barbettes, clear decks (the drawings above are the Hannover's too) ---------------------------------------
def her_sides(out):
    F = P('Hull_Fittings'); out.append(F); F.tube([(0, y, L.z(L.stem((y+DRT)/FT))+.02) for y in [lerp(1.1-DRT, 9.5, i/24) for i in range(25)]], .11, 8, 'hull'); zz = [lerp(-140.2, 140.0, i/150) for i in range(151)]
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.015), L.sheer(z)+.012, z) for z in zz], .06, 6, 'grey')
        for z0, z1, n, v in ((-134, -84, 24, 4.9), (88, 124, 18, 5.3)): [side_port(F, L, sg, z, v+max(0, (L.sheer(z)-6.3)*.5), .165) for z in [lerp(z0, z1, i/(n-1)) for i in range(n)]]
        v = .8; z = -99.0
        while v < L.sheer(z)-.3: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.11), v, z-.2), (sg*(x+.11), v, z+.2), (sg*(x-.02), v, z+.2)], .017, 4, 'rail'); v += .36
        z = 122.6; v = L.sheer(z)-1.5; x = L.half(z, v); a = math.atan2(L.half(z-.6, v)-L.half(z+.6, v), 1.2); b = math.atan2(L.half(z, v+.5)-L.half(z, v-.8), 1.3)
        with F.at(T(sg*(x+.14), v, z) @ RY(sg*(pi/2-a)) @ RX(b)):
            F.lathe([(.72, -.24), (.84, -.1), (.84, .04), (.66, .13), (.58, .02), (.58, -.2)], 0, .1, 0, 'z', 26, 'grey'); F.lathe([(.58, .0), (0, .0)], 0, .1, 0, 'z', 20, 'black'); F.beam((0, .1, .1), (0, -1.7, .18), .28, .26, 'dark'); F.box(1.8, .4, .34, 0, -1.76, .2, .06, 'dark')
            for q in (-1, 1): F.side([(.06, -1.7), (.4, -1.7), (.35, -.85), (.23, -.5), (.09, -.85)], .28, q*.7, mat='dark')


def barbettes_(out):
    A = P('Barbettes'); out.append(A); r = 6.35
    for i, (z, y1) in enumerate(TT): K_.barbette(A, FR(z), y1-.3, r, r+.05); A.lathe([(r+.12, on(6, z)-.3), (r+.12, on(6, z)+.3), (r+.07, on(6, z)+.3)], 0, 0, z, 'y', 72, 'dark')


def wells_(out):
    A = P('Gun_Rings'); out.append(A)
    for sg in (1, -1):
        for x, z, r in [(a, b, 2.05) for a, b, _ in S15]+[(S12[0][0], S12[0][1], 2.0)]: A.lathe([(r, on(x, z)-.1), (r, S15Y-.3), (r+.13, S15Y-.18), (r+.13, S15Y-.1), (0, S15Y-.1)], sg*x, 0, z, 'y', 48, 'grey')
        for x, z, v, a in S2:
            if v is None: A.lathe([(.55, -.08), (.55, .03), (0, .03)], sg*x, on(x, z), z, 'y', 28, 'grey')


def waist_(out):
    F = P('Lifelines'); out.append(F); K_.lines(F, FR(62), FR(-133), 1.8); K_.gear(F, [FR(z) for z in (36.0, 14.0, -46, -70, -102, -118, -130)], [FR(z) for z in (44.6, 26.4, -61, -95, -124)]); o = [(ME(z)-.12, z) for z in (-133, -135.4, -137.4, -139.0, -140.2)]; lines_on(F, o+[(0, -140.7)]+[(-x, z) for x, z in o[::-1]], lambda x, z: on(x, z)-.01, every=1.6)
    for sg in (1, -1):
        for z in (28.0, 2.0, -47.0, -78.0, -104.0): x = sg*(ME(z)-.16); F.ring(.36, .075, x, on(ME(z)-.2, z)+.62, z, 'x', 22, 8, 'red')


def quarter(out):
    "her quarterdeck as the pictures have it: the two grey hatches over her aircraft's hold, the girder's path between them, a few lockers, capstans and reels, the stern anchor's cable"
    F = P('Quarterdeck'); out.append(F)
    for sg in (1, -1):
        for x, z in ((3.4, -93.2), (3.6, -106.0)): F.box(2.3, .55, 1.5, sg*x, on(x, z)+.27, z, .06, 'grey'); F.box(.7, .6, 1.5, sg*x, on(x, z)+.33, z, .05, 'grey')
        x, z = 6.2, -90.0; v = on(x, z); F.lathe([(.95, -.5), (.95, -.44), (.5, -.42), (.5, .42), (.95, .44), (.95, .5), (0, .5)], sg*x, v+1.15, z, 'z', 30, 'grey'); F.lathe([(.8, -.4), (.8, .4)], sg*x, v+1.15, z, 'z', 30, 'wood'); [F.beam((sg*x+f, v, z+e*.55), (sg*x, v+1.15, z+e*.55), .08, .08, 'grey') for e in (-1, 1) for f in (-.7, .7)]
        x, z = 4.0, -99.6; v = on(x, z); F.box(1.8, .3, 4.4, sg*x, v+.14, z, .05, 'dark'); [F.lathe([(.62, 0), (.62, .2), (.45, .35), (.45, .85), (.6, 1.0), (.6, 1.15), (0, 1.2)], sg*x, v+.28, z+e, 'y', 26, 'dark') for e in (-.95, .95)]
        for x, z in ((8.0, -95.0), (7.4, -101.5)): hatch(F, sg*x, on(x, z), z, 1.05, 1.5)
        # the hatch over her aircraft's hold: one flat grey plate each side between Caesar and Dora, a low girder laid along its fore edge
        q = [(6.9, -65.4), (15.0, -65.4), (15.0, -73.0), (4.6, -73.0), (4.6, -67.6)]; q = [(sg*a, b) for a, b in q]; F.prism(q[::-1] if sg < 0 else q, lambda x, z: on(x, z)-.05, lambda x, z: on(x, z)+.18, 'deck', bottom=False); F.tube([(a, on(a, b)+.19, b) for a, b in q], .05, 6, 'grey', closed=True)
        a, b = 7.4, 15.0; [F.beam((sg*a, on(a, z)+h, z), (sg*b, on(b, z)+h, z), .09, .09, 'grey') for h in (.3, .85) for z in (-64.9, -64.3)]; [F.beam((sg*x, on(x, -64.6)+.3+.55*(i % 2), z), (sg*(x+.95), on(x, -64.6)+.85-.55*(i % 2), z), .05, .05, 'grey') for z in (-64.9, -64.3) for i, x in enumerate([lerp(a, b-.95, k/7) for k in range(8)])]; [F.beam((sg*x, on(x, -64.6)-.02, z), (sg*x, on(x, -64.6)+.85, z), .08, .08, 'grey') for x in (a, 11.2, b) for z in (-64.9, -64.3)]
    F.box(1.3, .8, 2.6, 0, on(0, -119.4)+.4, -119.4, .08, 'dark'); F.cable([(.0, on(0, -121)+.14, -120.8-i*.6) for i in range(15)], .11); F.box(1.5, .3, 3.2, 0, on(0, -130.6)+.12, -131.0, .06, 'grey')
    a = -139.2; F.tube([(0, on(0, a), a), (0, on(0, a)+7.4, a-6.6)], .09, 9, 'grey'); [F.rod((q*1.5, on(1.0, a), a+2.2), (0, on(0, a)+3.3, a-2.95), .05, 6, 'grey') for q in (-1, 1)]
    z = -133.4; v = L.sheer(z)-1.9; x = L.half(z, v)
    with F.at(T(x+.16, v, z) @ RY(pi/2+math.atan2(L.half(z+.6, v)-L.half(z-.6, v), 1.2))): F.beam((-1.5, 0, .1), (1.1, .25, .1), .2, .22, 'grey'); F.tube([(1.0, 1.15, .1), (1.45, .6, .12), (1.5, .1, .12), (1.3, -.45, .12), (.8, -.85, .1)], .17, 9, 'grey')


def bow(out):
    "her forecastle as it was drawn, without the vents and small gear; a second low breakwater swept out from Bruno's barbette"
    g = globals(); was = {k: g[k] for k in ('mushroom', 'paravane_', 'cable_drum', 'hatch')}; g.update({k: (lambda *a, **b: None) for k in was}); forecastle(out); g.update(was); F = P('Breakwaters'); out.append(F)
    for sg in (1, -1):
        q = [(sg*x, z) for x, z in ((6.3, 46.6), (7.4, 43.4), (11.8, 41.0), (14.6, 39.8), (ME(38.2)-.5, 38.2))]; n = len(q); f = lambda x, z: on(x, z)+.1+1.15*min(1, (z-37.2)/3.4); F.wall(q, lambda x, z: on(x, z)-.05, f, .06); F.tube([(x, f(x, z), z) for x, z in q], .06, 6, 'grey')
        for x, z in ((8.6, 78.6), (9.0, 58.0)): F.box(2.4, .5, 1.3, sg*x, on(x, z)+.25, z, .06, 'grey')
