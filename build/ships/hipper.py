"""Steel Currents: Naval Battles. KMS Admiral Hipper as she was in 1942 and 1943: eight 20.3 cm in four
twins, twelve 10.5 cm in six, twelve 3.7 cm in six, four triple banks of 53.3 cm tubes, eight fourfold and
eleven single 2 cm, three Arados.

*Off photographs*: her tower and its stages, the balls on their posts, her funnel with its raked cap and the
broad platform round it, the overhang of her bridge deck, her boats and cranes (Bundesarchiv Bild
101I-757-0037N-26A, DVM 10 Bild-23-63-24). *Off her published plan*: where everything stands along her and how
high. *Worked out*: the fittings of her walls. Her kit is her navy's (kriegsmarine.py) and her walls are
fitted out as the Bismarck's are (bismarck.py). Everything in metres: z from her middle, y from her
waterline. Her big searchlights are the game's own (shared/lampSeats.js), and so is her catapult's girder."""
from common import *
from hullform import FT
from hipper_lines import L, STATIONS, STERN, M as FEET, F as FR
from parts import bilge_keel, rudder
from usn_cruiser import pole, yard_on
from usn_battleship import side, light_shield
from decks import Deck, lockers
from kriegsmarine import *
import random
import kriegsmarine as km
import bismarck as bk
from bismarck import fit, footband, knees, platform, shield, wall_at, arc_in, capstan
import scharnhorst, panzer                                                              # her navy's kit that is written with them
from panzer import rangetube, hood_, window, span

CAM = .018; K_ = Deck(L, CAM); MD, ME = K_.MD, K_.ME
def on(x, z): return MD(x, z)
bk.on = on
X_ = lambda s: 'x+' if s > 0 else 'x-'
D1, D2, D3 = 8.0, 10.05, 12.35                                                          # superstructure deck, the first deck over it, her open bridge
SA, AB, FP, TB = 14.85, 18.95, 23.1, 25.6                                                  # the rafts' stage, the admiral's bridge, the forward stage, the foretop
FL, HS, HR = 16.95, 10.35, 13.2                                                         # her funnel's platform, the hangar's shoulder, its roof
MA = 16.25                                                                              # the lamps' stage on her mainmast

# ---- her mountings ------------------------------------------------------------------------------------------
KINDS = km.KINDS
TT = [(60.97, 6.42), (50.39, 9.05), (-48.59, 9.05), (-59.13, 6.4)]
S10 = [(8.36, 31.3, D1, 0), (8.45, -10.3, None, pi), (7.3, -28.4, D1, pi)]
S37 = [(6.15, 35.5, D2, .35), (4.75, -26.0, 10.65, pi/2), (3.35, -38.7, D2+.1, 2.6)]
S4 = [(2.75, 21.7, TB, pi/2), (2.75, 5.5, FL, pi/2+.35), (2.95, -29.75, 12.3, pi/2), (5.2, -41.7, D1, 2.2)]
S2 = [(5.35, 41.9, D1, .6), (4.2, 44.6, D1, .4), (6.4, -37.4, D1, 1.9), (3.5, -90.0, None, 2.9), (4.3, -84.6, None, 2.8)]
S2C = [(0, 28.75, FP, 0)]
TUBES = [(8.78, 21.0), (8.7, -20.85)]


def seats():
    S = [('t20c34' if i in (1, 2) else 't20c34a', f'Turret_{i+1}', 0, y, z, 0 if z > 0 else pi) for i, (z, y) in enumerate(TT)]
    for i, (x, z, v, a) in enumerate(S2C): S.append(('aa20', f'Flak20_C{i+1}', x, v+.03, z, a))
    for sg, s in ((1, 'P'), (-1, 'S')):
        for i, (x, z, v, a) in enumerate(S10): S.append(('dp105', f'Ten_{s}{i+1}', sg*x, (on(x, z) if v is None else v)+.42, z, a))
        for i, (x, z, v, a) in enumerate(S37): S.append(('aa37d', f'Flak37_{s}{i+1}', sg*x, v+.06, z, sg*a))
        for i, (x, z, v, a) in enumerate(S4): S.append(('aa20q', f'Vierling_{s}{i+1}', sg*x, v+.06, z, sg*a))
        for i, (x, z, v, a) in enumerate(S2): S.append(('aa20', f'Flak20_{s}{i+1}', sg*x, (on(x, z) if v is None else v)+.03, z, sg*a))
        for i, (x, z) in enumerate(TUBES): S.append(('tt3g', f'Tubes_{s}{i+1}', sg*x, on(x, z)+.12, z, 0))
    return S


SEATS = seats()
SHEET = {'main': ['t20c34a', 't20c34'], 'sec': ['dp105'], 'names': ['Anton', 'Bruno', 'Caesar', 'Dora'], 'aa': [
    ('aa37d', '3.7 cm SK C/30', 37, .75, 3200, 'aa37', (-.157, 1.484), ['Her six 3.7 cm twins: before her tower, abaft her mainmast, and before Caesar, a pair of each.']),
    ('aa20q', '2 cm Flakvierling 38', 20, .1, 1900, 'aa20q', (-.17, 1.571), ['Eight fourfold 2 cm: on her foretop, on her funnel\'s platform, on her after house and abreast Caesar.']),
    ('aa20', '2 cm C/38', 20, .12, 1900, 'aa1', (-.192, 1.571), ['And eleven single: one on the stage before her foretop, the rest abreast Bruno, on her superstructure', 'deck aft and on her quarterdeck.'])]}
VIEWS = {'plan': ((-900, 14, -2), (0, 18, -2), 6.3), 'bow': ((84, 30, 168), (0, 8, 28), 32), 'quarter': ((-86, 36, -172), (0, 8, -28), 32), 'port': ((310, 18, 0), (0, 11, 0), 40), 'stbd': ((-310, 18, 0), (0, 11, 0), 40), 'top': ((0, 310, 0), (0, 0, .01), 40),
         'bridge': ((32, 26, 66), (0, 15, 28), 40), 'towr': ((20, 32, 52), (0, 22, 22), 36), 'towr2': ((-20, 34, 2), (0, 20, 22), 42), 'fun': ((26, 26, -6), (0, 16, 10), 44), 'mid': ((40, 24, 2), (0, 9, -8), 50), 'side': ((52, 9, 8), (8, 8, 8), 48), 'after': ((26, 24, -62), (0, 12, -28), 44), 'after2': ((-24, 26, 2), (0, 13, -24), 46), 'step': ((26, 16, -76), (0, 7, -50), 44),
         'fcsl': ((22, 20, 104), (0, 7, 72), 42), 'bow2': ((22, 8, 134), (0, 5, 92), 36), 'stern': ((26, 16, -128), (0, 4, -88), 38), 'qdk': ((-18, 18, -112), (0, 6, -80), 44), 'under': ((36, -16, -128), (0, -5, -82), 32), 'low': ((30, 7, 52), (4, 12, 30), 46)}
LAMPS = []


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=44, camber=CAM, across=12, paint=lambda z: 'wood' if z < 90 else 'deck'); H.crease = 40; out.append(H)
    for f in PARTS: f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t20c34': 28, 't20c34a': 28, 'dp105': 30})


# ---- below her waterline -------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); m = FEET
    K_.screws(K, [(3.9*m, FR(-56.0), 2.3*m, 5.6*m, FR(-77.6), 2.75*m, ((FR(-75.8), 2.3*m, 4.5*m),), 9.6)])
    Y = -5.3; K.tube([Vector((0, Y, -66.0)), Vector((0, Y, -81.6))], .22, 18, 'hull'); K.lathe([(.76, 0), (.72, 3.0), (.56, 6.5), (.4, 9.0), (0, 9.0)], 0, Y, -66.4, '-z', 26, 'hull')
    K.tube([(0, Y, -78.6), (0, Y, -78.8), (0, Y, -80.6), (0, Y, -80.8)], .4, 18, 'hull'); R = []
    for z in [lerp(-66.5, -80.0, i/14) for i in range(15)]: t = (z+66.5)/-13.5; w = .34*max(0, 1-t)**.6+.06; h = L.y(L.foot(FR(z)))+.25; R.append([(w, Y, z), (w*1.1, h, z), (-w*1.1, h, z), (-w, Y, z)])
    K.loft(R, 'hull')
    rudder(K, [(-5.75, -85.0), (-4.0, -84.6), (-1.6, -84.4)], [(-5.75, -90.2), (-4.0, -90.7), (-1.5, -90.8)], .8, x=0); K.lathe([(.44, -2.9), (.44, -1.3)], 0, 0, -86.2, 'y', 20, 'hull')
    bilge_keel(K, L, -30, 32, y=lambda z: -6.15+.0011*abs(z)**1.7, d=.75)


# ---- on her side ---------------------------------------------------------------------------------------------------------
def sides(out):
    F = P('Hull_Fittings'); out.append(F); F.tube([(0, y, L.z(L.stem((y+7.2)/FT))+.02) for y in [lerp(-6.6, 8.1, i/22) for i in range(23)]], .09, 8, 'hull'); zz = [lerp(-102.4, 102.0, i/130) for i in range(131)]
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.012), L.sheer(z)+.012, z) for z in zz], .055, 6, 'grey'); F.tube([(sg*(ME(z)-.3), MD(ME(z)-.3, z)+.045, z) for z in zz[2:-2]], 1, mat='grey', sq=(.055, .09))
        q = [(sg*(L.half(z, 2.75)+.02), 2.75, z) for z in [lerp(-62, 62, i/60) for i in range(61)]]; F.tube(q, 1, mat='grey', sq=(.12, .1))                       # the head of her belt
        q = [(sg*(L.half(z, v)+.03), v, z) for z, v in [(lerp(62, 90, i/24), 2.75+1.4*(i/24)**1.6) for i in range(25)]]; F.tube(q, 1, mat='grey', sq=(.1, .1))
        for z0, z1, n, v in ((-97, 84, 74, 3.95), (-94, -62, 12, 1.95), (64, 88, 9, 2.2)): [side_port(F, L, sg, z, L.sheer(z)-5.6+v, .16) for z in [lerp(z0, z1, i/(n-1)) for i in range(n)]]
        for z in (76, 34, 20, -36, -76):
            v = .7
            while v < L.sheer(z)-.3: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.11), v, z-.2), (sg*(x+.11), v, z+.2), (sg*(x-.02), v, z+.2)], .016, 4, 'rail'); v += .36
        for z0, z1 in ((-82, -90), (46, 36)): v = 3.2; q = [(sg*(L.half(z, v)+.22), v, z) for z in [lerp(z0, z1, i/6) for i in range(7)]]; F.tube(q, .12, 10, 'wood'); [F.cube(.38, .11, .15, a-sg*.12, b-.16, c, 'grey') for a, b, c in q[::3]]
        for z in range(-86, 88, 12): F.tube([(sg*(L.half(z, 4.4)-.05), 4.4, z), (sg*(L.half(z, 4.4)+.1), 4.3, z), (sg*(L.half(z, 2.9)+.1), 2.9, z)], .045, 6, 'grey')
        z0, z1 = -36.5, -43.5; z = -40; x, v = sg*(ME(z)+.5), 4.9; F.stairs((x, v-.05, z0), (x, v+.03, z1), .85); [F.beam((sg*(ME(e)-.3), v-.18, e), (x+sg*.44, v-.14, e), .09, .11, 'grey') for e in (z0-.5, z, z1+.5)]
        # her anchors, drawn up into clews at the deck's edge
        z = 92.4; v = L.sheer(z)-1.2; x = L.half(z, v); a = math.atan2(L.half(z-.6, v)-L.half(z+.6, v), 1.2); b = math.atan2(L.half(z, v+.5)-L.half(z, v-.8), 1.3)
        with F.at(T(sg*(x+.12), v, z) @ RY(sg*(pi/2-a)) @ RX(b)):
            F.lathe([(.56, -.22), (.66, -.1), (.66, .04), (.5, .12), (.44, .02), (.44, -.2)], 0, .1, 0, 'z', 26, 'grey'); F.lathe([(.44, .0), (0, .0)], 0, .1, 0, 'z', 20, 'black'); F.beam((0, .1, .1), (0, -1.35, .16), .22, .2, 'dark'); F.box(1.35, .3, .28, 0, -1.4, .18, .06, 'dark')
            for q in (-1, 1): F.side([(.06, -1.35), (.32, -1.35), (.28, -.68), (.18, -.4), (.07, -.68)], .22, q*.52, mat='dark')


# ---- her forecastle ---------------------------------------------------------------------------------------------------------
def forecastle(out):
    F = P('Forecastle'); out.append(F); X, Z = 2.3, 72.6
    for sg in (1, -1):
        h, w = (sg*2.4, 91.6), (sg*X, Z+1.3); n = 28; F.cable([(lerp(h[0], w[0], i/n), on(2.4, lerp(h[1], w[1], i/n))+.13, lerp(h[1], w[1], i/n)) for i in range(n+1)]+[(sg*(X-.4), on(2.3, Z-1.4)+.28, Z-1.4), (sg*1.7, on(1.7, Z-2.4)+.2, Z-2.7)], .09)
        F.cable([(lerp(sg*(ME(92.2)-.25), h[0], i/3), on(3, 92)+.15, 92.0-.1*i) for i in range(4)], .09); F.lathe([(.56, 0), (.56, .15), (.4, .28), (.26, .28), (.26, .02), (0, .02)], sg*1.7, on(1.7, Z-3.0), Z-3.0, 'y', 24, 'grey'); capstan(F, sg*X, Z, .88)
        for z in (89.6, 86.0, 80.4): xx = lerp(h[0], w[0], (h[1]-z)/(h[1]-w[1])); F.box(.46, .3, .9, xx, on(2.4, z)+.17, z, .04, 'grey'); F.beam((xx, on(2.4, z)+.28, z), (xx, on(2.4, z)+.6, z-.36), .07, .07, 'dark')
        for z, x in ((83.6, 1.1), (70.4, 4.6)): F.lathe([(.13, 0), (.1, .75), (0, .77)], sg*x, on(x, z), z, 'y', 12, 'grey'); F.handwheel(.28, sg*x, on(x, z)+.86, z, ax='y', mat='dark', knob=False)
        for z, x, r, hh in ((95.4, 1.0, .28, .85), (78.6, 3.6, .42, 1.05), (74.8, 4.9, .45, 1.1), (68.0, 6.0, .4, 1.0), (57.2, 7.4, .42, 1.05), (64.6, 3.4, .38, .95), (87.0, .9, .28, .8), (53.2, 7.9, .4, 1.0)): mushroom(F, sg*x, on(x, z), z, r*.72, hh*.66)
        hatch(F, sg*4.0, on(4, 69.0), 68.6, 1.0, 1.4); hatch(F, sg*6.2, on(6.2, 60.0), 62.0, 1.0, 1.4); paravane_(F, sg*7.0, on(7, 54.6)+.56, 55.2, 0.0); F.locker(sg*5.4, on(5.4, 64.6), 65.2, 1.4, .9, .55, sg*pi/2, 'grey')
        x, z = sg*(ME(85.6)-.65), 85.6; v = on(4, z); F.lathe([(.18, 0), (.18, .08), (.11, .28), (.1, .85), (0, .85)], x, v, z, 'y', 14, 'grey'); F.tube([(x, v+.2, z), (x, v+2.1, z), (x+sg*.2, v+2.5, z), (x+sg*.75, v+2.7, z), (x+sg*1.25, v+2.6, z)], .075, 9, 'grey')
        cable_drum(F, sg*5.6, on(5.6, 70.6), 71.4, .3*sg, .6, .95)
    # her breakwaters: a wedge of plate before Anton, its knees behind it
    q = [(7.6, 66.6), (5.2, 67.8), (2.6, 69.1), (0, 70.4)]; q = q+[(-a, b) for a, b in q[:-1][::-1]]; top = lambda a, b: on(a, b)+1.2-.03*abs(a); F.wall(q, lambda a, b: on(a, b)-.05, top, .055); F.tube([(a, top(a, b), b) for a, b in q], .05, 6, 'grey')
    for (a, b), (c, d) in zip(q, q[1:]):
        for t in (.14, .38, .62, .86): x, z = lerp(a, c, t), lerp(b, d, t); F.push(T(x, on(x, z), z-.05)); F.side([(0, 0), (0, .9), (-.11, .9), (-.85, .06), (-.85, 0)], .045, 0, mat='grey'); F.pop()
    for x, z, w, l in ((0, 76.4, 1.3, 1.6), (0, 79.2, 1.2, 1.4)): v = on(0, z); F.loft([[(-w*.5, v+.02, z-l*.5), (w*.5, v+.02, z-l*.5), (w*.5, v+.52, z-l*.5), (0, v+.86, z-l*.5), (-w*.5, v+.52, z-l*.5)], [(-w*.5, v+.02, z+l*.5), (w*.5, v+.02, z+l*.5), (w*.5, v+.52, z+l*.5), (0, v+.86, z+l*.5), (-w*.5, v+.52, z+l*.5)]], 'grey'); [F.cube(.03, .3, .3, q_*(w*.5+.01), v+.28, z+e*l*.25, 'glass') for q_ in (-1, 1) for e in (-1, 1)]
    F.lathe([(.44, -.35), (.5, -.22), (.5, .22), (.44, .35), (.32, .26), (.32, -.26), (.44, -.35)], 0, on(0, 101.4)+.34, 101.5, 'z', 24, 'grey'); a, b = 100.4, on(0, 100.4); F.tube([(0, b, a), (0, b+4.6, a+.2)], .045, 8, 'grey'); [F.rod((q*.42, b, a-.75), (0, b+2.0, a+.08), .024, 5, 'grey') for q in (-1, 1)]; F.lathe([(.075, 0), (.075, .08), (0, .12)], 0, b+4.6, a+.2, 'y', 10, 'grey')
    K_.lines(F, FR(47.6), FR(101.0), 1.7); K_.gear(F, [FR(z) for z in (97.4, 87, 75, 61, 50)], [FR(z) for z in (94.2, 77, 58.6, 48.8)])


# ---- the rings under her turrets ---------------------------------------------------------------------------------------------
def barbettes(out):
    A = P('Barbettes'); out.append(A); R = 3.4
    for i, (z, y1) in enumerate(TT):
        K_.barbette(A, FR(z), y1-.2, R, R+.04); fd = 1 if z > 0 else -1; v = on(R, z)
        with A.at(T(0, 0, z) @ RY(0 if fd > 0 else pi)):
            if i in (1, 2):
                for s in (1, -1):
                    for a in (.5, .85, 1.2): trunk(A, R, v+.02, 8.3, s*a, .8, .45)
                    A.push(RY(s*.2)); A.port(0, 7.0, R, 'z+', .16); A.pop(); A.push(RY(s*1.55)); A.rungs(0, v+.2, 8.7, R, 'z+', .42, .33, .11); A.pop()
                A.ring(R+.04, .028, 0, 7.4, 0, 'y', 60, 4, 'grey')
        A.lathe([(R+.1, v-.3), (R+.1, v+.24), (R+.06, v+.24)], 0, 0, z, 'y', 60, 'dark')
        [ready_box(A, s*3.4, on(3.4, z+fd*5.2), z+fd*5.2, 1.1, .75, .5, 0) for s in (1, -1)]


# ---- her superstructure deck and the walls under it ------------------------------------------------------------
W1 = [(2.6, -46.0), (4.4, -44.9), (6.55, -41.0), (6.55, -31.6), (6.0, -30.6), (6.0, -17.2), (5.7, -16.4), (5.7, 4.6), (6.0, 5.6), (6.0, 26.8), (6.7, 28.4), (7.35, 34.4), (6.2, 44.6), (5.0, 47.4), (3.6, 47.9)]
D1O = [(2.8, -46.6), (4.7, -45.4), (7.0, -41.6), (7.0, -31.9), (9.2, -31.4), (9.5, -30.6), (9.5, -26.4), (9.0, -25.6), (7.1, -23.4), (6.9, -16.4), (6.4, -15.8), (6.4, 4.8), (6.9, 5.6), (6.9, 26.6), (9.3, 28.6), (10.1, 29.0), (10.35, 29.8), (10.35, 32.6), (9.9, 33.8), (6.75, 44.8), (5.3, 47.8), (3.7, 48.4)]


def deck_one(out):
    A = P('Superstructure_Deck'); out.append(A); H = mirror(W1); A.prism(H, lambda x, z: on(x, z)-.06, D1-.06, 'grey', bottom=False, top=False); A.tube([(x*1.002, on(x, z)+.05, z) for x, z in H], .045, 5, 'dark', closed=True); footband(A, H, on); deck_plate(A, mirror(D1O), D1, .1, 'wood')
    fit(A, W1, on, D1-.1, [(0, .5, 's'), (1, .3, 's'), (1, .7, 's'), (2, .08, 's'), (2, .22, 'd'), (2, .38, 's'), (2, .55, 'g'), (2, .7, 's'), (2, .88, 'w'), (4, .06, 's'), (4, .16, 'g'), (4, .27, 'd'), (4, .4, 's'), (4, .52, 's'), (4, .64, 'l'), (4, .76, 'd'), (4, .9, 's'),
        (6, .04, 's'), (6, .11, 'd'), (6, .19, 'g'), (6, .27, 'g'), (6, .36, 's'), (6, .45, 'h'), (6, .54, 's'), (6, .64, 'd'), (6, .73, 's'), (6, .82, 'G'), (6, .94, 's'), (8, .05, 's'), (8, .13, 's'), (8, .22, 'd'), (8, .32, 'g'), (8, .4, 's'), (8, .5, 'l'), (8, .6, 's'), (8, .7, 'd'), (8, .8, 's'), (8, .9, 'g'),
        (10, .3, 's'), (10, .75, 'g'), (11, .08, 's'), (11, .2, 's'), (11, .33, 'd'), (11, .46, 's'), (11, .58, 'b'), (11, .7, 's'), (11, .84, 's'), (12, .5, 's')])
    for sg in (1, -1):
        S_ = lambda q: side(q, sg)
        # the stands of her forward and after 10.5 cm, out to her side on props and knees; the ribs under the long slope of the deck forward
        for x, z, v, _ in S10:
            v0 = on(x, z) if v is None else D1; A.lathe([(1.62, -.04), (1.62, .26), (1.5, .33), (1.5, .42), (0, .42)], sg*x, v0, z, 'y', 40, 'grey'); A.bolts(24, 1.56, sg*x, v0+.33, z, r=.025)
            if v is not None:
                A.lathe([(1.0, on(x, z)-.05), (1.0, D1-.1)], sg*x, 0, z, 'y', 36, 'grey'); A.port(sg*(x+1.0), 6.9, z, X_(sg), .15)
        for x, z in ((10.0, 30.2), (10.0, 32.4), (9.15, -27.0), (9.15, -30.6), (8.5, 37.8), (7.6, 41.0), (7.0, -24.0), (6.7, 24.4), (6.7, 20.4), (6.7, 16.4), (6.7, 12.4), (6.7, 8.4)): A.beam((sg*x, on(x, z), z), (sg*x, D1-.1, z), .14, .14, 'grey'); A.box(.3, .05, .3, sg*x, on(x, z)+.03, z, .01, 'grey'); [A.rod((sg*x, D1-.7, z), (sg*x, D1-.12, z+e*.6), .035, 5, 'grey') for e in (-1, 1)]
        for z in (29.6, 31.3, 33.0, 34.8, 36.6, 38.4, 40.2, 42.0): x0 = lerp(7.35, 6.2, max(0, (z-34.4)/10.2)); x1 = lerp(9.9, 6.75, max(0, (z-33.8)/11.0)) if z > 33.8 else 10.2; bracket(A, (sg*x0, z), (sg*(x1-.1), z), D1-.1, .55, .05)
        for z in (-26.8, -28.4, -30.0): bracket(A, (sg*6.0, z), (sg*9.3, z), D1-.1, .7, .06)
        for z in (-20.0, -17.6, 6.8, 10.4, 14.4, 18.4, 22.4, 26.0): bracket(A, (sg*6.0, z), (sg*6.8, z), D1-.1, .5, .05)
        for d in (.35, .62): A.tube([(sg*(lerp(9.9, 6.75, t)-.02), D1-d*.6, lerp(33.8, 44.8, t)) for t in (0, .5, 1)], .03, 4, 'grey')
        for x, z, v, _ in S2:
            if v == D1: A.lathe([(.55, -.02), (.55, .03), (0, .03)], sg*x, D1, z, 'y', 28, 'grey')
        x, z = S4[3][:2]; A.lathe([(.95, -.02), (.95, .06), (0, .06)], sg*x, D1, z, 'y', 32, 'grey')
        # ladders, vents, lockers and reels on it
        A.stairs((sg*6.5, on(6.5, 46.6), 47.4), (sg*5.75, D1, 45.6), .66); A.stairs((sg*7.75, on(7.7, 25.4), 24.4), (sg*7.75, D1, 27.2), .7); A.stairs((sg*7.6, on(7.6, -34.8), -35.6), (sg*7.6, D1, -33.2), .7); A.stairs((sg*5.6, on(5.6, -45.6), -46.6), (sg*5.2, D1, -44.2), .66)
        deck_plate(A, S_([(6.9, -33.3), (8.05, -33.3), (8.05, -31.7), (6.9, -31.7)]), D1-.003, .09)
        for x, z, r, hh in ((5.9, 24.6, .34, .9), (6.2, 17.6, .36, .95), (5.7, 13.4, .32, .9), (6.0, -16.0+1.2, .3, .8), (6.4, -34.6, .34, .9), (4.2, -44.0, .32, .85), (5.6, 39.6, .36, .95), (3.6, 46.6, .3, .8)): mushroom(A, sg*x, D1, z, r*.8, hh)
        for x, z, a in ((7.6, 34.4, sg*-.3), (6.3, 38.0, sg*pi/2), (7.0, 29.0, 0), (6.4, -25.0, 0), (6.6, -32.6, 0), (6.2, 21.6, sg*pi/2), (4.0, -45.2, .5*sg), (6.5, -40.2, sg*pi/2)): ready_box(A, sg*x, D1, z, 1.0, .8, .48, a)
        for x, z, yw in ((5.2, 28.6, 1.8), (6.2, -23.2, 2.0), (5.0, 45.6, .5)): cowl(A, sg*x, D1, z, sg*yw, .27, 1.45)
        hosereel(A, sg*6.3, D1, 23.2, sg*pi/2, .34, .52); hosereel(A, sg*6.3, D1, -36.0, sg*pi/2, .34, .52); cable_drum(A, sg*6.25, D1, 39.8+.4, .5*sg, .85, 1.0); hatch(A, sg*3.4, D1, -43.2, .9, 1.15); A.locker(sg*6.4, D1, 15.2, 1.4, .85, .5, sg*pi/2, 'grey')
    holes = [(s*x, z, r) for s in (1, -1) for x, z, r in ((7.75, 27.5, 1.1), (7.6, -32.9, 1.0), (5.75, 45.6, .9), (5.2, -44.2, .9), (6.4, 0.0, 5.2), (6.4, -10.0, 6.0))]+[(0, TT[1][0], 4.2), (0, TT[2][0], 4.2)]
    rails(A, [(x*.985, z) for x, z in outset(mirror(D1O), -.1, True)], D1, holes=holes, every=1.7)


# ---- her bridge: the wedge of the forward house, the open bridge overhanging it, the conning tower --------------------------------
BL = [(4.35, 21.6), (4.35, 33.0), (6.7, 35.0), (6.85, 37.3), (2.4, 43.5), (0, 43.55)]                    # from the superstructure deck to the first deck
BU = [(4.3, 21.6), (4.3, 33.2), (3.55, 34.0), (3.55, 36.6), (4.4, 37.0), (4.4, 40.8), (2.4, 43.5), (0, 43.55)]       # from there to the bridge
OB = [(3.4, 28.4), (4.7, 31.0), (4.7, 36.0), (5.65, 36.1), (5.75, 39.6), (5.0, 40.6), (2.75, 44.0), (1.2, 44.55), (0, 44.6)]
CT = [(1.5, 33.9), (2.25, 35.0), (2.45, 36.9), (2.3, 38.9), (1.75, 40.1), (2.25, 41.0), (2.2, 42.4), (0, 42.55)]


def bridge(out):
    B = P('Bridge'); out.append(B); B.crease = 24; o = mirror(BL); B.prism(o, D1-.01, D2-.06, 'grey', bottom=False, top=False); B.tube([(x*1.003, D1+.05, z) for x, z in o], .045, 5, 'dark', closed=True); footband(B, o, D1); u = mirror(BU); B.prism(u, D2-.02, D3-.06, 'grey', bottom=False, top=False)
    fit(B, BL, D1, D2-.05, [(0, .06, 's'), (0, .2, 'd'), (0, .33, 's'), (0, .46, 'g'), (0, .58, 'g'), (0, .72, 's'), (0, .88, 'd'), (1, .5, 's'), (2, .5, 's'), (3, .1, 's'), (3, .24, 's'), (3, .4, 'd'), (3, .56, 's'), (3, .72, 'g'), (3, .88, 's')])
    fit(B, BU, D2, D3-.1, [(0, .1, 's'), (0, .3, 's'), (0, .5, 'd'), (0, .66, 'g'), (0, .84, 's'), (4, .2, 'G'), (4, .6, 'd'), (4, .84, 's'), (5, .2, 's'), (5, .5, 's'), (5, .8, 's')])
    # the wedge's front is stiffened from outside with plate webs, each cut to a point under the bridge's overhang
    for sg in (1, -1):
        for t in (.08, .26, .44, .62, .8, .96):
            x, z, w = wallspot(BL[3], BL[4], t); 
            with B.at(T(sg*x, 0, z) @ RY(sg*w)): B.side([(0, D1+.25), (.07, D1+.25), (.07, 11.2), (.34, 12.2), (.34, D3-.1), (0, D3-.1)], .035, 0, mat='grey') if x < 4.4 else B.side([(0, D1+.25), (.07, D1+.25), (.07, D2-.1), (0, D2-.1)], .035, 0, mat='grey')
        for x in (.6, 1.7): B.side([(43.52, D1+.25), (43.59, D1+.25), (43.59, 11.6), (43.92, 12.2), (43.92, D3-.1), (43.52, D3-.1)], .035, sg*x, mat='grey')
    # the first deck: a stand for a 3.7 cm pair either side in the lee of the house, its bulwark drawn out to a beak forward; the walk aft of it
    for sg in (1, -1):
        S_ = lambda q: side(q, sg)
        g = [(3.6, 33.6), (5.7, 32.9), (7.3, 33.7), (7.55, 35.6), (7.0, 37.6), (4.4, 41.4), (4.4, 37.0), (3.6, 36.6)]; deck_plate(B, S_(g), D2, .1); shield(B, S_([(4.75, 33.2), (5.7, 32.98), (7.22, 33.75), (7.47, 35.6), (6.93, 37.55), (4.42, 41.3)]), D2-.12, D2+1.15, every=1.0)
        for a, b in (((6.0, 34.4), (7.35, 34.4)), ((6.8, 36.4), (7.3, 36.4))): bracket(B, (sg*a[0], a[1]), (sg*b[0], b[1]), D2-.1, .8, .05)
        x, z = S37[0][:2]; B.lathe([(.95, -.02), (.95, .06), (0, .06)], sg*x, D2, z, 'y', 32, 'grey'); ready_box(B, sg*4.2, D2, 34.2, .8, .7, .4, sg*pi/2); ready_box(B, sg*5.2, D2, 38.7, .9, .7, .4, sg*.98); target_post(B, sg*4.7, D2, 40.0, sg*.6)
        w = [(4.3, 17.0), (6.4, 17.0), (6.85, 19.0), (7.0, 22.6), (6.9, 26.0), (6.2, 29.4), (5.2, 32.6), (4.35, 33.0)]; deck_plate(B, S_(w), D2, .1); lines_on(B, S_([(4.4, 17.08), (6.3, 17.08), (6.75, 19.0), (6.9, 22.6), (6.8, 25.0)]), D2, every=1.3); lines_on(B, S_([(6.7, 27.6), (6.1, 29.4), (5.15, 32.4)]), D2, every=1.2)
        for z in (18.4, 20.4, 26.2, 28.4, 30.4): bracket(B, (sg*4.35, z), (sg*(6.7 if z < 27 else 6.0 if z < 30 else 5.5), z), D2-.1, 1.0, .05)
        for x, z in ((6.5, 18.0), (6.7, 25.6)): B.beam((sg*x, D1, z), (sg*x, D2-.1, z), .12, .12, 'grey')
        B.stairs((sg*5.0, D1, 14.4), (sg*5.0, D2, 16.95), .66); signal12(B, sg*6.3, D2, 20.0, sg*pi/2, 1.25); flagbag(B, sg*5.4, D2, 18.6, 1.4); B.locker(sg*4.75, D2, 30.4, 1.1, .8, .45, sg*pi/2, 'grey'); mushroom(B, sg*4.9, D2, 28.8, .24, .7); phone(B, sg*4.3, D2+1.3, 26.8, sg*pi/2)
        # a hooded director in its tub on a flared pedestal abreast the tower: the sights of her torpedoes
        x, z = sg*6.3, 26.6; B.lathe([(.5, D2-.02), (.42, D2+.2), (.4, 11.3), (.62, 12.0), (1.05, 12.45), (1.1, 12.5), (1.1, 12.62), (0, 12.62)], x, 0, z, 'y', 32, 'grey'); hooded(B, x, 12.6, z, sg*1.2); B.push(T(x, 0, z) @ RY(sg*2.6)); B.rungs(0, D2+.3, 12.4, .46, 'z+', .36, .33, .1); B.pop()
    # the bridge deck over all, its bulwark with the wind's deflector, the side lights' boxes hung out on it
    deck_plate(B, mirror([(3.4, 21.4)]+OB), D3, .11, 'wood'); f = OB[1:]; f = f+[(-a, b) for a, b in f[:-1][::-1]]; shield(B, f, D3-.12, D3+1.35, every=1.0); q = [(a, b) for a, b in f if b > 38]; windscreen(B, q, D3+1.35, .18, .3); lo = [(a, b) for a, b in f if b > 39]; B.tube([(a, D3-.12, b) for a, b in lo], .04, 5, 'grey')
    r = lambda k, v: [(x*k, v, 38.0+(z-38.0)*k) for x, z in mirror(CT)]; top = D3+1.95; B.loft([r(1, D3-.02), r(1, top-.14), r(.965, top), r(.6, top+.05)], 'grey'); B.tube(r(1.004, top-.14), .035, 5, 'grey', closed=True); footband(B, [(x, z) for x, _, z in r(1, 0)], D3); rr = lambda k, v: [(x*k, v, 36.8+(z-36.8)*k) for x, z in mirror([(1.0, 34.4), (1.7, 35.2), (1.75, 37.8), (1.1, 39.2), (0, 39.4)])]; B.loft([rr(1, top), rr(.98, top+.5), rr(.8, top+.6)], 'grey'); B.tube(rr(.985, top+.49), .03, 5, 'grey', closed=True)
    for i, ts in ((1, (.5,)), (2, (.5,)), (3, (.5,)), (5, (.5,)), (6, (.3, .75))):
        for t in ts:
            for sg in (1, -1):
                with B.at(wall_at(B, D3+1.42, CT, i, t, sg)): B.box(.62, .22, .14, 0, 0, .02, .03, 'grey'); B.cube(.48, .09, .03, 0, 0, .09, 'black'); B.cube(.72, .045, .19, 0, .16, .06, 'grey')
    for x, z, v in ((.75, 41.6, top+.04), (-.75, 41.6, top+.04), (0, 40.9, top+.04), (1.2, 36.0, top+.6), (-1.2, 36.0, top+.6), (.7, 38.4, top+.6), (-.7, 38.4, top+.6)): B.lathe([(.26, -.04), (.26, .06), (.17, .1), (.15, .36), (.21, .4), (.21, .6), (.15, .66), (0, .68)], x, v, z, 'y', 16, 'grey'); B.cube(.22, .11, .03, x, v+.5, z+.2, 'glass')
    # the long rangefinder across the tower's after end, on its drum
    z = 34.9; B.lathe([(1.0, D3), (1.0, D3+2.35), (.9, D3+2.45), (.9, D3+2.75), (0, D3+2.75)], 0, 0, z-1.3, 'y', 36, 'grey'); B.push(T(0, 0, z-1.3) @ RY(pi)); B.rungs(0, D3+.3, D3+2.4, 1.0, 'z+', .4, .33, .12); B.pop(); rangetube(B, 0, D3+3.15, z-1.3, 3.4, .29, box=(1.3, .78, 1.0))
    for sg in (1, -1):
        S_ = lambda q: side(q, sg)
        for z in (30.0, 32.0, 34.4): bracket(B, (sg*4.3, z), (sg*4.65, z), D3-.1, .5, .05)
        for z in (37.0, 39.0): bracket(B, (sg*4.4, z), (sg*5.6, z), D3-.1, 1.0, .06)
        B.push(T(sg*5.76, D3+.62, 37.8) @ RY(sg*pi/2)); B.box(2.6, .8, .5, 0, 0, .14, .04, 'grey'); B.cube(.5, .5, .02, sg*-.85, .02, .4, 'glass'); B.cube(2.4, .04, .02, 0, -.2, .4, 'dark'); B.lathe([(.33+.07*math.cos(2*pi*k/8), .07*math.sin(2*pi*k/8)) for k in range(9)], sg*.2, 0, .44, 'z', 20, 'canvas'); B.pop()
        # the raised gallery along her side with its three aiming posts, screened toward the sea
        g = [(3.05, 30.9), (4.55, 31.1), (4.55, 35.9), (3.25, 36.0), (2.9, 34.6)]; B.prism(S_(g), D3, D3+.34, 'grey', bottom=False, top=False); deck_plate(B, S_(g), D3+.36, .05); [target_post(B, sg*3.95, D3+.36, z, sg*a) for z, a in ((31.9, 1.9), (33.5, pi/2), (35.1, 1.1))]; shield(B, S_([(3.05, 30.95), (4.5, 31.15), (4.5, 35.85)]), D3+.3, D3+1.75, every=1.0); B.cube(.6, .16, .3, sg*2.9, D3+.12, 33.4, 'grey')
        for x, z, a in ((5.1, 38.6, 1.2), (4.3, 41.0, .8), (2.4, 43.7, .35)): target_post(B, sg*x, D3, z, sg*a)
        pelorus(B, sg*3.3, D3, 42.3); voicepipes(B, sg*1.4, D3, 44.2, pi-sg*.15, 3); stand_box(B, sg*4.9, D3, 37.2, sg*-pi/2, 0); stand_box(B, sg*.7, D3, 44.3, pi, 1); duckboard(B, sg*3.6, D3, 39.8, .8, 2.2); duckboard(B, sg*1.4, D3, 43.5, 1.5, .6); phone(B, sg*5.62, D3+.65, 36.8, sg*-pi/2); speaker(B, sg*3.6, D3+1.35, 42.7, sg*.5); lookout(B, sg*4.9, D3, 39.9, sg*1.0); signal12(B, sg*3.9, D3, 29.9, sg*1.9, 1.25); mushroom(B, sg*2.9, D3, 29.6, .24, .7); B.locker(sg*2.8, D3, 37.3+.4, .9, .7, .4, sg*pi/2, 'grey')
        lines_on(B, S_([(3.3, 21.5), (3.3, 28.3), (4.6, 30.8)]), D3, every=1.3); B.stairs((sg*5.1, D2, 23.6), (sg*3.7, D3, 23.6), .6) if False else B.rungs(sg*4.3, D2+.3, D3-.1, 24.4, X_(sg), .42, .33, .12)
    pelorus(B, 0, D3, 43.6); B.rungs(5.6, D1+.4, D3-.4, 38.7, 'z+', .42, .33, .12) if False else None


def hooded(p, x, y, z, yaw=0.0, r=1.05):
    """A director under its round-topped hood of plate in a railed tub: the hood on its turntable, the flap over the sights, the glasses' ends."""
    with p.at(T(x, y, z) @ RY(yaw)):
        shield(p, ring_of(0, 0, r, n=26), -.06, .7, closed=True, every=.8); p.lathe([(.72, 0), (.72, .08), (.6, .14), (.6, .3), (0, .3)], ax='y', seg=30, mat='smooth')
        o = [(-.92, .3), (.86, .3), (.92, .75), (.86, 1.3), (.66, 1.62), (.3, 1.76), (-.4, 1.76), (-.74, 1.62), (-.92, 1.3)]; p.loft([[(X, v, w) for w, v in o] for X in (-.84, .84)], 'smooth'); [p.tube([(X, v, w) for w, v in o[1:]], .025, 5, 'grey') for X in (-.85, -.3, .3, .85)]
        p.box(1.2, .36, .08, 0, 1.12, .92, .03, 'grey'); p.cube(1.02, .2, .02, 0, 1.12, .97, 'glass'); p.cube(1.3, .04, .24, 0, 1.34, 1.0, 'grey')
        for q in (-1, 1): p.lathe([(.17, 0), (.17, .3), (.21, .32), (.21, .48), (0, .5)], q*.84, 1.12, .3, 'x' if q > 0 else '-x', 16, 'smooth'); p.cube(.1, .14, .02, q*1.24, 1.12, .52, 'glass'); [p.cube(.05, .1, .05, q*.86, v, -.3, 'dark') for v in (.6, 1.2)]
        p.push(T(0, .34, -.92) @ RY(pi)); p.door(0, 0, 0, 'z+', .6, 1.05); p.pop(); p.lathe([(.09, 0), (.09, .16), (.14, .18), (.14, .24), (0, .26)], .4, 1.76, -.2, 'y', 12, 'grey')


# ---- her tower ---------------------------------------------------------------------------------------------------------------------
ST = [(1.42, 20.5), (1.42, 24.7), (1.18, 25.5), (.66, 26.05), (0, 26.2)]                             # the shaft: flat sides, a round front
PA = [(1.0, 18.0), (2.3, 18.35), (2.75, 19.2), (2.75, 23.2)]                                          # the gallery of the admiral's bridge
AH = [(2.7, 23.0), (2.7, 26.0), (2.05, 27.4), (0, 27.75)]
PF = [(1.42, 24.4), (2.25, 25.6), (2.4, 27.2), (2.1, 29.2), (1.2, 30.7), (0, 31.3)]
PT = [(3.2, 19.7), (4.0, 20.3), (4.35, 21.4), (4.35, 24.6), (3.95, 26.0), (3.0, 26.7), (0, 26.95)]


def tower_(out):
    B = P('Tower'); out.append(B); B.crease = 24; rng = random.Random(37); ring = lambda v, k=1.0: [(x*k, v, 23.2+(z-23.2)*k) for x, z in mirror(ST)]
    # the house at her foot, its flat roof the rafts' stage and the walk round the shaft
    h = [(3.0, 21.3), (3.0, 27.0), (2.2, 28.0), (0, 28.05)]; S1 = 15.0; B.prism(mirror(h), D3-.02, S1-.06, 'grey', bottom=False, top=False); footband(B, mirror(h), D3); [B.tube([(x*1.003, v, z) for x, z in mirror(h)], .024, 4, 'grey', closed=True) for v in (13.4, 14.4)]; fit(B, h, D3, S1-.1, [(0, .12, 's'), (0, .34, 'd'), (0, .58, 'g'), (0, .84, 's'), (1, .5, 's')]); deck_plate(B, mirror([(3.15, 21.1), (3.15, 27.1), (2.3, 28.2), (0, 28.25)]), S1, .1)
    for x in (-1.35, -.45, .45, 1.35): B.push(T(x, 14.05, 28.05)); window(B, .62, .5); B.pop()
    for sg in (1, -1):
        B.push(wall_at(B, 14.05, h, 1, .5, sg)); window(B, .56, .46) if False else None; B.pop(); lines_on(B, side([(3.05, 21.2), (3.05, 27.05), (2.25, 28.1), (.4, 28.15)], sg), S1, every=1.1)
        B.rungs(sg*3.0, D3+.3, S1-.1, 26.4, X_(sg), .4, .33, .12); jbox(B, sg*3.02, 14.0, 24.7, sg*pi/2, .3, .4, .6, 3)
    # the after stage: her rafts, on a foot that sweeps in to the shaft
    q = [(1.42, 20.6), (2.7, 20.6), (2.7, 17.9), (0, 17.75)]; deck_plate(B, mirror(q), SA, .1); m = [(2.65, 20.55), (2.65, 17.95), (-2.65, 17.95), (-2.65, 20.55)]; shield(B, m, SA-.1, SA+.95, every=1.1); B.loft([[(x, SA-.1, z) for x, z in ((2.65, 20.6), (2.65, 18.0), (-2.65, 18.0), (-2.65, 20.6))], [(x, SA-.9, z) for x, z in ((1.9, 21.2), (1.9, 19.8), (-1.9, 19.8), (-1.9, 21.2))], [(x, D3+.02, z) for x, z in ((1.42, 21.35), (1.42, 20.95), (-1.42, 20.95), (-1.42, 21.35))]], 'grey', caps=False)
    for sg in (1, -1):
        for k in range(2): raft(B, sg*1.75, SA+.04+.4*k, 19.0, 1.4, 1.5)
    # the shaft itself, its plates' laps, its rivets, pipes and ladders
    B.loft([ring(D3), ring(TB-1.8), ring(TB, .98)], 'grey'); [B.tube(ring(v, 1.003), .022, 4, 'grey', closed=True) for v in (16.6, 18.2, 21.6, 22.8, 24.0)]
    for sg in (1, -1):
        for z in (21.4, 23.0, 24.6): [B.lathe([(.016, 0), (0, .018)], sg*1.42, v, z, 'x' if sg > 0 else '-x', 5, 'grey') for v in [S1+.3+.3*k for k in range(33)] if not AB-.6 < v < 21.6]
        for z, v in ((22.2, 17.4), (24.0, 17.4), (21.4, 22.4), (23.8, 22.4), (22.6, 24.4)): B.port(sg*1.42, v, z, X_(sg), .15)
        B.push(T(sg*1.42, S1+.1, 23.1) @ RY(sg*pi/2)); B.door(0, 0, 0, 'z+', .64, 1.6); B.pop(); B.push(T(sg*1.42, 21.45, 22.0) @ RY(sg*pi/2)); B.door(0, 0, 0, 'z+', .6, 1.45); B.pop()
        for z, r_ in ((20.9, .07), (21.12, .045), (25.0, .05)): B.tube([(sg*(1.44+r_), S1+.1, z), (sg*(1.44+r_), TB-1.5, z)], r_, 7, 'grey'); [B.cube(.12, .06, r_*2+.1, sg*1.46, v, z, 'grey') for v in (16.2, 18.0, 22.0, 23.4)]
        B.rungs(sg*.6, D3+.4, AB-.2, 20.5, 'z-', .4, .34, .13); jbox(B, sg*1.42, 16.6, 21.9, sg*pi/2, .26, .34, .6, 2)
    # a hooded director on the front of the shaft: its tub on a dished bracket over the bridge
    z = 28.7; v = 16.75; B.loft([[(x, v, zz) for x, zz in ((1.05, 26.0), (1.1, 28.7), (.6, 29.7), (-.6, 29.7), (-1.1, 28.7), (-1.05, 26.0))], [(x, v-.75, zz) for x, zz in ((.8, 26.0), (.7, 28.0), (.4, 28.6), (-.4, 28.6), (-.7, 28.0), (-.8, 26.0))], [(x, v-1.45, zz) for x, zz in ((.5, 26.0), (.3, 26.5), (.2, 26.6), (-.2, 26.6), (-.3, 26.5), (-.5, 26.0))]], 'grey'); hooded(B, 0, v+.06, z, 0.0, 1.12); lines_on(B, [(1.05, 27.6), (1.05, 26.2)], v, every=.9); lines_on(B, [(-1.05, 27.6), (-1.05, 26.2)], v, every=.9)
    # her admiral's bridge: the gallery round the shaft, the windowed house at the front of it, its sights on their arms
    g = PA+[(2.7, 23.4)]; o = mirror(g); deck_plate(B, o, AB, .1); shield(B, [(x, z) for x, z in PA[::-1]]+[(-x, z) for x, z in PA], AB-.3, AB+1.3, every=.95); windscreen(B, [(2.75, 23.2), (2.75, 19.2), (2.3, 18.35)], AB+1.3, .15, .26)
    B.loft([[(x*.98, AB-.3, z) for x, z in mirror(PA)], [(x*.62, AB-1.35, 21.6+(z-21.6)*.62) for x, z in mirror(PA)]], 'grey', caps=False)
    W0_, W1_ = AB-.5, AB+2.25; H_ = mirror(AH); B.prism(H_, W0_, W1_, 'grey', top=False); deck_plate(B, mirror([(2.8, 22.85), (2.85, 26.1), (2.15, 27.6), (0, 27.95)]), W1_+.05, .09); [B.tube([(x*1.003, u, z+.01) for x, z in H_], .028, 5, 'grey', closed=True) for u in (W0_, AB+.95)]; B.loft([[(x*k, u, 24.6+(z-24.6)*k) for x, z in H_] for u, k in ((W0_-.6, .6), (W0_, .97))], 'grey')
    for i, n in ((0, 3), (1, 2), (2, 3)):
        for k in range(n):
            for sg in (1, -1):
                t = (k+.5)/n if i != 2 else 1-(k+.5)/n*.97
                with B.at(wall_at(B, AB+1.55, AH, i, t, sg)): B.box(.6, .72, .05, 0, 0, .01, .02, 'grey'); B.cube(.46, .56, .03, 0, 0, .03, 'glass'); B.cube(.68, .04, .18, 0, .4, .09, 'grey'); B.lathe([(.15, .046), (.13, .062), (0, .062)], 0, .03, 0, 'z', 16, 'glass') if k % 2 else B.cube(.46, .03, .03, 0, 0, .05, 'grey')
    q_ = [(2.75, 24.6), (2.75, 26.05), (2.08, 27.5), (0, 27.85)]; q_ = q_+[(-a, b) for a, b in q_[:-1][::-1]]; lines_on(B, q_, W1_+.05, h=.75, wires=2, every=.95)
    for sg in (1, -1):
        B.box(1.0, 1.0, 1.7, sg*3.15, AB+.9, 23.55, .05, 'grey'); B.beam((sg*3.6, AB+.95, 23.55), (sg*4.05, AB+.95, 23.55), .5, .5, 'grey'); nightsight(B, sg*4.55, AB+.95, 23.55, sg); bracket(B, (sg*2.6, 23.55), (sg*3.55, 23.55), AB+.4, .8, .06)
        for x, z, a in ((2.3, 21.0, pi/2), (2.0, 19.1, 2.3)): target_post(B, sg*x, AB, z, sg*a)
        voicepipes(B, sg*2.55, AB, 22.4, sg*-pi/2, 2); phone(B, sg*2.68, AB+.7, 20.0, sg*-pi/2); duckboard(B, sg*2.1, AB, 21.4, .8, 2.0); lookout(B, sg*1.9, AB, 20.0, sg*1.9) if False else None; speaker(B, sg*1.5, AB+1.9, 21.0, sg*pi/2); mushroom(B, sg*1.6, W1_+.05, 25.0, .18, .45)
        for z in (19.6, 21.6): bracket(B, (sg*1.42, z), (sg*2.7, z), AB-.12, 1.1, .05)
    # the forward stage high on the shaft, a boat-shaped screen of plate with one 2 cm in its bows
    o = mirror(PF); deck_plate(B, o, FP, .1); f = PF+[(-a, b) for a, b in PF[:-1][::-1]]; shield(B, f, FP-.45, FP+1.0, every=.95); windscreen(B, [(a, b) for a, b in f if b > 27], FP+1.0, .15, .26); B.tube([(a, FP-.45, b) for a, b in f], .035, 5, 'grey'); lo = [(a*.985, b) for a, b in f]; B.loft([[(a, FP-.42, b) for a, b in lo], [(a*.6, FP-1.05, 25.6+(b-25.6)*.52) for a, b in lo], [(a*.3, FP-2.2, 25.6+(b-25.6)*.14) for a, b in lo]], 'grey')
    B.lathe([(.55, -.02), (.55, .03), (0, .03)], 0, FP, S2C[0][1], 'y', 28, 'grey'); [ready_box(B, q*1.75, FP, 26.4, .7, .6, .36, q*pi/2) for q in (-1, 1)]; [target_post(B, q*1.7, FP, 28.0, q*.9) for q in (-1, 1)]
    # her foretop: a broad platform on a dished foot, screened right round, two fourfold 2 cm on it
    platform(B, PT, TB, 1.3, 24.0); m = mirror(PT); B.loft([[(x*.99, TB-.3, z) for x, z in m], [(x*.7, TB-.75, 23.2+(z-23.2)*.72) for x, z in m], [(x*.36, TB-1.75, 23.2+(z-23.2)*.86 if abs(z-23.2) < 1 else 23.2+(z-23.2)*.8) for x, z in m]], 'grey', caps=False)
    for sg in (1, -1):
        for z in (20.8, 22.4, 24.0): bracket(B, (sg*1.42, z), (sg*4.1, z), TB-.12, 1.35, .06)
        B.lathe([(.95, -.02), (.95, .06), (0, .06)], sg*S4[0][0], TB, S4[0][1], 'y', 32, 'grey'); target_post(B, sg*3.5, TB, 24.9, sg*1.0); target_post(B, sg*2.0, TB, 26.2, sg*.3); voicepipes(B, sg*3.8, TB, 23.6, sg*-pi/2, 2); phone(B, sg*4.28, TB+.6, 22.9, sg*-pi/2); lookout(B, sg*3.1, TB, 25.7, sg*.6); ready_box(B, sg*1.2, TB, 20.2, .7, .6, .36, 0)
        # her signal yards at its foot, the spreaders of her aerials
        for v, z, x0, x1 in ((TB-.1, 20.4, 4.0, 7.4), (AB+.6, 19.0, 2.75, 5.6)):
            B.tube([(sg*x0, v, z), (sg*lerp(x0, x1, .5), v+.02, z), (sg*x1, v+.06, z)], .065, 8, 'grey'); B.rod((sg*lerp(x0, x1, .72), v, z), (sg*(x0-.3), v-.9, z), .035, 6, 'grey'); [B.box(.05, .12, .05, sg*lerp(x0, x1, k), v-.12, z, .01, 'dark') for k in (.3, .45, .6, .75, .95)]; B.lathe([(.07, 0), (.07, .05), (.055, .06), (.055, .22), (.07, .23), (0, .29)], sg*(x1-.08), v+.09, z, 'y', 9, 'glass')
        B.tube([(sg*2.6, TB+1.0, 26.6), (sg*3.9, TB+1.3, 28.8)], .035, 6, 'grey')
    # over it the drum of her main director, the 7 m hood on it, her radar's cabin and its mattress over that
    zc = 23.3; T1 = TB+1.75; g = [(1.0, 21.9), (1.65, 22.6), (1.65, 24.0), (1.0, 24.7)]; r2 = lambda k, v: [(x*k, v, zc+(z-zc)*k) for x, z in mirror(g)]; B.loft([r2(1, TB), r2(1, T1-.2), r2(.92, T1), r2(.6, T1+.05)], 'grey'); B.tube(r2(1.004, T1-.2), .03, 5, 'grey', closed=True); footband(B, mirror(g), TB); B.push(T(0, TB+.12, 21.9) @ RY(pi)); B.door(0, 0, 0, 'z+', .6, 1.35); B.pop()
    for sg in (1, -1): B.port(sg*1.65, TB+1.1, zc, X_(sg), .14)
    B.lathe([(1.62, 0), (1.5, .1), (1.5, .4), (0, .4)], 0, T1, zc, 'y', 44, 'grey'); cupola(B, 0, T1+.35, zc, 3.7, False); y = T1+.35+2.5; o = mirror([(1.15, zc-1.2), (1.15, zc+.7), (.8, zc+1.1)]); B.prism(o, y, y+2.55, 'smooth', bottom=False); deck_plate(B, [(a*1.04, zc+(b-zc)*1.04) for a, b in o], y+2.6, .07); [B.tube([(a*1.004, u, b) for a, b in o], .025, 5, 'grey', closed=True) for u in (y+.12, y+.95, y+1.8, y+2.48)]
    mattress(B, 0, y+1.35, zc+1.55, 3.9, 1.95); [B.beam((q*.9, y+u, zc+.8), (q*.9, y+u, zc+1.5), .08, .1, 'grey') for q in (-1, 1) for u in (.7, 2.0)]; B.push(T(0, y+.12, zc-1.2) @ RY(pi)); B.door(0, 0, 0, 'z+', .58, 1.35); B.pop(); mattress(B, 0, y+1.4, zc-1.55, 1.9, 1.2, pi); [B.beam((q*.5, y+u, zc-1.2), (q*.5, y+u, zc-1.5), .06, .07, 'grey') for q in (-1, 1) for u in (1.1, 1.8)]
    for q in (-1, 1): B.rungs(q*1.15, y+.2, y+2.5, zc-.5, X_(q), .38, .3, .11); jbox(B, q*1.15, y+1.2, zc+.3, q*pi/2, .24, .32, .5, 2); lines_on(B, [(q*1.05, zc+.6), (q*1.05, zc-1.1), (q*.1, zc-1.1)], y+2.63, h=.7, wires=2, every=.85)
    B.lathe([(.16, 0), (.16, .08), (.09, .12), (.08, .9), (.28, .95), (.28, 1.0), (.05, 1.02), (.05, 1.6), (0, 1.65)], 0, y+2.6, zc+.2, 'y', 14, 'grey'); LAMPS.append((0, S1+.02, 27.3, 0)) if False else None
    # the balls of her flak directors on their tall flared posts, either side of the shaft
    for sg in (1, -1): post_ball(B, sg*5.05, 23.35, D1, 13.0, 1.92, rng, sg)
    # her foremast, a pole close abaft the tower, stepped on the first deck
    zp = 18.9; deck_plate(B, mirror([(4.35, 21.65), (4.35, 17.0), (0, 17.0)]), D2, .1); lines_on(B, [(4.2, 17.08), (-4.2, 17.08)], D2, every=1.2); hh = mirror([(2.4, 17.6), (2.4, 21.6)]); B.prism(hh, D1-.01, D2-.05, 'grey', bottom=False, top=False); footband(B, hh, D1); fit(B, [(2.4, 21.6), (2.4, 17.6)], D1, D2-.1, [(0, .25, 's'), (0, .55, 'd'), (0, .85, 's')])
    pole(B, (0, D2, zp), (0, 40.6, zp), table([(D2, .28), (22, .24), (30, .17), (36, .11), (40.6, .05)]), 18); B.lathe([(.55, 0), (.55, .08), (.36, .16), (.33, .5), (0, .5)], 0, D2, zp, 'y', 24, 'grey') if False else None
    for q in (-1, 1): B.tube([(q*1.1, TB-.2, 20.2), (q*.14, TB-.3, zp+.1)], .07, 8, 'grey'); B.tube([(q*.9, AB, 18.4), (q*.14, AB-.1, zp-.1)], .06, 8, 'grey') if False else None
    yard_on(B, 34.6, zp-.1, 2.8, .055); B.rungs(0, TB, 36.0, zp-.17, 'z-', .34, .34, .12); [B.lathe([(.26, -.06), (.3, -.05), (.3, .05), (.26, .06)], 0, v, zp, 'y', 18, 'grey') for v in (14.0, 17.4, 21.4)]


def raft(p, x, y, z, w, l):
    """A float of her life rafts: the canvas-covered ring, its lashings and the grating slung in it."""
    r = .19; o = rrect(-w/2+r, -l/2+r, w/2-r, l/2-r, .28, 5); q = [(x+a, y+r, z+b) for a, b in o]; p.tube(q, r, 10, 'canvas', closed=True)
    for a, b in ((-w*.28, 0), (0, 0), (w*.28, 0)): p.cube(.1, .03, l-.3, x+a, y+.06, z, 'wood')
    for t in range(0, len(o), 3): a, b = o[t]; p.push(T(x+a, y+r, z+b) @ RY(math.atan2(a, b))); p.ring(r+.012, .012, 0, 0, 0, 'x', 12, 4, 'rail'); p.pop()


def nightsight(p, x, y, z, sg):
    """The twin big glasses of her torpedo officers: two eight-sided barrels side by side on a cradle."""
    with p.at(T(x, y, z)):
        p.box(1.7, .16, .5, 0, -.42, 0, .03, 'grey'); p.lathe([(.2, -.9), (.16, -.8), (.14, -.5)], 0, 0, 0, 'y', 16, 'grey')
        for q in (-.45, .45): p.lathe([(0, -.55), (.24, -.55), (.24, -.4), (.3, -.3), (.36, .2), (.36, .5), (.3, .5), (.28, .4), (0, .4)], q, 0, 0, 'z', 8, 'grey'); p.lathe([(.27, .42), (0, .44)], q, 0, 0, 'z', 16, 'glass'); p.ring(.365, .02, q, 0, .1, 'z', 16, 4, 'dark')


def post_ball(p, x, z, y0, y1, r, rng, sg):
    """A flak director's ball on its tall post, flared to carry it."""
    a = 1.3; p.lathe([(a, y0-.02), (a, y1-.4), (a+.12, y1+.2), (a+.34, y1+.8), (r-.08, y1+1.35), (r-.08, y1+1.5), (0, y1+1.5)], x, 0, z, 'y', 44, 'grey'); [p.tube([(x+(a+.006)*math.cos(q), v, z+(a+.006)*math.sin(q)) for q in [2*pi*k/36 for k in range(36)]], .02, 4, 'grey', closed=True) for v in (y0+.06, y0+1.9, y0+3.6)]
    sphere(p, x, y1+1.48, z, r, 0, 1.3, 1.1); tower_gear(p, x, z, a, y0+.1, y1-.5, (sg*.5, sg*2.4), rng); p.push(T(x, y0+.14, z) @ RY(sg*pi/2)); p.door(0, 0, a-.01, 'z+', .62, 1.5); p.pop(); p.push(T(x, 0, z) @ RY(sg*2.7)); p.rungs(0, y0+.3, y1-.3, a, 'z+', .4, .33, .13); p.pop()


# ---- her funnel ------------------------------------------------------------------------------------------------------------------------
def fo(w, za, zf, n=9, e=2.35):
    """A round-ended oblong: half breadth w, from za to zf, each end an ellipse e deep."""
    a = [(w*math.cos(pi/2*i/n), zf-e+e*math.sin(pi/2*i/n)) for i in range(n+1)]; b = [(w*math.cos(pi/2*i/n), za+e-e*math.sin(pi/2*i/n)) for i in range(n+1)]
    r = b[::-1]+[(w, lerp(za+e, zf-e, t)) for t in (.25, .5, .75)]+a; return r+[(-x, z) for x, z in r[1:-1][::-1]]


FA, FZ1 = 6.1, 15.2
FP_ = [(0, 4.35), (3.6, 4.4), (4.3, 5.4), (4.8, 7.4), (5.35, 8.4), (5.35, 10.0), (4.8, 10.9), (3.4, 12.0), (2.75, 14.0), (1.9, 16.1), (0, 16.35)]


def funnel(out):
    A = P('Funnel'); out.append(A); ring = lambda w, v, za=FA, zf=FZ1, e=2.35: [(x, v, z) for x, z in fo(w, za, zf, e=e)]
    # the casings of her uptakes and air trunks round its foot
    h = [(2.9, 4.9), (3.1, 5.2), (3.1, 11.6), (2.5, 13.6), (2.5, 16.4), (0, 16.5)]; v1 = 11.0; A.prism(mirror(h), D1-.01, v1-.06, 'grey', bottom=False, top=False); deck_plate(A, mirror([(x*1.03, 10.5+(z-10.5)*1.015) for x, z in h]), v1, .09); footband(A, mirror(h), D1); fit(A, h, D1, v1-.1, [(1, .08, 's'), (1, .24, 'G'), (1, .42, 'd'), (1, .58, 'g'), (1, .72, 'g'), (1, .9, 's'), (3, .3, 's'), (3, .7, 'd')])
    A.loft([ring(2.35, v1-.02, 5.85, 15.5), ring(2.1, v1+.7), ring(2.02, v1+1.1), ring(2.02, FL-.1)], 'grey', caps=False)
    A.loft([ring(2.02, FL-.1), ring(2.12, FL+.2, 6.0, 15.5), ring(2.12, 19.7, 6.0, 15.5), ring(1.98, 20.3, 6.15, 15.3)], 'grey', caps=False)
    A.loft([ring(1.98, 20.3, 6.15, 15.3), ring(2.34, 20.42, 5.75, 15.7), ring(2.34, 20.62, 5.75, 15.7), ring(2.05, 20.7, 6.05, 15.35)], 'grey', caps=False)
    # the rail and the stays round the shelf of the cap, the cap itself: raked, its front curved over, open aft and up
    sh = [(x, z) for x, _, z in ring(2.27, 0, 5.82, 15.62)]; [A.lathe([(.03, 0), (.03, .22), (0, .24)], x, 20.62, z, 'y', 6, 'grey') for x, z in sh[::2]]; A.tube([(x, 20.86, z) for x, z in sh], .025, 5, 'grey', closed=True)
    N = len(fo(1, 0, 1)); C = []
    base = fo(2.0, 6.3, 15.15); rim_ = fo(1.62, 6.75, 13.35, e=1.9); mid = fo(1.98, 6.4, 14.85); mid2 = fo(1.86, 6.55, 14.25, e=2.1); rise = lambda z: 21.35+max(0, z-6.75)*.43
    C = [[(x, 20.62, z) for x, z in base], [(x, 21.0+max(0, z-9)*.16, z) for x, z in mid], [(x, lerp(21.0+max(0, z-9)*.16, rise(z), .62), z) for x, z in mid2], [(x, rise(z), z) for x, z in rim_]]
    A.loft(C, 'black', caps=False); inn = [[(x*.955, rise(z)+.02, 10.05+(z-10.05)*.965) for x, z in rim_], [(x*.95, 20.9, 10.0+(z-10.0)*.96) for x, z in rim_]]; A.loft([C[-1], inn[0], inn[1]], 'black', caps=False); A.add(inn[1], [tuple(range(N)), tuple(range(N))[::-1]], 'black'); A.tube([(x, rise(z)+.03, z) for x, z in rim_], .05, 7, 'black', closed=True); A.tube([(x*1.005, y+.02, z) for x, y, z in C[1]], .025, 5, 'dark', closed=True)
    for z in (7.6, 8.8, 10.0, 11.2, 12.4): A.beam((-1.52, rise(z)-.1, z), (1.52, rise(z)-.1, z), .05, .18, 'dark')
    for x in (-.8, 0, .8): A.beam((x, rise(7.0)-.1, 7.0), (x, rise(13.1)-.1, 13.1), .05, .18, 'dark')
    for z in (8.2, 10.2, 12.2): A.tube([(-1.66, rise(z), z), (-1.0, rise(z)+.55, z), (1.0, rise(z)+.55, z), (1.66, rise(z), z)], .035, 6, 'dark')
    A.tube([(0, rise(7.0), 7.0), (0, rise(8.2)+.55, 8.2), (0, rise(12.2)+.55, 12.2), (0, rise(13.2), 13.2)], .03, 6, 'dark')
    for v, w, za, zf in ((12.6, 2.03, FA, FZ1), (14.2, 2.03, FA, FZ1), (15.8, 2.03, FA, FZ1), (18.4, 2.13, 6.0, 15.5), (19.6, 2.13, 6.0, 15.5)):
        r = ring(w, v, za, zf); A.tube(r, .026, 5, 'grey', closed=True); [A.lathe([(.017, 0), (0, .02)], x, v+.07, z, 'x' if x > 0 else '-x', 5, 'grey') for x, _, z in r if abs(x) > .4]
    # her platform, wide in the middle for her lamps, square aft for the fourfold 2 cm, drawn in to a beak forward
    o = mirror(FP_[1:-1]); o = [(0, 4.35)]+[(-x, z) for x, z in FP_[1:-1]]+[(0, 16.35)]+[(x, z) for x, z in FP_[1:-1][::-1]]; deck_plate(A, o, FL, .11, 'dark'); shield(A, o, FL-.35, FL+.95, closed=True, every=1.05); A.tube([(x, FL-.35, z) for x, z in o], .035, 5, 'grey', closed=True)
    lo = [(x*.97, FL-.32, z) for x, z in o]; A.loft([lo, [(x*.62 if abs(x) > 1.9 else x, FL-.85, 10.6+(z-10.6)*.86) for x, _, z in lo]], 'grey', caps=False)
    fx = lambda z, w=2.02: w if FA+2.35 < z < FZ1-2.35 else w*math.sqrt(max(0, 1-((z-(FA+2.35 if z < 10 else FZ1-2.35))/2.35)**2))
    for sg in (1, -1):
        LAMPS.append((sg*4.05, FL+.02, 9.2, sg)); x, z = S4[1][:2]; A.lathe([(.95, -.02), (.95, .06), (0, .06)], sg*x, FL, z, 'y', 32, 'grey')
        for z in (6.9, 8.6, 10.1, 11.6): bracket(A, (sg*(fx(z)-.05), z), (sg*({6.9: 4.5, 8.6: 5.2, 10.1: 5.2, 11.6: 3.7}[z]), z), FL-.12, 1.9, .05)
        bracket(A, (sg*1.0, 6.5), (sg*1.0, 4.6), FL-.12, 1.7, .05); bracket(A, (sg*.8, 15.0), (sg*.8, 16.1), FL-.12, 1.3, .05)
        # pipes up its sides: the waste steam's, the sirens', the galley's
        for z, r, top in ((8.2, .14, 20.2), (8.6, .09, 20.0), (12.3, .11, 20.2), (13.0, .08, 19.6)): A.tube([(sg*(fx(z)+.03+r), v1+.1, z), (sg*(fx(z)+.03+r), FL-.2, z), (sg*(fx(z)+.14+r), FL+.3, z), (sg*(fx(z)+.14+r), top, z)], r, 9, 'grey'); [A.cube(.16, .07, r*2+.12, sg*(fx(z)+r*.5), v, z, 'grey') for v in (12.4, 14.0, 15.6)]
        A.rungs(sg*2.02, v1+1.2, FL-.3, 10.4, X_(sg), .42, .33, .13); A.rungs(sg*2.12, FL+.2, 20.2, 10.4, X_(sg), .42, .33, .13); A.beam((sg*2.1, 13.0, 9.5), (sg*2.1, 13.0, 11.3), .12, .16, 'grey')
        # the catwalk halfway up, the tall air trunks standing against the casing, cowls
        c = [(2.0, 7.4), (2.75, 7.5), (2.75, 9.4), (2.0, 9.5)]; deck_plate(A, side(c, sg), 15.55, .06, 'dark'); lines_on(A, side(c[1:3], sg), 15.55, h=.9, every=.9); [bracket(A, (sg*2.0, z), (sg*2.7, z), 15.5, .5, .04) for z in (7.6, 9.3)]
        for z0, z1, x1, v in ((5.3, 7.2, 4.4, 12.6), (12.6, 14.8, 3.9, 12.9)):
            q = side([(2.2, z0), (x1, z0), (x1, z1), (2.2, z1)], sg); A.prism(q, D1-.01, v-.5, 'grey', bottom=False, top=False); A.loft([[(a, v-.5, b) for a, b in q], [(a*.93 if abs(a) > 3 else a, v, (z0+z1)/2+(b-(z0+z1)/2)*.8) for a, b in q]], 'grey'); footband(A, q, D1); [grille(A, sg*(x1+.01), v-1.2-k*1.1, (z0+z1)/2, sg*pi/2, (z1-z0)*.72, .85, lid=False) for k in (0, 1)]; A.push(T(sg*(x1), D1+.14, (z0+z1)/2) @ RY(sg*pi/2)); A.door(0, 0, 0, 'z+', .64, 1.55); A.pop()
        cowl(A, sg*2.7, v1+.02, 12.0, sg*.8, .26, 1.4); cowl(A, sg*2.75, v1+.02, 9.0, sg*2.2, .24, 1.3); jbox(A, sg*2.12, FL+1.1, 9.4, sg*pi/2, .28, .4, .5, 2); valve(A, sg*2.02, 12.6, 11.6, sg*pi/2, .15, 1.6, .85); lines_on(A, [(sg*3.05, 7.4), (sg*3.05, 11.6), (sg*2.5, 13.4)], v1, every=1.3)
        ready_box(A, sg*4.0, FL, 6.4, .8, .65, .38, sg*1.4); target_post(A, sg*2.5, FL, 13.9, sg*.8); siren_(A, sg*.75, FL+2.0, 15.75)
    A.rungs(0, v1+1.2, FL-.3, FA, 'z-', .42, .33, .12); [A.tube([(q*.55, v1+1.0, FA-.06), (q*.55, 20.2, FA-.2)], .1, 9, 'grey') for q in (-1, 1)]
    # the narrow gangway from its beak across to the tower
    g = [(.55, 16.25), (.55, 18.05)]; deck_plate(A, mirror(g), FL, .07, 'dark'); [lines_on(A, [(q*.5, 16.3), (q*.5, 18.0)], FL, h=.95, every=.85) for q in (-1, 1)]; [A.beam((q*.4, FL-.12, 16.0), (q*.4, FL-.12, 18.0), .07, .14, 'grey') for q in (-1, 1)]; [A.rod((q*.4, FL-.1, 18.0), (q*.4, SA+.95, 18.0), .05, 6, 'grey') for q in (-1, 1)]


def siren_(p, x, y, z):
    p.beam((x*.6, y-.05, z-.5), (x, y-.05, z), .07, .07, 'grey'); p.lathe([(.09, 0), (.09, .22), (.16, .32), (.16, .8), (.1, .95), (0, .97)], x, y, z, 'y', 16, 'dark'); p.box(.42, .05, .42, x, y-.02, z, .01, 'grey')


# ---- her boats ----------------------------------------------------------------------------------------------------------
def boats(out):
    A = P('Boats'); out.append(A)
    def skid(x, z, l, v, w=2.4):
        """The skids a boat stands on: two frames of square props with their braces."""
        for e in (-l, l):
            A.beam((x-w/2, v-.1, z+e), (x+w/2, v-.1, z+e), .16, .18, 'grey')
            for q in (-w/2+.1, w/2-.1): A.beam((x+q, D1 if abs(x+q) < 6.3 else on(x+q, z+e), z+e), (x+q, v-.15, z+e), .13, .13, 'grey')
            A.rod((x-w/2+.1, D1+.1, z+e), (x+w/2-.1, v-.2, z+e), .035, 6, 'grey')
        for q in (-w/2+.1, w/2-.1): A.beam((x+q, v-.1, z-l), (x+q, v-.1, z+l), .1, .14, 'grey')
    for sg in (1, -1):
        # the big motor boats abreast her funnel, a cutter in the skids outboard of each, another under her davit frame by the tubes
        x, z = sg*5.0, 11.7; km.seabee(A, x, 9.65, z, 10.6, 2.75, 1.45); cradle(A, x, 9.1, z, 10.6, .55); skid(x, z, 2.9, 9.15, 2.5)
        x, z = sg*7.75, 11.6; v = 8.95; A.whaleboat(x, v+.45, z, 7.6, 2.05, .95, yaw=0, cover=sg < 0, gripes=(-2.2, 2.2)); [A.beam((sg*6.3, v-.05, z+e), (x+sg*1.0, v-.05, z+e), .12, .16, 'grey') for e in (-2.2, 2.2)]; [A.beam((x+sg*.9, on(x+sg*.9, z+e), z+e), (x+sg*.9, v-.1, z+e), .12, .12, 'grey') for e in (-2.2, 2.2)]; [A.side([(z+e-.09, v), (z+e+.09, v), (z+e+.07, v+.62), (z+e-.07, v+.62)], 1.5, x, mat='grey') for e in (-2.2, 2.2)]
        # the frame of girders over the forward tubes, a pulling boat slung in it
        x0, z0, z1, top = sg*8.95, 17.2, 26.3, 12.15
        for zz, q in ((z0, 1), (z1, -1)): A.beam((x0, on(8.95, zz), zz), (x0, top, zz), .3, .3, 'grey'); A.beam((x0, top-.05, zz), (sg*7.2, top-.05, zz), .16, .2, 'grey'); A.side([(zz, on(8.95, zz)), (zz+q*.75, on(8.95, zz)), (zz+q*.15, on(8.95, zz)+1.2), (zz, on(8.95, zz)+1.2)][::q], .1, x0, mat='grey'); A.beam((sg*7.2, D1, zz), (sg*7.2, top, zz), .16, .16, 'grey') if zz > 20 else A.beam((sg*7.0, D1, zz), (sg*7.2, top, zz), .16, .16, 'grey')
        A.beam((x0, top, z0), (x0, top, z1), .22, .24, 'grey'); A.beam((x0, 9.05, z0), (x0, 9.05, z1), .16, .18, 'grey')
        for a, b in ((z0, z0+4.0), (z1, z1-4.0)): A.beam((x0, 9.1, a), (x0, top-.1, b), .1, .1, 'grey'); A.beam((x0, 6.6, a), (x0, 9.0, b), .1, .1, 'grey')
        x, z = sg*8.05, 21.8; A.whaleboat(x, 9.75, z, 7.8, 2.0, .95, yaw=0, cover=False, gripes=(-2.4, 2.4)); [A.beam((sg*7.0, 9.6, z+e), (x0, 9.6, z+e), .1, .14, 'grey') for e in (-2.3, 2.3)]; [A.rod((x, 10.7, z+e), (x, top-.05, z+e), .02, 5, 'rail') for e in (-3.2, 3.2)]; [A.beam((x-sg*.0, top-.05, z+e), (x0, top-.05, z+e), .1, .12, 'grey') for e in (-3.2, 3.2)]; [A.beam((x, top-.05, z+e), (sg*7.2, top-.05, z+e), .1, .12, 'grey') for e in (-3.2, 3.2)]; A.beam((sg*7.2, top-.05, z0), (sg*7.2, top-.05, z1), .1, .14, 'grey')
        # abaft the hangar: a cutter to starboard, a motor launch to port, high on their skids; two dinghies under covers between
        x, z = sg*5.35, -11.6
        if sg < 0: A.whaleboat(x, 10.75, z, 10.2, 2.45, 1.2, yaw=0, cover=False, gripes=(-3.0, 3.0)); skid(x, z, 3.0, 10.35, 2.0); [A.side([(z+e-.1, 10.3), (z+e+.1, 10.3), (z+e+.08, 11.1), (z+e-.08, 11.1)], 1.7, x, mat='grey') for e in (-3.0, 3.0)]
        else: km.seabee(A, x, 10.85, z, 8.8, 2.4, 1.3); cradle(A, x, 10.35, z, 8.8, .5); skid(x, z, 2.7, 10.35, 2.1)
        x, z = sg*2.75, -12.0; A.whaleboat(x, D1+.55, z, 5.6, 1.75, .8, yaw=0, cover=True, gripes=(-1.6, 1.6)); [A.side([(z+e-.08, D1), (z+e+.08, D1), (z+e+.06, D1+.72), (z+e-.06, D1+.72)], 1.3, x, mat='grey') for e in (-1.6, 1.6)]
    for k in range(3): raft(A, 0, D1+.05+.42*k, -13.9, 1.6, 1.8)


# ---- her cranes ------------------------------------------------------------------------------------------------
def jib(p, J, d, w, every=.55):
    """A plated box jib along J (z, y), its depth and width at each point, its frames and rivets."""
    n = len(J); dirs = []
    for i in range(n): a, b = J[max(0, i-1)], J[min(n-1, i+1)]; l = math.hypot(b[0]-a[0], b[1]-a[1]); dirs.append(((b[0]-a[0])/l, (b[1]-a[1])/l))
    R = [[(-k, v-dz*h, z+dv*h), (k, v-dz*h, z+dv*h), (k, v+dz*h, z-dv*h), (-k, v+dz*h, z-dv*h)] for (z, v), (dz, dv), h, k in zip(J, dirs, d, w)]
    p.loft([[r[0], r[3], r[2], r[1]] for r in R], 'grey')
    for e in range(4): p.tube([r[e] for r in R], .04, 5, 'grey')
    for i in range(n-1):
        l = math.dist(J[i], J[i+1]); m = max(1, int(l/every/2))
        for k in range(m):
            t = k/m; r = [tuple(lerp(a, b, t) for a, b in zip(R[i][e], R[i+1][e])) for e in range(4)]; p.tube(r, .03, 4, 'grey', closed=True)
        for q in (1, 2):                                                                        # lightening holes through its flanks: dark lozenges
            pass


def cranes_(out):
    for sg, nm in ((1, 'Crane_P'), (-1, 'Crane_S')):
        # foot on her upper deck abreast the hangar, the jib laid forward and down along her side
        C = P(nm); out.append(C); x, z = 8.6, -3.9; y = on(x, z); C.push(T(sg*x, y, z) @ RY(sg*.02)); C.lathe([(1.0, 0), (1.0, .12), (.8, .2), (.74, 1.0), (.88, 1.08), (.88, 1.24), (0, 1.24)], ax='y', seg=36, mat='grey'); C.bolts(20, .93, 0, .12, 0, r=.026)
        C.box(1.3, 1.0, 1.4, 0, 1.75, -.5, .05, 'grey'); C.cyl(.34, 1.0, 0, 2.3, -1.2, 'x', 20, .02, 'dark'); [C.cyl(.42, .05, q*.48, 2.3, -1.2, 'x', 20, .01, 'grey') for q in (-1, 0, 1)]; C.box(.7, .55, .6, 0, 1.55, -1.5, .04, 'grey')
        for q in (-1, 1): C.beam((q*.76, 1.3, .7), (q*.3, 5.2, -.9), .16, .18, 'grey'); C.beam((q*.76, 1.3, -1.0), (q*.3, 5.2, -.9), .16, .18, 'grey'); C.side([(-1.1, 1.24), (1.0, 1.24), (.85, 1.9), (.3, 2.3), (-.8, 2.2)], .1, q*.76, mat='grey'); C.cyl(.18, .14, q*.86, 1.75, .7, 'x', 18, .015, 'dark')
        for t in (.35, .7): C.beam((-lerp(.76, .3, t), lerp(1.3, 5.2, t), lerp(.7, -.9, t)), (lerp(.76, .3, t), lerp(1.3, 5.2, t), lerp(.7, -.9, t)), .09, .11, 'grey')
        C.beam((-.42, 5.2, -.9), (.42, 5.2, -.9), .2, .24, 'grey'); [C.lathe([(.24, -.03), (.24, .03), (.18, .025), (.18, -.025), (.24, -.03)], q*.15, 5.4, -.9, 'x', 18, 'dark') for q in (-1, 1)]
        J = [(.6, 1.75), (4.5, 2.35), (9.5, 3.3), (13.6, 4.05), (14.9, 4.15), (15.8, 3.75), (18.4, 1.95), (20.2, .75)]; jib(C, J, [.24, .36, .42, .42, .42, .38, .3, .2], [.55, .44, .38, .34, .33, .3, .26, .22])
        for q in (-1, 1):
            for t in (.18, .36, .54, .72): a, b = J[1], J[3]; zz, vv = lerp(a[0], b[0], t), lerp(a[1], b[1], t); ww = lerp(.44, .34, t); C.push(T(q*(ww+.012), vv, zz) @ RY(q*pi/2) @ RZ(q*-.18)); C.plate(rrect(-.62, -.2, .62, .2, .19, 5), .012, c=0, mat='black'); C.tube([(u, v, .02) for u, v in rrect(-.64, -.22, .64, .22, .2, 5)], .025, 5, 'grey', closed=True); C.pop()
            C.rod((q*.15, 5.5, -.8), (q*.15, 4.75, 14.2), .017, 4, 'rail'); C.rod((q*.24, 5.4, -.8), (q*.24, 3.9, 9.4), .017, 4, 'rail'); C.lathe([(.27, -.03), (.27, .03), (.2, .025), (.2, -.025), (.27, -.03)], q*.15, 4.62, 14.9, 'x', 20, 'dark'); C.rod((q*.15, 4.85, 15.1), (q*.1, 1.0, 20.3), .015, 4, 'rail')
        C.box(.24, .4, .2, 0, .35, 20.3, .04, 'dark'); C.tube([(0, .15, 20.3), (.09, .02, 20.3), (0, -.1, 20.3), (-.1, 0, 20.3)], .03, 6, 'dark'); C.pop()
        # the crutches the jib lies in, on her upper deck
        for e, vv in ((9.6, 2.85), (13.4, 3.5)): X = sg*(x+math.sin(.02)*e*1.0); zz = z+e; y1 = y+vv-.02; [C.beam((X+q*.55, on(x, zz), zz), (X+q*.5, y1, zz), .11, .11, 'grey') for q in (-1, 1)]; C.beam((X-.6, y1, zz), (X+.6, y1, zz), .13, .15, 'grey'); C.rod((X-.55, on(x, zz)+.1, zz), (X+.5, y1-.1, zz), .03, 5, 'grey')


# ---- the hangar, the catapult on its roof ------------------------------------------------------------------------------
HA = [(4.05, -16.0), (4.05, -7.0), (5.65, -6.9), (5.65, 4.4), (4.6, 4.9), (0, 4.95)]


def hangar(out):
    A = P('Hangar'); out.append(A); A.crease = 24; o = mirror(HA); A.prism(o, D1-.01, HS-.06, 'grey', bottom=False, top=False); A.tube([(x*1.002, D1+.05, z) for x, z in o], .045, 5, 'dark', closed=True); footband(A, o, D1); deck_plate(A, mirror([(4.3, -16.3), (4.3, -7.3), (6.15, -7.2), (6.15, 4.5), (4.8, 5.1), (0, 5.15)]), HS, .1)
    fit(A, HA, D1, HS-.05, [(0, .1, 's'), (0, .28, 'd'), (0, .5, 'g'), (0, .72, 's'), (0, .9, 's'), (2, .08, 's'), (2, .2, 'd'), (2, .34, 'g'), (2, .46, 'g'), (2, .6, 's'), (2, .74, 'd'), (2, .88, 's')])
    # the hall over the shoulder: its flanks slope in to a flat roof, two banks of louvres in each
    z0, z1 = -6.6, 4.3; w0, w1 = 5.3, 3.5; e0 = [(w0, HS, z0), (w0, HS, z1), (w1, HR-.06, z1-.5), (w1, HR-.06, z0+.3)]
    for sg in (1, -1):
        q = [(sg*x, y, z) for x, y, z in e0]; k = [(sg*x, HS+.55, z) for x, z in ((w0, z0), (w0, z1))]; A.add([q[0], q[1], k[1], k[0], q[2], q[3]], [f if sg > 0 else f[::-1] for f in ((1, 0, 3, 2)[::-1], (2, 3, 5, 4)[::-1])], 'grey')
        sl = math.atan2(HR-.06-HS-.55, w0-w1); n_ = (math.sin(sl), math.cos(sl))
        for zc in (-3.9, 1.6):
            for k in range(5):
                t = .2+.15*k; x, y = lerp(w0, w1, t), lerp(HS+.55, HR-.06, t); A.push(T(sg*(x+.02), y+.02, zc) @ RZ(sg*-(pi/2-sl))); A.box(.3, .12, 2.5, 0, .1, 0, .03, 'grey'); A.pop()
            for e in (-1.4, 1.4): A.beam((sg*(w0-.1), HS+.75, zc+e), (sg*(w1+.25), HR-.35, zc+e), .1, .12, 'grey')
        for z in (-6.4, -1.2, 4.1): A.beam((sg*(w0+.01), HS+.05, z), (sg*(w0+.01), HS+.56, z), .1, .08, 'grey'); A.beam((sg*(w0+.02), HS+.56, z), (sg*(w1+.02), HR-.05, z), .1, .08, 'grey')
        for z in (-5.6, -3.4, -1.2, 1.0, 3.2): A.push(T(sg*w0, HS, z)); A.side([(-.03, 0), (.03, 0), (.03, .42), (-.03, .42)], .55, sg*.3, mat='grey'); A.pop()
        for z in (-14.8, -12.4, -10.0, -7.8): bracket(A, (sg*4.05, z), (sg*4.28, z), HS-.1, .4, .05)
        for z in (-6.0, -3.6, -1.2, 1.2, 3.6): bracket(A, (sg*5.65, z), (sg*6.1, z), HS-.1, .5, .05)
        lines_on(A, [(sg*3.45, z1-.6), (sg*3.45, z0+.4)], HR, h=.56, wires=2, every=1.7); A.rungs(sg*5.65, D1+.3, HS-.1, 3.7, X_(sg), .42, .33, .12); mushroom(A, sg*2.6, HR, 2.6, .28, .75); hosereel(A, sg*2.7, HR, -4.6, sg*pi/2, .3, .46)
    ends = lambda z, f: A.add([(-w0, HS, z), (w0, HS, z), (w0, HS+.55, z), (w1, HR-.06, z-(.5 if f else -.3)), (-w1, HR-.06, z-(.5 if f else -.3)), (-w0, HS+.55, z)], [(0, 1, 2, 5) if f else (5, 2, 1, 0), (5, 2, 3, 4) if f else (4, 3, 2, 5)], 'grey'); ends(z1, True); ends(z0, False)
    deck_plate(A, mirror([(w1+.08, z0+.2), (w1+.08, z1-.42)]), HR, .1); A.box(3.4, .12, 10.2, 0, HR+.05, (z0+z1)/2-.1, .03, 'grey'); [A.cube(3.44, .05, .08, 0, HR+.13, z, 'dark') for z in (-5.2, -3.2, -1.2, .8, 2.8)]; [A.beam((q*2.05, HR+.06, z0+.3), (q*2.05, HR+.06, z1-.5), .1, .12, 'grey') for q in (-1, 1)]
    # the doors of the hall look aft over the turntable's drum
    A.cube(6.4, 2.0, .08, 0, HS+1.2, z0-.02, 'grey') if False else [A.cube(.07, 2.1, .06, -2.8+.8*i, HS+1.35, z0+.1, 'grey') for i in range(8)]; [A.cube(6.0, .08, .06, 0, HS+v, z0+.08, 'grey') for v in (.4, 1.3, 2.3)]
    # the drum of her catapult; the girder on it trains, and is the game's own
    x, y, z = CAT; A.lathe([(2.1, HS-.02), (2.1, HS+.12), (1.8, HS+.25), (1.8, y-.75), (2.1, y-.45), (2.1, y-.18), (1.9, y-.08), (1.7, y), (0, y)], 0, 0, z, 'y', 52, 'grey'); A.bolts(32, 2.0, 0, y-.18, z, r=.026); A.bolts(30, 1.98, 0, HS+.12, z, r=.026)
    for t in [2*pi*(k+.5)/12 for k in range(12)]: A.push(T(0, 0, z) @ RY(t)); A.side([(1.79, HS+.25), (2.08, HS+.25), (1.86, HS+1.1), (1.79, HS+1.1)], .04, 0, mat='grey'); A.pop()
    A.push(T(0, HS+.2, z) @ RY(2.6)); A.door(0, 0, 1.81, 'z+', .6, 1.4); A.pop(); A.push(T(0, 0, z) @ RY(-2.0)); A.rungs(0, HS+.4, y-.6, 1.8, 'z+', .4, .33, .13); A.pop()
    lines_on(A, [(4.2, -7.4), (4.2, -16.2), (-4.2, -16.2), (-4.2, -7.4)], HS, every=1.6); [mushroom(A, q*3.3, HS, -14.6, .28, .75) for q in (-1, 1)]; [ready_box(A, q*3.2, HS, -11.8, .9, .7, .42, pi/2) for q in (-1, 1)]; hatch(A, 0, HS, -13.6, .9, 1.2)


CAT = (0, 13.55, -9.0)


# ---- her mainmast -----------------------------------------------------------------------------------------------------
def mainmast(out):
    N = P('Mainmast'); out.append(N); zm = -16.75; pole(N, (0, D1, zm), (0, 28.6, zm), table([(D1, .42), (20, .36), (28.6, .27)]), 22); N.lathe([(.7, 0), (.7, .1), (.5, .2), (.45, .5), (0, .5)], 0, D1, zm, 'y', 28, 'grey')
    # its three legs: one out to either side, one aft
    for a, b in (((4.35, D1, zm-.05), (.25, 27.2, zm+.02)), ((-4.35, D1, zm-.05), (-.25, 27.2, zm+.02)), ((0, D2+.6, -22.7), (0, 26.6, zm-.3))):
        N.tube([a, b], .2, 14, 'grey'); N.lathe([(.4, 0), (.4, .08), (.27, .16), (.25, .4)], a[0], a[1], a[2], 'y', 20, 'grey'); [N.lathe([(.235, -.05), (.26, 0), (.235, .05)], *(lerp(p_, q_, t) for p_, q_ in zip(a, b)), 'y', 14, 'grey') for t in (.2, .45, .7, .9)]
    # the lamps' stage: a half round of plate abaft the mast
    o = [(0, -16.2), (3.0, -16.2), (3.45, -17.3), (3.2, -18.7), (2.2, -19.8), (0, -20.5)]; m = o+[(-x, z) for x, z in o[1:-1][::-1]]; deck_plate(N, m, MA, .11, 'dark'); shield(N, m, MA-.12, MA+1.05, closed=True, every=1.0); [LAMPS.append((s*1.75, MA+.02, -17.75, s)) for s in (1, -1)]
    for q in (-1, 1): N.rod((q*.3, MA-2.0, zm), (q*2.9, MA-.1, -17.0), .075, 8, 'grey'); N.rod((q*.1, MA-1.6, zm-.2), (q*1.6, MA-.1, -19.6), .07, 8, 'grey'); N.beam((q*2.6, MA-.18, -16.5), (q*2.2, MA-.18, -19.6), .08, .14, 'grey'); target_post(N, q*.9, MA, -19.7, pi-q*.3); speaker(N, q*2.6, MA+1.0, -19.2, q*2.2)
    # braces lower down, the vent trunks and the pipes that climb it
    v = 13.0; N.beam((-3.25, v, zm), (3.25, v, zm), .12, .16, 'grey'); N.beam((0, v, zm-.3), (0, v, -21.9), .12, .16, 'grey'); tower_gear(N, 0, zm, .4, D1+.6, 15.8, (pi-.6, pi+.6), random.Random(5)); [N.lathe([(.4, -.06), (.47, -.05), (.47, .05), (.4, .06)], 0, u, zm, 'y', 22, 'grey') for u in (10.5, 15.0, 19.0, 23.0)]; N.rungs(0, HS+.6, 27.0, zm+.4, 'z+', .4, .34, .14)
    # the small stage at the head of the legs, the topmast, the crow's nest and the signal yard
    o = [(-.95, zm-1.5), (.95, zm-1.5), (1.2, zm-.4), (.95, zm+.9), (-.95, zm+.9), (-1.2, zm-.4)]; deck_plate(N, o[::-1], 27.6, .09, 'dark'); lines_on(N, [(a*.95, b) for a, b in o+o[:1]], 27.6, h=1.0, every=.9); N.loft([[(a*.5, 27.52, zm+(b-zm)*.6) for a, b in o[::-1]], [(a*.25, 26.6, zm+(b-zm)*.2) for a, b in o[::-1]]], 'grey'); N.lathe([(.2, 0), (.2, .06), (.12, .1), (.11, .8), (.26, .85), (.26, 1.35), (0, 1.4)], 0, 27.62, zm-1.05, 'y', 18, 'grey')
    pole(N, (0, 27.4, zm+.38), (0, 50.4, zm+.38), table([(27.4, .25), (37, .19), (45, .11), (50.4, .05)]), 14); [N.cube(.3, .14, .6, 0, u, zm+.2, 'grey') for u in (27.9, 28.5)]; N.rungs(0, 28.6, 37.0, zm+.56, 'z+', .34, .34, .12)
    N.lathe([(.35, 0), (.8, .5), (.85, .52), (.85, 1.65), (.8, 1.65), (.8, .56), (0, .56)], 0, 37.6, zm+.38, 'y', 28, 'grey'); N.ring(.86, .03, 0, 39.25, zm+.38, 'y', 28, 5, 'grey'); yard_on(N, 37.0, zm+.3, 5.4, .08); yard_on(N, 46.2, zm+.34, 1.7, .045); N.tube([(0, 36.6, zm+.2), (0, 37.0, zm-5.2)], .065, 8, 'grey'); N.rod((0, 33.4, zm+.2), (0, 36.85, zm-3.2), .04, 6, 'grey'); [N.rod((q*2.7, 37.0, zm+.3), (0, 35.0, zm+.3), .035, 6, 'grey') for q in (-1, 1)]
    # the house at its foot, the rafts on its roof
    h = [(3.0, -20.9), (3.0, -17.4)]; hv = 12.9; N.prism(mirror([(1.0, -24.4), (2.3, -24.3), (2.3, -21.0)]+h), D1-.01, D2-.05, 'grey', bottom=False, top=False); hh = mirror([(1.5, -21.2)]+h); N.prism(hh, D2-.05, hv-.05, 'grey', bottom=False, top=False); footband(N, hh, D2); deck_plate(N, mirror([(1.7, -21.4), (3.2, -21.0), (3.2, -17.25)]), hv, .09); fit(N, h, D2, hv-.05, [(0, .2, 's'), (0, .5, 'd'), (0, .8, 'g')])
    for q in (-1, 1): [raft(N, q*2.0, hv+.04+.4*k, -19.6, 1.3, 1.7) for k in range(3)]; lines_on(N, [(q*3.1, -17.4), (q*3.1, -20.95), (q*1.7, -21.3)], hv, h=.9, every=1.1)


# ---- her after house ------------------------------------------------------------------------------------------------------------------------
AL = [(2.6, -41.4), (5.15, -38.1), (5.15, -31.2), (3.95, -29.5), (3.95, -24.5), (4.6, -24.2), (4.6, -17.6)]
AU = [(1.7, -36.6), (3.65, -34.9), (3.65, -28.3)]
AG = [(.95, -41.0), (1.25, -40.2), (1.15, -39.3), (.85, -38.6), (.95, -37.8), (3.35, -35.3)]                     # the gangway to the pod of her after control


def after_house(out):
    A = P('After_House'); out.append(A); A.crease = 24; D4 = 12.3; o = mirror(AL); d2 = D2+.1; A.prism(o, D1-.01, d2-.06, 'grey', bottom=False, top=False); A.tube([(x*1.003, D1+.05, z) for x, z in o], .045, 5, 'dark', closed=True); footband(A, o, D1)
    fit(A, AL, D1, d2-.05, [(0, .3, 's'), (0, .7, 's'), (1, .1, 's'), (1, .24, 'd'), (1, .4, 's'), (1, .55, 'g'), (1, .7, 's'), (1, .87, 's'), (2, .5, 's'), (3, .14, 's'), (3, .36, 'd'), (3, .6, 'g'), (3, .84, 's'), (5, .12, 's'), (5, .3, 'g'), (5, .5, 'd'), (5, .72, 's')])
    dk = [(2.75, -41.7), (5.4, -38.3), (5.4, -36.4), (6.0, -34.6), (6.0, -29.0), (5.0, -27.6), (5.0, -17.4)]; deck_plate(A, mirror(dk), d2, .1); knees(A, [(3.95, -29.2), (3.95, -24.8)], d2-.1, 1.0, 1.4, .7)
    # the bulwark round her after 3.7 cm pair, drawn round from one side to the other; rails along the rest of the deck
    s = [(5.3, -36.0), (5.32, -38.25), (2.72, -41.58)]; s = s+[(-x, z) for x, z in s[::-1]]; shield(A, s, d2-.12, d2+1.1, every=1.05)
    up = mirror(AU); A.prism(up, d2-.02, D4-.06, 'grey', bottom=False, top=False); footband(A, up, d2); deck_plate(A, mirror([(1.85, -36.9), (3.8, -35.1), (3.8, -28.1)]), D4, .1)
    for sg in (1, -1):
        S_ = lambda q: side(q, sg); lines_on(A, S_([(5.35, -36.2), (5.9, -34.6), (5.9, -29.1), (5.4, -28.4)]), d2, every=1.3); lines_on(A, S_([(4.9, -23.2), (4.9, -17.5)]), d2, every=1.3)
        for z in (-34.0, -32.0, -30.2): bracket(A, (sg*5.1 if z < -31 else sg*4.4, z), (sg*5.9, z), d2-.1, .7, .05)
        for zc in (-33.9, -32.4): grille(A, sg*3.66, d2+1.2, zc, sg*pi/2, 1.3, 1.5, lid=False)
        scuttle_lid(A, sg*3.65, d2+1.5, -30.9, sg*pi/2, .19); A.push(T(sg*3.65, d2+.14, -29.6) @ RY(sg*pi/2)); A.door(0, 0, 0, 'z+', .7, 1.6); A.pop(); jbox(A, sg*3.66, d2+1.3, -28.8, sg*pi/2, .3, .4, .5, 2)
        x, z = S37[2][:2]; A.lathe([(.95, -.02), (.95, .06), (0, .06)], sg*x, d2, z, 'y', 32, 'grey'); ready_box(A, sg*4.7, d2, -36.6, .9, .7, .4, sg*pi/2); ready_box(A, sg*1.6, d2, -41.0, .8, .65, .38, pi)
        # the 3.7 cm's own stand abaft the mainmast: a sponson of plate run out over the 10.5 cm
        x, z = S37[1][:2]; v = S37[1][2]; g = [(3.4, -28.6), (4.6, -28.2), (6.2, -27.2), (6.45, -25.9), (6.3, -24.4), (5.6, -23.4), (3.4, -23.2)]; deck_plate(A, S_(g), v, .1); shield(A, S_(g[1:-1]), v-.45, v+1.1, every=.95); A.tube([(a, v-.45, b) for a, b in S_(g[1:-1])], .03, 5, 'grey'); A.lathe([(.95, -.02), (.95, .06), (0, .06)], sg*x, v, z, 'y', 32, 'grey')
        for zz in (-27.4, -25.8, -24.2): bracket(A, (sg*3.95, zz), (sg*6.1, zz), v-.12, 1.7, .06)
        ready_box(A, sg*3.9, v, -23.9, .8, .7, .4, 0); A.stairs((sg*5.9, D1, -20.6), (sg*5.9, v-.02, -23.0), .66)
        # the lattice of plate that shuts the gap by the mast: small lockers and a vent trunk in the lee
        A.locker(sg*2.8, d2, -26.4, 1.0, .8, .45, sg*pi/2, 'grey'); cowl(A, sg*2.4, d2, -24.9, sg*2.4, .24, 1.25); mushroom(A, sg*1.2, d2, -25.8, .24, .7)
    A.push(T(0, d2+.12, -28.3)); A.door(0, 0, 0, 'z+', .7, 1.6); A.pop(); A.stairs((1.4, d2, -26.2), (1.4, D4, -28.0), .62); A.push(T(0, D1+.1, -41.42) @ RY(pi)); A.door(0, 0, 0, 'z+', .72, 1.6); A.pop()
    # the long bulwarks that run aft from the upper deck to the pod over the 3.7 cm: her after control station
    g = mirror(AG); deck_plate(A, g, D4, .1); A.prism([(x*.55, -39.6+(z+39.6)*.62) for x, z in mirror(AG[:4])], d2, D4-.1, 'grey', bottom=False, top=False)
    for sg in (1, -1):
        shield(A, side([(3.62, -28.4), (3.62, -32.6)], sg), D4-.12, D4+.62, every=1.0); shield(A, side([(3.62, -32.6), (3.62, -34.9), (3.35, -35.3)]+AG[4:3:-1]+AG[3::-1], sg), D4-.12, D4+1.35, every=1.0); target_post(A, sg*.75, D4, -40.0, sg*2.5); voicepipes(A, sg*.9, D4, -38.9, sg*-pi/2, 2)
        x, z = S4[2][:2]; A.lathe([(.95, -.02), (.95, .06), (0, .06)], sg*x, D4, z, 'y', 32, 'grey') if False else None; target_post(A, sg*2.6, D4, -35.0, sg*1.9); lookout(A, sg*3.0, D4, -33.7, sg*pi/2); signal12(A, sg*2.3, D4, -34.6, sg*2.2, 1.25); ready_box(A, sg*.9, D4, -28.6, .8, .65, .38, 0)
    pelorus(A, 0, D4, -40.6); shield(A, [(.95, -41.0), (-.95, -41.0)], D4-.12, D4+1.35, every=1.0)
    # the after conning tower and, on its drum, the after director with her second radar over it
    c = [(0, -36.3), (1.1, -35.2), (1.62, -33.4), (1.62, -31.2), (1.1, -30.1), (0, -29.9)]; r_ = lambda v, k: [(x*k, v, -33.0+(z+33.0)*k) for x, z in c+[(-a, b) for a, b in c[1:-1][::-1]]]; A.loft([r_(D4, 1), r_(D4+2.1, 1), r_(D4+2.25, .95), r_(D4+2.3, .6)], 'grey'); A.tube(r_(D4+2.1, 1.004), .035, 5, 'grey', closed=True); A.tube(r_(D4+.08, 1.01), .05, 5, 'dark', closed=True)
    for t, i in ((.5, 1), (.5, 2), (.5, 3)):
        for sg in (1, -1):
            x, z, w = wallspot(c[i], c[i+1], t)
            with A.at(T(sg*x, D4+1.55, z) @ RY(sg*w)): A.box(.56, .2, .13, 0, 0, .02, .03, 'grey'); A.cube(.44, .08, .03, 0, 0, .085, 'black'); A.cube(.66, .04, .17, 0, .15, .06, 'grey')
    for x, z in ((0, -35.2), (.6, -34.4), (-.6, -34.4)): A.lathe([(.24, -.04), (.24, .06), (.16, .1), (.14, .4), (.2, .44), (.2, .64), (0, .72)], x, D4+2.27, z, 'y', 16, 'grey'); A.cube(.2, .1, .03, x, D4+2.8, z-.19, 'glass')
    zc, y = -31.4, D4+2.3; A.lathe([(1.45, 0), (1.45, .14), (1.3, .22), (0, .22)], 0, y, zc, 'y', 40, 'grey'); b = mirror([(1.0, zc-1.1), (1.25, zc-.6), (1.25, zc+.6), (.8, zc+1.1)]); A.loft([[(p_, v, q_) for p_, q_ in b] for v in (y+.2, y+2.3)], 'smooth'); rangetube(A, 0, y+1.35, zc, 2.6, .27, box=(1.0, .7, .9)); [A.tube([(a*1.004, v, z) for a, z in b], .024, 5, 'grey', closed=True) for v in (y+.35, y+2.2)]
    d = mirror([(.95, zc-1.35), (1.35, zc-.9), (1.35, zc+.9), (.95, zc+1.35)]); A.loft([[(p_, v, q_) for p_, q_ in d] for v in (y+2.3, y+4.4)], 'smooth'); deck_plate(A, [(a*1.04, zc+(z-zc)*1.04) for a, z in d], y+4.46, .07); [A.tube([(a*1.004, v, z) for a, z in d], .024, 5, 'grey', closed=True) for v in (y+2.4, y+3.3, y+4.3)]
    mattress(A, 0, y+3.35, zc-1.8, 3.6, 1.8, pi); [A.beam((s*.9, y+v, zc-1.2), (s*.9, y+v, zc-1.75), .08, .1, 'grey') for s in (-1, 1) for v in (2.8, 4.0)]; A.push(T(0, y+2.5, zc+1.35)); A.door(0, 0, 0, 'z+', .56, 1.35); A.pop(); A.rungs(1.35, y+2.4, y+4.4, zc+.4, 'x+', .36, .3, .11); lines_on(A, [(1.25, zc-.9), (1.25, zc+.85), (-1.25, zc+.85), (-1.25, zc-.9)], y+4.5, h=.7, wires=2, every=.9)
    pole(A, (0, y+4.4, zc), (0, 26.4, zc), table([(y+4.4, .3), (20.6, .2), (24, .12), (26.4, .05)]), 14); [A.beam((s*.7, y+4.5, zc), (s*.1, 20.6, zc), .05, .08, 'grey') for s in (-1, 1)]; yard_on(A, 24.0, zc-.1, 1.9, .045); A.rungs(0, y+4.8, 25.0, zc-.24, 'z-', .3, .33, .12)
    # the balls on their posts abreast her mainmast
    for sg in (1, -1): post_ball(A, sg*5.0, -18.95, D1, 12.6, 1.95, random.Random(11), sg); A.lathe([(.95, -.02), (.95, .06), (0, .06)], sg*S4[2][0], D4, S4[2][1], 'y', 32, 'grey')


# ---- along her waist ---------------------------------------------------------------------------------------------------------------------------------
def waist(out):
    F = P('Lifelines'); out.append(F)
    for a, b in ((47.4, 27.6), (13.6, -5.6), (-14.4, -14.8), (-27.2, -47)): K_.lines(F, FR(a), FR(b), 1.8)
    K_.gear(F, [FR(z) for z in (43.4, 8.0, -34, -45)], [FR(z) for z in (40.2, 5.4, -37.4, -46.4)])
    for sg in (1, -1):
        for x, z, r, hh in ((8.4, 41.6, .4, 1.0), (8.7, 14.6, .38, .95), (8.5, -33.6, .4, 1.0), (7.4, -43.4, .36, .95)): mushroom(F, sg*x, on(x, z), z, r*.72, hh*.66)
        for x, z in ((7.8, 44.0), (7.6, -39.6)): hatch(F, sg*x, on(x, z), z, 1.0, 1.4)
        cable_drum(F, sg*7.0, on(7, 47.4), 47.0, .4*sg, .62, 1.0); F.locker(sg*7.4, on(7.4, 1.4), 1.6, 1.4, .9, .55, sg*pi/2, 'grey'); [cable_drum(F, sg*6.7, on(6.7, z), z, pi/2, .5, .8) for z in (.0, -2.2+.4)]; ready_box(F, sg*8.0, on(8, -7.2), -7.0, 1.1, .8, .5, 0); ready_box(F, sg*7.0, on(7, -12.6), -12.9, 1.0, .8, .48, sg*pi/2)
        for x, z in TUBES: F.lathe([(1.42, -.1), (1.42, .06), (1.3, .12), (0, .12)], sg*x, on(x, z), z, 'y', 44, 'grey'); F.bolts(24, 1.36, sg*x, on(x, z)+.08, z, r=.024)


# ---- her quarterdeck ------------------------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F)
    for sg in (1, -1):
        for x, z, r, hh in ((7.2, -56.0, .42, 1.05), (5.2, -67.6, .4, 1.0), (3.2, -77.6, .36, .95), (3.9, -88.0, .36, .95), (1.6, -94.4, .32, .85), (6.8, -62.4, .38, .95), (5.8, -74.0, .34, .9)): mushroom(F, sg*x, on(x, z), z, r*.72, hh*.66)
        for x, z, l in ((1.7, -70.2, 1.5), (3.9, -72.4, 1.3), (2.2, -86.2, 1.4)): hatch(F, sg*x, on(x, z), z, 1.0, l)
        capstan(F, sg*2.0, -80.8, .66); F.locker(sg*5.2, on(5, -78.2), -78.4, 1.5, .9, .55, sg*pi/2, 'grey'); cable_drum(F, sg*3.7, on(3.7, -80.6), -80.8, 0.0, .62, .95); ready_box(F, sg*2.4, on(2.4, -90), -90.0, .9, .72, .4, sg*pi/2); ready_box(F, sg*3.2, on(3, -84.6), -84.6, .9, .72, .4, sg*pi/2)
        for x, z, v, _ in S2:
            if v is None: F.lathe([(.55, -.08), (.55, .03), (0, .03)], sg*x, on(x, z), z, 'y', 28, 'grey')
        F.lathe([(.13, 0), (.1, .75), (0, .77)], sg*4.8, on(4.8, -83), -82.6, 'y', 12, 'grey'); F.handwheel(.28, sg*4.8, on(4.8, -83)+.86, -82.6, ax='y', mat='dark', knob=False)
        # smoke floats' racks right aft
        for z in (-96.0, -97.4): x = sg*(ME(z)-.75); F.box(.5, .1, 1.1, x, on(3, z)+.06, z, .02, 'grey'); [F.cyl(.24, .8, x, on(3, z)+.35, z+e, 'x', 16, .02, 'dark') for e in (-.28, .28)]
    F.cable([(1.2+i*.26, on(2, -92)+.13, -88.8-i*.55) for i in range(10)], .078); F.lathe([(.46, 0), (.46, .13), (.31, .24), (.2, .24), (.2, .02), (0, .02)], 1.2, on(1.2, -88.4), -88.4, 'y', 22, 'grey')
    z = -76.0; v = on(0, z); F.loft([[(-.7, v, z-1.2), (.7, v, z-1.2), (.7, v+.46, z-1.2), (0, v+.86, z-1.2), (-.7, v+.46, z-1.2)], [(-.7, v, z+1.2), (.7, v, z+1.2), (.7, v+.46, z+1.2), (0, v+.86, z+1.2), (-.7, v+.46, z+1.2)]], 'wood')
    for q in (-1, 1):
        for e in (-.78, -.26, .26, .78): F.push(T(q*.35, v+.665, z+e) @ RZ(q*-.52)); F.cube(.46, .03, .42, 0, .0, 0, 'wood'); F.cube(.35, .03, .31, 0, .02, 0, 'glass'); F.pop()
    K_.lines(F, FR(-47), FR(-96.6), 1.75); K_.gear(F, [FR(z) for z in (-54, -66, -78, -88, -95)], [FR(z) for z in (-59, -72, -92)]); o = [(ME(z)-.12, z) for z in (-96.6, -98.8, -100.6, -101.8, -102.5)]; lines_on(F, o+[(0, -102.8)]+[(-x, z) for x, z in o[::-1]], on, every=1.6)
    a = -101.6; F.tube([(0, on(0, a), a), (0, on(0, a)+5.6, a-1.4)], .055, 9, 'grey'); [F.rod((q*.65, on(.65, a), a+1.1), (0, on(0, a)+2.0, a-.45), .028, 5, 'grey') for q in (-1, 1)]; F.lathe([(.09, 0), (.09, .1), (0, .15)], 0, on(0, a)+5.6, a-1.4, 'y', 10, 'grey')


# ---- her rigging ----------------------------------------------------------------------------------------------------------------------------------
def rigging(out):
    w = P('Rigging'); out.append(w); zf, zm = 18.9, -16.37
    span(w, (0, 39.6, zf), (0, 49.6, zm), .6); span(w, (0, 33.6, 23.5), (0, on(0, 98)+4.4, 100.6), 1.3); span(w, (0, 25.6, -31.4), (0, on(0, -100)+5.4, -102.8), 1.1); span(w, (0, 26.0, -31.4), (0, 45.4, zm), .5)
    for q in (-1, 1):
        for a, b in ((5.2, 6.8), (3.6, 4.6)): span(w, (q*a, 37.1, zm), (q*b, TB+.05, 20.4), .8)
        span(w, (q*2.6, 34.6, zf), (q*2.4, 37.1, zm), .6); span(w, (q*4.6, 37.1, zm), (q*1.8, 24.1, -31.5), .5)
        w.rod((q*.2, 36.4, zm-.2), (q*4.6, D1+.05, -21.8), .018, 4, 'rail'); w.rod((q*.15, 33.0, zf-.1), (q*2.4, FL+.95, 14.2), .015, 4, 'rail'); w.rod((q*.15, 38.4, zf), (q*3.6, TB+1.3, 20.2), .013, 4, 'rail')
        for t in (.45, .6, .75, .9): w.rod((q*7.2*t, TB-.15, 20.4), (q*(4.6+1.4*(t-.45)), D2+1.1, 18.4+t), .008, 3, 'rail'); w.rod((q*5.3*t, 36.9, zm), (q*(3.2+1.6*(t-.45)), D2+.9, -22.4), .008, 3, 'rail')


PARTS = [underwater, sides, forecastle, barbettes, deck_one, bridge, tower_, funnel, boats, cranes_, hangar, mainmast, after_house, waist, quarterdeck, rigging]
