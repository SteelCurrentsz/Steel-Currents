# RM Littorio (Remodeled)
"""Steel Currents: Naval Battles. The battleship Littorio (`roma` in the game's files, as load outs saved
before her name was changed know her by it): nine 381 mm in three triples, twelve 152 mm in four, twelve
90 mm in single stabilised houses, a round tower of storeys with a rangefinder's box out of either
quarter, two funnels with slanted mouths, and a deck cut down aft for her catapult.

Her hull and what stands where along her are off the US Navy's recognition plate of her class of February
1943 (ONI 202, a side and a plan to one scale); her upperworks (roma_up.py), her 90 mm seats and the gear
about her decks are laid out over three pictures of her the owner supplied, with the lens of each worked
out. What neither shows is the game's. Metres: x to port, z ahead of her middle, y over her waterline.
The girder of her catapult and her big searchlights are the game's own (seaplaneFits.js,
shared/lampSeats.js)."""
from regia import *
import regia as rg
from kriegsmarine import smooth, cowl, cable_drum, seabee, cradle, lamp_
from usn_cruiser import pole, yard_on
from hullform import FT
from roma_lines import L, STATIONS, STERN, F0, T0
from parts import bilge_keel, rudder
import random
from marine import windows
from decks import *

P.port_seg = 12; P.door_seg = 2; tube_ = P.tube
P.tube = lambda s, pts, r, seg=8, *a, **k: tube_(s, pts, r, 4 if r <= .052 and seg == 5 else seg, *a, **k)
K_ = Deck(L, None); MD, ME = K_.MD, K_.ME
fr = lambda z: F0-z; hf = lambda v: (v+T0)/FT; ZB = L.zb
FC = lambda z: L.upper_y(z)                                                        # the edge of her weather deck
def U(x, z): return MD(x, z)
import roma_up as up
from roma_up import HC, FA, FB, FD, MZ, AZ, house_, platform_a, tower_foot, bridge, tower, foremast, funnels, lamp_bridge, directors, after_tower, boats, stern_crane, litter
up.hers(U=U)
import roma_fc as fc
fc.hers(L=L, U=U, ME=ME); stripes = fc.stripes
TT = [(52.2, 8.6), (30.8, 12.9), (-60.2, 10.9)]
KINDS = rg.KINDS
S15 = [(10.8, 8.35, 20.6, 0), (10.0, 7.85, -51.2, pi)]
S15T = 2.78                                                                          # the stands on their roofs
H90 = [(9.35, -20.6), (10.3, -13.8), (11.0, -7.2), (11.1, -.5), (10.0, 5.2), (8.4, 10.7)]                    # her 90s, each on a broad round seat, its rim wrapped in canvas
HY = 9.75
A37 = [(8.4, -2.4, 1.5), (7.9, 1.2, 1.3)]                                            # her 37 mm twins on the midships platform
F37 = [(0, 111.05), (0, 105.95), (0, 95.75), (0, 86.75)]                                # and the singles down the middle of her forecastle
A20 = [(7.3, -13.3, FD, 2.0), (6.5, 4.3, FA, 1.0), (9.2, -37.0, None, 1.7), (5.0, -43.0, HC, 1.9), (8.5, -65.9, None, 2.2)]
SEATS = [('t381f', 'Turret_1', 0, TT[0][1], TT[0][0], 0), ('t381t', 'Turret_2', 0, TT[1][1], TT[1][0], 0), ('t381t', 'Turret_3', 0, TT[2][1], TT[2][0], pi)]
ON = {}
for i, (z, v) in ((1, TT[1]), (2, TT[2])):
    for sg, s in ((1, 'P'), (-1, 'S')): nm = f'Roof37_{i+1}{s}'; SEATS.append(('aa37i', nm, sg*2.45, v+4.18, z-9.1 if i == 1 else z+9.1, sg*(1.2 if i == 1 else 1.9))); ON[nm] = f'No.{i+1}'
for i, (x, z) in enumerate(F37): SEATS.append(('aa37is', f'Single37_{i+1}', x, U(x, z)+.05, z, 0))
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, v, z, a) in enumerate(S15):
        n = 2*i+(1 if sg > 0 else 2); SEATS.append(('t152i', f'Second_{n}', sg*x, v, z, a)); nm = f'Roof20_{n}'; SEATS.append(('aa20i', nm, sg*x, v+S15T+.03, z, sg*(1.2 if i == 0 else 1.9)))
    for i, (x, z) in enumerate(H90): SEATS.append(('h90', f'Ninety_{s}{i+1}', sg*x, HY, z, sg*pi/2))
    for i, (x, z, a) in enumerate(A37): SEATS.append(('aa37i', f'Twin37_{s}{i+1}', sg*x, FA+.03, z, sg*a))
    for i, (x, z, v, a) in enumerate(A20): SEATS.append(('aa20i', f'Twin20_{s}{i+1}', sg*x, (U(x, z) if v is None else v)+.03, z, sg*a))

SHEET = {'main': ['t381f', 't381t'], 'sec': ['t152i'], 'on': ON, 'aa': [
    ('h90', '90 mm/50 Ansaldo 1939', 90, 2.6, 7000, 'dp', (-.052, 1.309), ['Twelve 90 mm/50 in single stabilised houses, six a side in a curved row along her deck.'], 'dp'),
    ('aa37i', '37 mm/54 Breda twin', 37, .4, 3500, 'aa2', (-.175, 1.396), ['Eight 37 mm/54 Breda twins: a pair in the stand on No.2\'s roof, a pair on No.3\'s, and two a side', 'on her midships platform.']),
    ('aa37is', '37 mm/54 Breda', 37, .4, 3500, 'aa1', (-.087, 1.571), ['Four single 37 mm/54 on her forecastle.']),
    ('aa20i', '20 mm/65 Breda twin', 20, .12, 1800, 'aa20', (-.175, 1.571), ['Fourteen 20 mm/65 Breda twins: one on the roof of each 152 mm, the rest on her platforms, her', 'after house and her quarterdeck.'])]}
FIT = dict(seed=43, dense=.9, skip=('Hull_Fittings', 'Deckhouse', 'Gun_Platform', 'Tower_Foot', 'Bridge', 'Tower', 'Foremast', 'Funnels', 'Lamp_Bridge', 'Directors', 'After_Tower', 'Quarterdeck', 'Forecastle_Gear'), bridges=())      # nothing hung on her walls that the pictures don't show
VIEWS = {'ear': ((9, 41, 22), (3.5, 31, 11.5), 24), 'back': ((-14, 27, -12), (0, 19, 9), 30), 'brk': ((22, 14, -104), (4, 5, -68), 34), 'bow': ((-86, 34, 196), (0, 9, 36), 32), 'quarter': ((92, 40, -200), (0, 7, -40), 32), 'port': ((330, 20, 0), (0, 14, 0), 43), 'stbd': ((-330, 20, 0), (0, 14, 0), 43), 'top': ((0, 340, 0), (0, 0, .01), 42),
         'bridge': ((-32, 24, 44), (0, 20, 10), 40), 'bridgeaft': ((30, 30, -16), (0, 20, 8), 44), 'tower': ((-20, 34, 34), (0, 28, 11), 36), 'towertop': ((16, 40, 32), (0, 32, 10), 36), 'ahead': ((0, 20, 70), (0, 20, 10), 34), 'fcsl': ((30, 24, 134), (0, 7, 84), 42), 'side': ((44, 22, 32), (6, 10, 2), 46),
         'waist': ((46, 30, -36), (3, 12, -10), 42), 'funnel': ((30, 34, -34), (0, 18, -10), 44), 'after': ((-30, 28, -58), (0, 14, -30), 42), 'boats': ((26, 26, -62), (0, 11, -40), 42), 'aircraft': ((36, 28, -140), (0, 5, -96), 44), 'stern': ((-34, 12, -152), (0, 3, -112), 38), 'under': ((-46, -18, -146), (0, -5, -94), 34), 'anchors': ((-34, 10, 146), (-3, 5, 104), 26), 'belt': ((-60, 6, 90), (-14, 2, 46), 26)}

LAMPS = [('sl_eu120', sg*x, y, z, sg) for x, y, z in ((2.35, 24.24, 6.3), (2.1, 19.99, AZ-.9), (4.2, 19.04, AZ+1.6)) for sg in (1, -1)]


def bare(H, dk, top):
    """Her upper deck, but none of it under the bands of her forecastle: they are her deck there (a skin laid over it flickered)."""
    n = len(H.F); zs = sorted(p[2] for p in top); zc = max(z for z in zs if z < 34.6); ze = min(z for z in zs if z > 118.4); dk(top, lambda z: 'deck' if not zc < z < ze else 'red', 16)
    r = H.mats.index('red'); keep = [i for i, m in enumerate(H.M) if i < n or m != r]; H.F = [H.F[i] for i in keep]; H.M = [H.M[i] for i in keep]; fc.ZC = zc


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=34); H.crease = 40; out.append(H); bare(H, dk, top); dk(low, lambda z: 'wood')
    for f in PARTS: f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t381f': 28, 't381t': 28, 't152i': 28, 'h90': 34})


def solid(p, sg, o, y0, y1, mat='grey', top='deck'): p.prism(side(o, sg), y0, y1, mat, top=False, bottom=False); p.prism(side(o, sg), y1, y1+.001, top, bottom=False)


def round_(p, x, z, prof, n=48, mat='grey', beads=()): p.lathe(prof, x, 0, z, 'y', n, mat); [p.ring(r+.012, .026, x, y, z, 'y', n, 5, 'grey') for r, y in beads]


# ---- below her waterline ---------------------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); q = lambda x0, z0, y0, x1, z1, y1, arms, d: (x0/FT, fr(z0), hf(y0), x1/FT, fr(z1), hf(y1), [(fr(z), a/FT, b/FT) for z, a, b in arms], d)
    K_.screws(K, [q(7.6, -55.0, -6.6, 8.6, -80.4, -6.9, ((-77.9, 5.8, 9.4),), 8.0), q(3.0, -73.0, -7.5, 3.7, -101.4, -7.1, ((-98.4, .9, 4.2),), 9.0)])
    rudder(K, [(-6.5, -101.5), (-5.2, -96.5), (-3.6, -91.5), (-1.6, -88.0)], [(-6.5, -112.35), (-5.2, -112.3), (-3.6, -112.1), (-1.6, -111.6)], .8)                       # the fin her main rudder hangs at the end of
    rudder(K, [(-9.25, -109.6), (-8.9, -108.8), (-8.5, -108.6), (-6.95, -108.55), (-6.6, -108.9)], [(-9.25, -115.9), (-8.9, -116.4), (-8.5, -116.65), (-6.95, -116.7), (-6.6, -116.7)], 1.05)     # her main rudder: its foot runs forward under the fin
    rudder(K, [(-6.62, -112.6), (-1.6, -112.5)], [(-6.62, -116.7), (-4.3, -116.7), (-3.3, -116.0), (-1.6, -115.2)], 1.0); K.lathe([(.42, -3.4), (.42, -1.2)], 0, 0, -113.6, 'y', 22, 'hull')
    for s in (1, -1):                                                                                                                                                # and the two small ones in the wash of the wing screws
        with K.at(T(s*7.2, 0, 0)): rudder(K, [(-7.9, -87.3), (-7.5, -86.7), (-5.4, -86.0), (-3.0, -85.5)], [(-7.9, -90.1), (-7.5, -90.5), (-4.4, -90.6), (-3.0, -90.0)], .55, x=0); K.lathe([(.22, -5.0), (.22, -2.6)], 0, 0, -87.8, 'y', 18, 'hull')
    bilge_keel(K, L, -34, 38, y=lambda z: -8.2+.5*((z-2)/36)**2, d=.9)


# ---- her belt: thick plates standing out from her side, a sloping shelf along their head ---------------------------------------------
BZ = (60.5, -72.0)
def bw(z): t = min((BZ[0]-z)/7, (z-BZ[1])/16, 1); return .1+.36*max(0, t)**.7


def belt(out):
    A = P('Belt'); A.crease = 30; out.append(A); zz = [lerp(*BZ, i/76) for i in range(77)]; hb = lambda z: 3.95-.35*max(0, (-40-z)/32)
    for s in (1, -1):
        rows = [[(s*(L.half(z, hb(z)+.02)-.03), hb(z)+.02, z), (s*(L.half(z, hb(z)-1.25)+bw(z)), hb(z)-1.25, z), (s*(L.half(z, .6)+bw(z)), .6, z), (s*(L.half(z, -1.4)+bw(z)), -1.4, z), (s*(L.half(z, -3.2)+bw(z)*.8), -3.2, z), (s*(L.half(z, -4.2)-.04), -4.2, z)] for z in zz]; m = 6
        A.add([p for r in rows for p in r], [((i*m+j, i*m+j+1, (i+1)*m+j+1, (i+1)*m+j) if s < 0 else (i*m+j, (i+1)*m+j, (i+1)*m+j+1, i*m+j+1)) for i in range(76) for j in range(m-1)], 'hull')
        for r, fl in ((rows[0], s > 0), (rows[-1], s < 0)): z = r[0][2]; V = r+[(s*(L.half(z, y)-.05), y, z) for y in (-3.2, -1.4, .6, hb(z)-1.25)]; A.add(V, [tuple(range(len(V)))[::-1] if fl else tuple(range(len(V)))], 'hull')
        for j in (1,): A.tube([r[j] for r in rows], .05, 6, 'grey')
        for i in range(3, 76, 4): r = rows[i]; A.tube([(x+s*.006, y, z) for x, y, z in r[:4]], .02, 4, 'grey')                          # the joints of its plates


# ---- on her side ----------------------------------------------------------------------------------------------------------------
SCUTTLES = ((99.5, 8.12), (97.6, 8.06), (95, 7.98), (93.3, 7.97), (91.5, 7.92), (88.8, 7.88), (86.1, 7.82), (84.3, 7.81), (80.6, 7.75), (78.5, 7.68), (76.4, 7.66), (72.2, 7.54), (71.2, 7.54), (68, 7.43), (62.1, 7.15), (59.3, 7.05), (57.5, 7), (55.7, 6.95), (53.6, 6.9), (50.4, 6.82), (46.2, 6.75), (42.1, 6.68), (38.6, 6.64), (35.4, 6.6), (32.3, 6.6), (29.3, 6.6), (26.2, 6.6), (22.2, 6.6), (15, 6.6), (13.1, 6.6), (-12.3, 6.6), (-17.5, 6.6), (-23.8, 6.57), (-29.1, 6.53), (-32.1, 6.5), (-35.2, 6.48), (-38.3, 6.45), (-40.3, 6.44), (-44.4, 6.4), (-48.5, 6.37), (-51.6, 6.35), (-53.7, 6.33), (-56.7, 6.31), (-58.9, 6.29), (-60.9, 6.27), (-64, 6.25), (-67.1, 6.22),
            (69.9, 5.65), (69, 5.63), (67, 5.6), (64.8, 5.56), (61.8, 5.5), (58.4, 5.44), (56.7, 5.41), (54.5, 5.37), (52.3, 5.33), (51.4, 5.32), (48.2, 5.26), (44.1, 5.18), (41, 5.13), (39, 5.09), (35.7, 5.03), (32.9, 5.02), (30.5, 5.02), (27.4, 5.02), (24.4, 5.02), (18.3, 5.02), (17.4, 5.02), (15.2, 5.02), (13.3, 5.02), (12.4, 5.02), (10.4, 5.02), (8.2, 5.02), (2.4, 5.02), (0.6, 5.02), (-2.2, 5.02), (-4.3, 5.02), (-6.3, 5.02), (-8.4, 5.02), (-11.6, 5.02), (-14.7, 5.02), (-16.8, 5.02), (-18.8, 5.02), (-20.9, 5.02), (-24, 5.02), (-26.2, 5.02), (-29.3, 5.02), (-31.2, 5.02), (-33.4, 5.02), (-38.6, 5.02), (-40.6, 5.02), (-43.7, 5.02), (-45.6, 5.02), (-49.8, 5.02), (-52.9, 5.02), (-57, 5.02), (-59.1, 5.02), (-62.1, 5.02), (-63, 5.02), (-66, 5.02),
            (-68.1, 3.62), (-69, 3.62), (-70.5, 3.62), (-72.3, 3.62), (-74.2, 3.62), (-75.8, 3.62), (-78.5, 3.62), (-80.1, 3.62), (-81.7, 3.62), (-83.5, 3.62), (-85.9, 3.62), (-88.6, 3.62), (-91.2, 3.62), (-92.1, 3.62), (-94.4, 3.62), (-95.2, 3.62), (-98, 3.62), (-101.2, 3.62), (-103.6, 3.62), (-107.4, 3.62), (-108.6, 3.62))                         # her scuttles, each where the pictures have it


def scuttle(F, sg, z, v, r=.16):
    x = L.half(z, v); dz = L.half(z+.2, v)-L.half(z-.2, v); dy = L.half(z, v+.15)-L.half(z, v-.15); F.push(T(sg*x, v, z) @ RY(sg*(pi/2-math.atan2(dz, .4))) @ RX(math.atan2(dy, .3))); F.port(0, 0, 0, 'z+', r); F.pop()


def side_davit(F, sg, z):
    """One of the davits folded down against her side: its bracket, the arm laid aft along her deck's edge and bent down."""
    S = lambda z, y, o: (sg*(L.half(z, y)+o), y, z); F.tube([S(z, FC(z)-.28, .12), S(z, 5.4, .12), S(z-.45, 5.3, .12)], .065, 7, 'grey'); [F.beam(S(z, y, -.03), S(z, y, .14), .22, .2, 'grey') for y in (5.45, 6.2, FC(z)-.35)]; F.tube([S(z, FC(z)-.3, .2), S(z-1.2, FC(z)-.27, .2), S(z-2.3, FC(z)-.32, .2), S(z-2.95, FC(z)-.62, .21), S(z-3.4, 6.1, .22), S(z-3.75, 5.3, .22), S(z-3.85, 4.95, .2)], .075, 8, 'grey'); F.lathe([(.13, -.06), (.13, .1), (0, .12)], *S(z, FC(z)-.24, .16), 'y', 12, 'grey')


def strake(F, sg, z0, z1, v, r=.05, n=60, out=.0, mat='grey'): F.tube([(sg*(L.half(z, v(z) if callable(v) else v)+out), v(z) if callable(v) else v, z) for z in [lerp(z0, z1, i/n) for i in range(n+1)]], r, 6, mat)


def one_anchor(F, sg, z, v, size=1.35):
    x = L.half(z, v); a = math.atan2(L.half(z-.5, v)-L.half(z+.5, v), 1); b = math.atan2(L.half(z, v+.4)-L.half(z, v-.4), .8)
    with F.at(T(sg*x, v, z) @ RY(sg*(pi/2-a)) @ RX(b) @ Matrix.Scale(size, 4)):
        F.lathe([(.7, -.3), (.8, .02), (.74, .2), (.56, .24), (.44, .12), (.4, -.3)], 0, .75, 0, 'z', 26, 'grey'); F.lathe([(.44, .08), (0, .07)], 0, .75, 0, 'z', 16, 'black'); F.beam((0, .75, .2), (0, -1.05, .32), .26, .24, 'dark'); F.side([(.12, -1.35), (.64, -1.3), (.64, -.95), (.12, -.85)], 1.35, 0, mat='dark')
        for q in (-1, 1): F.plate([(-.24, 0), (.24, 0), (.2, .8), (0, 1.25), (-.2, .8)], .12, m=T(q*.52, -1.15, .44) @ RZ(-q*.14) @ RX(.16), c=.01, mat='dark')


def on_side(out):
    F = P('Hull_Fittings'); out.append(F); sh = FC; st = [(v-T0, F0-L.stem(v/FT)) for v in (4.6, 5.8, 7.2, 8.6, 10, 11.6, 13.2, 14.8, 16.4, 18.0, 19.4, 20.2)]; F.tube([(0, h, z+.02) for h, z in st], .12, 8, 'hull')
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.016), sh(z)+.02, z) for z in [lerp(ZB, 119.6, i/110) for i in range(111)]], .075, 6, 'grey'); lo = lambda z: L.main_y(z); F.tube([(sg*(L.half(z, lo(z))+.012), lo(z)+.02, z) for z in [lerp(ZB, -113.6, i/60) for i in range(61)]], .075, 6, 'grey')
        rng = random.Random(8)
        for z, v in SCUTTLES: scuttle(F, sg, z, v)
        for z0, z1, y0, y1 in ((69.6, 58.6, 7.75, 7.25), (-50.5, -62.5, 6.2, 6.05)):                                                                     # the long poles lashed along her side
            q = [(sg*(L.half(z, y)+.13), y, z) for z, y in [(lerp(z0, z1, i/8), lerp(y0, y1, i/8)) for i in range(9)]]; F.tube(q, .07, 8, 'wood'); [F.cube(.2, .06, .1, a-sg*.08, b-.06, c, 'grey') for a, b, c in q[1::3]]
        for z in (13.4, 6.4, -14.6, -21.9): side_davit(F, sg, z)
        F.push(T(sg*(L.half(28.9, 5.5)+.09), 5.5, 28.9) @ RY(sg*pi/2) @ RX(-.1)); [F.beam((a, -.8, 0), (a, .8, 0), .1, .09, 'wood') for a in (-.5, 0, .5)]; [F.beam((-.55, -.72+.18*k, .03), (.55, -.72+.18*k, .03), .05, .09, 'wood') for k in range(9)]; F.pop()                # a grating hung there


# ---- her forecastle ------------------------------------------------------------------------------------------------------------------
def forecastle(out):
    fc.forecastle(out); fc.breakwater(out); F = P('Forecastle_Gear'); out.append(F)
    for sg in (1, -1):
        for x, z, r, h in ((11.0, 45.4, .42, .9), (10.9, 40.2, .42, .95), (10.4, 33.4, .44, .95), (12.0, 31.0, .4, .9)): fungo(F, sg*x, U(x, z)+.03, z, r, h)
        for x, z, a in ((11.9, 33.6, pi/2),): hosereel(F, sg*x, U(x, z)+.03, z, sg*a, .46, .7)
        for x, z, a in ((12.5, 28.6, 0),): F.box(.9, 1.5, .62, sg*x, U(x, z)+.78, z, .04, 'grey', RY(sg*(pi/2+a)))
        cable_drum(F, sg*10.6, U(10.6, 31.6), 31.6, 0, .72, 1.1)
    hatch(F, 0, U(0, 41.6)+.03, 41.6, 1.1, 1.5); K_.lines(F, fr(99.8), fr(83.0), 1.8); K_.lines(F, fr(78.6), fr(24.6), 1.8); K_.lines(F, fr(110.0), fr(106.2), 1.5); K_.gear(F, (fr(48.0), fr(27.4)), (fr(41.0),), (), nets=(), rafts=())
    b = U(0, 119.0); F.tube([(0, b, 119.0), (0, b+6.0, 119.3)], .055, 8, 'grey'); F.lathe([(.09, 0), (.09, .1), (0, .14)], 0, b+6.0, 119.3, 'y', 10, 'grey'); [F.rod((q*.35, b, 118.2), (0, b+2.4, 119.1), .03, 5, 'grey') for q in (-1, 1)]


# ---- the rings under her turrets and her other guns ------------------------------------------------------------------------------------------
def barbettes(out):
    A = P('Barbettes'); out.append(A); r = 6.72
    for i, (z, y1) in enumerate(TT):
        y0 = FC(z); v1 = y1-.2; A.lathe([(r, y0-.5), (r, v1-.12), (r+.07, v1-.09), (r+.07, v1-.02), (r-.15, v1), (0, v1)], 0, 0, z, 'y', 88, 'grey'); A.ring(r+.02, .05, 0, y0+.05, z, 'y', 88, 5, 'grey'); h = v1-y0
        [A.beam(((r+.005)*math.sin(a), y0+.05, z+(r+.005)*math.cos(a)), ((r+.005)*math.sin(a), v1-.14, z+(r+.005)*math.cos(a)), .24, .02, 'grey') for a in [2*pi*(k+.5)/14 for k in range(14)]]
        if i == 0: continue
        fd = 1 if i == 1 else -1; m = lerp(y0, v1, .47); A.ring(r+.012, .03, 0, m, z, 'y', 88, 5, 'grey')
        with A.at(T(0, 0, z) @ RY(0 if fd > 0 else pi)):
            # the gallery round its fore side, on knees, with its rail; its doors and scuttles; canvas rolls hung on it
            a0, a1 = -1.95, 1.95; n = 40; an = [lerp(a0, a1, k/n) for k in range(n+1)]; R1 = r+.95; v = m+.05
            A.add([(q*math.sin(a), y_, q*math.cos(a)) for y_ in (v, v-.07) for q in (r-.02, R1) for a in an], [(k, n+1+k, n+2+k, k+1) for k in range(n)]+[(2*n+2+k, 2*n+3+k, 3*n+4+k, 3*n+3+k) for k in range(n)]+[(n+1+k, 3*n+3+k, 3*n+4+k, n+2+k) for k in range(n)], 'grey')
            stanchions(A, [(R1*.995*math.sin(a), v, R1*.995*math.cos(a)) for a in an[::2]], h=1.0, wires=3, every=1.2); [A.push(RY(lerp(a0, a1, k/12))) or A.side([(r-.03, v-.07), (R1-.05, v-.07), (r-.03, v-.75)], .05, 0, mat='grey') or A.pop() for k in range(13)] if False else None
            for k in range(13):
                with A.at(RY(lerp(a0+.05, a1-.05, k/12))): A.side([(r-.03, v-.07), (R1-.05, v-.07), (r-.03, v-.75)], .05, 0, mat='grey')
            for s in (1, -1):
                for a in (.32, .9, 1.5):
                    with A.at(RY(s*a)): A.port(0, v1-.75, r, 'z+', .16); A.port(0, y0+.95, r, 'z+', .16)
                with A.at(RY(s*.62)): A.door(0, v+.05, r-.0, 'z+', .7, 1.6)
                with A.at(RY(s*1.22)): A.door(0, y0+.14, r-.0, 'z+', .7, 1.6)
                with A.at(RY(s*2.12)): A.rungs(0, y0+.2, v1-.1, r, 'z+', .42, .33, .12)
                with A.at(RY(s*1.02)): A.tube([(-1.1, v+.62, R1+.05), (0, v+.6, R1+.26), (1.1, v+.62, R1+.05)], .17, 9, 'canvas')
            with A.at(RY(0)): A.rungs(0, y0+.2, v, r, 'z+', .42, .33, .12) if False else None


def gun_seats(out):
    A = P('Gun_Seats'); out.append(A)
    for s in (1, -1):
        for x, v, z, a in S15: b = U(x, z)-.25; A.lathe([(2.86, b), (2.86, v-.3), (2.96, v-.2), (2.96, v-.15), (0, v-.15)], s*x, 0, z, 'y', 60, 'grey'); A.ring(2.88, .035, s*x, U(x-2, z)+.05, z, 'y', 60, 5, 'grey')
        for i, (x, z) in enumerate(H90):                                                                                                   # the round pedestals, each with its foot's flange, its door, its cable trunks
            b = U(x, z)-.12; v = HY-.38; A.lathe([(2.5, b), (2.5, b+.55), (2.3, b+.62), (2.3, v-.35), (2.36, v-.3), (2.36, v), (0, v)], s*x, 0, z, 'y', 56, 'grey'); A.ring(2.31, .026, s*x, lerp(b, v, .55), z, 'y', 56, 5, 'grey')
            A.lathe([(2.36, v-.3), (2.58, v-.2), (2.66, v+.05), (2.66, v+.42), (2.6, v+.56), (2.52, v+.6), (2.42, v+.56), (2.42, v+.12), (2.02, v+.1)], s*x, 0, z, 'y', 56, 'canvas'); [A.ring(2.67, .03, s*x, v+y, z, 'y', 56, 4, 'canvas') for y in (.06, .42)]; A.lathe([(2.4, v+.16), (2.0, v+.16)], s*x, 0, z, 'y', 56, 'deck')
            with A.at(T(s*x, 0, z) @ RY(s*(.45 if i % 2 else 2.6))): A.box(.78, 1.0, .1, 0, b+1.15, 2.31, .04, 'grey'); A.cube(.6, .1, .03, 0, b+1.35, 2.37, 'dark')
            with A.at(T(s*x, 0, z) @ RY(s*1.2)): A.cube(1.1, .12, .03, 0, b+.42, 2.5, 'dark')
            for a in (1.75, 5.0): A.push(T(s*x, 0, z) @ RY(s*a)); A.tube([(0, b+.6, 2.35), (0, v-.3, 2.35)], .05, 6, 'grey'); A.box(.24, .32, .14, 0, b+1.1, 2.37, .02, 'grey'); A.pop()
        for i in range(5): (x0, z0), (x1, z1) = H90[i], H90[i+1]; x, z = lerp(x0, x1, .5)+2.3, lerp(z0, z1, .5); A.box(.5, .8, 1.15, s*x, U(x, z)+.4, z, .04, 'grey'); A.cube(.04, .5, .9, s*(x+.26), U(x, z)+.42, z, 'dark') if i % 2 else None


# ---- the gear along her weather deck ----------------------------------------------------------------------------------------------------------------------------
def deck_gear(out):
    A = P('Deck_Gear'); out.append(A)
    for s in (1, -1):
        for x, z, r, h in ((8.6, 24.0, .42, .95), (12.9, 16.0, .36, .85), (8.7, -38.9, .4, .8), (11.8, -57.4, .4, .9), (4.6, -67.2, .4, .9)): fungo(A, s*x, U(x, z), z, r, h)
        hatch(A, s*6.9, U(6.9, -64.0), -64.0, 1.0, 1.9)
        for x, z in ((13.0, 8.0), (13.0, 26.4)): hosereel(A, s*x, U(x, z), z, s*pi/2, .46, .68)
        pass
    K_.lines(A, fr(23.6), fr(-68.2), 1.8); K_.gear(A, tuple(fr(z) for z in (12.4, -9.6, -24.2, -46.4, -63.0)), tuple(fr(z) for z in (15.4, -12.8, -58.8)), (), nets=(), rafts=())
    # the rail across the break of her deck, the ladders down it
    e = ME(ZB+.2)-.2; v = U(0, ZB+.2); lines_on(A, [(-e, ZB+.16), (-8.2, ZB+.16)], lambda x, z: U(x, z), every=1.5); lines_on(A, [(-6.9, ZB+.16), (6.9, ZB+.16)], lambda x, z: U(x, z), every=1.5); lines_on(A, [(8.2, ZB+.16), (e, ZB+.16)], lambda x, z: U(x, z), every=1.5)


# ---- her quarterdeck ----------------------------------------------------------------------------------------------------------------------------------------------
Q = lambda x, z: MD(x, z)
CZ, CV = -111.2, 5.2                                                                    # her catapult's turntable: where it stands, the top of its drum
def quarterdeck(out):
    A = P('Quarterdeck'); out.append(A)
    ys = [lerp(L.main_y(ZB)-.3, L.upper_y(ZB), i/8) for i in range(9)]; xs = [lerp(-1, 1, i/16) for i in range(17)]; V = [(L.half(ZB, y)*u*.999, y if j < 8 else U(L.half(ZB, y)*u, ZB+.01), ZB) for j, y in enumerate(ys) for u in xs]; A.add(V, [(j*17+i, (j+1)*17+i, (j+1)*17+i+1, j*17+i+1) for j in range(8) for i in range(16)], 'grey')                 # the wall her deck is cut down at, its stiffeners
    for x in (-13.0, -9.6, -6.4, -1.6, 1.6, 6.4, 9.6, 13.0): A.cube(.14, L.upper_y(ZB)-L.main_y(ZB)-.3, .025, x, (L.upper_y(ZB)+L.main_y(ZB))/2+.1, ZB-.01, 'grey')
    A.tube([(x, U(x, ZB+.01)+.01, ZB-.01) for x in [lerp(-1, 1, i/20)*L.half(ZB, L.upper_y(ZB)) for i in range(21)]], .06, 6, 'grey')
    for s in (1, -1):
        A.stairs((s*9.9, Q(9.9, ZB-2.4), ZB-2.5), (s*9.9, U(9.9, ZB+.2), ZB+.05), 1.0); step_side(A, s)
        for x in (2.2, 7.6, 8.8): A.port(s*x, Q(x, ZB-.5)+1.55, ZB-.01, 'z-', .17)
        for x in (6.9,): A.door(s*x, Q(x, ZB-.5)+.14, ZB-.01, 'z-', .74, 1.64)
        A.rungs(s*8.2, Q(8.2, ZB-.5)+.3, U(8.2, ZB+.2)-.1, ZB, 'z-', .42, .33, .11)
        for x, z in ((11.6, -75.5), (9.4, -93.3), (6.3, -105.9), (4.3, -112.6)): bitts(A, s*min(x, ME(z)-1.0), Q(x, z), z, s*math.atan2(ME(z-1)-ME(z+1), 2)*-1)
        for z in (-97.4, -107.9, -115.6): x = ME(z)-.3; chock(A, s*x, Q(x, z), z, s*math.atan2(ME(z+.5)-ME(z-.5), 1), 1.5, .6)
    for x, z in ((1.35, -71.4), (1.3, -74.7), (-1.35, -71.4), (-1.35, -72.9), (-1.35, -74.5), (-1.4, -76.2), (-1.5, -78.4), (-6.7, -77.7), (-6.9, -81.2), (6.4, -77.9), (6.6, -81.5), (6.3, -82.4), (5.1, -88.1), (1.3, -89.3), (3.5, -90.6), (.9, -90.9), (.8, -92.4), (1.3, -94.5), (-5.4, -87.8), (2.7, -99.6), (2.7, -103.9), (-3.4, -98.9), (4.6, -109.2)): mushroom_(A, x, Q(x, z), z)
    for x, z, w, l in ((6.6, -73.2, 1.0, 1.9), (1.9, -84.6, 1.0, 1.9)): A.box(w, .22, l, x, Q(x, z)+.1, z, .03, 'grey')
    x, z = 10.9, -78.9; v = Q(x, z); A.lathe([(.16, 0), (.16, .1), (.09, .16), (.08, 1.5), (.05, 1.6), (.035, 4.6), (0, 4.62)], x, v, z, 'y', 12, 'grey'); A.ring(.24, .03, x, v+4.6, z, 'y', 18, 6, 'rail'); [A.rod((x-c, v+4.6, z-d), (x+c, v+4.6, z+d), .02, 5, 'rail') for c, d in ((.24, 0), (0, .24))]
    K_.lines(A, fr(ZB-.6), fr(-112.6), 1.8); pass
    q = [(x, z) for x, z in [(ME(z)-.12, z) for z in (-112.6, -115.0, -117.0, -118.6, -119.6)]]+[(0, -120.1)]; lines_on(A, [(a, b) for a, b in q]+[(-a, b) for a, b in reversed(q[:-1])], lambda x, z: Q(x, max(z, -119.8))-.01, every=1.3)
    v = Q(0, -119.4); A.tube([(0, v, -119.5), (0, v+2.2, -119.85), (0, v+6.6, -120.55)], .07, 9, 'wood'); A.lathe([(.11, 0), (.11, .1), (0, .14)], 0, v+6.6, -120.55, 'y', 10, 'grey'); [A.beam((q*.35, v, -118.9), (0, v+1.9, -119.75), .07, .07, 'grey') for q in (-1, 1)]; [A.box(.24, .26, .22, q*.16, v+y, -119.6-.15*y, .03, 'grey') for q, y in ((1, .9), (-1, 1.3), (1, 1.75))]
    for q in (-1, 1): A.cyl(.3, 1.3, q*.1, v+.42+.34*(q+1), -118.75+.3*q, 'x', 18, .02, 'dark')


def bitts(A, x, y, z, yaw):
    """A pair of bollards on their bed."""
    with A.at(T(x, y, z) @ RY(yaw)): A.box(.66, .12, 1.9, 0, .05, 0, .02, 'dark'); [A.lathe([(.27, 0), (.24, .06), (.24, .6), (.31, .66), (.31, .76), (.2, .82), (0, .83)], 0, .08, e, 'y', 20, 'dark') for e in (-.52, .52)]


def mushroom_(A, x, y, z, r=.4, h=.62): A.lathe([(r*.7, -.02), (r*.7, .05), (r*.55, .08), (r*.55, h*.5), (r*.97, h*.64), (r, h*.72), (r, h*.9), (r*.85, h), (0, h+.02)], x, y, z, 'y', 20, 'grey')


def step_side(A, s):
    """Her side where her deck is cut down: its plate run down to the quarterdeck in a hollow curve, and the landing over the ladder there."""
    n = 10; y1, y0 = L.upper_y(ZB), L.main_y(ZB); R_ = 1.9; p = [(ZB-R_*math.sin(pi/2*i/n), y1-(y1-y0)*(1-math.cos(pi/2*i/n))**.9 if i else y1) for i in range(n+1)]; x = lambda y: L.half(ZB, y)
    c = [(ZB-R_*(1-math.cos(pi/2*i/n)), y1-(y1-y0-.02)*math.sin(pi/2*i/n)) for i in range(n+1)]
    for o, f in ((0, s > 0), (-.05, s < 0)):
        V = [(s*(x(y)+o-.004-.16*(ZB-z)), y, z) for z, y in c]+[(s*(x(y)+o-.004), y, ZB+.03) for z, y in c]; A.add(V, [((i, i+1, n+2+i, n+1+i) if f else (i, n+1+i, n+2+i, i+1)) for i in range(n)], 'hull')
    A.tube([(s*(x(y)-.03-.16*(ZB-z)), y, z) for z, y in c], .05, 6, 'grey')
    A.box(1.5, .07, 1.1, s*11.5, y1-.02, ZB-.5, .01, 'grey'); [A.beam((s*e, y0, ZB-.95), (s*e, y1-.05, ZB-.95), .07, .07, 'grey') for e in (10.85, 12.1)]; lines_on(A, [(s*10.8, ZB-1.0), (s*12.2, ZB-1.0), (s*12.2, ZB-.05)], lambda a, b: y1, h=.95, every=1.2)
    A.cyl(.68, 1.7, s*11.7, y0+.92, ZB-1.75, 'x', 26, .03, 'wood'); [A.cyl(.8, .07, s*11.7+e, y0+.92, ZB-1.75, 'x', 26, .01, 'grey') for e in (-.88, .88)]; [A.beam((s*11.7+e, y0, ZB-1.75+g), (s*11.7+e, y0+.8, ZB-1.75+g*.3), .07, .07, 'grey') for e in (-.96, .96) for g in (-.5, .5)]


def sight(p, x, y, z, yaw=0.0):
    """The light guns' control sight: a man's shoulder yoke on a pillar, a ring and a small telescope."""
    with p.at(T(x, y, z) @ RY(yaw)): p.lathe([(.3, 0), (.3, .05), (.12, .1), (.09, 1.15), (.15, 1.2), (.15, 1.34), (0, 1.34)], ax='y', seg=16, mat='grey'); p.box(.34, .2, .4, 0, 1.44, .02, .03, 'grey'); p.cyl(.05, .5, .1, 1.62, .06, 'z', 12, .008, 'dark'); p.tube([(-.24, 1.4, -.1), (-.3, 1.36, -.42), (.3, 1.36, -.42), (.24, 1.4, -.1)], .025, 6, 'dark'); [p.ring(r, .006, -.1, 1.72, .1, 'z', 14, 3, 'dark') for r in (.11, .055)]


def catapult_seat_low(out):
    """A seat with a short rail let into the deck, as the Cesare Borgia has hers (borgia.py)."""
    A = P('Catapult_Seat'); out.append(A); v = Q(0, CZ); A.lathe([(2.3, v-.25), (2.3, v+.12), (2.05, v+.2), (1.75, v+.3), (1.7, CV-.32), (1.95, CV-.2), (1.95, CV), (0, CV)], 0, 0, CZ, 'y', 52, 'grey'); A.ring(1.97, .035, 0, CV-.06, CZ, 'y', 52, 5, 'grey'); A.bolts(28, 2.17, 0, v+.12, CZ, r=.03)
    for k in range(10): A.push(T(0, 0, CZ) @ RY(2*pi*(k+.5)/10)); A.side([(1.7, v+.25), (2.2, v+.15), (1.7, CV-.35)], .05, 0, mat='grey'); A.pop()
    R = 9.6; q = [(R*math.sin(a), CZ+R*math.cos(a)) for a in [lerp(-.5, .5, i/20) for i in range(21)]]; A.tube([(x, Q(x, z)+.05, z) for x, z in q], 1, mat='grey', sq=(.16, .1))


def catapult_seat(out):
    A = P('Catapult_Seat'); out.append(A); v = Q(0, CZ); A.lathe([(2.3, v-.25), (2.3, v+.12), (2.05, v+.2), (1.75, v+.3), (1.7, CV-.32), (1.95, CV-.2), (1.95, CV), (0, CV)], 0, 0, CZ, 'y', 52, 'grey'); A.ring(1.97, .035, 0, CV-.06, CZ, 'y', 52, 5, 'grey'); A.bolts(28, 2.17, 0, v+.12, CZ, r=.03)
    for k in range(10): A.push(T(0, 0, CZ) @ RY(2*pi*(k+.5)/10)); A.side([(1.7, v+.25), (2.2, v+.15), (1.7, CV-.35)], .05, 0, mat='grey'); A.pop()
    R = 13.4; q = [(R*math.sin(a), CZ+R*math.cos(a)) for a in [lerp(-.8, .8, i/32) for i in range(33)]]; q = [(x, z) for x, z in q if abs(x) < ME(z)+.9]; A.tube([(x, 4.55, z) for x, z in q], 1, mat='grey', sq=(.34, .14)); [A.beam((x, Q(min(abs(x), ME(z)-.05), z)-.04, z), (x, 4.52, z), .1, .12, 'grey') for x, z in q[1:-1:2] if abs(x) < ME(z)]; [A.beam((math.copysign(ME(z)-.05, x), 4.0, z), (x, 4.5, z), .1, .1, 'grey') for x, z in (q[0], q[-1])]                                                                      # the rail its fore end runs on


# ---- her wires ------------------------------------------------------------------------------------------------------------------------------------------------------------------
def rigging(out):
    R = P('Rigging'); out.append(R); w = lambda a, b, r=.018: R.rod(a, b, r, 4, 'rail'); az = AZ-.5; mz = 4.45
    for s in (1, -1):
        for k, x in enumerate((5.3, 4.3, 3.3)): w((s*x, 40.7, mz), (s*(3.0-.5*k), 25.3, AZ-.8)); w((s*(x-.4), 40.7, mz), (s*(2.4-.25*k), 18.9, 4.2+.5*k))
        w((s*5.4, 40.7, mz), (s*7.6, FA+1, 5.6)); w((s*3.0, 45.5, 4.4), (s*5.5, 40.7, 4.45)); w((s*2.8, 31.3, az), (s*5.6, HC, -43.6)); w((s*2.0, 31.3, az), (s*5.9, HC, -39.0)); w((s*.1, 44.0, 4.4), (s*6.9, FA, 6.2)); w((s*.1, 43.6, 4.7), (s*6.4, HC, -2.0)) if False else None; w((s*.1, 30.6, az), (s*6.6, HC, -25.0)); w((s*5.3, 32.3, 5.2), (s*3.9, 28.1, 9.5)); w((s*3.0, 25.3, AZ-.8), (s*5.2, 18.7, AZ+1.0))
    w((0, 46.6, 4.3), (0, 35.0, AZ-.3)); w((0, 30.5, az), (0, 28.7, AZ-6.3))


def loose(out): litter(out, U, Q, ME)


PARTS = (underwater, belt, on_side, stripes, forecastle, house_, barbettes, gun_seats, platform_a, tower_foot, bridge, tower, foremast, funnels, lamp_bridge, directors, after_tower, boats, deck_gear, quarterdeck, catapult_seat, stern_crane, loose, rigging)
