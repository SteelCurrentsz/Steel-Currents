"""Steel Currents: Naval Battles. KMS Admiral Graf Spee as she sailed in August 1939: six 28 cm in two
triples, eight 15 cm in single shields, six 10.5 cm in three twins, eight 3.7 cm in four, ten single 2 cm
and two fourfold banks of 53.3 cm tubes on her quarterdeck.

*Off photographs*: her tower with its flat sloping plates, its wings and windows (NH 81110, NH 104024,
NH 51981-A), her turrets, the step down to her quarterdeck and the ladder there (NH 80897), her after house
and rangefinder (NH 80976), her open bridge round the conning tower (NH 51983-A), the lamps' platform on
her funnel (NH 51991-A), the housings of her tubes (NH 80974). *Off her published profile and plan*: where
everything stands along her and how high. *Worked out*: the fittings of her walls. Her kit is her navy's
(kriegsmarine.py). Everything in metres: z from her middle, y from her waterline. Her sister Scheer
(scheer.py) is built on her."""
from common import *
from hullform import FT
from panzer_lines import L, STATIONS, STERN, M as FEET, F as FR, ZB
from parts import bilge_keel, rudder
from usn_cruiser import pole, yard_on
from usn_battleship import side, light_shield
from decks import Deck, lockers
from kriegsmarine import *
import random
import kriegsmarine as km
import bismarck as bk
from bismarck import fit, footband, knees, shield, wall_at, arc_in, capstan
import fine as fn


class Decks(Deck):
    def MD(s, x, z): return s.L.deck(x, z)


K_ = Decks(L, .018); MD, ME = K_.MD, K_.ME; SH = L.sheer_at
def on(x, z): return MD(x, z)
UP = lambda x, z: L.deck(x, z, True)                                     # her quarterdeck, whichever side of the break
D1, D2, D3, D4 = 8.45, 11.1, 13.3, 15.5                                  # superstructure deck, the bridge deck round her conning tower, her lower and upper bridge wings
LS, TB, RF = 19.8, 23.2, 25.55                                                # the lamp's stage before her tower, the foretop, the foot of its rangefinder's hood
FL, FU = 16.6, 20.5                                                             # her funnel's platform, its lip

# ---- her mountings ------------------------------------------------------------------------------------------
KINDS = km.KINDS
TT = [(49.7, 6.62), (-43.8, 6.58)]
S15 = [(7.95, 20.4, 0), (8.93, 13.85, 0), (8.98, -7.65, pi), (7.85, -14.6, pi)]
S10 = (8.93, 7.82); S10C = -32.15
S37 = [(4.3, 28.1, D2, .6), (4.25, -21.7, D1, pi/2)]
S2 = [(3.35, 7.3, FL, .9), (4.05, 1.7, FL, pi/2), (6.6, -30.2, None, 2.0), (5.0, -53.6, None, 2.5), (1.7, -83.6, None, 2.8)]
TUBES = (3.75, -71.0)


def seats():
    S = [('t28c28', 'Turret_1', 0, TT[0][1], TT[0][0], 0), ('t28c28', 'Turret_2', 0, TT[1][1], TT[1][0], pi)]
    for sg, s in ((1, 'P'), (-1, 'S')):
        for i, (x, z, a) in enumerate(S15): S.append(('s15m', f'Six_{s}{i+1}', sg*x, on(x, z)+.02, z, a))
        S.append(('dp105', f'Ten_{s}', sg*S10[0], D1+.45, S10[1], 0))
        for i, (x, z, v, a) in enumerate(S37): S.append(('aa37d', f'Flak37_{s}{i+1}', sg*x, v+.06, z, sg*a))
        for i, (x, z, v, a) in enumerate(S2): S.append(('aa20', f'Flak20_{s}{i+1}', sg*x, (on(x, z) if v is None else v)+.03, z, sg*a))
        S.append(('tt4h', f'Tubes_{s}', sg*TUBES[0], on(*TUBES)+.12, TUBES[1], pi))
    return S+[('dp105', 'Ten_C', 0, D1+.45, S10C, pi)]


SEATS = seats()
SHEET = {'main': ['t28c28'], 'sec': ['s15m'], 'names': ['Anton', 'Bruno'], 'on': {}, 'aa': [
    ('dp105', '10.5 cm SK C/33', 105, 4.2, 6400, 'dp', (-.14, 1.396), ['Her three 10.5 cm twins: one a side abreast her funnel, out at her side, and one on her after house.'], 'dp'),
    ('aa37d', '3.7 cm SK C/30', 37, .75, 3200, 'aa37', (-.157, 1.484), ['Four 3.7 cm twins: two before her tower, two on her after house.']),
    ('aa20', '2 cm C/30', 20, .12, 1900, 'aa1', (-.192, 1.571), ['Ten single 2 cm: four on her funnel\'s platform, the rest on her decks aft.'])]}
VIEWS = {'plan': ((-900, 14, -2), (0, 16, -2), 6.0), 'bow': ((76, 28, 152), (0, 8, 26), 32), 'quarter': ((-78, 34, -156), (0, 7, -26), 32), 'port': ((280, 16, 0), (0, 10, 0), 40), 'stbd': ((-280, 16, 0), (0, 10, 0), 40), 'top': ((0, 280, 0), (0, 0, .01), 40),
         'bridge': ((27, 18, 62), (0, 15, 24), 34), 'towr': ((11, 21, 52), (0, 18, 22), 30), 'towr2': ((-24, 28, 4), (0, 18, 20), 38), 'brg': ((14, 25, 46), (0, 12, 30), 40), 'mid': ((38, 24, 12), (0, 9, -2), 50), 'mid2': ((-36, 24, -30), (0, 9, -8), 46), 'after': ((28, 20, -56), (0, 10, -30), 42),
         'side': ((50, 9, 6), (8, 7, 4), 46), 'step': ((24, 12, -76), (2, 5, -52), 40), 'qdk': ((-20, 20, -108), (0, 4, -72), 42), 'stern': ((22, 12, -118), (0, 3, -80), 36), 'under': ((34, -14, -120), (0, -4, -70), 32), 'fcsl': ((18, 20, 104), (0, 7, 72), 42), 'stem': ((14, 6, 118), (0, 3, 86), 34), 'fun': ((20, 26, -6), (0, 16, 4), 40), 'ast': ((0, 14, -190), (0, 10, 0), 16)}
LAMPS = []
X_ = lambda s: 'x+' if s > 0 else 'x-'


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=40, up=8, across=12); H.crease = 40; out.append(H); LAMPS.clear()
    dk(top, lambda z: 'wood' if z < 84.5 else 'deck'); dk(low, lambda z: 'wood')
    for f in PARTS: f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t28c28': 28, 's15m': 28, 'dp105': 30, 'tt4h': 35})


# ---- below her waterline -------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); m = FEET
    K_.screws(K, [(3.0*m, FR(-54.5), 2.6*m, 3.65*m, FR(-77.0), 2.55*m, ((FR(-75.2), 1.6*m, 4.3*m),), 9.0)])
    # her one rudder, hung under the end of her deadwood
    rudder(K, [(-6.05, -79.0), (-4.2, -79.0), (-1.9, -78.9)], [(-6.05, -84.6), (-4.4, -85.2), (-1.75, -85.2)], .72, x=0); K.lathe([(.5, -2.6), (.5, -1.0)], 0, 0, -80.6, 'y', 20, 'hull')
    bilge_keel(K, L, -30, 34, y=lambda z: -5.95+.0011*abs(z)**1.7, d=.7)


# ---- on her side ---------------------------------------------------------------------------------------------------------
def sides(out):
    F = P('Hull_Fittings'); out.append(F); F.tube([(0, y, L.z(L.stem((y-L.base)/FT))+.02) for y in [lerp(-6.2, 6.3, i/22) for i in range(23)]], .09, 8, 'hull')
    up = [lerp(ZB, 92.2, i/110) for i in range(111)]; lo = [lerp(-92.4, ZB-.05, i/50) for i in range(51)]
    for sg in (1, -1):
        for zz in (up, lo): F.tube([(sg*(ME(z)+.012), SH(z)+.012, z) for z in zz], .05, 6, 'grey'); F.tube([(sg*(ME(z)-.28), MD(ME(z)-.28, z)+.045, z) for z in zz[2:-2]], 1, mat='grey', sq=(.05, .09))
        # her belt's upper edge standing out of her side, swept down at its ends, the rubbing strake over it
        q = [(sg*(L.half(z, v)+.05), v, z) for z, v in [(66.5, .2), (64.5, .9), (62, 1.75), (59.5, 2.1)]+[(z, 2.15) for z in range(56, -57, -4)]+[(-59, 2.0), (-61, 1.2), (-62.5, .3)]]; F.tube(q, 1, mat='grey', sq=(.16, .16))
        [F.tube([(sg*(L.half(z, v)+.008), v, z) for v in (.35, 1.2, 2.05)], .018, 4, 'grey') for z in range(-54, 58, 7)]
        # two rows of scuttles with their eyebrows
        for z0, z1, n, v in ((-55, 84, 70, 1.05), (-24, 80, 42, 3.1), (-88, -60, 17, 1.0)):
            for z in [lerp(z0, z1, i/(n-1)) for i in range(n)]:
                y = SH(z)-v; side_port(F, L, sg, z, y, .15); x = L.half(z, y+.2); F.tube([(sg*(x+.02), y+.19-abs(e)*.35, z+e) for e in (-.2, -.1, 0, .1, .2)], .02, 4, 'grey')
        for z in (74, 58, 34, 16, -6, -34, -66):                                       # rungs up her side
            v = .5
            while v < SH(z)-.35: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.11), v, z-.2), (sg*(x+.11), v, z+.2), (sg*(x-.02), v, z+.2)], .016, 4, 'rail'); v += .36
        for z in (66, 44, 28, 9, -12, -28, -46, -58, -72): h = min(SH(z)-.5, 4.6); F.tube([(sg*(L.half(z, h)-.05), h, z), (sg*(L.half(z, h)+.09), h-.1, z), (sg*(max(L.half(z, 1.9), L.half(z, 2.15)+.1)+.09), 2.35, z)], .045, 6, 'grey')
        # her boat boom and her accommodation ladder, triced up along her
        for z0, z1, v in ((41, 30, 3.6), (-29, -38, 3.6)): q = [(sg*(L.half(z, v)+.2), v, z) for z in [lerp(z0, z1, i/7) for i in range(8)]]; F.tube(q, .11, 10, 'wood'); [F.cube(.36, .1, .14, a-sg*.12, b-.15, c, 'grey') for a, b, c in q[::3]]
        z0, z1 = -44.5, -51.0; x, v = sg*(ME(-47.5)+.45), 4.75; F.stairs((x, v-.03, z0), (x, v+.03, z1), .74); [F.beam((sg*(ME(e)-.3), v-.16, e), (x+sg*.4, v-.12, e), .08, .1, 'grey') for e in (z0-.4, -47.5, z1+.4)]
        # an anchor either bow in its hawse, a second to port: a wide ring standing off the flare, the stockless anchor hove up into it
        for z in ((84.6, 88.0) if sg > 0 else (84.6,)):
            v = SH(z)-1.7; x = L.half(z, v); a = math.atan2(L.half(z-.6, v)-L.half(z+.6, v), 1.2); b = math.atan2(L.half(z, v+.5)-L.half(z, v-.8), 1.3)
            with F.at(T(sg*(x+.1), v, z) @ RY(sg*(pi/2-a)) @ RX(b)):
                F.lathe([(.8, -.26), (.98, -.1), (.98, .05), (.78, .15), (.68, .02), (.68, -.22)], 0, .1, 0, 'z', 28, 'grey'); F.lathe([(.68, 0), (0, 0)], 0, .1, 0, 'z', 22, 'black'); F.beam((0, .15, .1), (0, -1.35, .18), .24, .22, 'dark'); F.box(1.55, .34, .3, 0, -1.4, .2, .06, 'dark')
                for q in (-1, 1): F.side([(.06, -1.35), (.36, -1.35), (.32, -.6), (.2, -.32), (.08, -.6)], .24, q*.6, mat='dark')
        # her side cut down in a sweep from the forecastle deck to the quarterdeck
        n = 14; pts = [(ZB+.02, SH(ZB))]+[(lerp(ZB, ZB-3.6, t), lerp(SH(ZB), L.main_y(ZB)+.02, 1-(1-t)**2.1)) for t in [i/n for i in range(1, n+1)]]; V = []
        for z, y in pts: V += [(sg*(L.half(z, y)+.0), y, z), (sg*(L.half(z, L.main_y(z))-.0), L.main_y(z)-.02, z)]
        fs = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(n)]; F.add(V, [f if sg > 0 else f[::-1] for f in fs], 'grey'); V2 = [(x-sg*.05, y, z) for x, y, z in V]; F.add(V2, [f[::-1] if sg > 0 else f for f in fs], 'grey'); F.tube([V[2*i] for i in range(n+1)], .05, 6, 'grey')


# ---- her forecastle ---------------------------------------------------------------------------------------------------------
def forecastle(out):
    F = P('Forecastle'); out.append(F); X, Z = 2.15, 67.6
    for sg in (1, -1):
        h, w = (sg*2.1, 84.8), (sg*X, Z+1.3); n = 26; F.cable([(lerp(h[0], w[0], i/n), on(2.1, lerp(h[1], w[1], i/n))+.13, lerp(h[1], w[1], i/n)) for i in range(n+1)]+[(sg*(X-.4), on(2, Z-1.4)+.28, Z-1.4), (sg*1.5, on(1.5, Z-2.4)+.2, Z-2.8)], .09)
        F.cable([(lerp(sg*(ME(84.8)-.2), h[0], i/3), on(2.3, 84.8)+.15, 84.8) for i in range(4)], .09); F.lathe([(.55, 0), (.55, .14), (.4, .26), (.26, .26), (.26, .02), (0, .02)], sg*1.5, on(1.5, Z-3.1), Z-3.1, 'y', 24, 'grey'); capstan(F, sg*X, Z, .92)
        for z in (82.6, 78.6, 73.4): F.box(.46, .3, .9, sg*2.12, on(2.1, z)+.17, z, .04, 'grey'); F.beam((sg*2.12, on(2.1, z)+.28, z), (sg*2.12, on(2.1, z)+.6, z-.36), .07, .07, 'dark')
        for z, x in ((76.0, 1.0), (65.4, 4.2)): F.lathe([(.13, 0), (.1, .75), (0, .77)], sg*x, on(x, z), z, 'y', 12, 'grey'); F.handwheel(.28, sg*x, on(x, z)+.86, z, ax='y', mat='dark', knob=False)
        for z, x, r, hh in ((87.6, 1.0, .28, .8), (71.4, 3.9, .42, 1.0), (66.0, 5.6, .46, 1.05), (61.0, 6.6, .4, 1.0), (43.0, 7.6, .44, 1.05), (54.4, 6.8, .38, .95), (80.4, 1.0, .28, .8), (38.4, 7.9, .4, .95)): mushroom(F, sg*x, on(x, z), z, r*.72, hh*.66) if free(x, z) else None
        hatch(F, sg*3.9, on(3.9, 62.0), 62.0, 1.05, 1.45); hatch(F, sg*6.3, on(6.3, 46.6), 46.6, 1.05, 1.45); paravane_(F, sg*6.5, on(6.5, 57.6)+.6, 57.6, 0.0); F.locker(sg*5.4, on(5.4, 59.4), 59.4, 1.5, .9, .55, sg*pi/2, 'grey')
        x, z = sg*(ME(80)-.6), 80; v = on(3.6, z); F.lathe([(.18, 0), (.18, .08), (.11, .28), (.1, .85), (0, .85)], x, v, z, 'y', 14, 'grey'); F.tube([(x, v+.2, z), (x, v+2.1, z), (x+sg*.2, v+2.5, z), (x+sg*.75, v+2.7, z), (x+sg*1.25, v+2.6, z)], .075, 9, 'grey')
        # the smaller breakwater's wing abreast her barbette
    q = [(7.0, 60.4), (4.6, 62.4), (2.2, 64.1), (0, 64.9)]; q = q+[(-a, b) for a, b in q[:-1][::-1]]; top = lambda a, b: on(a, b)+1.2-.03*abs(a); F.wall(q, lambda a, b: on(a, b)-.05, top, .06); F.tube([(a, top(a, b), b) for a, b in q], .05, 6, 'grey')
    for (a, b), (c, d) in zip(q, q[1:]):
        for t in (.16, .4, .64, .88): x, z = lerp(a, c, t), lerp(b, d, t); F.push(T(x, on(x, z), z-.05)); F.side([(0, 0), (0, .9), (-.12, .9), (-.85, .06), (-.85, 0)], .05, 0, mat='grey'); F.pop()
    for z, w, l in ((70.8, 1.3, 1.6), (60.2, 1.0, 1.4)): F.loft([[(-w*.5, on(0, z)+.02, z-l*.5), (w*.5, on(0, z)+.02, z-l*.5), (w*.5, on(0, z)+.6, z-l*.5), (-w*.5, on(0, z)+.6, z-l*.5)], [(-w*.5, on(0, z)+.02, z+l*.3), (w*.5, on(0, z)+.02, z+l*.3), (w*.5, on(0, z)+.48, z+l*.3), (-w*.5, on(0, z)+.48, z+l*.3)], [(-.06, on(0, z)+.02, z+l*.9), (.06, on(0, z)+.02, z+l*.9), (.06, on(0, z)+.1, z+l*.9), (-.06, on(0, z)+.1, z+l*.9)]], 'grey'); [F.beam((e*w*.5, on(0, z)+.61, z-l*.48), (e*w*.5, on(0, z)+.49, z+l*.28), .05, .05, 'dark') for e in (-.8, -.4, 0, .4, .8)]
    F.lathe([(.45, -.36), (.52, -.22), (.52, .22), (.45, .36), (.33, .28), (.33, -.28), (.45, -.36)], 0, on(0, 91.4)+.36, 91.6, 'z', 24, 'grey'); a, b = 90.4, on(0, 90.4); F.tube([(0, b, a), (0, b+5.0, a+.2)], .05, 8, 'grey'); [F.rod((q*.42, b, a-.8), (0, b+2.2, a+.08), .025, 5, 'grey') for q in (-1, 1)]; F.lathe([(.08, 0), (.08, .08), (0, .12)], 0, b+5.0, a+.2, 'y', 10, 'grey')
    K_.lines(F, FR(41), FR(91), 1.8); K_.gear(F, [FR(z) for z in (87, 78, 69, 58)], [FR(z) for z in (83, 72, 55)])


# ---- the rings under her turrets ---------------------------------------------------------------------------------------------
def barbettes(out):
    A = P('Barbettes'); out.append(A)
    for z, y1 in TT:
        K_.barbette(A, FR(z), y1-.28, 4.7, 4.75); fd = 1 if z > 0 else -1; A.lathe([(4.81, on(4.8, z)-.3), (4.81, on(4.8, z)+.28), (4.77, on(4.8, z)+.28)], 0, 0, z, 'y', 64, 'dark')
        [ready_box(A, s*4.0, on(4.0, z+fd*6.4), z+fd*6.4, 1.2, .75, .55, 0) for s in (1, -1)]


# ---- her superstructure deck and the houses under it ----------------------------------------------------------------------------
FWD = [(3.4, 17.2), (5.4, 17.6), (5.4, 34.6), (1.95, 40.7), (0, 40.75)]                     # port half: the house round her tower's foot, tapering to Anton
MIDH = [(3.4, 17.2), (3.4, 8.6), (5.1, 8.2), (5.1, -3.2), (5.6, -3.6), (5.6, -8.9), (4.85, -9.2), (3.75, -10.4)]
AFTH = [(3.75, -10.4), (3.75, -18.9), (5.3, -19.6), (5.3, -23.4), (4.8, -24.0), (4.8, -28.9), (3.8, -29.6), (3.8, -32.3), (1.95, -35.1), (0, -35.15)]
HOUSE = [(x, z) for x, z in reversed(FWD)][:-1]+MIDH[:-1]+AFTH                              # bow to stern, port side
HP = HOUSE[::-1]                                                                                       # and stern to bow, as the walls' fittings want it


def deck_one(out):
    A = P('Superstructure_Deck'); out.append(A); o = mirror(HP); A.prism(o, lambda x, z: on(x, z)-.06, D1-.06, 'grey', bottom=False, top=False); A.tube([(x*1.002, on(x, z)+.05, z) for x, z in o], .05, 5, 'dark', closed=True); footband(A, o, on)
    # the deck itself, run out past the wall here and there: over the boats' skids abaft her tower, round the 3.7 cm aft, at her sides
    E = [(1.95, -35.45), (3.95, -32.5), (3.95, -29.9), (5.0, -29.1), (5.0, -24.2), (5.75, -23.7), (5.75, -19.4), (4.3, -18.6), (4.3, -10.5), (5.9, -9.2), (5.9, -3.3), (5.4, -2.9), (5.4, 8.5), (5.4, 17.3), (5.7, 17.5), (5.7, 34.7), (2.1, 41.0), (0, 41.05)]; deck_plate(A, mirror(E), D1, .1, 'wood')
    def w(z0, z1): return next(i for i in range(len(HP)-1) if abs(HP[i][1]-z0) < .05 and abs(HP[i+1][1]-z1) < .05)
    a, b, c, d, e, f, g, h, k = w(-35.1, -32.3), w(-28.9, -24.0), w(-23.4, -19.6), w(-18.9, -10.4), w(-8.9, -3.6), w(-3.2, 8.2), w(8.6, 17.2), w(17.6, 34.6), w(34.6, 40.7)
    fit(A, HP, on, D1-.1, [(a, .3, 's'), (a, .7, 'g'), (b, .15, 's'), (b, .45, 'd'), (b, .72, 's'), (b, .9, 'h'), (c, .25, 's'), (c, .72, 's'), (d, .08, 's'), (d, .22, 'd'), (d, .36, 's'), (d, .5, 'g'), (d, .6, 'g'), (d, .76, 's'), (d, .9, 'd'),
        (e, .2, 's'), (e, .5, 'd'), (e, .8, 's'), (f, .07, 's'), (f, .18, 'g'), (f, .28, 'g'), (f, .4, 'd'), (f, .53, 's'), (f, .64, 'b'), (f, .75, 's'), (f, .9, 'd'), (g, .15, 's'), (g, .35, 's'), (g, .6, 'd'), (g, .82, 's'),
        (h, .06, 's'), (h, .14, 's'), (h, .23, 'd'), (h, .33, 's'), (h, .42, 'g'), (h, .5, 'g'), (h, .59, 's'), (h, .68, 'd'), (h, .78, 's'), (h, .87, 's'), (h, .95, 'w'), (k, .2, 's'), (k, .42, 'd'), (k, .62, 's'), (k, .85, 's')])
    for sg in (1, -1):
        # the stand of the 10.5 cm pair, a house of its own out at her side and the bridge of plate across to it
        x, z = S10; s = side([(7.1, 4.9), (10.1, 4.9), (10.15, 9.9), (7.1, 9.9)], sg); A.prism(s, lambda a, b: on(a, b)-.05, D1-.06, 'grey', bottom=False, top=False); footband(A, s, on)
        o_ = side([(5.3, -2.2), (6.7, -2.0), (7.1, .4), (7.3, 2.6), (7.3, 4.5), (10.75, 4.5), (10.95, 5.2), (10.95, 9.9), (10.3, 10.9), (7.4, 10.9), (6.3, 8.4), (5.3, 7.2)], sg); deck_plate(A, o_, D1+.005, .11, 'wood')
        for e_ in (5.6, 7.4, 9.2): bracket(A, (sg*10.1, e_), (sg*10.9, e_), D1-.1, .9, .06)
        for z_ in (-1.0, 1.2, 3.4): bracket(A, (sg*5.1, z_), (sg*6.9, z_), D1-.1, .8, .05)
        A.push(T(sg*8.6, 0, 9.9)); A.door(0, on(8.6, 9.9)+.16, 0, 'z+', .7, 1.6); A.pop(); [A.port(sg*10.12, on(10, z_)+1.55, z_, X_(sg), .16) for z_ in (6.2, 8.6)]
        lines_on(A, side([(7.25, 2.4), (7.25, 4.6), (10.7, 4.6), (10.88, 5.25), (10.88, 9.85), (10.25, 10.8), (7.45, 10.8), (6.4, 8.5)], sg), D1, every=1.2)
        A.lathe([(1.62, -.02), (1.62, .28), (1.5, .36), (1.5, .45), (0, .45)], sg*x, D1, z, 'y', 40, 'grey'); A.bolts(24, 1.56, sg*x, D1+.36, z, r=.025)
        A.lathe([(.95, -.02), (.95, .06), (0, .06)], sg*S37[1][0], D1, S37[1][1], 'y', 32, 'grey')
        # ladders up to it from her upper deck, ventilators, lockers, reels
        for x_, z0, z1 in ((6.45, 34.4, 32.2), (6.6, -26.6, -24.5), (6.4, -12.6, -10.6)): A.stairs((sg*x_, on(x_, z0), z0), (sg*x_, D1, z1), .68)
        deck_plate(A, side([(5.6, 31.1), (6.85, 31.1), (6.85, 32.25), (5.6, 32.25)], sg), D1-.003, .09); lines_on(A, side([(6.8, 32.2), (6.8, 31.15), (5.75, 31.15)], sg), D1, every=1.0)
        for x_, z_, r, hh in ((4.8, 19.4, .34, .95), (4.4, 32.6, .36, .95), (4.5, -26.2, .34, .9), (3.3, -13.4, .34, .95), (4.7, 5.6, .34, .9), (4.6, -6.6, .38, .95), (2.6, 37.6, .32, .85), (3.1, -31.0, .3, .8)): mushroom(A, sg*x_, D1, z_, r*.8, hh)
        for x_, z_, a_ in ((9.6, 10.35, 0), (4.6, 25.0, sg*pi/2), (4.4, -28.3, 0), (3.6, -17.2, sg*pi/2), (5.0, 1.6, sg*pi/2), (5.1, -24.0, 0)): ready_box(A, sg*x_, D1, z_, 1.1, .85, .5, a_)
        for x_, z_, yw in ((4.9, 7.6, .4), (3.4, -11.6, 2.4), (4.7, 23.0, 1.2)): cowl(A, sg*x_, D1, z_, sg*yw, .27, 1.5)
        for x_, z_ in ((4.6, -18.0), (5.0, 29.4)): hosereel(A, sg*x_, D1, z_, sg*pi/2, .34, .52)
    A.lathe([(1.62, -.02), (1.62, .28), (1.5, .36), (1.5, .45), (0, .45)], 0, D1, S10C, 'y', 40, 'grey'); A.bolts(24, 1.56, 0, D1+.36, S10C, r=.025)
    holes = [(s*x_, z_, r) for s in (1, -1) for x_, z_, r in ((6.4, 31.7, 1.3), (5.0, -24.6, 1.5), (4.4, -10.6, 1.4), (5.5, 2.6, 5.0), (S15[0][0]-2.6, S15[0][1], .4))]
    rails(A, [(x*.985, z) for x, z in outset(mirror(E), -.1, True)], D1, holes=holes, every=1.7)


# ---- her bridge: the house before the tower, her conning tower and its open bridge ------------------------------------------------
BO = [(3.05, 24.0), (3.05, 25.6), (4.75, 26.2), (4.75, 30.2), (3.05, 31.0), (3.05, 38.0), (1.8, 40.0), (0, 40.05)]
CT = [(1.25, 31.7), (1.8, 32.4), (1.85, 34.6), (1.55, 36.0), (.85, 36.8), (0, 37.0)]


def bridge(out):
    B = P('Bridge'); out.append(B); B.crease = 24; o = mirror(BO); B.prism(o, D1-.01, D2-.06, 'grey', bottom=False, top=False); B.tube([(x*1.003, D1+.05, z) for x, z in o], .045, 5, 'dark', closed=True); footband(B, o, D1)
    fit(B, BO, D1, D2-.1, [(2, .22, 's'), (2, .5, 'd'), (2, .8, 's'), (4, .08, 's'), (4, .22, 's'), (4, .36, 'd'), (4, .5, 's'), (4, .64, 'g'), (4, .78, 's'), (4, .92, 's'), (5, .5, 's'), (6, .55, 's')])
    # the bridge deck: a stand for a 3.7 cm pair either side, forward the open bridge with its bulwark
    E = [(3.3, 23.6), (4.2, 25.2), (5.6, 26.0), (6.15, 27.2), (6.15, 29.2), (5.5, 30.4), (3.9, 31.2), (3.5, 31.8), (3.6, 33.0), (3.6, 38.0), (2.1, 40.55), (0, 40.6)]; deck_plate(B, mirror(E), D2, .11, 'wood'); knees(B, [(4.75, 26.4), (4.75, 30.1)], D2-.1, 1.25, 1.2, .8); knees(B, [(3.05, 32.0), (3.05, 37.8)], D2-.1, .5, 1.6, .5)
    f = [(3.55, 33.0), (3.55, 38.0), (2.07, 40.5), (0, 40.55)]; f = f+[(-a, b) for a, b in f[:-1][::-1]]; shield(B, f, D2-.1, D2+1.3, every=1.0); windscreen(B, f, D2+1.3, .18, .3); B.tube([(x, D2+.62, z) for x, z in outset(f, .03)], .02, 5, 'grey')
    for sg in (1, -1):
        r = side([(3.75, 31.35), (5.5, 30.45), (6.1, 29.2), (6.1, 27.2), (5.55, 26.08), (4.2, 25.3)], sg); shield(B, r, D2-.1, D2+1.0, every=1.0); B.lathe([(.95, -.02), (.95, .06), (0, .06)], sg*S37[0][0], D2, S37[0][1], 'y', 32, 'grey'); [ready_box(B, sg*x, D2, z, .8, .7, .38, a) for x, z, a in ((3.4, 26.4, sg*pi/2), (3.6, 30.6, sg*.5))]
        # what stands along the inside of the bulwark: aiming posts, boxes of telephones, voice pipes, chart tables
        for z, a in ((34.0, 1.3), (37.2, .9)): target_post(B, sg*3.05, D2, z, sg*a)
        for z, k in ((35.0, 0), (35.8, 1), (36.5, 0)): stand_box(B, sg*3.3, D2, z, sg*-pi/2, k)
        voicepipes(B, sg*2.3, D2, 39.7, pi-sg*.55, 3); phone(B, sg*3.5, D2+.65, 33.6, sg*-pi/2); lookout(B, sg*1.5, D2, 39.6, sg*.35); signal12(B, sg*3.0, D2, 32.6, sg*pi/2, 1.3); duckboard(B, sg*2.6, D2, 35.4, .7, 3.0); B.locker(sg*1.1, D2, 38.3, .8, .75, .42, 0, 'grey'); speaker(B, sg*3.35, D2+1.1, 38.0, sg*.7)
        B.stairs((sg*3.9, D1, 24.9-.5), (sg*3.9, D2, 22.6), .62) if False else B.rungs(sg*3.05, D1+.3, D2-.2, 33.4, X_(sg), .42, .33, .12); [B.box(.34, .28, .2, sg*2.75, D2+1.05, z, .03, 'dark') for z in (38.6,)]
    pelorus(B, 0, D2, 39.4); duckboard(B, 0, D2, 38.9, 2.2, .7); B.rungs(0, D1+.4, D2-.3, 40.05, 'z+', .42, .33, .12)
    # her conning tower: an armoured drum of flat bent plates, slits right round, the flat roof with its periscopes; the forward 7 m rangefinder across its after end
    r = lambda k, v: [(x*k, v, 34.2+(z-34.2)*k) for x, z in mirror(CT)]; top = D2+1.75; B.loft([r(1, D2-.02), r(1, top-.12), r(.965, top), r(.6, top+.03)], 'grey'); B.tube(r(1.004, top-.12), .035, 5, 'grey', closed=True); footband(B, [(x, z) for x, _, z in r(1, 0)], D2)
    for i, ts in ((1, (.3, .75)), (2, (.5,)), (3, (.5,)), (4, (.55,))):
        for t in ts:
            for sg in (1, -1):
                with B.at(wall_at(B, D2+1.3, CT, i, t, sg)): B.box(.6, .22, .13, 0, 0, .02, .03, 'grey'); B.cube(.46, .09, .03, 0, 0, .085, 'black'); B.cube(.7, .04, .18, 0, .16, .06, 'grey')
    for x, z in ((0, 36.1), (.8, 35.5), (-.8, 35.5), (1.05, 34.2), (-1.05, 34.2), (.45, 34.9), (-.45, 34.9)): B.lathe([(.24, -.02), (.24, .06), (.15, .1), (.13, .3), (.19, .34), (.19, .52), (.13, .58), (0, .6)], x, top+.02, z, 'y', 16, 'grey'); B.cube(.2, .1, .03, x, top+.46, z+.18, 'glass')
    B.lathe([(1.02, 0), (1.02, .1), (.86, .16), (.86, .42), (0, .42)], 0, top, 32.75, 'y', 32, 'grey'); rangetube(B, 0, top+.72, 32.75, 3.6, .3, box=(1.1, .72, .9))
    # the director for her 15 cm on its column between the conning tower and the tower
    z = 28.55; B.lathe([(1.0, 0), (1.0, .1), (.78, .2), (.74, 1.5), (.95, 1.75), (.95, 1.9), (0, 1.9)], 0, D2, z, 'y', 36, 'grey'); hood15(B, 0, D2+1.9, z)
    for sg in (1, -1): B.push(T(0, 0, z) @ RY(sg*2.2)); B.rungs(0, D2+.3, D2+1.7, .76, 'z+', .38, .33, .1); B.pop(); mushroom(B, sg*1.9, D2, 26.4, .24, .7); hatch(B, sg*1.7, D2, 30.6, .8, .9)


def rangetube(p, x, y, z, half, r, box=(1.2, .8, .9), yaw=0.0):
    """A long rangefinder on its cradle: the tube in its joints, the end boxes and their glasses, the seats' housing at the middle."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.box(box[0], box[1], box[2], 0, 0, -.05, .06, 'grey'); p.box(.5, .24, .14, 0, .05, box[2]/2-.02, .03, 'dark')
        for q in (-1, 1):
            p.lathe([(r+.03, .3), (r+.03, .5), (r-.02, .53), (r-.02, half*.52), (r+.02, half*.53), (r+.02, half*.58), (r-.03, half*.6), (r-.03, half-.75), (r+.05, half-.72), (r+.05, half-.06), (r-.02, half), (0, half)], 0, 0, 0, 'x' if q > 0 else '-x', 22, 'grey')
            p.box(.5, r*1.05, .1, q*(half-.4), 0, r-.0, .02, 'grey'); p.cube(.36, r*.7, .02, q*(half-.4), 0, r+.055, 'glass'); p.tube([(q*.6, r+.12, -r*.4), (q*(half-.2), r+.12, -r*.4)], .014, 4, 'rail'); [p.rod((q*half*t, r-.04, -r*.35), (q*half*t, r+.12, -r*.4), .012, 4, 'rail') for t in (.25, .5, .75, .92)]


def hood15(p, x, y, z):
    """The small revolving hood of a 15 cm director: a bent plate body with a peaked roof, glasses out of either cheek."""
    with p.at(T(x, y, z)):
        o = [(.5, -.85), (.88, -.4), (.88, .45), (.5, .8)]; r = lambda k, v: [(a*k, v, b*k) for a, b in mirror(o)]; p.loft([r(.92, 0), r(1, .12), r(1, 1.15), r(.86, 1.42), r(.4, 1.5)], 'grey'); [p.tube(r(1.006, v), .018, 4, 'grey', closed=True) for v in (.14, 1.15)]
        for q in (-1, 1): p.lathe([(.2, 0), (.2, .26), (.16, .3), (.16, .5), (0, .5)], q*.86, .82, 0, 'x' if q > 0 else '-x', 16, 'grey'); p.cube(.18, .16, .02, q*1.2, .82, .175, 'glass'); p.push(T(q*.68, .8, .64) @ RY(q*.62)); p.box(.26, .26, .1, 0, 0, .02, .02, 'grey'); p.cube(.17, .17, .02, 0, 0, .08, 'glass'); p.pop()
        p.box(.36, .3, .1, 0, .84, .8, .02, 'grey'); p.cube(.26, .2, .02, 0, .84, .86, 'glass'); p.push(T(0, .2, -.85) @ RY(pi)); p.door(0, 0, 0, 'z+', .5, 1.0); p.pop(); p.lathe([(.11, 0), (.11, .16), (.2, .2), (.2, .28), (0, .34)], 0, 1.48, -.2, 'y', 14, 'grey')


def hood_(p, x, y, z, half=5.0, R=1.08, H=1.95, yaw=0.0, r=.33):
    """The hood of a long rangefinder: a tall drum with square shoulders on its flanks, the arms out of them to their end
    boxes, a grab rail under each (NH 81110, NH 80897)."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(R+.22, -.02), (R+.22, .1), (R+.05, .16), (R+.05, .3), (R-.05, .3)], ax='y', seg=44, mat='grey'); p.bolts(24, R+.14, 0, .1, 0, r=.022)
        p.lathe([(0, .3), (R, .3), (R, H), (R-.1, H+.1), (.3, H+.16), (0, H+.16)], ax='y', seg=44, mat='grey'); [p.tube([(math.cos(t)*(R+.004), v, math.sin(t)*(R+.004)) for t in [2*pi*k/44 for k in range(44)]], .018, 4, 'grey', closed=True) for v in (.42, H-.06)]
        for a in (.5, -.5, 2.6, -2.6): p.push(RY(a)); p.cube(.13, H-.5, .03, 0, (H+.36)/2, R, 'grey'); [p.lathe([(.02, .015), (0, .035)], 0, .5+.18*k, R, 'z', 5, 'grey') for k in range(int((H-.6)/.18)+1)]; p.pop()
        c = .3+(H-.3)*.56; S0 = R+.82
        for q in (-1, 1):
            sh = [(-.62, .5), (.55, .5), (.72, .8), (.72, H-.3), (.5, H-.12), (-.5, H-.12), (-.62, H-.3)]; ring = lambda X, k: [(q*X, c+(v-c)*k, w*k) for w, v in sh]; R_ = [ring(R*.6, 1), ring(S0-.16, .94), ring(S0, .8)]; p.loft(R_ if q > 0 else [t[::-1] for t in R_], 'grey'); p.tube(ring(S0-.15, .95), .02, 5, 'grey', closed=True)
            p.lathe([(r+.08, S0-.02), (r+.08, S0+.14), (r, S0+.17), (r, half*.62), (r+.035, half*.63), (r+.035, half*.7), (r-.02, half*.715), (r-.02, half-.8), (r+.06, half-.77), (r+.06, half-.05), (r, half), (0, half)], 0, c, .06, 'x' if q > 0 else '-x', 22, 'grey')
            p.box(.56, r*1.1, .1, q*(half-.42), c, .06+r, .02, 'grey'); p.cube(.42, r*.72, .02, q*(half-.42), c, .06+r+.06, 'glass')
            p.tube([(q*(S0+.1), c-r-.18, .06), (q*(half-.15), c-r-.18, .06)], .016, 5, 'rail'); [p.rod((q*X, c-r+.03, .06), (q*X, c-r-.18, .06), .012, 4, 'rail') for X in (S0+.2, lerp(S0, half, .5), half-.3)]
            p.push(T(q*.42, c+.12, 0) @ T(0, 0, math.sqrt(max(0, R*R-.176)))); p.box(.34, .3, .1, 0, 0, .0, .02, 'grey'); p.cube(.24, .2, .02, 0, 0, .06, 'glass'); p.cube(.4, .04, .18, 0, .18, .04, 'grey'); p.pop()
            for k in range(int((H-.6)/.3)): p.push(RY(q*2.05)); p.tube([(-.16, .55+.3*k, R-.02), (-.16, .55+.3*k, R+.1), (.16, .55+.3*k, R+.1), (.16, .55+.3*k, R-.02)], .013, 4, 'rail'); p.pop()
        p.push(T(0, .42, -R) @ RY(pi)); p.door(0, 0, -.01, 'z+', .55, 1.15); p.pop()


# ---- her tower: flat sloping plates, not a tube -----------------------------------------------------------------------------------
# (height, half-breadth of its front plate and its place, of its widest and its place, of its after end and its place)
TW = [(D1-.02, 2.5, 24.5, 3.3, 21.6, 2.75, 18.5), (13.2, 2.32, 24.4, 3.12, 21.5, 2.6, 18.5), (17.2, 1.98, 24.2, 2.72, 21.4, 2.25, 18.55), (20.2, 1.55, 23.95, 2.2, 21.3, 1.85, 18.7), (TB, 1.18, 23.65, 1.72, 21.2, 1.5, 18.9)]


def tw(y, k=0.0):
    """Her tower's outline at a height (port half, bow first), `k` metres outside it."""
    i = next((i for i in range(len(TW)-1) if y <= TW[i+1][0]+1e-9), len(TW)-2); a, b = TW[i], TW[i+1]; t = (y-a[0])/(b[0]-a[0]); w0, z0, w1, z1, w2, z2 = (lerp(p, q, t) for p, q in zip(a[1:], b[1:])); return [(w0+k, z0+k), (w1+k, z1), (w2+k, z2-k)]


def on_front(B, x, y):
    """A frame on her tower's front plate."""
    z = tw(y)[0][1]; lean = math.atan2(tw(y-.4)[0][1]-tw(y+.4)[0][1], .8); return T(x, y, z) @ RX(-lean)


def on_side(y, t, sg, fore=True):
    """A frame on her tower's flank: t from its front edge to its widest, or from there aft."""
    a, b, c = tw(y); (p, q) = ((a, b) if fore else (b, c)); x, z = lerp(p[0], q[0], t), lerp(p[1], q[1], t); W = math.atan2(p[1]-q[1], q[0]-p[0]); W = W if x*math.sin(W) > 0 else W+pi; return T(sg*x, y, z) @ RY(sg*W)


def window(B, w=.56, h=.44, shut=True, flap=True):
    """One of her bridge's square windows: its frame, the glass, the wiper, the plate that folds down under it."""
    B.tube([(-w/2, -h/2, .03), (w/2, -h/2, .03), (w/2, h/2, .03), (-w/2, h/2, .03)], .032, 5, 'grey', closed=True); B.cube(w-.02, h-.02, .02, 0, 0, .006, 'glass'); B.rod((-.02, h*.45, .035), (.1, -h*.25, .035), .01, 4, 'dark'); B.cube(w+.14, .035, .13, 0, h/2+.07, .06, 'grey')
    if flap: B.box(w*.96, h*.92, .05, 0, -h-.1, .03, .015, 'grey'); [B.cube(.07, .1, .05, q*w*.3, -h/2-.08, .04, 'dark') for q in (-1, 1)]; B.lathe([(.05, 0), (.05, .02), (0, .03)], 0, -h-.12, .055, 'z', 10, 'grey')


def tower_(out):
    B = P('Tower'); out.append(B); B.crease = 22; rng = random.Random(39)
    ring = lambda y, k=0.0: [(x, y, z) for x, z in mirror(tw(y, k))]
    B.loft([ring(t[0]) for t in TW], 'grey', caps=False); B.tube(ring(D1+.05, .01), .045, 5, 'dark', closed=True); footband(B, mirror(tw(D1)), D1)
    for y in (10.6, 12.1, 13.9, 16.0, 17.95, 19.05, 20.55, 21.75, 22.5): B.tube(ring(y, .006), .022, 4, 'grey', closed=True)             # her plates' laps
    for y0, y1 in zip([D1]+[13.2, 17.2, 20.2], (13.2, 17.2, 20.2, TB)):                                               # rivets down every edge
        for e in range(3):
            n = int((y1-y0)/.26)
            for k in range(n): y = lerp(y0, y1, (k+.5)/n); x, z = tw(y)[e]; [B.lathe([(.018, 0), (0, .02)], s*x, y, z+(-.12 if e != 2 else .12), 'x' if s > 0 else '-x', 5, 'grey') for s in (1, -1)]
    # her front plate, from below: the conning bridge's windows, the row of four on the upper, a louvre, ports, the lamps of her signals
    for x in (-1.35, -.45, .45, 1.35):
        with B.at(on_front(B, x, 17.05)): window(B)
    for x in (-1.9, -1.1, 1.1, 1.9):
        with B.at(on_front(B, x, 14.78)): window(B, .5, .42, flap=False)
    with B.at(on_front(B, 0, 18.45)): B.box(2.0, .42, .06, 0, 0, .02, .02, 'grey'); [B.cube(.04, .34, .06, lerp(-.9, .9, i/14), 0, .055, 'dark') for i in range(15)]
    for x, y in ((-.95, 19.3), (.95, 19.3), (-.38, 21.35), (.38, 21.35), (0, 14.7)):
        with B.at(on_front(B, x, y)): scuttle_lid(B, 0, 0, 0, 0, .19)
    with B.at(on_front(B, 0, 16.0)): B.box(.34, .3, .24, 0, .05, .1, .03, 'dark'); [B.cyl(.09, .12, q*.24, .05, .24, 'z', 12, .01, 'glass') for q in (-1, 1)]
    with B.at(on_front(B, 0, 20.9)): B.box(.6, .8, .05, 0, 0, .02, .015, 'grey'); [B.cyl(.05, .55, e*.14, 0, .12, 'y', 10, .008, 'grey') for e in (-1, 0, 1)]; [B.lathe([(.05, 0), (.13, -.16), (.15, -.2), (0, -.2)], e*.14, -.28, .12, 'y', 12, 'grey') for e in (-1, 0, 1)]
    for v in (12.3, 13.0): pass
    for sg in (1, -1):
        # doors, scuttles, louvres and rungs on her flanks and her after end
        for y, t, f, k in ((10.2, .5, True, 's'), (10.2, .3, False, 's'), (12.55, .5, True, 'g'), (12.55, .55, False, 's'), (18.6, .5, True, 's'), (18.6, .4, False, 'g'), (20.9, .55, True, 's'), (22.0, .5, False, 's'), (16.7, .5, False, 's'), (14.5, .5, False, 's')):
            with B.at(on_side(y, t, sg, f)): scuttle_lid(B, 0, 0, 0, 0, .19) if k == 's' else grille(B, 0, 0, 0, 0, .74, .56)
        for y, t, f in ((D1+.16, .72, False), (D3+.12, .3, False), (D4+.12, .3, False)):
            with B.at(on_side(y+.8, t, sg, f) @ T(0, -.8, 0)): B.door(0, 0, 0, 'z+', .66, 1.6); B.cube(.86, .05, .24, 0, 1.84, .11, 'grey')
        for y in [D4+1.2+.34*k for k in range(int((TB-D4-1.4)/.34))]:
            with B.at(on_side(y, .72, sg, False)): B.tube([(-.2, 0, -.02), (-.2, 0, .12), (.2, 0, .12), (.2, 0, -.02)], .015, 4, 'rail')
        for y, t, f in ((D3+1.0, .86, False), (D4+1.1, .8, False), (18.9, .8, True), (21.4, .2, False)):
            with B.at(on_side(y, t, sg, f)): jbox(B, 0, 0, .02, 0, .24, .32, .5, 2)
        with B.at(on_side(11.6, .8, sg, False)): valve(B, 0, 0, .02, 0, .14, 1.2, 1.2)
        # pipes and cable runs up her after corner
        for d, r in ((.25, .07), (.45, .045), (.6, .045)): q = [(sg*(tw(y)[2][0]-d), y, tw(y)[2][1]-.09) for y in (D1+.1, 13.2, 17.2, 20.2, TB-.1)]; B.tube(q, r, 7, 'grey'); [B.cube(.2, .06, .12, q[0][0]*0+sg*(tw(y)[2][0]-d), y, tw(y)[2][1]-.05, 'grey') for y in (10.4, 12.4, 16.4, 18.4, 21.4)]
        # siren and steam pipe on her flank
        with B.at(on_side(19.6, .3, sg, True)): B.beam((0, -.1, 0), (0, -.1, .4), .16, .08, 'grey'); B.lathe([(.07, 0), (.07, .2), (.15, .3), (.15, .72), (.1, .85), (0, .87)], 0, -.05, .32, 'y', 14, 'grey')
    B.push(T(0, D1+.14, tw(D1+.5)[2][1]) @ RY(pi)); B.door(0, 0, 0, 'z+', .7, 1.62); B.pop(); B.push(T(0, D2+.0, tw(D2)[2][1]-.01) @ RY(pi)); B.door(0, .2, 0, 'z+', .7, 1.62); B.pop()
    wings(B); stage(B); foretop(B); aerials(B); post(B)


def wall_box(B, o, y0, y1, k0, zc, xc=0.0):
    """A bulwark whose foot is drawn in: the outline o at y1 and k0 of it at y0 toward xc, zc. Returns the rings."""
    lo = [(xc+(x-xc)*k0, y0, zc+(z-zc)*k0) for x, z in o]; hi = [(x, y1, z) for x, z in o]; return lo, hi


def wings(B):
    """Her two pairs of wings. The lower: a wheelhouse with three windows forward each side of the tower and one round its
    corner, an open wing abaft it whose screen has a lip that throws the wind up. The upper: open wings with rounded ends."""
    for sg in (1, -1):
        W = lambda q: side(q, sg)
        # ---- the lower bridge. Its floor runs from her tower's front plate out and aft
        fl = [(2.2, 24.35), (3.95, 24.2), (4.55, 23.7), (5.75, 23.0), (5.95, 22.4), (5.95, 19.6), (5.6, 18.8), (3.9, 18.1), (2.5, 18.4)]; deck_plate(B, W(fl), D3, .1)
        rm = lambda y: [(2.25, 24.38), (3.95, 24.2), (4.5, 23.65), (4.5, 21.9), (3.05, 21.6)]
        hb = [(2.25, 24.42), (3.95, 24.22), (4.52, 23.68), (4.52, 22.0)]; H1, H2 = 14.5, 15.02                            # sill and head of the windows
        q = W(hb); q = q if sg > 0 else q
        B.wall(hb if sg > 0 else [(-x, z) for x, z in hb], D3-.05, H1, .05); B.wall(hb if sg > 0 else [(-x, z) for x, z in hb], H2, 15.34, .05)
        for (a, b), n in ((((2.25, 24.42), (3.95, 24.22)), 3), (((3.95, 24.22), (4.52, 23.68)), 1), (((4.52, 23.68), (4.52, 22.0)), 2)):
            wd = math.dist(a, b)/n
            for i in range(n):
                x, z, w = wallspot(a, b, (i+.5)/n)
                with B.at(T(sg*x, (H1+H2)/2, z) @ RY(sg*w)):
                    B.cube(wd+.02, H2-H1+.02, .015, 0, 0, 0, 'glass'); B.tube([(-wd/2+.07, H1-.02-(H1+H2)/2, .03), (wd/2-.07, H1-.02-(H1+H2)/2, .03), (wd/2-.07, (H2-H1)/2+.02, .03), (-wd/2+.07, (H2-H1)/2+.02, .03)], .03, 5, 'grey', closed=True); B.rod((0, .24, .04), (.1, -.1, .04), .01, 4, 'dark')
                for t in (i/n, (i+1)/n): X, Z = lerp(a[0], b[0], t), lerp(a[1], b[1], t); B.beam((sg*X, H1-.05, Z), (sg*X, H2+.05, Z), .1, .08, 'grey')
        # roof of the wheelhouse, with a visor, and its after wall
        rf = [(2.0, 24.55), (4.05, 24.4), (4.72, 23.78), (4.72, 21.75), (3.0, 21.45)]; deck_plate(B, W(rf), 15.4, .08); B.wall([(sg*4.52, 22.0), (sg*3.05, 21.75)], D3, 15.34, .05); B.push(T(sg*3.75, D3+.1, 21.87) @ RY(pi)); B.door(0, 0, .02, 'z+', .62, 1.6); B.pop()
        plated(B, W(hb[:3]), D3, H1-.06, .85) if sg > 0 else plated(B, W(hb[:3]), D3, H1-.06, .85)
        # the open wing: screen from the wheelhouse's corner out and round aft
        sc = [(4.55, 23.62), (5.35, 23.2), (5.7, 22.92), (5.86, 22.6), (5.92, 22.2), (5.92, 19.8), (5.8, 19.3), (5.5, 18.86), (4.9, 18.55), (3.95, 18.2)]; shield(B, W(sc), D3-.32, D3+1.32, every=.95); windscreen(B, W(sc[:6]), D3+1.32, .16, .3)
        B.tube([(x, D3-.32, z) for x, z in W(sc)], .035, 5, 'grey')
        for z in (22.8, 21.4, 20.0, 18.9): t = 1; x = 3.1; bracket(B, (sg*x, z), (sg*5.7, z), D3-.1, 1.35, .06)
        bracket(B, (sg*2.3, 24.0), (sg*3.8, 24.0), D3-.1, .9, .06)
        target_post(B, sg*5.2, D3, 21.6, sg*1.3); target_post(B, sg*5.1, D3, 19.6, sg*2.0); lookout(B, sg*4.6, D3, 18.9, sg*2.4); voicepipes(B, sg*5.55, D3, 20.6, sg*-pi/2, 3); phone(B, sg*5.85, D3+.62, 21.2, sg*-pi/2); pelorus(B, sg*5.1, D3, 22.5); duckboard(B, sg*5.0, D3, 20.6, 1.0, 2.6); B.push(T(sg*5.95, D3+.75, 22.0) @ RY(sg*pi/2)); B.box(.6, .42, .26, 0, 0, .1, .03, 'dark'); B.cube(.3, .26, .02, 0, 0, .24, 'glass'); B.pop(); [B.box(.3, .5, .2, sg*(3.0+.45*i), D3+1.0, 21.98, .03, 'dark') for i in (0, 1)]
        # ---- the upper bridge's wing
        u = [(1.95, 24.2), (3.35, 24.1), (3.85, 23.96), (4.22, 23.66), (4.46, 23.24), (4.55, 22.7), (4.55, 21.1), (4.46, 20.6), (4.2, 20.14), (3.75, 19.8), (2.4, 19.6)]; deck_plate(B, W(u), D4, .1); s = u[:-1]; lo = .5
        # its bulwark: upright above, tucked in under the floor
        hi = W([(x, z) for x, z in s]); shield(B, hi, D4-.02, D4+1.42, every=.9); windscreen(B, W(s[1:7]), D4+1.42, .15, .28); r0 = [(x, D4, z) for x, z in hi]; r1 = [(sg*(abs(x)-(.62 if abs(x) > 3 else .0)), D4-.62, 21.9+(z-21.9)*.82) for x, z in hi]; n = len(hi); B.add(r0+r1, [((i, i+1, n+i+1, n+i) if sg > 0 else (n+i, n+i+1, i+1, i)) if False else (i, n+i, n+i+1, i+1) for i in range(n-1)], 'grey'); B.add(r1+[(sg*2.0, D4-.62, 20.4), (sg*2.0, D4-.62, 23.6)], [tuple(range(n+2)), tuple(range(n+2))[::-1]], 'grey'); B.tube(r1, .035, 5, 'grey'); B.tube(r0, .03, 5, 'grey')
        for z in (23.0, 21.6): B.beam((sg*2.7, D4+.02, z), (sg*4.4, D4+.02, z), .06, .1, 'grey')
        target_post(B, sg*3.9, D4, 22.9, sg*1.0); target_post(B, sg*3.9, D4, 20.8, sg*1.9); voicepipes(B, sg*4.25, D4, 21.9, sg*-pi/2, 2); stand_box(B, sg*3.3, D4, 23.6, pi-sg*.2, 1); duckboard(B, sg*3.6, D4, 21.8, .8, 1.8); signal12(B, sg*3.3, D4, 20.1, sg*2.6, 1.2)
        # signal lamp and running light in its box on the wing's outside
        B.push(T(sg*4.6, D4+.85, 22.3) @ RY(sg*pi/2)); B.box(1.0, .42, .3, 0, 0, .1, .03, 'dark'); B.cube(.28, .24, .02, sg*.24, 0, .26, 'glass'); B.pop()
        # the ladders between them, up her after end
        B.stairs((sg*4.1, D1, 19.9-2.6), (sg*4.1, D1+2.4, 19.0-3.4), .6) if False else None
        B.rungs(sg*3.0, D3+.2, D4-.1, 20.4, X_(sg), .4, .33, .14)
    # the flat walk that joins the lower wings abaft the tower
    deck_plate(B, [(3.95, 18.2), (3.95, 17.3), (-3.95, 17.3), (-3.95, 18.2), (-2.6, 18.45), (2.6, 18.45)], D3, .09); lines_on(B, [(3.9, 18.15), (3.9, 17.35), (-3.9, 17.35), (-3.9, 18.15)], D3, every=1.1); [bracket(B, (q*1.4, 18.45), (q*1.4, 17.4), D3-.09, .8, .06) for q in (-1, 1)]


def stage(B):
    """The lamp's stage, a tongue of plate out before her tower on a dished web, railed round."""
    z0 = tw(LS)[0][1]; o = [(1.5, z0-.1), (1.62, z0+1.4), (1.5, z0+2.9), (1.0, z0+3.9), (0, z0+4.25)]; m = mirror(o); deck_plate(B, m, LS, .09, 'dark'); e = [(x*1.0, z) for x, z in m]; lines_on(B, [(x*.97, z-.03) for x, z in m], LS, h=1.0, wires=3, every=.85)
    lo = [(x*.55, LS-1.5, z0-.15+(z-z0+.15)*.12) for x, z in m]; B.loft([[(x, LS-.08, z) for x, z in m], [(x*.86, LS-.75, z0-.1+(z-z0+.1)*.62) for x, z in m], lo], 'grey', caps=False); B.tube([(x, LS-.05, z) for x, z in m], .045, 6, 'grey')
    LAMPS.append((0, LS+.02, z0+2.5, 0)); B.lathe([(.5, 0), (.5, .04), (0, .04)], 0, LS, z0+2.5, 'y', 24, 'grey'); B.locker(1.05, LS, z0+.5, .7, .6, .36, pi/2, 'grey')
    for sg in (1, -1):
        # the small railed platforms on her flanks a little under it, for her signal lamps
        x = tw(LS-.4)[1][0]; o = side([(x-.3, 22.6), (x+1.15, 22.3), (x+1.45, 21.7), (x+1.15, 20.7), (x-.25, 20.4)], sg); deck_plate(B, o, LS-.4, .07, 'dark'); lines_on(B, o[1:4] if sg > 0 else o[1:4], LS-.4, h=.95, every=.8); [bracket(B, (sg*(x-.05), z), (sg*(x+1.2), z), LS-.47, .85, .05) for z in (21.0, 22.0)]; signal12(B, sg*(x+.75), LS-.4, 21.5, sg*pi/2, 1.25)


FO = [(1.95, 26.3), (3.35, 25.1), (3.55, 23.6), (3.55, 20.0), (3.2, 18.5), (2.1, 17.2)]


def foretop(B):
    """Her foretop: a long eight-sided platform, its bulwark standing on a course of plate that is drawn in under it."""
    m = mirror(FO); lo = [(x*.72, TB-.42, 21.8+(z-21.8)*.74) for x, z in m]; mid = [(x, TB+.22, z) for x, z in m]; neck = [(x*.5, TB-.9, 21.5+(z-21.5)*.5) for x, z in m]; B.loft([neck, lo, mid], 'grey', caps=False); B.tube(mid, .04, 5, 'grey', closed=True); B.tube(lo, .025, 5, 'grey', closed=True)
    F_ = TB+.3; deck_plate(B, [(x*.985, z) for x, z in m], F_, .07); shield(B, m, TB+.22, TB+1.72, closed=True, every=1.0); windscreen(B, m[:4], TB+1.72, .15, .26); windscreen(B, m[-4:], TB+1.72, .15, .26); windscreen(B, [m[-1], m[0]], TB+1.72, .15, .26)
    for (ax, az), (bx, bz) in zip(m, m[1:]+m[:1]): B.beam((ax*.735, TB-.38, 21.8+(az-21.8)*.755), (ax*.985, TB+.18, 21.8+(az-21.8)*.985), .05, .09, 'grey')
    # the rangefinder's roller path on its drum, the 10 m hood and over it the cabin of her Seetakt set, its mattress before it
    z = 21.75; B.lathe([(1.5, F_), (1.5, RF-.35), (1.36, RF-.2), (1.36, RF), (0, RF)], 0, 0, z, 'y', 44, 'grey'); [B.tube([(1.51*math.cos(t), v, z+1.51*math.sin(t)) for t in [2*pi*k/40 for k in range(40)]], .02, 4, 'grey', closed=True) for v in (F_+.4, RF-.4)]
    hood_(B, 0, RF, z, 5.0, 1.12, 2.0); y = RF+2.14; o = mirror([(.95, z-1.0), (1.05, z-.2), (1.05, z+.55), (.7, z+.95)]); B.prism(o, y, y+1.75, 'grey', bottom=False); deck_plate(B, [(a*1.04, z+(b-z)*1.04) for a, b in o], y+1.8, .06); [B.tube([(a*1.004, v, b) for a, b in o], .02, 4, 'grey', closed=True) for v in (y+.1, y+.9, y+1.66)]; mattress(B, 0, y+.85, z+1.34, 2.7, 1.55); [B.beam((q*.6, y+v, z+.8), (q*.6, y+v, z+1.3), .07, .08, 'grey') for q in (-1, 1) for v in (.3, 1.4)]; B.push(T(0, y+.12, z-1.0) @ RY(pi)); B.door(0, 0, 0, 'z+', .55, 1.3); B.pop()
    # the lantern over all: her battle lamps on a short post
    B.lathe([(.16, 0), (.16, .08), (.09, .12), (.08, 1.0), (.3, 1.05), (.3, 1.1), (.05, 1.12), (.05, 1.9), (0, 1.95)], 0, y+1.8, z-.3, 'y', 14, 'grey'); [B.lathe([(.09, 0), (.1, .06), (.1, .2), (.06, .26), (0, .27)], .22*math.cos(a), y+1.8+v, z-.3+.22*math.sin(a), 'y', 10, 'glass') for v in (1.1, 1.5) for a in (0, pi/2, pi, 3*pi/2)]; B.lathe([(.28, 0), (.28, .04), (0, .05)], 0, y+1.8+1.46, z-.3, 'y', 12, 'grey')
    for q in (-1, 1): B.rungs(q*1.05, y+.2, y+1.7, z+.1, X_(q), .34, .3, .1); lines_on(B, [(q*.95, z+.7), (q*.95, z-.9)], y+1.8, h=.6, wires=2, every=.8)
    for sg in (1, -1):
        for zz, a in ((25.4, .5), (23.2, 1.3), (20.4, 1.8)): target_post(B, sg*(2.3 if zz > 25 else 2.95), F_, zz, sg*a)
        for zz in (24.2, 21.6): voicepipes(B, sg*3.3, F_, zz, sg*-pi/2, 2)
        lookout(B, sg*2.3, F_, 18.3, sg*2.6); phone(B, sg*3.5, F_+.7, 22.2, sg*-pi/2); ready_box(B, sg*2.9, F_, 19.2, .7, .6, .36, sg*pi/2); mushroom(B, sg*.9, F_, 18.2, .2, .6); stand_box(B, sg*1.1, F_, 25.7, pi, sg > 0)
    B.push(T(0, F_+.0, 17.5)); hatch(B, 0, 0, .45, .8, .8); B.pop()


def aerials(B):
    """The yards on her foretop: one out of each side at its foot and one at its head, the spreaders of her aerials raked forward."""
    for sg in (1, -1):
        for v, z, x0, x1 in ((TB+1.05, 23.0, 3.5, 6.2), (TB-.55, 20.2, 2.4, 6.0)):
            B.tube([(sg*x0, v, z), (sg*lerp(x0, x1, .5), v+.02, z), (sg*x1, v+.06, z)], .065, 8, 'grey'); B.rod((sg*lerp(x0, x1, .72), v, z), (sg*(x0-.05 if v > TB else 1.8), v-.8, z), .035, 6, 'grey'); [B.box(.05, .12, .05, sg*lerp(x0, x1, k), v-.12, z, .01, 'dark') for k in (.3, .45, .6, .75, .95)]; B.lathe([(.07, 0), (.07, .05), (.055, .06), (.055, .22), (.07, .23), (0, .29)], sg*(x1-.08), v+.09, z, 'y', 9, 'glass')
        B.tube([(sg*2.9, TB+1.5, 25.4), (sg*4.6, TB+2.2, 28.2)], .04, 6, 'grey'); B.tube([(sg*2.6, TB+1.5, 17.9), (sg*4.4, TB+1.9, 15.4)], .04, 6, 'grey')


def post(B):
    """The pole mast close abaft her tower, stepped on the signal deck there; her signal yard, her flag lockers."""
    z = 15.15; S_ = 11.3; o = mirror([(1.9, 11.6), (3.6, 12.4), (4.1, 13.6), (4.1, 16.6), (3.6, 17.4), (2.6, 18.45)]); deck_plate(B, o, S_, .09); h = mirror([(1.6, 12.6), (2.3, 13.2), (2.3, 17.2), (1.9, 18.4)]); B.prism(h, D1-.01, S_-.05, 'grey', bottom=False, top=False); footband(B, h, D1); knees(B, [(2.3, 13.4), (2.3, 17.0)][::-1], S_-.08, 1.6, 1.3, .7); fit(B, [(2.3, 17.2), (2.3, 13.2)], D1, S_-.1, [(0, .2, 's'), (0, .5, 'd'), (0, .82, 's')])
    q = [(2.0, 11.65), (3.55, 12.45), (4.05, 13.6), (4.05, 16.5)]; lines_on(B, q[::-1]+[(-a, b) for a, b in q], S_, every=1.2)
    pole(B, (0, S_, z), (0, 35.9, z), table([(S_, .27), (20, .24), (27, .17), (33, .11), (35.9, .05)]), 18); B.lathe([(.55, 0), (.55, .08), (.36, .16), (.33, .5), (0, .5)], 0, S_, z, 'y', 24, 'grey'); [B.lathe([(.29, -.06), (.33, -.05), (.33, .05), (.29, .06)], 0, v, z, 'y', 18, 'grey') for v in (14.0, 17.5, 21.0, 24.5)]
    for q in (-1, 1): B.tube([(q*2.0, S_, 17.3), (q*.12, 20.6, z+.15)], .1, 9, 'grey'); B.tube([(q*.9, TB+.3, 17.8), (q*.14, TB+.1, z+.15)], .07, 8, 'grey')
    yard_on(B, 24.9, z-.1, 6.4, .085); yard_on(B, 32.4, z-.1, 2.6, .055); [B.rod((q*3.6, 24.9, z-.1), (q*.15, 22.6, z), .04, 6, 'grey') for q in (-1, 1)]; B.rungs(0, S_+.6, 32.0, z-.2, 'z-', .36, .34, .12)
    for q in (-1, 1): flagbag(B, q*3.0, S_, 14.6, 1.6); signal12(B, q*3.4, S_, 16.4, q*pi/2, 1.25); B.locker(q*1.3, S_, 12.3, .9, .7, .42, 0, 'grey'); B.stairs((q*3.2, D1, 11.2-1.3), (q*3.2, S_, 12.6), .62)


# ---- her funnel ------------------------------------------------------------------------------------------------------------------------
FZ, FHL, FHW = 2.75, 3.5, 2.05
RAKE = 0.0                                                                   # how far her cap leans: her sister's stands higher forward
BUSY = []                                                                     # where a sister carries something more on her decks
def free(x, z): return all(math.hypot(abs(x)-a, z-b) > r for a, b, r in BUSY)


def funnel(out):
    A = P('Funnel'); out.append(A); A.crease = 30; n = 56; OV = []
    for i in range(n): t = 2*pi*(i+.5)/n; c, s = math.cos(t), math.sin(t); u = 1/(abs(c)**3.2+abs(s)**2.5)**(1/2.8); OV.append((FHW*c*u*.99, FHL*s*u*.99))
    ring = lambda k, v, tilt=0.0: [(x*k, v+tilt*(q/FHL), FZ+q*(1+(k-1)*FHW/FHL)) for x, q in OV]
    # the house her uptakes come up through, the casing, the band round its head and the black lip inside
    h = [(2.9, -2.4), (3.3, -1.9), (3.3, 7.0), (2.7, 7.9), (0, 7.95)]; A.prism(mirror(h), D1-.01, 10.7, 'grey', bottom=False, top=False); deck_plate(A, mirror([(x*1.04, FZ+(z-FZ)*1.02) for x, z in h]), 10.78, .1); footband(A, mirror(h), D1); fit(A, h, D1, 10.6, [(1, .08, 's'), (1, .22, 'g'), (1, .34, 'g'), (1, .5, 'd'), (1, .68, 'G'), (1, .9, 's'), (2, .5, 's'), (3, .5, 'g')])
    A.loft([ring(1.2, 10.7), ring(1.09, 11.3), ring(1.0, 11.8), ring(1.0, 15.0), ring(1.0, FU-1.2, RAKE)], 'grey', caps=False)
    rg = lambda k, v: ring(k, v, RAKE); A.loft([rg(1.0, FU-1.25), rg(1.045, FU-1.15), rg(1.045, FU-.85), rg(1.02, FU-.8), rg(1.02, FU), rg(1.0, FU+.06), rg(.955, FU+.06), rg(.935, FU-.15), rg(.93, FU-1.6)], 'black', caps=False); A.add(rg(.932, FU-1.55), [tuple(range(n))], 'black'); [A.tube(rg(k, v), r, 5, 'dark', closed=True) for k, v, r in ((1.05, FU-1.15, .035), (1.05, FU-.85, .03), (.98, FU+.07, .045))]
    for q in (-.55, 0, .55): k = (1-abs(q)**2.5)**(1/3.2); A.beam((-FHW*.92*k, FU-.2+RAKE*q, FZ+q*FHL), (FHW*.92*k, FU-.2+RAKE*q, FZ+q*FHL), .06, .2, 'dark')
    A.beam((0, FU-.2-RAKE*.92, FZ-FHL*.92), (0, FU-.2+RAKE*.92, FZ+FHL*.92), .06, .2, 'dark'); [A.tube([(q*1.7, FU-.1+RAKE*e/FHL, FZ+e), (q*.9, FU+.7+RAKE*e/FHL, FZ+e), (0, FU+.9+RAKE*e/FHL, FZ+e)], .04, 6, 'dark') for q in (-1, 1) for e in (-1.6, 0, 1.6)]
    for v in (12.4, 14.0, 15.6, 18.1): A.tube(ring(1.004, v), .025, 5, 'grey', closed=True)
    for k in range(0, n, 2):                                                          # rivets down its butts
        x, q = OV[k]; W = math.atan2(x/FHW**2, q/FHL**2)
        if k % 7 == 0:
            with A.at(T(x*1.001, 0, FZ+q*1.001) @ RY(W)): [A.lathe([(.016, 0), (0, .018)], 0, v, 0, 'z', 4, 'grey') for v in [12.0+.36*i for i in range(20)]]; A.cube(.1, 7.2, .02, 0, 15.6, 0, 'grey')
    # her platform right round it, dished under, with a rail and canvas; it spreads to a lamp's wing either side
    o = [(0, -3.4), (2.2, -3.1), (3.6, -2.0), (4.75, -.4), (4.95, 1.4), (4.75, 3.2), (4.5, 5.0), (4.4, 6.8), (3.9, 8.4), (2.5, 9.6), (0, 10.0)]; m = o+[(-x, z) for x, z in o[1:-1][::-1]]; deck_plate(A, m, FL, .11, 'dark'); lines_on(A, [(x*.98, FZ+(z-FZ)*.985) for x, z in m+m[:1]], FL, h=1.0, wires=3, every=1.05); A.tube([(x, FL-.03, z) for x, z in m], .045, 6, 'grey', closed=True)
    fx = lambda z: FHW*max(0, 1-abs((z-FZ)/FHL)**2.5)**(1/3.2)
    for sg in (1, -1):
        for z in (-.2, 1.4, 3.0, 4.6): bracket(A, (sg*(fx(z)-.05), z), (sg*4.5, z), FL-.11, 1.9, .06)
        bracket(A, (sg*.8, FZ-FHL+.05), (sg*1.4, -3.0), FL-.11, 1.6, .06); bracket(A, (sg*1.0, FZ+FHL-.1), (sg*1.6, 9.5), FL-.11, 2.3, .06)
        LAMPS.append((sg*3.55, FL+.02, 4.6, sg)); LAMPS.append((sg*1.5, FL+.02, -2.0, 2*sg)); [A.lathe([(.5, 0), (.5, .04), (0, .04)], sg*x, FL, z, 'y', 24, 'grey') for x, z in ((3.55, 4.6), (1.5, -2.0))]
        for i in (0, 1): A.lathe([(.55, -.02), (.55, .03), (0, .03)], sg*S2[i][0], FL, S2[i][1], 'y', 28, 'grey')
        ready_box(A, sg*2.9, FL, 9.0, .7, .55, .36, sg*.6); ready_box(A, sg*3.6, FL, -.7, .7, .55, .36, sg*1.0); lookout(A, sg*4.2, FL, 6.2, sg*pi/2)
        # steam pipes up its after corners, sirens, rungs, intakes at its foot, life rings
        for z, r, tp in ((-.1, .12, FU+.3), (.55, .09, FU-.1), (5.7, .1, FU+.2)): A.tube([(sg*(fx(z)+.02+r), 11.9, z), (sg*(fx(z)+.02+r), tp, z)], r, 9, 'grey'); [A.cube(.18, .07, r*2+.14, sg*(fx(z)+r*.5), v, z, 'grey') for v in (12.6, 14.6, 18.0, 19.2)]
        A.rungs(sg*2.03, 11.9, FL-.2, 2.1, X_(sg), .42, .33, .14); A.rungs(sg*2.03, FL+.3, FU-1.4, 2.1, X_(sg), .42, .33, .14)
        for z in (1.0, 3.8): grille(A, sg*(fx(z)+.005), 12.9, z, sg*pi/2, 1.1, .8, lid=False)
        A.push(T(sg*(fx(4.6)+.02), 14.8, 4.6) @ RY(sg*pi/2)); A.lathe([(.36+.07*math.cos(2*pi*k/8), .06+.07*math.sin(2*pi*k/8)) for k in range(9)], ax='z', seg=20, mat='canvas'); A.pop()
        jbox(A, sg*fx(3.4), FL+1.1, 3.4, sg*pi/2, .28, .4, .5, 2); valve(A, sg*fx(.2), 13.2, -.0, sg*1.7, .14, 1.4, .85)
        A.lathe([(.1, 0), (.1, .25), (.17, .33), (.17, .85), (.11, 1.0), (0, 1.02)], sg*.9, FL+1.1, FZ+FHL+.45, 'y', 16, 'grey'); A.beam((sg*.9, FL+1.05, FZ+FHL-.2), (sg*.9, FL+1.05, FZ+FHL+.6), .1, .08, 'grey')
        for x, z, yw, rr, hh in ((2.6, 6.8, .3, .27, 1.4), (2.5, -1.4, 2.6, .27, 1.4)): cowl(A, sg*x, 10.8, z, sg*yw, rr, hh)
        lines_on(A, [(sg*3.35, -1.8), (sg*3.35, 6.9), (sg*2.75, 7.8)], 10.78, every=1.4)
        # the small boat derricks off the platform's fore end
        A.tube([(sg*2.5, FL+.1, 9.3), (sg*2.9, FL+2.6, 11.6)], .09, 8, 'grey'); A.rod((sg*2.5, FL+2.2, 8.6), (sg*2.9, FL+2.6, 11.6), .02, 4, 'rail'); A.rod((sg*2.5, FL, 8.7), (sg*2.5, FL+2.2, 8.6), .05, 7, 'grey'); A.rod((sg*2.9, FL+2.5, 11.6), (sg*2.9, FL+.6, 11.6), .014, 4, 'rail'); A.box(.16, .3, .16, sg*2.9, FL+.5, 11.6, .03, 'dark')
    # the mast at its after edge: a pole with two raked legs off the platform, the crosstree and its yard (NH 80897)
    z = -1.15; pole(A, (0, 10.8, z), (0, 33.4, z), table([(10.8, .3), (18, .27), (26, .18), (30, .1), (33.4, .045)]), 18); A.lathe([(.55, 0), (.55, .08), (.36, .16), (.34, .5), (0, .5)], 0, 10.8, z, 'y', 24, 'grey')
    for q in (-1, 1): A.tube([(q*2.35, FL+.05, .4), (q*.14, 25.3, z+.1)], .13, 11, 'grey'); [A.lathe([(.16, -.04), (.18, 0), (.16, .04)], q*lerp(2.35, .14, t), lerp(FL, 25.3, t), lerp(.4, z+.1, t), 'y', 12, 'grey') for t in (.03, .5, .97)]; A.rod((q*lerp(2.35, .14, .42), lerp(FL, 25.3, .42), lerp(.4, z, .42)), (0, lerp(FL, 25.3, .55), z), .05, 7, 'grey')
    A.rod((-1.42, 20.25, -.25), (1.42, 20.25, -.25), .055, 7, 'grey'); yard_on(A, 25.7, z-.1, 5.6, .085); yard_on(A, 31.7, z-.1, 1.8, .05); [A.rod((q*3.4, 25.7, z-.1), (q*.15, 23.6, z), .04, 6, 'grey') for q in (-1, 1)]; A.rungs(0, 11.4, 31.0, z-.2, 'z-', .36, .34, .12)
    A.lathe([(.5, 0), (.62, .1), (.62, .9), (.5, 1.0), (0, 1.0)], 0, 20.4, z-.75, 'y', 20, 'grey'); A.beam((0, 20.4, z), (0, 20.4, z-1.2), .5, .08, 'grey')


# ---- her boats, on skids before and abaft her funnel -------------------------------------------------------------------------
def boats(out):
    A = P('Boats'); out.append(A)
    for sg in (1, -1):
        for x, z, l, b, h, yw in ((4.55, 13.0, 9.2, 2.3, 1.3, 0), (3.75, -6.4, 8.4, 2.1, 1.2, sg*.05), (5.55, -14.2, 9.0, 2.2, 1.25, 0)):
            if z < -10: A.whaleboat(sg*x, D1+.62, z, l, b, .95, yaw=0, cover=sg > 0, gripes=(-2.6, 2.6)); cradle(A, sg*x, D1, z, l, .62); continue      # low ones, under her catapult's girder
            seabee(A, sg*x, D1+.62, z, l, b, h, yw); cradle(A, sg*x, D1, z, l, .62)
        # the skid beams that carry them out past the wall, on struts to her upper deck
        for z in (10.4, 12.9, 15.4): A.beam((sg*3.3, D1-.2, z), (sg*5.7, D1-.2, z), .16, .22, 'grey'); A.beam((sg*5.55, on(5.5, z), z), (sg*5.55, D1-.3, z), .14, .14, 'grey'); A.rod((sg*3.5, D1-1.4, z), (sg*5.4, D1-.35, z), .05, 7, 'grey')
        for z in (-17.2, -14.4, -11.6): A.beam((sg*3.7, D1+.05, z), (sg*6.7, D1+.05, z), .16, .2, 'grey'); A.rod((sg*3.8, D1-1.2, z), (sg*6.2, D1-.05, z), .06, 7, 'grey'); A.rod((sg*6.55, D1, z), (sg*3.9, D1-.05, z), .02, 4, 'grey')
        for z in (-8.9, -4.0): pass
        # a cutter in its davits at her side, swung in over the rail
        z = -1.3; xb = sg*(ME(z)-.75); v = on(9.5, z)+1.0; A.whaleboat(xb, v, z, 7.6, 2.05, .95, yaw=0, cover=sg < 0, gripes=(-2.2, 2.2))
        for e in (-2.9, 2.9):
            a = sg*(ME(z)-2.1); A.lathe([(.24, 0), (.24, .1), (.15, .28), (.14, .85), (0, .85)], a, on(8.4, z), z+e, 'y', 14, 'grey'); q = [(a, on(8.4, z)+.2, z+e), (a, v+1.4, z+e), (a+sg*.14, v+1.95, z+e), (a+sg*.5, v+2.3, z+e), (xb, v+2.42, z+e)]; A.tube(q, .085, 9, 'grey'); A.rod((xb, v+2.35, z+e), (xb, v+.85, z+e*.93), .014, 4, 'rail'); A.box(.14, .24, .14, xb, v+1.0, z+e*.95, .03, 'dark')
        for e in (-1.9, 1.9): A.side([(z+e-.1, on(9.5, z)), (z+e+.1, on(9.5, z)), (z+e+.08, v+.1), (z+e-.08, v+.1)], 1.5, xb, mat='grey')


# ---- her two boat cranes, abreast the funnel's after end -------------------------------------------------------------------------
def cranes_(out):
    for sg, nm in ((1, 'Crane_P'), (-1, 'Crane_S')):
        C = P(nm); out.append(C); x, z = 6.55, -.6; C.push(T(sg*x, 0, z) @ RY(pi+sg*.17)); crane(C, 0, D1+.02, 0, 8.4, 3.0, -sg); C.lathe([(1.0, D1-.02), (1.0, D1+.05), (0, D1+.05)], 0, 0, 0, 'y', 32, 'grey'); C.pop()
        # the crutch its head lies in
        X, Z = sg*(x-math.sin(.17)*9.6), z-math.cos(.17)*9.6
        C.lathe([(.62, on(x, z)), (.62, D1-.02)], sg*x, 0, z, 'y', 28, 'grey')


# ---- the catapult's turntable abaft her funnel -------------------------------------------------------------------------------------------
CAT = (0, 11.05, -13.7)


def catapult(out):
    A = P('Catapult_Seat'); out.append(A); x, y, z = CAT; A.lathe([(1.75, D1-.02), (1.75, D1+.12), (1.5, D1+.2), (1.35, D1+1.6), (1.7, y-.45), (1.7, y-.2), (1.55, y-.1), (1.4, y), (0, y)], 0, 0, z, 'y', 48, 'grey'); A.bolts(28, 1.64, 0, D1+.12, z, r=.026); A.bolts(28, 1.62, 0, y-.2, z, r=.024)
    for t in [2*pi*(k+.5)/10 for k in range(10)]: A.push(T(0, 0, z) @ RY(t)); A.side([(1.34, D1+.2), (1.68, D1+.2), (1.42, D1+1.4), (1.34, D1+1.4)], .04, 0, mat='grey'); A.pop()
    A.push(T(0, D1+.2, z) @ RY(.8)); A.door(0, 0, 1.38, 'z+', .6, 1.3); A.pop(); A.push(T(0, 0, z) @ RY(-1.2)); A.rungs(0, D1+.4, y-.5, 1.4, 'z+', .4, .33, .14); A.pop()
    for q in (-1, 1): A.box(.9, .7, .7, q*2.2, D1+.37, z+1.6, .05, 'grey'); A.cyl(.26, .9, q*2.2, D1+1.0, z+1.6, 'x', 18, .02, 'dark'); A.tube([(q*2.0, D1+.7, z+1.3), (q*1.6, D1+1.1, z+.6)], .06, 7, 'grey')


# ---- her after house: the after 10 m rangefinder, the 15 cm director, the control under them -------------------------------------
def after_house(out):
    A = P('After_House'); out.append(A); A.crease = 26; z = -21.4; Y = 12.0
    h = [(1.7, -27.6), (2.35, -26.9), (2.35, -23.4), (1.2, -22.4)]; top = 10.95; A.prism(mirror(h), D1-.01, top-.06, 'grey', bottom=False, top=False); deck_plate(A, mirror([(1.9, -28.0), (2.75, -27.1), (2.75, -23.0), (1.2, -22.2)]), top, .1); footband(A, mirror(h), D1); fit(A, h, D1, top-.1, [(0, .5, 's'), (1, .14, 's'), (1, .4, 'd'), (1, .68, 'g'), (1, .88, 's')])
    lines_on(A, [(2.65, -23.1), (2.65, -27.05), (1.85, -27.9), (-1.85, -27.9), (-2.65, -27.05), (-2.65, -23.1)], top, every=1.2)
    A.push(T(0, D1+.14, -27.62) @ RY(pi)); A.door(0, 0, 0, 'z+', .7, 1.6); A.pop()
    # the drum of the rangefinder, the hood on it, the short pole on that
    A.lathe([(1.35, D1-.01), (1.35, Y-.75), (1.5, Y-.55), (1.5, Y-.05), (1.35, Y), (0, Y)], 0, 0, z, 'y', 48, 'grey'); [A.tube([(1.355*math.cos(t), v, z+1.355*math.sin(t)) for t in [2*pi*k/40 for k in range(40)]], .02, 4, 'grey', closed=True) for v in (D1+.1, 9.9)]; hood_(A, 0, Y, z, 5.0, 1.12, 2.0, pi)
    for a, v in ((.7, 9.95), (2.2, 9.95), (-.7, 9.95), (-2.2, 9.95)): A.push(T(0, 0, z) @ RY(a)); A.port(0, v, 1.35, 'z+', .16); A.pop()
    for a in (1.5, -1.5): A.push(T(0, 0, z) @ RY(a)); A.rungs(0, D1+.3, Y-.8, 1.35, 'z+', .4, .33, .13); A.pop()
    p0 = Y+2.15; [A.rod((.42*math.cos(t), p0, z+.42*math.sin(t)), (0, p0+1.3, z), .035, 6, 'grey') for t in (.5, 2.6, 4.7)]; pole(A, (0, p0, z), (0, 24.6, z), table([(p0, .07), (20, .055), (24.6, .03)]), 10); yard_on(A, 24.2, z, .9, .03)
    # the after 15 cm director before the 10.5 cm pair, its low screen
    zd = -25.4; A.lathe([(.9, top), (.9, top+.1), (.72, top+.2), (.7, top+.75), (.9, top+.95), (.9, top+1.05), (0, top+1.05)], 0, 0, zd, 'y', 36, 'grey'); hood15(A, 0, top+1.05, zd)
    for sg in (1, -1):
        target_post(A, sg*2.1, top, -26.3, sg*2.0); voicepipes(A, sg*2.45, top, -24.4, sg*-pi/2, 2); A.stairs((sg*3.3, D1, -26.8), (sg*3.3, top, -24.8), .58) if False else A.rungs(sg*2.35, D1+.3, top-.1, -24.0, X_(sg), .4, .33, .13)
        # the bulwark of the after 10.5 cm's lockers, boxes of its charges
        for a in (1.15, 1.75, 2.35): ready_box(A, sg*2.55*math.sin(a), D1, S10C-2.35*math.cos(pi-a) if False else S10C+2.3*math.cos(a), .75, .75, .42, sg*a)
        # big ventilators either side
        A.lathe([(.42, 0), (.42, 1.1), (.62, 1.2), (.62, 1.42), (.3, 1.6), (0, 1.62)], sg*3.3, D1, -26.9, 'y', 22, 'grey'); A.lathe([(.36, 0), (.36, .9), (.54, 1.0), (.54, 1.2), (.26, 1.36), (0, 1.38)], sg*2.9, D1, -29.4, 'y', 20, 'grey')
        A.box(1.1, .75, .8, sg*3.3, D1+.38, -19.7+.3, .05, 'grey')


# ---- her upper deck, amidships ---------------------------------------------------------------------------------------------------------
def waist(out):
    F = P('Lifelines'); out.append(F)
    for a, b in ((40.5, 11.4), (3.4, 2.2), (-4.8, ZB+.4)): K_.lines(F, FR(a), FR(b), 1.8)
    K_.gear(F, [FR(z) for z in (44.4, 25, -20, -36, -50)], [FR(z) for z in (35, -25, -46)])
    for sg in (1, -1):
        for x, z, r, hh in ((8.6, 30.6, .42, 1.0), (7.0, 25.8, .36, .95), (8.8, -19.6, .4, 1.0), (7.9, -33.8, .44, 1.05), (6.7, -50.4, .4, 1.0), (7.6, -39.6, .36, .95), (6.6, 38.0, .4, .95), (7.0, 1.8, .34, .9)): mushroom(F, sg*x, on(x, z), z, r*.72, hh*.66) if free(x, z) else None
        for x, z in ((8.0, 33.6), (7.7, -23.0), (7.0, -36.4), (5.2, -52.0)): hatch(F, sg*x, on(x, z), z, 1.0, 1.4) if free(x, z) else None
        for x, z, a in ((6.6, 28.2, sg*pi/2), (6.4, -32.6, sg*pi/2), (7.2, -46.6, sg*pi/2)): F.locker(sg*x, on(x, z), z, 1.4, .9, .55, a, 'grey') if free(x, z) else None
        for x, z, v, a in S2:
            if v is None and z > ZB: ready_box(F, sg*(x-1.5), on(x-1.5, z), z-.6, .8, .7, .4, sg*pi/2)
        for x, z in ((5.9, 24.4), (4.3, -13.2)): F.push(T(sg*x, on(x, z), z)); F.lathe([(.3, 0), (.3, 1.0), (.2, 1.2), (.1, 1.26), (0, 1.26)], ax='y', seg=16, mat='grey'); F.pop()
        cable_drum(F, sg*6.0, on(6.0, -54.4), -54.4, 0.0, .6, .95)
    # the breakwater-like coaming round Bruno's muzzles, the big cable reel on her centreline abaft him
    F.locker(0, on(0, -36.9), -36.9, 1.7, .95, .6, 0, 'grey')


# ---- the bulkhead at the break, the ladders down it, her quarterdeck ------------------------------------------------------------------
def step(out):
    A = P('Break'); out.append(A); w = L.half(ZB, UP(0, ZB)-.3)-.06; y0, y1 = L.main_y(ZB), L.upper_y(ZB); wq = lambda y: L.half(ZB, y)-.03
    n = 12; V = [(lerp(-1, 1, i/n)*wq(v), v if v < y1 else L.deck(lerp(-1, 1, i/n)*wq(v), ZB+.01), ZB+.02) for v in (y0-.02, y1+.02) for i in range(n+1)]; m = n+1; A.add(V, [(i, i+1, m+i+1, m+i)[::-1] for i in range(n)], 'grey')
    lip = [(lerp(-1, 1, i/16)*(wq(y1)-.05)) for i in range(17)]; A.tube([(x, L.deck(x, ZB+.01)+.03, ZB+.0) for x in lip], .06, 6, 'grey')
    # the middle of the deck runs on aft over a house of its own, a ladder up its face either end; the corners outboard of it stand back in shadow (NH 80974)
    E, W = ZB-2.7, 4.35; U = lambda x: L.deck(x, ZB+.01); f = lambda x, z=ZB-.2: UP(x, z); o = mirror([(W, ZB+.03), (W, E+.7), (W-.7, E)][::-1]); o = [(W-.7, E), (W, E+.7), (W, ZB+.03), (-W, ZB+.03), (-W, E+.7), (-W+.7, E)]
    A.prism(o, lambda x, z: UP(x, z)-.05, lambda x, z: U(x)-.06, 'grey', bottom=False, top=False); footband(A, o, UP)
    za = table([(0, E-.3), (W-.55, E-.3), (W+.25, E+.55)]); xs = [lerp(-W-.25, W+.25, i/16) for i in range(17)]; xs = sorted(set(xs+[W-.55, -W+.55])); n = len(xs); A.add([(x, U(x)+.006, za(abs(x))) for x in xs]+[(x, U(x)+.006, ZB+.1) for x in xs], [(i, n+i, n+i+1, i+1) for i in range(n-1)]+[(i, i+1, n+i+1, n+i) for i in range(n-1)], 'wood'); d = [(x, za(abs(x))) for x in xs]+[(W+.25, ZB+.1), (-W-.25, ZB+.1)]; A.tube([(x, U(x)-.03, z) for x, z in d], .06, 6, 'grey', closed=True)
    r = lambda q: lines_on(A, q, lambda x, z: U(x), every=1.2)
    for sg in (1, -1):
        r([(sg*(W+.18), ZB+.1), (sg*(W+.18), E+.55), (sg*(W-.35), E-.02)]); r([(sg*(wq(y1)-.12), ZB+.12), (sg*(W+.25), ZB+.12)]); A.stairs((sg*3.2, f(3.2, E-1.9), E-2.0), (sg*3.2, U(3.2), E-.28), .8)
        for x, z, a, k in ((1.9, E, pi, 'd'), (1.05, E, pi, 'g'), (.4, E, pi, 'g'), (W, ZB-1.0, sg*pi/2, 's'), (5.6, ZB, pi, 'd'), (4.75, ZB, pi, 's')):
            A.push(T(sg*x, f(x, z-.2), z) @ RY(a))
            if k == 'd': A.door(0, .14, 0, 'z+', .72, 1.62); A.cube(.9, .05, .26, 0, 1.9, .12, 'grey')
            elif k == 'g': A.box(.5, 1.0, .06, 0, 1.25, .02, .02, 'grey'); A.cube(.38, .86, .02, 0, 1.25, .055, 'black'); [A.cube(.36, .03, .05, 0, .9+.14*i, .06, 'grey') for i in range(6)]
            else: scuttle_lid(A, 0, 1.55, 0, 0, .2)
            A.pop()
        A.tube([(sg*2.45, f(2)+.1, E-.09), (sg*2.45, y1-.2, E-.09)], .06, 7, 'grey'); hosereel(A, sg*5.0, f(5), ZB-.45, 0, .32, .5)
        for x in (5.95, 6.35): A.lathe([(.17, 0), (.17, .85), (.1, 1.0), (.06, 1.02), (.06, 1.12), (0, 1.12)], sg*x, f(6), ZB-.35, 'y', 14, 'grey')
        for x in (.2, 1.4): A.lathe([(.17, 0), (.17, .85), (.1, 1.0), (.06, 1.02), (.06, 1.12), (0, 1.12)], sg*x, f(0, E), E-.3, 'y', 14, 'grey')
    r([(2.7, E-.24), (-2.7, E-.24)])


def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F)
    for sg in (1, -1):
        for x, z, r, hh in ((5.4, -61.6, .42, 1.0), (4.2, -78.4, .4, 1.0), (2.6, -86.4, .32, .85), (3.4, -80.6, .3, .8)): mushroom(F, sg*x, on(x, z), z, r*.72, hh*.66) if free(x, z) else None
        for x, z, l in ((2.2, -62.8, 1.4), (2.6, -81.4, 1.3)): hatch(F, sg*x, on(x, z), z, 1.0, l) if free(x, z) else None
        capstan(F, sg*1.7, -79.2, .66); F.locker(sg*4.9, on(4.8, -64.2), -64.2, 1.4, .9, .55, sg*pi/2, 'grey') if free(4.9, -64.2) else None; cable_drum(F, sg*1.9, on(1.9, -88.2), -88.0, 0.0, .5, .8)
        F.lathe([(2.0, -.05), (2.0, .06), (1.7, .12), (0, .12)], sg*TUBES[0], on(*TUBES), TUBES[1], 'y', 44, 'grey'); F.bolts(30, 1.9, sg*TUBES[0], on(*TUBES)+.06, TUBES[1], r=.026)
        x, z = S2[-1][:2]; ready_box(F, sg*(x+1.2), on(x, z), z+.4, .8, .7, .4, sg*pi/2)
        for x, z in ((3.7, -83.0),): F.lathe([(.13, 0), (.1, .75), (0, .77)], sg*x, on(x, z), z, 'y', 12, 'grey'); F.handwheel(.28, sg*x, on(x, z)+.86, z, ax='y', mat='dark', knob=False)
        # a torpedo derrick beside each bank, laid along her
        x, z = 5.35, -67.0; F.lathe([(.2, 0), (.2, .1), (.12, .3), (.11, 1.5), (0, 1.5)], sg*min(x, ME(z)-.5), on(x, z), z, 'y', 14, 'grey'); F.beam((sg*min(x, ME(z)-.5), on(x, z)+1.45, z), (sg*(ME(-62)-.8), on(5, -62)+1.3, -62.2), .1, .14, 'grey')
        side_ = [(sg*(ME(z)+.35), z) for z in (-88.2, -89.4)]
    # her stream anchor on the port quarter in its hawse, its cable
    F.cable([(.9+i*.24, on(1.5, -84)+.12, -80.6-i*.5) for i in range(9)], .075); F.lathe([(.42, 0), (.42, .12), (.3, .22), (.2, .22), (.2, .02), (0, .02)], .9, on(.9, -80.3), -80.3, 'y', 22, 'grey')
    # the skylight over the wardroom
    z = -66.6; v = on(0, z)
    if True:
        z = -65.4; F.box(1.3, .46, 2.4, 0, v+.23, z, .04, 'wood'); F.loft([[(-.65, v+.46, z-1.2), (.65, v+.46, z-1.2), (0, v+.84, z-1.2)], [(-.65, v+.46, z+1.2), (.65, v+.46, z+1.2), (0, v+.84, z+1.2)]], 'wood')
        for q in (-1, 1):
            for e in (-.78, -.26, .26, .78): F.push(T(q*.325, v+.655, z+e) @ RZ(q*-.53)); F.cube(.44, .03, .42, 0, .0, 0, 'wood'); F.cube(.33, .03, .31, 0, .02, 0, 'glass'); F.pop()
    K_.lines(F, FR(ZB-4.0), FR(-65.4), 1.7); K_.lines(F, FR(-77.4), FR(-89.6), 1.7); K_.gear(F, [FR(z) for z in (-62.4, -79.4, -85, -89)], [FR(z) for z in (-65, -82, -87)])
    o = [(ME(z)-.12, z) for z in (-89.6, -90.9, -91.8, -92.4)]; lines_on(F, o+[(0, -92.7)]+[(-x, z) for x, z in o[::-1]], lambda x, z: on(x, min(z, -89.6) if False else z)-.01, every=1.5)
    a = -91.6; F.tube([(0, on(0, a), a), (0, on(0, a)+6.0, a-1.9)], .055, 9, 'grey'); [F.rod((q*.6, on(.6, a), a+1.1), (0, on(0, a)+2.2, a-.7), .028, 5, 'grey') for q in (-1, 1)]; F.lathe([(.09, 0), (.09, .1), (0, .15)], 0, on(0, a)+6.0, a-1.9, 'y', 10, 'grey')


# ---- her rigging ----------------------------------------------------------------------------------------------------------------------------------
def span(w, A, B, sag=.5, r=.012, n=10):
    A, B = Vector(A), Vector(B); w.tube([A+(B-A)*(i/n)-Vector((0, 4*sag*(i/n)*(1-i/n), 0)) for i in range(n+1)], r, 4, 'rail')
    for t in (.06, .94): c = A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.26), (.05, -.2), (.03, -.1), (.05, 0), (.03, .1), (.05, .2), (0, .26)], ax='y', seg=7, mat='dark'); w.pop()


def rigging(out):
    w = P('Rigging'); out.append(w); zf, za = 15.05, -1.25
    for q in (-1, 1):
        for a, b in ((6.0, 5.2), (4.2, 3.6)): span(w, (q*a, 24.95, zf), (q*b, 25.75, za), .6)
        span(w, (q*2.4, 32.45, zf), (q*1.6, 31.75, za), .5); span(w, (q*1.6, 31.7, za), (q*.8, 24.2, -21.4), .5); span(w, (q*4.4, TB+1.95, 15.4), (q*5.4, 25.75, za), .3) if False else None
        w.rod((q*.2, 25.2, za), (q*5.2, D1+.05, -9.4), .018, 4, 'rail'); w.rod((q*.12, 30.6, za), (q*4.6, FL+.05, -.6), .015, 4, 'rail'); w.rod((q*.15, 30.8, 15.15), (q*3.3, TB+2.0, 18.4), .015, 4, 'rail')
        for t in (.4, .53, .66, .79, .92): w.rod((q*6.4*t, 24.85, zf), (q*(2.4+1.6*(t-.4)), 12.2, 14.0+t), .008, 3, 'rail')
        for t in (.5, .75, .95): w.rod((q*5.6*t, 25.6, za), (q*(3.3+1.2*(t-.5)), FL+1.0, -1.6), .008, 3, 'rail')
        for v in (TB+1.0,): [w.rod((q*lerp(3.5, 6.2, k), v, 23.0), (q*(4.0+k), D3+1.3, 20.4), .008, 3, 'rail') for k in (.45, .7, .95)]
    span(w, (0, 35.2, 15.15), (0, 33.2, za), .4); span(w, (0, RF+5.6, 21.45), (0, on(0, 88)+4.2, 90.5), 1.2); span(w, (0, 24.4, -21.4), (0, 33.2, za), .4); span(w, (0, 24.4, -21.4), (0, on(0, -91)+5.4, -93.2), 1.0)


PARTS = [underwater, sides, forecastle, barbettes, deck_one, bridge, tower_, funnel, boats, cranes_, catapult, after_house, waist, step, quarterdeck, rigging]
bk.on = on
