"""Steel Currents: Naval Battles. KMS Frithjof, a large cruiser of the Kriegsmarine's last plans that was never laid
down: the Scharnhorst's nine 28 cm on a hull of her own, fourteen 15 cm in seven twins, two banks of five tubes, four
twin 5.5 cm and twenty-one fourfold 3 cm.

She has no photographs. What the game has always given her is kept: her length, where her guns stand, the shape
she shows against the sky, which is the Scharnhorst's carried further. So her tower, her funnel, her hangar and her
masts are the ones that ship's drawing gives (scharnhorst.py), set on this hull and at these heights; her bridge block
is taller and glazed, her decks, stands and tubs are laid for this battery, and what is on them is her own. *Worked
out*: her fittings. Metres: z from her middle, y from her waterline. Her big searchlights are the game's own
(shared/lampSeats.js), and so is her catapult's girder."""
from common import *
from hullform import FT
from frithjof_lines import L, STATIONS, STERN, M as FEET, F as FR
from parts import bilge_keel, rudder
from usn_battleship import side, light_shield
from decks import Deck
from kriegsmarine import *
import random
import kriegsmarine as km
import bismarck as bk
from bismarck import fit, footband, knees, platform, shield, wall_at, arc_in, capstan
import scharnhorst as sh, beowulf as bw, hipper
from hipper import raft, X_
from beowulf import tub

CAM = .018; K_ = Deck(L, CAM); MD, ME = K_.MD, K_.ME
def on(x, z): return MD(x, z)
LAMPS = []; D1, D2, D3, D4, D5, FL, TB = 7.7, 10.0, 12.45, 15.2, sh.D5, sh.FL, sh.TB

# ---- her mountings ------------------------------------------------------------------------------------------
KINDS = km.KINDS
TT = [(62.92, 6.85), (45.5, 10.1), (-68.56, 6.75)]
S15 = [(9.6, 7.8, D1+.45, 0), (12.6, -3.1, D1+.45, 0), (9.6, -14.1, D1+.45, pi)]; S15C = (-54.45, D1+.45)
S55 = [(11.6, 2.95), (11.6, -9.3)]
FT_ = 10.05                                                                             # the flak stands on their drums
S3 = [(8.1, 36.0, None, .5), (4.35, 16.6, D5, pi/2), (9.45, 18.9, FT_, 1.1), (2.75, -41.3, 11.0, pi), (3.9, -8.0, FL, 1.9), (6.3, -28.7, 11.15, pi/2), (9.1, -35.6, FT_, 2.0), (5.02, -44.8, D1, 2.0), (9.9, -52.6, None, 2.2), (5.3, 38.7, D1, .5)]
TUBES = (12.5, -22.4)


def hers():
    """The other two ships' drawings, set to this ship's hull and heights."""
    for m in (bk, hipper): m.on = on
    for m in (sh, bw): m.L, m.K_, m.MD, m.ME, m.on, m.FR, m.FEET, m.LAMPS = L, K_, MD, ME, on, FR, FEET, LAMPS
    sh.TT, sh.D4 = TT, D4; sh.S37 = S3[:4]; sh.S2 = [(0, 0, 0, 0), (0, 12.4, TB, 0), (3.9, -8.0, FL, 1.8)]; sh.S4 = [(6.3, -28.7, 11.15, pi/2)]


def back():
    import importlib
    for m in (sh, bw): importlib.reload(m)


SEATS = [('t28c34a', 'Turret_1', 0, TT[0][1], TT[0][0], 0), ('t28c34f', 'Turret_2', 0, TT[1][1], TT[1][0], 0), ('t28c34f', 'Turret_3', 0, TT[2][1], TT[2][0], pi)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, v, a) in enumerate(S15): SEATS.append(('s15c28', f'Six_{s}{i+1}', sg*x, v, z, a))
    for i, (x, z) in enumerate(S55): SEATS.append(('aa55', f'Flak55_{s}{i+1}', sg*x, on(x, z)+.06, z, sg*pi/2))
    for i, (x, z, v, a) in enumerate(S3): SEATS.append(('aa30q', f'Flak30_{s}{i+1}', sg*x, (on(x, z) if v is None else v)+.06, z, sg*a if a != pi else pi))
    SEATS.append(('tt5g', f'Tubes_{s}', sg*TUBES[0], on(*TUBES)+.12, TUBES[1], 0))
SEATS += [('s15c28', 'Six_C', 0, S15C[1], S15C[0], pi), ('aa30q', 'Flak30_F', 0, FL+.06, -11.25, pi)]
SHEET = {'main': ['t28c34a', 't28c34f'], 'sec': ['s15c28'], 'names': ['Anton', 'Bruno', 'Caesar'], 'aa': [
    ('aa55', '5.5 cm Gerät 58 twin', 55, 1.2, 5500, 'aa55', (-.17, 1.57), ['Her four 5.5 cm twins, two a side in her waist. (Two more ride on the roofs of Bruno and Caesar', 'and are drawn with them.)'], 'dp'),
    ('aa30q', '3 cm Flak 103/38', 30, .25, 2800, 'aa30', (-.17, 1.57), ['And twenty-one fourfold 3 cm, from before her bridge to abreast Caesar.'])]}
VIEWS = {**sh.VIEWS, 'fun': ((36, 30, -34), (0, 14, -8), 46), 'fbr': ((26, 26, 76), (0, 14, 28), 42), 'step': ((30, 20, -98), (0, 7, -60), 44), 'waist': ((46, 16, 6), (10, 8, -4), 52), 'gun': ((17, 17, 72), (0, 10, 48), 42)}


def build():
    hers(); LAMPS.clear(); out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=46, camber=CAM, across=12, paint=lambda z: 'wood' if z < 104 else 'deck'); H.crease = 40; out.append(H)
    underwater(out); bw.sides(out); bw.forecastle(out); sh.barbettes(out); deck_one(out); sh.bridge(out); lights(out); sh.tower_(out); sh.funnel(out); sh.midships(out); sh.cranes_(out); sh.hangar(out); sh.mainmast(out); sh.after_house(out)
    stands(out); waist(out); quarterdeck(out); sh.rigging(out); back()
    return out, stand(out, SEATS, KINDS, crease_by={'t28c34f': 28, 't28c34a': 28, 's15c28': 28})


# ---- below her waterline -------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); m = FEET
    K_.screws(K, [(6.27*m, FR(-72), 3.4*m, 6.27*m, FR(-96.6), 3.55*m, ((FR(-94.4), 3.4*m, 6.4*m),), 10.0)])
    Y = -6.42; K.tube([Vector((0, Y, -82.0)), Vector((0, Y, -99.0))], .25, 18, 'hull'); K.lathe([(.86, 0), (.82, 3.0), (.66, 7.0), (.46, 10.0), (0, 10.0)], 0, Y, -84.6, '-z', 26, 'hull'); K.tube([(0, Y, -96.2), (0, Y, -96.4), (0, Y, -97.6), (0, Y, -97.8)], .45, 18, 'hull'); R = []
    for s in (1, -1): foil(K, Vector((0, Y, -97.0)), Vector((s*2.2, L.y(L.foot(FR(-97.0)))+.7, -96.8)), 1.0, .16)
    for z in [lerp(-82, -95.4, i/14) for i in range(15)]: t = (z+82)/-13.4; w = .4*max(0, 1-t)**.6+.06; h = L.y(L.foot(FR(z)))+.25; b = min(Y, h-.05); R.append([(w, b, z), (w*1.1, h, z), (-w*1.1, h, z), (-w, b, z)])
    K.loft(R, 'hull')
    for s in (1, -1):
        with K.at(T(s*2.71, -2.6, 0) @ RZ(s*-.1) @ T(0, 2.6, 0)): rudder(K, [(-6.9, -100.7), (-5.0, -100.4), (-2.2, -100.2)], [(-6.9, -105.6), (-5.0, -106.0), (-2.0, -106.2)], .78, x=0); K.lathe([(.46, -2.8), (.46, -1.2)], 0, 0, -102.2, 'y', 20, 'hull')
    bilge_keel(K, L, -36, 34, y=lambda z: -7.75+.0011*abs(z)**1.7, d=.8)


# ---- her superstructure deck, the stands of her 15 cm run out from it ------------------------------------------------------------
D1O = [(1.9, -58.2), (6.65, -50.2), (6.65, -42.4), (6.9, -40.6), (6.9, -16.4), (8.95, -12.6), (8.95, 6.4), (7.9, 9.6), (6.5, 12.4), (6.35, 21.4), (6.35, 34.6), (6.6, 37.4), (7.3, 39.0), (6.5, 40.6), (4.6, 41.6)]
H1O = [(x*.985-.02, z+(.12 if z < -50 else 0)) for x, z in D1O]


def deck_one(out):
    A = P('Superstructure_Deck'); out.append(A); H = mirror(H1O); A.prism(H, lambda x, z: on(x, z)-.06, D1-.06, 'grey', bottom=False, top=False); A.tube([(x*1.002, on(x, z)+.05, z) for x, z in H], .05, 5, 'dark', closed=True); footband(A, H, on); deck_plate(A, mirror(D1O), D1, .1, 'wood')
    fit(A, H1O, on, D1-.1, [(0, .2, 's'), (0, .45, 'd'), (0, .7, 's'), (1, .12, 's'), (1, .3, 's'), (1, .5, 'd'), (1, .7, 's'), (1, .88, 'w'), (3, .04, 's'), (3, .1, 'g'), (3, .17, 'g'), (3, .25, 'd'), (3, .33, 's'), (3, .4, 'G'), (3, .47, 'G'), (3, .55, 's'), (3, .62, 'd'), (3, .7, 's'), (3, .77, 'h'), (3, .84, 's'), (3, .93, 'l'),
        (5, .06, 's'), (5, .3, 'd'), (5, .47, 's'), (5, .56, 'g'), (5, .66, 's'), (5, .9, 's'), (8, .3, 's'), (8, .7, 'd'), (9, .06, 's'), (9, .15, 's'), (9, .24, 'g'), (9, .33, 'g'), (9, .44, 'd'), (9, .54, 's'), (9, .63, 's'), (9, .72, 'b'), (9, .82, 's'), (9, .92, 'w')])
    for sg in (1, -1):
        S_ = lambda q: side(q, sg)
        for i in (0, 2):                                                                                   # the forward and after stands: a round of deck on a drum
            x, z = S15[i][:2]; A.lathe([(2.3, on(x, z)-.1), (2.3, D1-1.0), (2.72, D1-.2), (2.72, D1-.06)], sg*x, 0, z, 'y', 44, 'grey'); deck_plate(A, ring_of(sg*x, z, 2.85, n=44), D1+.004, .1, 'grey'); [(A.push(T(sg*x, 0, z) @ RY(sg*t)), A.port(0, on(x, z)+1.4, 2.3, 'z+', .15), A.pop()) for t in (.7, 1.6, 2.4)]
            for t in [2*pi*k/12 for k in range(12)]: px, pz = sg*x+2.33*math.sin(t), z+2.33*math.cos(t); bracket(A, (px, pz), (sg*x+2.8*math.sin(t), z+2.8*math.cos(t)), D1-.1, .8, .05)
            A.push(T(sg*x, on(x, z)+.12, z) @ RY(sg*(1.1 if i else 2.0))); A.door(0, 0, 2.29, 'z+', .66, 1.5); A.pop()
        x, z = S15[1][:2]; o = S_([(8.8, -6.1), (11.2, -6.4), (14.0, -6.3), (15.5, -4.9), (15.5, -1.3), (14.0, .1), (11.2, .2), (8.8, -.1)]); deck_plate(A, o, D1+.004, .1, 'grey'); h = S_([(8.7, -5.3), (14.0, -5.1), (14.4, -4.6), (14.4, -1.6), (14.0, -1.1), (8.7, -.9)]); A.prism(h, lambda a, b: on(min(abs(a), 14.0)*(1 if a > 0 else -1), b)-.08, D1-.06, 'grey', bottom=False, top=False); footband(A, h, lambda a, b: on(14.0, b)-.02) if False else None
        for e in (-4.6, -3.1, -1.6): bracket(A, (sg*14.4, e), (sg*15.4, e), D1-.1, 1.3, .06)
        for e in (-3.9, -2.4): A.port(sg*14.4, 6.8, e, X_(sg), .17)
        for a, b in ((-5.25, -6.3), (-.95, .1)): [bracket(A, (sg*q, a), (sg*q, b), D1-.1, .8, .05) for q in (10.4, 12.4)]; A.port(sg*12.0, 6.8, a, 'z-' if a < -3 else 'z+', .15) if False else None
        for x, z, v, _ in S15: A.lathe([(2.2, -.02), (2.2, .2), (2.1, .28), (2.1, .33), (0, .33)], sg*x, D1, z, 'y', 48, 'grey'); A.bolts(30, 2.15, sg*x, D1+.2, z, r=.026)
        A.stairs((sg*7.75, on(7.7, -31.2), -31.2), (sg*7.75, D1, -28.9), .72); deck_plate(A, S_([(6.6, -28.95), (8.2, -28.95), (8.2, -27.8), (6.6, -27.8)]), D1-.003, .09); lines_on(A, [(sg*8.1, -28.8), (sg*8.1, -27.9), (sg*6.95, -27.9)], D1, every=1.0)
        A.stairs((sg*7.15, on(7.1, 25.6), 25.6), (sg*7.15, D1, 27.8), .72); deck_plate(A, S_([(6.2, 27.75), (7.6, 27.75), (7.6, 28.9), (6.2, 28.9)]), D1-.003, .09); lines_on(A, [(sg*7.5, 27.9), (sg*7.5, 28.8), (sg*6.4, 28.8)], D1, every=1.0)
        for x, z, r, hh in ((7.6, 1.8, .36, .95), (5.2, -19.0, .36, .9), (5.4, -24.6, .4, 1.0), (3.0, -57.0+.8, .32, .85), (4.6, 34.0, .36, .95), (8.2, 4.4, .3, .85)): mushroom(A, sg*x, D1, z, r*.8, hh)
        for x, z, a in ((8.3, .4, sg*pi/2), (6.2, -17.6, sg*pi/2), (3.2, -48.0, 0), (5.7, -47.2, sg*pi/2), (5.6, 33.0, sg*pi/2), (4.6, 40.4, 0)): ready_box(A, sg*x, D1, z, 1.1, .9, .52, a)
        for x, z, yw in ((5.6, -15.0, 2.2), (7.2, 9.6, .5), (5.5, -40.6, 1.6)): cowl(A, sg*x, D1, z, sg*yw, .28, 1.55)
        hosereel(A, sg*6.0, D1, -21.4, sg*pi/2, .36, .56); hosereel(A, sg*5.7, D1, 36.0, sg*pi/2, .36, .56); hatch(A, sg*3.4, D1, 38.0, .95, 1.2); [A.lathe([(1.1, -.02), (1.1, .06), (0, .06)], sg*x, D1, z, 'y', 32, 'grey') for x, z, v, _ in S3 if v == D1]
        light_shield(A, S_([(4.6, 40.75), (5.8, 40.55), (6.55, 40.2), (7.0, 39.2), (6.65, 37.7)]), lambda a, b: D1, 1.05); light_shield(A, S_([(6.5, -43.4), (6.5, -46.4)]), lambda a, b: D1, 1.05)
    A.lathe([(2.2, -.02), (2.2, .2), (2.1, .28), (2.1, .33), (0, .33)], 0, D1, S15C[0], 'y', 48, 'grey'); A.bolts(30, 2.15, 0, D1+.2, S15C[0], r=.026)
    holes = [(s*x, z, r) for s in (1, -1) for x, z, r in ((7.7, -28.4, 1.5), (7.15, 28.3, 1.5), (9.6, 7.8, 3.6), (9.6, -14.1, 3.6), (8.9, -3.1, 3.6), (6.6, 39.0, 2.6), (6.65, -44.9, 2.0))]+[(0, TT[1][0], 5.6), (0, S15C[0], 4.6)]
    rails(A, [(x*.985, z) for x, z in outset(mirror(D1O), -.12, True)], D1, holes=holes, every=1.8)


def lights(out):
    """The armoured bridge in the head of the block: a row of deep square lights under her open bridge, right round its front."""
    B = P('Bridge_Lights'); out.append(B); BO = sh.BO
    for i, n in ((2, 4), (3, 5), (4, 3)):
        for k in range(n):
            t = (k+.5)/n if i != 4 else 1-(k+.5)/n*.98
            for sg in (1, -1):
                with B.at(wall_at(B, 14.32, BO, i, t, sg)): B.box(.8, .72, .06, 0, 0, .01, .02, 'grey'); B.cube(.62, .52, .03, 0, 0, .035, 'glass'); B.cube(.92, .05, .26, 0, .42, .11, 'grey'); [B.lathe([(.024, 0), (0, .026)], e*.35, c*.31, .04, 'z', 5, 'grey') for e in (-1, 1) for c in (-1, 1)]
    o = mirror(BO); [B.tube([(x*1.004, v, z) for x, z in o], 1, mat='grey', sq=(.05, .16), closed=True) for v in (13.72,)]
    for sg in (1, -1):                                                                                      # a stiffening strake at each deck of the front, bolted
        for v in (9.0, 11.3): a, b = BO[3], BO[4]; B.tube([(sg*a[0]*1.004, v, a[1]), (sg*b[0], v, b[1]+.03), (0, v, 34.99)], 1, mat='grey', sq=(.05, .2)); [B.lathe([(.03, 0), (0, .03)], sg*lerp(a[0], b[0], t)*1.007, v, lerp(a[1], b[1], t)+.045, 'z', 6, 'grey') for t in [(k+.5)/12 for k in range(12)]]


# ---- the tubs of her light guns ------------------------------------------------------------------------------------------------------
def stands(out):
    A = P('Gun_Stands'); out.append(A)
    for sg in (1, -1):
        for x, z in S55: v = on(x, z); A.lathe([(1.4, -.1), (1.4, .02), (1.32, .06), (0, .06)], sg*x, v, z, 'y', 40, 'grey'); tub(A, sg*x, z, 1.85, v, 1.15, open_=sg*-pi/2)
        for i, op in ((2, -pi/2), (6, -pi/2)):                                       # the drums abreast her bridge and her hangar, a louvre and a door in each
            x, z, v, _ = S3[i]; A.lathe([(1.45, on(x, z)-.08), (1.45, v-1.1), (1.98, v-.25), (2.0, v-.1), (2.0, v), (0, v)], sg*x, 0, z, 'y', 44, 'grey'); A.lathe([(1.5, on(x, z)+.12), (1.5, on(x, z)+.02)], sg*x, 0, z, 'y', 44, 'dark'); tub(A, sg*x, z, 1.97, v, 1.05, open_=sg*op); A.ring(1.47, .028, sg*x, 8.0, z, 'y', 44, 4, 'grey')
            A.push(T(sg*x, on(x, z)+.12, z) @ RY(sg*pi/2*.4)); A.door(0, 0, 1.44, 'z+', .64, 1.55); A.pop(); A.push(T(sg*x, 0, z) @ RY(sg*op)); A.rungs(0, on(x, z)+.3, v+.3, 1.45, 'z+', .4, .33, .3); A.pop(); A.port(sg*(x+1.45), 7.4, z, X_(sg), .15)
            for t in [2*pi*(k+.5)/10 for k in range(10)]: A.push(T(sg*x, 0, z) @ RY(t)); A.side([(1.44, v-1.6), (1.46, v-1.6), (1.92, v-.3), (1.44, v-.3)], .04, 0, mat='grey'); A.pop()
        for i in (0, 8): x, z = S3[i][:2]; v = on(x, z); A.lathe([(1.1, -.06), (1.1, .06), (0, .06)], sg*x, v, z, 'y', 32, 'grey'); tub(A, sg*x, z, 1.9, v, 1.05, open_=sg*-pi/2); ready_box(A, sg*(x-.4), on(x, z-2.7), z-2.7, 1.0, .8, .45, 0)
        x, z, v, _ = S3[4]; A.lathe([(1.1, -.02), (1.1, .06), (0, .06)], sg*x, v, z, 'y', 32, 'grey')
        x, z = TUBES; A.lathe([(1.42, -.1), (1.42, .06), (1.3, .12), (0, .12)], sg*x, on(x, z), z, 'y', 44, 'grey'); A.bolts(24, 1.36, sg*x, on(x, z)+.08, z, r=.024)


def waist(out):
    F = P('Lifelines'); out.append(F)
    for a, b in ((46, 6.4), (-12.4, -15.4), (-27.6, -53)): K_.lines(F, FR(a), FR(b), 1.8)
    K_.gear(F, [FR(z) for z in (31.0, 12.4, -30, -46)], [FR(z) for z in (39.6, 24.4, -31.8, -49.6)])
    for sg in (1, -1):
        for x, z, r, hh in ((10.8, 32.6, .45, 1.05), (11.6, 23.4, .4, 1.0), (12.4, -31.0, .45, 1.05), (10.6, -41.4, .45, 1.1), (8.8, -47.0, .4, 1.0), (11.4, 14.2, .4, 1.0)): mushroom(F, sg*x, on(x, z), z, r*.72, hh*.66)
        for x, z in ((9.4, 14.0), (9.6, -43.8), (8.4, 30.6), (10.6, -18.4+.4)): hatch(F, sg*x, on(x, z), z, 1.05, 1.5) if z != -18.0 else None
        F.locker(sg*7.6, on(7.6, 32.0), 32.0, 1.5, .95, .6, sg*pi/2, 'grey'); cable_drum(F, sg*8.0, on(8, -47.8), -47.8, 0.0, .72, 1.1)
        x, z = sg*11.0, 29.0; F.whaleboat(x, on(11, z)+.75, z, 8.6, 2.3, 1.05, yaw=sg*-.24, cover=False, gripes=(-2.6, 2.6)); [(F.push(T(x, on(11, z), z) @ RY(sg*-.24)), F.side([(e-.1, 0), (e+.1, 0), (e+.08, .95), (e-.08, .95)], 1.8, 0, mat='grey'), F.pop()) for e in (-2.5, 2.5)]
        for e in (-3.4, 3.4): px, pz = sg*(ME(z+e)-.45), z+e; v = on(12.6, pz); F.lathe([(.2, 0), (.2, .08), (.12, .3), (.11, .9), (0, .9)], px, v, pz, 'y', 14, 'grey'); F.tube([(px, v+.2, pz), (px, v+2.4, pz), (px-sg*.3, v+2.95, pz), (px-sg*.9, v+3.2, pz), (px-sg*1.4, v+3.15, pz)], .085, 9, 'grey')
        for x, z in ((8.7, 23.6), (8.3, -39.4)): [raft(F, sg*x, on(x, z)+.05+.42*k, z, 1.5, 2.0) for k in range(3)]


def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F)
    for sg in (1, -1):
        for x, z, r, hh in ((9.4, -61.0, .42, 1.05), (7.6, -75.4, .42, 1.05), (6.8, -84.0, .4, 1.0), (4.6, -90.6, .38, .95), (3.0, -98.6, .38, .95), (5.0, -101.4, .36, .95), (1.8, -112.0, .34, .9), (8.8, -69.6, .4, 1.0)): mushroom(F, sg*x, on(x, z), z, r*.72, hh*.66)
        for x, z, l in ((2.4, -83.8, 1.6), (5.0, -81.0, 1.4), (1.8, -100.6, 1.5), (6.2, -91.4, 1.4), (3.6, -109.0, 1.3)): hatch(F, sg*x, on(x, z), z, 1.05, l)
        capstan(F, sg*2.4, -94.6, .74); F.locker(sg*6.2, on(6.2, -87.4), -87.4, 1.5, .9, .55, sg*pi/2, 'grey'); cable_drum(F, sg*4.6, on(4.6, -86.4), -86.4, 0.0, .72, 1.05); cable_drum(F, sg*3.0, on(3, -106.0), -106.0, 0.0, .55, .85); [raft(F, sg*7.4, on(7.4, -79.4)+.05+.42*k, -79.4, 1.5, 2.0) for k in range(3)]
        F.lathe([(.14, 0), (.11, .8), (0, .82)], sg*5.6, on(5.6, -96.0), -96.0, 'y', 12, 'grey'); F.handwheel(.3, sg*5.6, on(5.6, -96.0)+.92, -96.0, ax='y', mat='dark', knob=False)
        for z in (-112.0, -113.6): x = sg*(ME(z)-.8); F.box(.5, .1, 1.1, x, on(3, z)+.06, z, .02, 'grey'); [F.cyl(.24, .8, x, on(3, z)+.35, z+e, 'x', 16, .02, 'dark') for e in (-.28, .28)]
    F.cable([(1.4+i*.3, on(2, -104)+.14, -103.4-i*.62) for i in range(10)], .085); F.lathe([(.5, 0), (.5, .14), (.34, .26), (.22, .26), (.22, .02), (0, .02)], 1.4, on(1.4, -103.0), -103.0, 'y', 22, 'grey')
    z = -88.6; v = on(0, z); F.loft([[(-.75, v, z-1.4), (.75, v, z-1.4), (.75, v+.48, z-1.4), (0, v+.9, z-1.4), (-.75, v+.48, z-1.4)], [(-.75, v, z+1.4), (.75, v, z+1.4), (.75, v+.48, z+1.4), (0, v+.9, z+1.4), (-.75, v+.48, z+1.4)]], 'wood')
    for q in (-1, 1):
        for e in (-.9, -.3, .3, .9): F.push(T(q*.375, v+.695, z+e) @ RZ(q*-.51)); F.cube(.48, .03, .46, 0, .0, 0, 'wood'); F.cube(.36, .03, .34, 0, .02, 0, 'glass'); F.pop()
    K_.lines(F, FR(-53), FR(-113.0), 1.8); K_.gear(F, [FR(z) for z in (-62, -78, -90, -102, -111)], [FR(z) for z in (-68, -84, -107)]); o = [(ME(z)-.12, z) for z in (-113.0, -115.2, -117.0, -118.5, -119.3)]; lines_on(F, o+[(0, -119.75)]+[(-x, z) for x, z in o[::-1]], on, every=1.6)
    a = -118.2; F.tube([(0, on(0, a), a), (0, on(0, a)+6.0, a-1.5)], .06, 9, 'grey'); [F.rod((q*.7, on(.7, a), a+1.2), (0, on(0, a)+2.2, a-.5), .03, 5, 'grey') for q in (-1, 1)]; F.lathe([(.1, 0), (.1, .1), (0, .16)], 0, on(0, a)+6.0, a-1.5, 'y', 10, 'grey')
