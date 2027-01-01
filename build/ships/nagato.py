"""Steel Currents: Naval Battles. The battleship Nagato as she fought in the summer and the autumn of
1944: eight 41 cm in four twins, eighteen 14 cm in casemates, four twin 12.7 cm, ninety-eight 25 mm
in triples, pairs and singles, one funnel for the two she had been built with, and the pagoda of
platforms round her foremast.

Where things stand along her and how high is off the US Navy's recognition plate of her (ONI 41-42,
October 1942: her side and her deck from above) and her published sizes. Their shapes are drawn for
the game with her photographs to look at: at Hashirajima, in Brunei Bay in October 1944, from dead
ahead under way, and the US Navy's own of 1945 and 1946, square off her side, off her bow and from
the air. Her light guns are as many as she reported that July; their places are the game's where no
photograph shows them. Metres: x to port, z ahead of her middle, y over her waterline. The girder of
her catapult and her big searchlights are the game's own (seaplaneFits.js, shared/lampSeats.js)."""
from ijn import *
from hullform import FT
from nagato_lines import L, STATIONS, STERN, F0, T0
from parts import bilge_keel, rudder
import ijn as jn
import random
from marine import windows
from usn_battleship import side
from usn_cruiser import raft_flat
from decks import *

P.port_seg = 12; P.door_seg = 2; tube_ = P.tube
P.tube = lambda s, pts, r, seg=8, *a, **k: tube_(s, pts, r, 4 if r <= .052 and seg == 5 else seg, *a, **k)
K_ = Deck(L, None); MD, ME = K_.MD, K_.ME
fr = lambda z: F0-z; hf = lambda v: (v+T0)/FT; ZB = L.zb
FC = lambda z: L.upper_y(z)                                                        # the edge of her forecastle deck
AM, D2, HA, HR = 8.2, 9.0, 13.05, 15.05                                              # the boat deck; over her upper casemates; the 12.7 cm guns'; the roof of the house under her tower
B2, B3, B4, B5, B6, B7, B8 = 17.0, 19.3, 21.75, 24.8, 28.3, 31.6, 35.2                 # the levels of the pagoda: the lower bridge, the compass bridge, its roof, ... the foretop
LP, SLY, A1, A2 = 14.3, 18.6, 14.4, 18.7                                             # platforms round her funnel; the searchlights'; those on her after tower
TT = [(64.2, 7.6), (49.8, 10.85), (-46.7, 8.6), (-61.0, 4.95)]
KINDS = jn.KINDS
C1 = [(13.0, 35.9), (13.0, 27.5), (13.0, 19.05), (13.0, 10.67), (12.95, -13.3), (11.35, -20.9)]; C2 = [(10.2, 31.5), (10.2, 23.0), (10.2, 14.5)]
XO, XU = 14.1, 11.25                                                                # how far out her lower and her upper casemates' wall stands
SEATS = [(('t41', 't41a', 't41a', 't41')[i], f'Turret_{i+1}', 0, v, z, 0 if i < 2 else pi) for i, (z, v) in enumerate(TT)]
HAG = [(9.35, HA, 27.3), (6.1, 10.2, -16.0)]
A3 = [(13.95, 6.95, 2.2, 1.57), (8.5, LP, 5.9, 1.57), (8.5, FC(-28), -25.7, 1.9), (8.35, D2, 42.6, .9), (5.4, AM, -9.6, 1.75), (3.0, MD(3, -87), -87.0, 2.6)]
A2G = [(4.2, B2, 31.0, 1.57), (3.75, HR, 38.6, 1.0), (9.55, D2, 37.6, 1.3), (4.35, A1, -20.6, 1.9), (4.6, LP, 11.0, 1.2)]
AG1 = [(5.6, 72.0, .5), (5.2, 77.6, .5), (3.7, 84.2, .4), (11.7, 44.6, 1.3), (12.6, 5.2, 1.57), (12.6, -2.2, 1.57), (12.4, -7.8, 1.6), (9.0, -68.6, 1.8), (8.2, -74.6, 1.8), (7.2, -80.6, 1.9), (4.9, -93.0, 2.2), (8.6, -31.4, 1.7), (8.6, -35.8, 1.7), (9.0, -4.8, 1.57), (9.9, 9.6, 1.4)]
def sg1y(x, z): return MD(x, z) if z > ZB or z < -46 else (D2 if (x, z) == (9.9, 9.6) else AM if (x, z) == (9.0, -4.8) else FCD(x, z))
def FCD(x, z): return FC(z)+.012*13*max(0, 1-(x/13)**2)                                # her forecastle deck where her casemates carry it
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z) in enumerate(C1): SEATS.append(('c14', f'Casemate_{s}{i+1}', sg*x, 3.36 if i < 4 else 3.42, z, sg*(.52 if i < 4 else 2.65)))
    for i, (x, z) in enumerate(C2): SEATS.append(('c14', f'Casemate_{s}{i+7}', sg*x, FC(z)+.06, z, sg*.52))
    for i, (x, v, z) in enumerate(HAG): SEATS.append(('h127t', f'Flak_{s}{i+1}', sg*x, v+.03, z, sg*1.57))
    for i, (x, v, z, a) in enumerate(A3): SEATS.append(('aa25t', f'Triple25_{s}{i+1}', sg*x, v+.03, z, sg*a))
    for i, (x, v, z, a) in enumerate(A2G): SEATS.append(('aa25d', f'Twin25_{s}{i+1}', sg*x, v+.03, z, sg*a))
    for i, (x, z, a) in enumerate(AG1): SEATS.append(('aa25s', f'Single25_{s}{i+1}', sg*x, sg1y(x, z)+.02, z, sg*a))
ON = {}
for n, (z, v) in ((2, TT[1]), (3, TT[2])):                                            # the triples on the roofs of No.2 and No.3
    d = 1 if n == 2 else -1
    for sg, s in ((1, 'P'), (-1, 'S')): nm = f'Roof25_{n}{s}'; SEATS.append(('aa25t', nm, sg*2.05, v+2.95+.45, z-d*2.7, sg*1.57)); ON[nm] = f'No.{n}'

SHEET = {'main': ['t41', 't41a'], 'sec': ['c14'], 'on': ON, 'aa': [
    ('h127t', '12.7 cm Type 89', 127, 4.0, 6800, 'ha', (-.14, 1.57), ['Four 12.7 cm/40 Type 89 twins in their shields, two a side: abreast her pagoda, and abreast', 'her mainmast a deck lower.'], 'dp'),
    ('aa25t', '25 mm Type 96 triple', 25, .16, 3000, 'aa', (-.175, 1.396), ['Sixteen triple 25 mm Type 96: on the roofs of No.2 and No.3, abreast her funnel, on her', 'deck abreast her turrets and on her quarterdeck.']),
    ('aa25d', '25 mm Type 96 twin', 25, .16, 3000, 'aa25d', (-.175, 1.396), ['Ten pairs, up her tower and round her funnel and her mainmast.']),
    ('aa25s', '25 mm Type 96 single', 25, .22, 3000, 'aa25s', (-.175, 1.396), ['And thirty singles, along her weather decks.'])]}
FIT = dict(seed=52, dense=1.3, bridges=('Bridge_House', 'Lower_Bridge', 'Compass_Bridge', 'Pagoda', 'Foretop'))
VIEWS = {'bow': ((-72, 28, 170), (0, 9, 34), 32), 'quarter': ((76, 32, -172), (0, 7, -34), 32), 'port': ((290, 18, 0), (0, 12, 0), 45), 'stbd': ((-290, 18, 0), (0, 12, 0), 45), 'top': ((0, 306, 0), (0, 0, .01), 43),
         'bridge': ((-34, 30, 78), (0, 24, 33), 38), 'bridgeaft': ((36, 34, -2), (0, 23, 31), 40), 'tower': ((-22, 36, 62), (0, 30, 34), 36), 'towertop': ((-13, 42, 54), (0, 36, 34), 38), 'fcsl': ((26, 22, 122), (0, 7, 76), 42), 'side': ((52, 14, 58), (12, 7, 22), 40),
         'waist': ((-44, 24, -12), (0, 12, 4), 46), 'funnel': ((30, 28, 34), (0, 16, 5), 44), 'after': ((-34, 28, -50), (0, 13, -20), 44), 'aftp': ((32, 24, -44), (0, 12, -20), 44), 'quarterdeck': ((32, 26, -124), (0, 5, -78), 44), 'stern': ((-28, 13, -138), (0, 2, -100), 38), 'under': ((-44, -16, -132), (0, -5, -84), 34), 'ahead': ((0, 16, 190), (0, 18, 30), 20)}
LAMPS = []


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=34); H.crease = 40; out.append(H); dk(top, lambda z: 'wood'); dk(low, lambda z: 'wood' if z < -42 else 'grey')
    dk([(x, FC(z)+.0, z) for x, z in D1C], lambda z: 'wood'); LAMPS.clear()
    underwater(out); on_side(out); casemates(out); forecastle(out); upper_battery(out); boat_deck(out); bridge_house(out); lower_bridge(out); compass_bridge(out); pagoda(out); foretop(out)
    funnel(out); lamps(out); after_tower(out); mainmast(out); boats(out); catapult(out); quarterdeck(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t41': 32, 't41a': 32, 'c14': 30, 'h127t': 34})


# ---- the outlines of her casemates' walls: each gun stands half out of its corner, the wall drawn in ahead of it to let it look forward --------
def bay(xg, zg, xo, d=1, back=None):
    """The wall round one gun, aft to forward; `d` -1 for a gun that looks aft. `back`: how far in it is cut."""
    i = back or xg-1.15; q = [(xo, zg-d*1.05), (i, zg+d*1.05), (i, zg+d*1.5), (lerp(i, xo, .42), zg+d*3.0), (lerp(i, xo, .8), zg+d*4.7), (xo, zg+d*6.3)]; return q if d > 0 else q[::-1]


W1 = [(4.7, -45.3), (7.2, -45.0), (10.2, -39.6), (10.2, -21.95), (12.35, -19.85), (12.35, -19.4), (12.1, -17.2), (11.8, -14.8), (11.8, -14.35), (XO, -12.25)]
for (xg, zg) in C1[3::-1]: W1 += bay(xg, zg, XO)[:6 if zg < 30 else 3]
W1 += [(12.55, 39.6), (13.05, 42.0), (13.05, 47.2), (12.1, 50.6), (12.1, 57.6)]
W2 = [(XU, 8.3)]
for (xg, zg) in C2[::-1]: W2 += bay(xg, zg, XU)[:6 if zg < 30 else 3]
W2 += [(10.1, 35.6), (10.45, 38.2), (10.35, 41.6), (7.6, 47.0), (4.7, 48.4)]


def cover(W, guns, xo, o=.13):
    """The deck's edge over a battery: along the wall, and out over the drum of every gun."""
    out = []; cut = lambda z: next(((xg, zg, d) for xg, zg, d in guns if -1.2 < (z-zg)*d < 1.62), None)
    for x, z in W:
        if not cut(z): out.append((x+o, z))
    for xg, zg, d in guns: X = next(a for a, b in W if abs(b-(zg-d*1.05)) < .06); out += [(X+o, zg-d*1.2), (X+o, zg+d*.25), (xg+.62, zg+d*1.22), (xg-.5, zg+d*1.55), (xg-1.0, zg+d*1.7)]
    return sorted(out, key=lambda q: q[1])


D1E = cover(W1[1:], [(x, z, 1 if z > 0 else -1) for x, z in C1], XO); D2E = cover(W2, [(x, z, 1) for x, z in C2], XU)
D1C = [(12.0, ZB)]+[(x, z) for x, z in reversed(D1E)]+[(4.6, -45.35)]                        # the forecastle deck's edge from the break aft


def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); q = lambda x0, z0, y0, x1, z1, y1, arms, d: (x0/FT, fr(z0), hf(y0), x1/FT, fr(z1), hf(y1), [(fr(z), a/FT, b/FT) for z, a, b in arms], d)
    K_.screws(K, [q(7.6, -52.0, -5.6, 8.0, -78.2, -5.6, ((-76.0, 5.2, 8.6), (-65.6, 7.2, 8.8)), 7.0), q(3.5, -66.0, -6.6, 3.7, -88.0, -6.5, ((-85.9, 1.2, 4.4),), 9.0)])
    for x in (2.3, -2.3): rudder(K, [(-9.0, -91.4), (-7.0, -90.9), (-5.0, -90.8), (-2.6, -91.0)], [(-9.0, -96.4), (-6.0, -97.2), (-2.6, -97.0)], .75, x=x); K.lathe([(.5, -3.6), (.5, -1.4)], x, 0, -92.9, 'y', 20, 'hull')
    bilge_keel(K, L, -38, 34, y=lambda z: -7.35+.6*((z+2)/38)**2, d=.9)


# ---- on her side ----------------------------------------------------------------------------------------------
def scuttle(F, sg, z, v, r=.16):
    x = L.half(z, v); dz = L.half(z+.2, v)-L.half(z-.2, v); dy = L.half(z, v+.15)-L.half(z, v-.15); F.push(T(sg*x, v, z) @ RY(sg*(pi/2-math.atan2(dz, .4))) @ RX(math.atan2(dy, .3))); F.port(0, 0, 0, 'z+', r); F.pop()


def strake(F, sg, z0, z1, v, r=.05, n=60, out=.0, mat='grey'): F.tube([(sg*(L.half(z, v(z) if callable(v) else v)+out), v(z) if callable(v) else v, z) for z in [lerp(z0, z1, i/n) for i in range(n+1)]], r, 6, mat)


def one_anchor(F, sg, z, v, size=1.25):
    x = L.half(z, v); a = math.atan2(L.half(z-.5, v)-L.half(z+.5, v), 1); b = math.atan2(L.half(z, v+.4)-L.half(z, v-.4), .8)
    with F.at(T(sg*x, v, z) @ RY(sg*(pi/2-a)) @ RX(b) @ Matrix.Scale(size, 4)):
        F.lathe([(.66, -.3), (.74, .04), (.66, .2), (.46, .14), (.4, -.3)], 0, .55, 0, 'z', 24, 'grey'); F.lathe([(.44, .08), (0, .07)], 0, .55, 0, 'z', 16, 'black'); F.beam((0, .6, .18), (0, -1.05, .32), .26, .24, 'dark'); F.side([(.12, -1.35), (.64, -1.3), (.64, -.95), (.12, -.85)], 1.35, 0, mat='dark')
        for q in (-1, 1): F.plate([(-.24, 0), (.24, 0), (.2, .8), (0, 1.25), (-.2, .8)], .12, m=T(q*.52, -1.15, .44) @ RZ(-q*.14) @ RX(.16), c=.01, mat='dark')


def on_side(out):
    F = P('Hull_Fittings'); out.append(F)
    F.tube([(0, h, z+.02) for h, z in [(v-T0, F0-L.stem(v/FT)) for v in (6.8, 8, 9.5, 11, 12.6, 14, 15.4, 16.8, 17.8)]], .1, 8, 'hull')
    sh = lambda z: L.upper_y(z)
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.016), sh(z)+.02, z) for z in [lerp(ZB, 111.9, i/70) for i in range(71)]], .075, 6, 'grey'); F.tube([(sg*(L.half(z, sh(z)-.32)+.02), sh(z)-.32, z) for z in [lerp(ZB, 111.0, i/60) for i in range(61)]], .05, 6, 'grey')
        q = [(sg*(ME(z)+.014), L.main_y(z)+.014, z) for z in [lerp(-111.9, ZB-.02, i/150) for i in range(151)]]; F.tube(q, .06, 6, 'grey')                       # the edge of her quarterdeck and of the ledge over her bulge
        strake(F, sg, ZB+.1, 106, lambda z: sh(z)-2.3, .03); strake(F, sg, ZB, 108, lambda z: 3.3+.2*max(0, (z-ZB)/40), .035); strake(F, sg, -106, ZB, lambda z: 1.35, .03, 90); strake(F, sg, -104, -42, lambda z: L.main_y(z)-1.6, .03)
        # the joints of the plates down her bulge, the wash ports along it, rungs
        for i in range(24):
            z = -40+4.3*i
            if z < 58: F.tube([(sg*(L.half(z, v)+.004), v, z) for v in [lerp(.1, L.main_y(z)-.05, k/6) for k in range(7)]], .026, 5, 'grey')
        for z in (-54, -31, -8, 15, 38, 56, 74, 96):
            v = 1.0; h1 = (sh(z) if z > ZB else L.main_y(z))-.3
            while v < h1: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.12), v, z-.2), (sg*(x+.12), v, z+.2), (sg*(x-.02), v, z+.2)], .017, 4, 'rail'); v += .36
        for i in range(19): z = 68.6+2.06*i; (scuttle(F, sg, z, sh(z)-1.35) if i % 6 != 4 else None)                                  # her scuttles
        for i in range(12): z = 70.0+2.5*i; (scuttle(F, sg, z, sh(z)-3.7) if i % 5 != 3 else None)
        for i in range(31): z = -106.5+2.05*i; (scuttle(F, sg, z, L.main_y(z)-1.15) if i % 8 != 5 and z < -43 else None)
        for z in (72, 80, 88, -50, -58, -66, -76, -86, -97):                                                                        # waste pipes
            t = sh(z) if z > ZB else L.main_y(z); F.tube([(sg*(L.half(z, t-.7)-.05), t-.7, z)]+[(sg*(L.half(z, v)+.07), v, z) for v in [lerp(t-.8, 1.6, k/7) for k in range(8)]], .055, 6, 'grey')
        # the guards over her outer screws
        v, zc, R = .7, -78.2, 4.4; o = lambda a: (sg*(L.half(zc+R*math.cos(a), v)+1.9*math.sin(a)**.8), v, zc+R*math.cos(a)); A_ = [lerp(.02, pi-.02, i/18) for i in range(19)]; F.tube([o(a) for a in A_], .1, 8, 'grey')
        for a in (.42, .86, 1.32, 1.82, 2.28, 2.72): x, _, z = o(a); F.rod((x, v, z), (sg*(L.half(z, v)-.04), v, lerp(z, zc, .22)), .06, 6, 'grey'); F.rod((x, v, z), (sg*(L.half(z, v+1.4)-.04), v+1.4, lerp(z, zc, .22)), .05, 6, 'grey')
        F.push(T(sg*0, 0, 0)); F.pop()
        one_anchor(F, sg, 97.6, 5.75)
        # the chrysanthemum's stand: a boss each side of the bow chock is left plain; bow chocks, the roller fairlead in her sheer
        z = 101.2; e = ME(z); F.push(T(sg*(e+.02), sh(z)+.05, z) @ RY(-sg*math.atan2(ME(z-.5)-ME(z+.5), 1))); [F.tube([(sg*-.12, 0, k*.95), (sg*-.12, .42, k*.8), (sg*-.1, .66, k*.5), (sg*-.06, .6, k*.24)], .13, 8, 'grey') for k in (-1, 1)]; F.beam((sg*-.1, .06, -1.0), (sg*-.1, .06, 1.0), .3, .16, 'grey'); F.pop()
    F.lathe([(.62, 0), (.62, .05), (.5, .09), (.2, .12), (0, .13)], 0, 7.35, F0-L.stem((7.35+T0)/FT)+.1, 'z', 32, 'brass')                                  # the crest at her stem
    for i in range(16): a = 2*pi*i/16; F.push(T(0, 7.35, F0-L.stem((7.35+T0)/FT)+.16) @ RZ(a)); F.box(.13, .4, .05, 0, .36, .0, .02, 'brass'); F.pop()


# ---- her lower casemates, and the forecastle deck over them ----------------------------------------------------------------
def casemates(out):
    A = P('Casemates'); out.append(A); o = mirror(W1); A.prism(o, lambda x, z: L.main_y(z)-.08, lambda x, z: FC(z)+.02, 'grey', top=False, bottom=False)
    for sg in (1, -1):
        zz = [ZB, 64.5, 62.4, 60.2, 57.55]; X0, X1 = L.half(ZB, L.main_y(ZB)), 12.0; t = lambda z: (ZB-z)/(ZB-57.55)
        skin(A, sg, [(lerp(X0, 12.1, t(z)), L.main_y(z)-.08, z) for z in zz], [(lerp(X1, 12.1, t(z)), FC(z)+.03, z) for z in zz], n=3)
        A.tube([(sg*(x+.0), FC(z)+.0, z) for x, z in D1C], .075, 6, 'grey'); A.tube([(sg*(x*1.0+.02), L.main_y(z)+.05, z) for x, z in W1[1:]], .05, 5, 'grey'); A.tube([(sg*(x+.02), FC(z)-.62, z) for x, z in W1[1:]], .028, 5, 'grey')
        for x, z in C1:                                                               # what each drum turns in: its ring on the ledge, the lid under the deck
            A.lathe([(1.42, -.12), (1.42, .02), (1.3, .05), (0, .05)], sg*x, 3.34, z, 'y', 36, 'grey'); A.lathe([(0, -.02), (1.38, -.02), (1.38, .1), (0, .1)], sg*x, FC(z)-.12, z, 'y', 36, 'grey')
    v = 4.95; n = len(W1); seg = lambda a, b: (W1[a], W1[b])
    lit(A, *seg(1, 2), v, 1.7); lit(A, *seg(2, 3), v, 1.95, skip=(3, 6)); doors(A, *seg(2, 3), 3.55, (.4, .74), .74, 1.7); lit(A, (XO, -12.25), (XO, 9.6), v, 1.95, skip=(1, 6, 7, 10)); doors(A, (XO, -12.25), (XO, 9.6), 3.5, (.13, .93), .74, 1.7)
    for x, z in C1[:4]: a, b = (lerp(11.85, XO, .8), z+4.7), (XO, z+6.3); (ports(A, a, b, v, (.2, .85), .16) if z < 30 else None); q = ((lerp(11.85, XO, .42), z+3.0), (lerp(11.85, XO, .8), z+4.7)); (ports(A, *q, v, (.5,), .16) if z < 30 else None)
    for a, b in zip(W1[-6:], W1[-5:]): lit(A, a, b, v, 1.9)
    lit(A, (12.1, 58.2), (11.9, 65.6), v, 1.9)
    rng = random.Random(3)
    for a, b in ((W1[2], W1[3]), ((XO, -12.25), (XO, 9.6)), ((13.05, 42.0), (13.05, 47.2))): wall_gear(A, a, b, 3.5, 6.3, [(.4, .05), (.74, .05), (.13, .05), (.93, .05)], rng)
    # the ledge: chocks for her boats, bollards, eyes, the ladders up to her deck
    for sg in (1, -1):
        for z in (-30.6, 44.2, 7.4): A.rungs(sg*(10.2 if z < -20 else XO if z < 20 else 13.05), 3.4, 6.6, z, 'x+' if sg > 0 else 'x-', .42, .33, .11)
        for z in (-36, -4.4, 24.4, 41, 52.6): bitt(A, sg*(L.half(z, 3.2)-.75), L.main_y(z), z, 0, .15, .5, .8)
        for z in (-40, -25, -9, 5, 16.4, 33, 46.4, 55): A.lathe([(.1, 0), (.1, .06), (.05, .1), (.05, .22), (0, .24)], sg*(L.half(z, 3.2)-.35), L.main_y(z), z, 'y', 8, 'grey')
        # the sponson of the triple that stands out over her ledge abreast the funnel
        x, z, v, R = A3[0][0], A3[0][2], A3[0][1], 2.15; A.lathe([(.35, -2.9), (.7, -2.6), (R-.08, -.42), (R, -.36), (R, 0), (0, 0)], sg*x, v, z, 'y', 40, 'grey'); A.lathe([(R-.05, .004), (0, .004)], sg*x, v, z, 'y', 40, 'deck'); shield(A, [(sg*x+sg*R*math.sin(a), z-R*math.cos(a)) for a in [lerp(.32, pi-.32, i/16) for i in range(17)]][::sg], v-.05, v+1.02, every=.9)
        lockers(A, sg*x, v, z, R, 7, (.5 if sg > 0 else pi+.5), (pi-.5 if sg > 0 else 2*pi-.5), .6, .55); A.prism(side([(12.2, z-1.5), (14.4, z-1.5), (14.4, z+1.5), (12.2, z+1.5)], sg), FC(z)-.02, v, 'grey', bottom=False); A.box(1.2, .28, .5, sg*11.95, FC(z)+.16, z, .03, 'grey', RY(pi/2))


def forecastle(out):
    F = P('Forecastle'); out.append(F); U = lambda x, z: MD(x, z) if z > ZB else FCD(x, z)
    for sg in (1, -1):
        zh, xh, zc, xc = 97.0, sg*2.5, 79.4, sg*2.3; n = 26; f = lambda t: (lerp(xh, xc, t), lerp(zh, zc+1.1, t)); F.cable([(f(i/n)[0], U(*f(i/n))+.12, f(i/n)[1]) for i in range(n+1)]+[(xc, U(xc, zc)+.5, zc+.62)], .085)
        F.lathe([(.58, 0), (.58, .17), (.42, .3), (.28, .3), (.28, .02), (0, .02)], xh, U(xh, zh), zh+.1, 'y', 24, 'grey')
        for t in (.2, .42, .66): x, z = f(t); F.box(.5, .32, 1.0, x, U(x, z)+.18, z, .04, 'grey'); F.beam((x, U(x, z)+.3, z), (x, U(x, z)+.64, z-.4), .08, .08, 'dark')
        F.box(1.3, .05, 16.0, (xh+xc)/2, U(2.4, 88)+.03, 88.4, .02, 'dark', RX(-math.atan2(U(2.4, 96)-U(2.4, 81), 15)))
        x, z = xc, zc; v = U(x, z); F.lathe([(1.02, -.03), (1.02, .08), (.84, .14), (.68, .26), (.5, .4), (.46, .8), (.52, 1.06), (.72, 1.2), (.72, 1.34), (.58, 1.46), (0, 1.48)], x, v, z, 'y', 34, 'grey')
        for i in range(8): a = 2*pi*i/8; F.beam((x+.49*math.cos(a), v+.35, z+.49*math.sin(a)), (x+.55*math.cos(a), v+1.04, z+.55*math.sin(a)), .08, .08, 'grey')
        F.lathe([(.13, 0), (.1, .8), (0, .82)], x+sg*1.3, U(x, z-1.5), z-1.5, 'y', 12, 'grey'); F.handwheel(.28, x+sg*1.3, U(x, z-1.5)+.9, z-1.5, ax='y', mat='dark', knob=False)
        # her breakwaters: two low V's ahead of her guns, their knees behind
        for z0, w, hh in ((80.9, 9.3, .85),):
            q = side([(w, z0-7.4), (w*.55, z0-3.6), (.9, z0-.7), (.02, z0)], sg); F.wall(q, lambda a, b: U(a, b)-.05, lambda a, b: U(a, b)+hh, .05); F.tube([(a, U(a, b)+hh, b) for a, b in q], .045, 6, 'grey')
            for (a, b), (c, d) in zip(q, q[1:]):
                for t in (.2, .5, .8):
                    if math.dist((a, b), (c, d)) > 2: x, z = lerp(a, c, t), lerp(b, d, t); F.push(T(x, U(x, z), z-.04)); F.side([(0, 0), (0, hh-.05), (-.1, hh-.05), (-.75, .05), (-.75, 0)], .04, 0, mat='grey'); F.pop()
        for z, w, r, hh in ((92.4, 4.1, .34, .95), (86.4, 5.2, .4, 1.05), (75.4, 4.0, .42, 1.1), (70.4, 8.8, .36, 1.0), (57.2, 8.4, .44, 1.15), (60.8, 10.4, .34, .95), (54.4, 6.7, .36, 1.0), (103.6, 1.6, .28, .85), (46.4, 11.3, .36, .95), (39.4, 11.4, .32, .9)): mushroom(F, sg*w, U(w, z), z, r, hh)
        cowl(F, sg*7.4, U(7.4, 74.4), 74.4, 0, .3, 1.5); cowl(F, sg*9.3, U(9.3, 55.2), 55.2, 0, .32, 1.6)
        hatch(F, sg*4.6, U(4.6, 90.0), 90.0, .95, 1.4); hatch(F, sg*8.6, U(8.6, 66.0), 66.0, .95, 1.4); hatch(F, sg*10.6, U(10.6, 52.4), 52.4, .9, 1.3); hosereel(F, sg*6.6, U(6.6, 79.2), 79.6, sg*.3, .42, .66); hosereel(F, sg*10.6, U(10.6, 58.4), 58.4, sg*pi/2, .42, .66)
        us.paravane(F, sg*7.2, U(7.2, 70)+.5, 70.2, pi); F.box(1.5, .95, .7, sg*9.5, U(9.5, 50.2)+.5, 50.2, .05, 'grey', RY(pi/2)); valve(F, sg*6.2, U(6.2, 62)+.75, 73.0, 0, .14, .1, .7)
        for x, z, a in ((6.4, 68.9, 0), (9.6, 63.8, sg*.6)): F.box(1.1, .72, .55, sg*x, U(x, z)+.38, z, .04, 'grey', RY(a))
        for x, z, _ in AG1[:4]: F.lathe([(.78, 0), (.78, .05), (.7, .07)], sg*x, sg1y(x, z)-.05, z, 'y', 26, 'grey'); ready_box(F, sg*(x-1.45 if x > 4 else x+.0), U(x, z)-.02, z-(.2 if x > 4 else 1.7), .8, .62, .45, sg*pi/2 if x > 4 else 0)
    for z, w, l in ((74.6, 1.0, 1.5), (104.4, .8, .9), (86.6, .95, 1.3)): hatch(F, 0, U(0, z), z, w, l)
    K_.lines(F, fr(111.0), fr(103.0), 1.5); K_.lines(F, fr(99.6), fr(ZB+.2), 1.8)
    for sg in (1, -1): lines_on(F, side([(x-.12, z) for x, z in D1E if 37.9 < z < ZB]+[(11.88, ZB-.1)], sg), lambda x, z: FCD(x, z)-.02, every=2.0)
    K_.gear(F, tuple(fr(z) for z in (108.2, 92.0, 80.0, 68.4)), tuple(fr(z) for z in (89.4, 72.8)), (), nets=(), rafts=())
    b = MD(0, 110.4); F.tube([(0, b, 110.4), (0, b+7.0, 110.9)], .06, 8, 'grey'); F.lathe([(.1, 0), (.1, .1), (0, .15)], 0, b+7.0, 110.9, 'y', 10, 'grey'); [F.rod((q*.7, b, 109.4), (0, b+2.8, 110.6), .03, 5, 'grey') for q in (-1, 1)]
    K_.barbette(F, fr(TT[0][0]), TT[0][1], 5.05) if TT[0][0] > ZB else None
    z, y1 = TT[0]; F.lathe([(5.05, FC(z)-.4), (5.05, y1-.12), (5.12, y1-.09), (5.12, y1-.02), (4.9, y1), (0, y1)], 0, 0, z, 'y', 72, 'grey')


# ---- her upper casemates, the deck over them -------------------------------------------------------------------------------------
def upper_battery(out):
    A = P('Upper_Battery'); out.append(A); o = mirror(W2); A.prism(o, lambda x, z: FC(z)-.05, D2-.04, 'grey', top=False, bottom=False); deck_plate(A, mirror(D2E+[(4.6, 48.5)]), D2, .1, 'wood')
    for sg in (1, -1):
        A.tube([(sg*(x+.02), FC(z)+.12, z) for x, z in W2[1:]], .05, 5, 'grey'); A.tube([(sg*(x+.02), D2-.55, z) for x, z in W2[1:]], .026, 5, 'grey')
        for x, z in C2: A.lathe([(1.42, -.1), (1.42, .03), (1.3, .06), (0, .06)], sg*x, FC(z)+.04, z, 'y', 36, 'grey')
        lines_on(A, side([(x-.1, z) for x, z in D2E if not 41.4 < z < 44.2], sg), D2, every=1.9)
        for z in (11.4, 38.8): A.rungs(sg*(XU if z < 20 else 10.45), FC(z)+.2, D2-.05, z, 'x+' if sg > 0 else 'x-', .42, .33, .11)
        A.stairs((sg*11.7, FC(40), 47.6), (sg*8.9, D2, 44.7), .7) if False else None
        # the triple beside her No.2 turret: its round stand on the deck's shoulder, its screen
        x, v, z, R = A3[3][0], A3[3][1], A3[3][2], 1.9; A.lathe([(R, -.1), (R, 0), (0, 0)], sg*x, v+.012, z, 'y', 36, 'grey'); shield(A, ring_of(sg*x, z, R, *((.9, pi+.7) if sg > 0 else (pi-.7, 2*pi-.9)), 18), v-.05, v+1.02, every=.95); bracket(A, (sg*8.6, 44.6), (sg*(x+1.2), 44.2), v-.08, 1.0, .05)
        x, v, z = A2G[2][:3]; shield(A, side([(10.52, 35.9), (10.58, 39.4)], sg), v-.05, v+.95, every=.9)
    v = FC(20)+1.35; lit(A, W2[-3], W2[-2], v, 1.7); ports(A, W2[-4], W2[-3], v, (.2, .5, .8), .16); lit(A, (XU, 8.3), (XU, 13.4), v, 1.7); doors(A, W2[-5], W2[-4], FC(38)+.12, (.5,), .74, 1.65)
    for x, z in C2[1:]: ports(A, (lerp(9.05, XU, .8), z+4.7), (XU, z+6.3), v, (.5,), .16)
    for q in (-1, 1): A.push(T(q*8.0, FC(8)+.15, 8.27) @ RY(pi)); A.door(0, 0, 0, 'z+', .74, 1.65); A.pop()
    rng = random.Random(5); wall_gear(A, W2[-4], W2[-3], FC(40)+.1, D2-.1, [(.2, .08), (.5, .08), (.8, .08)], rng)
    z, y1 = TT[1]; r = 5.05; A.lathe([(r, FC(z)-.3), (r, y1-.12), (r+.07, y1-.09), (r+.07, y1-.02), (r-.15, y1), (0, y1)], 0, 0, z, 'y', 72, 'grey'); A.ring(r+.02, .05, 0, FC(z)+.1, z, 'y', 72, 5, 'grey')
    for i in range(10): a = 2*pi*(i+.5)/10; A.beam(((r+.005)*math.sin(a), FC(z)+.1, z+(r+.005)*math.cos(a)), ((r+.005)*math.sin(a), y1-.14, z+(r+.005)*math.cos(a)), .2, .02, 'grey')
    # on the deck abaft the turret: ventilators, lockers, hoses; the low house before her funnel's
    S0 = [(5.7, 9.3), (5.9, 9.6), (5.9, 21.3)]; house(A, mirror(S0), D2, 10.95, lip=.04); lit(A, S0[1], S0[2], 10.1, 1.8, skip=(1, 4)); doors(A, S0[1], S0[2], D2+.1, (.25, .7), .7, 1.55)
    for sg in (1, -1):
        for x, z, r, h in ((7.4, 12.4, .4, 1.1), (7.6, 17.4, .36, 1.0), (4.4, 12.0, .5, 1.0), (4.2, 18.4, .42, .9), (2.0, 15.4, .4, .85)): mushroom(A, sg*x, 10.95 if x < 5.9 else D2, z, r, h)
        cowl(A, sg*7.0, D2, 20.0, 0, .34, 1.9); cowl(A, sg*3.0, 10.95, 20.4, 0, .3, 1.5); hosereel(A, sg*6.6, D2, 14.8, sg*pi/2, .4, .6); ready_box(A, sg*8.6, D2, 10.6, 1.0, .8, .5, sg*pi/2); ready_box(A, sg*8.4, D2, 39.4, 1.0, .8, .5, 0); mushroom(A, sg*8.8, D2, 34.8, .34, .95); hatch(A, sg*7.2, D2, 42.8 if False else 40.4, .85, 1.1)
        A.stairs((sg*8.6, D2, 21.9), (sg*8.6, HA, 25.0), .7) if False else None
    raft_flat(A, 3.9, 11.2, 15.2, 1.7, 3.0, .19); raft_flat(A, -3.9, 11.2, 15.2, 1.7, 3.0, .19)


# ---- the boat deck between her funnel and her mainmast ------------------------------------------------------------------------------------
W3 = [(9.0, -13.4), (9.6, -12.7), (9.6, 8.32)]


def boat_deck(out):
    A = P('Boat_Deck'); out.append(A); A.prism(mirror(W3), lambda x, z: FC(z)-.05, AM-.04, 'grey', top=False, bottom=False); o = [(9.3, -13.8), (10.3, -13.0), (10.3, 8.28)]; deck_plate(A, mirror(o), AM, .1, 'wood')
    for sg in (1, -1):
        for z in [lerp(-12.4, 7.4, i/8) for i in range(9)]: A.beam((sg*10.18, FC(z), z), (sg*10.18, AM-.1, z), .1, .1, 'grey'); A.beam((sg*9.5, AM-.17, z), (sg*10.28, AM-.15, z), .07, .14, 'grey')
        lines_on(A, side([(10.2, -13.0), (10.2, -7.0)], sg), AM, every=1.9); lines_on(A, side([(10.2, -2.4), (10.2, 8.2)], sg), AM, every=1.9)
        A.stairs((sg*9.95, FC(-6), -3.2), (sg*9.95, AM, -5.6), .6) if False else A.rungs(sg*9.6, FC(0)+.1, AM-.1, -4.4, 'x+' if sg > 0 else 'x-', .4, .33, .1); A.push(T(sg*8.4, AM, 8.2) @ RY(0)); A.pop(); A.rungs(sg*7.0, AM+.0, D2+.1, 8.32, 'z-', .42, .33, .1)
        x, v, z = A3[4][0], A3[4][1], A3[4][2]; A.lathe([(1.1, 0), (1.1, .05), (1.0, .07)], sg*x, v-.02, z, 'y', 30, 'grey'); shield(A, ring_of(sg*x, z, 1.95, *((-.5, 2.4) if sg > 0 else (2*pi-2.4, 2*pi+.5)), 18), v-.05, v+1.0, every=.95)
        for x, z, r, h in ((8.4, -11.6, .36, 1.0), (7.0, -5.8, .32, .9), (3.6, -13.0, .34, .95)): mushroom(A, sg*x, AM, z, r, h)
        ready_box(A, sg*8.7, AM, -9.0, 1.0, .8, .5, sg*pi/2); hosereel(A, sg*8.4, AM, 6.6, sg*pi/2, .4, .6)
    lit(A, W3[1], W3[2], FC(0)+.95, 2.2, skip=(3, 6)); doors(A, W3[1], W3[2], FC(0)+.06, (.36, .7), .62, 1.45)


# ---- the house under her tower, the 12.7 cm guns' deck -------------------------------------------------------------------------------------
S1 = [(6.0, 21.7), (7.3, 23.0), (7.3, 35.4), (5.0, 40.4), (2.2, 40.8)]
HD = [(6.5, 21.3), (8.9, 22.6), (11.3, 24.4), (12.0, 26.0), (12.0, 28.8), (11.3, 30.6), (8.6, 34.0), (7.75, 35.8), (5.2, 41.0), (2.2, 41.35)]
S2 = [(3.6, 25.4), (4.9, 26.8), (4.9, 36.6), (2.6, 40.2)]


def drum(p, sg, x, z, v0, v1, r, R):
    """The column that lifts one of her high-angle directors clear of her deck, corbelled out at its head, its door and rungs."""
    p.lathe([(r+.12, 0), (r+.12, .12), (r, .2), (r, v1-v0-1.5), (R, v1-v0-.5), (R, v1-v0), (0, v1-v0)], sg*x, v0, z, 'y', 36, 'grey')
    for v in (1.6, 3.4, 5.2): (p.ring(r+.012, .026, sg*x, v0+v, z, 'y', 36, 5, 'grey') if v < v1-v0-1.6 else None)
    p.push(T(sg*x, v0+.15, z) @ RY(sg*2.4)); p.door(0, 0, r-.02, 'z+', .62, 1.55); p.rungs(0, 2.0, v1-v0-1.7, r, 'z+', .4, .33, .1) if v1-v0 > 4 else None; p.pop()


def bridge_house(out):
    B = P('Bridge_House'); out.append(B); o = mirror(S1); B.prism(o, D2-.05, HA-.05, 'grey', top=False, bottom=False); deck_plate(B, mirror(HD), HA, .11); B.tube([(x*1.003, D2+.06, z) for x, z in o], .05, 5, 'grey', closed=True); B.tube([(x*1.003, 11.1, z) for x, z in o], .028, 5, 'grey', closed=True)
    lit(B, S1[1], S1[2], 11.95, 1.55, skip=(2, 5)); lit(B, S1[1], S1[2], 10.2, 1.55, skip=(0, 3, 6)); doors(B, S1[1], S1[2], D2+.12, (.06, .44, .82), .72, 1.7); lit(B, S1[2], S1[3], 11.95, 1.4); lit(B, S1[2], S1[3], 10.2, 1.4); lit(B, S1[0], S1[1], 11.95, 1.0)
    for x in (-3.6, -1.8, 1.8, 3.6): B.push(T(x, 11.95, 21.7) @ RY(pi)); B.port(0, 0, 0, 'z+', .16); B.pop()
    for x in (-2.7, 2.7): B.push(T(x, D2+.12, 21.7) @ RY(pi)); B.door(0, 0, 0, 'z+', .72, 1.7); B.pop()
    wall_gear(B, S1[1], S1[2], D2+.1, HA-.1, [(.06, .05), (.44, .05), (.82, .05)], random.Random(9))
    f = whole(HD); shield(B, HD[1:7], HA-.1, HA+.92, every=1.0); shield(B, side(HD[1:7], -1), HA-.1, HA+.92, every=1.0); lines_on(B, HD[6:], HA, every=1.5); lines_on(B, side(HD[6:], -1), HA, every=1.5); lines_on(B, [(-6.4, 21.35), (6.4, 21.35)], HA, every=1.7); lines_on(B, [(6.5, 21.35), (8.8, 22.6)], HA, every=1.4); lines_on(B, [(-8.8, 22.6), (-6.5, 21.35)], HA, every=1.4)
    scoop(B, HD[1:7], HA-.1, 1.7, 1.25, lambda x, z: (7.28, min(max(z, 23.2), 35.2)), .06); plated(B, HD[1:7], HA-.05, HA+.86, 1.5); plated(B, side(HD[1:7], -1), HA-.05, HA+.86, 1.5)
    # the roof house, square under the tower
    house(B, mirror(S2), HA, HR, lip=.12); lit(B, S2[1], S2[2], HA+1.3, 1.5, skip=(0, 3)); doors(B, S2[1], S2[2], HA+.1, (.05, .52), .7, 1.6); lit(B, S2[2], S2[3], HA+1.3, 1.2); lines_on(B, S2[1:], HR, every=1.6); lines_on(B, side(S2[1:], -1), HR, every=1.6)
    for sg in (1, -1):
        B.lathe([(1.75, -.0), (1.75, .05), (1.6, .07)], sg*HAG[0][0], HA-.02, HAG[0][2], 'y', 44, 'grey')
        for z in (23.6, 24.6, 30.9): B.locker(sg*(7.0+.0), HA, z, .9, .85, .5, sg*pi/2, 'grey')
        for z, x in ((31.8, 9.3), (24.0, 9.6)): B.locker(sg*x, HA, z, .8, .8, .5, sg*(.9 if z > 30 else 2.2), 'grey')
        # the director's column at her side abaft the guns, up from her forecastle deck
        x, z = 9.75, 20.0; drum(B, sg, x, z, D2, 13.7, .95, 1.62); ha_director(B, sg*x, 13.7, z, sg*pi/2); B.prism(side([(6.0, 19.4), (8.9, 19.4), (8.9, 20.6), (6.0, 20.6)], sg), 11.6, 11.68, 'dark'); lines_on(B, side([(6.2, 20.6), (8.8, 20.6)], sg), 11.68, every=1.2); B.beam((sg*6.0, 11.55, 20.0), (sg*8.9, 11.55, 20.0), .1, .16, 'grey')
        rf15(B, sg*6.4, HA, 38.0, sg*1.1); mushroom(B, sg*6.3, HA, 34.2, .36, .95); mushroom(B, sg*3.4, HA, 23.2, .4, 1.0); cowl(B, sg*5.4, HA, 22.4, pi, .32, 1.6); hosereel(B, sg*1.2, HA, 23.6, 0, .4, .6)
        B.stairs((sg*7.95, D2, 36.8), (sg*7.95, HA, 33.6), .66) if False else B.rungs(sg*7.3, D2+.2, HA-.1, 34.4, 'x+' if sg > 0 else 'x-', .42, .33, .11); B.stairs((sg*6.0, HA, 27.0), (sg*5.3, HR, 29.2), .6) if False else B.rungs(sg*4.9, HA+.1, HR+.05, 33.6, 'x+' if sg > 0 else 'x-', .42, .33, .1)
        x, v, z = A2G[1][:3]; shield(B, side([(4.05, 38.05), (2.75, 40.05)], sg), v-.05, v+.95, every=.9)


# ---- the pagoda ------------------------------------------------------------------------------------------------------------------------------
TZ = 32.6                                                                          # the middle of the tower
O2 = [(2.6, 27.4), (4.7, 27.9), (5.5, 29.2), (5.5, 37.2), (4.6, 39.9), (2.1, 42.0)]
O3 = [(2.6, 27.8), (4.4, 28.3), (5.0, 29.6), (5.0, 37.6), (4.2, 40.2), (1.9, 42.2)]
W3B = [(4.62, 33.2), (4.62, 37.5), (3.9, 39.9), (1.75, 41.75)]
O4 = [(2.8, 25.6), (5.0, 26.2), (6.0, 27.8), (6.0, 32.6), (5.15, 35.2), (5.0, 37.9), (4.2, 40.3), (1.9, 42.35)]
O5 = [(2.3, 28.0), (4.2, 28.5), (5.2, 30.2), (5.3, 34.4), (4.7, 36.9), (3.2, 38.6), (1.9, 39.2)]
O6 = [(2.6, 26.7), (4.7, 27.3), (5.9, 29.2), (6.1, 33.4), (5.6, 36.0), (4.2, 38.2), (2.0, 39.5)]
O7 = [(2.4, 27.6), (4.2, 28.2), (5.0, 30.0), (5.1, 34.6), (4.4, 37.4), (2.6, 39.3)]
O8 = [(1.7, 29.0), (3.1, 29.5), (3.75, 31.0), (3.75, 35.2), (3.0, 37.2), (1.4, 38.4)]
SH = [(1.9, 28.9), (2.35, 29.4), (2.35, 34.8), (1.6, 36.0)]                           # her shaft: the lift's trunk and the tripod's middle leg boxed together


def shaft(B, y0, y1, k=1.0): B.prism(mirror([(x*k, TZ+(z-TZ)*k) for x, z in SH]), y0, y1, 'grey', top=False, bottom=False)


def legs(B, y0, y1):
    """The tripod's two after legs between these heights, and the great round mast at the front of the tower."""
    a, b = Vector((4.5, HA, 27.3)), Vector((1.7, B7, 30.6)); at = lambda y: a.lerp(b, (y-HA)/(B7-HA))
    for q in (-1, 1): p0, p1 = at(y0), at(y1); B.tube([(q*p0.x, p0.y, p0.z), (q*p1.x, p1.y, p1.z)], .52, 18, 'grey')
    B.lathe([(1.72, y0), (1.72, y1)], 0, 0, 36.9, 'y', 34, 'grey')


def watch(B, y, pts, kind=glasses):
    for x, z, a in pts:
        for q in (-1, 1): kind(B, q*x, y, z, q*a)


def lower_bridge(out):
    B = P('Lower_Bridge'); out.append(B); core = [(2.7, 27.9), (3.7, 28.8), (3.7, 37.0), (2.4, 39.4)]; house(B, mirror(core), HR, B2-.1, lip=.02); lit(B, core[1], core[2], HR+1.2, 1.5); doors(B, core[1], core[2], HR+.08, (.3, .8), .66, 1.55); legs(B, HA, B4); shaft(B, HR, B4)
    flat(B, O2, B2, 1.25, mid=TZ, wind=33); scoop(B, O2, B2-.1, 1.0, 1.4, lambda x, z: (3.68, min(max(z, 28.8), 37.4)) if z < 38.6 else (1.6, 38.4))
    c = [(2.9, 28.4), (3.75, 29.1), (3.75, 37.4), (3.0, 39.4), (1.4, 40.6)]; o = mirror(c); B.prism(o, B2, B3-.1, 'grey', top=False, bottom=False); lit(B, c[1], c[2], B2+1.45, 1.4, skip=(1, 4)); doors(B, c[1], c[2], B2+.12, (.23, .8), .68, 1.62); lit(B, c[2], c[3], B2+1.45, 1.2); lit(B, c[3], c[4], B2+1.45, .9); B.tube([(x*1.004, B2+.05, z) for x, z in o], .04, 5, 'grey', closed=True)
    props(B, [((3.75, 27.6), (4.6, 28.6)), ((3.9, 38.0), (3.8, 40.2))], HR, B2-.1); wall_gear(B, c[1], c[2], B2+.1, B3-.15, [(.23, .07), (.8, .07)], random.Random(12))
    watch(B, B2, ((4.7, 36.6, 1.3), (4.2, 38.9, .8), (2.4, 41.1, .3))); watch(B, B2, ((4.9, 28.9, 2.0),), lamp60); watch(B, B2, ((4.75, 34.6, 1.5),), rf15)
    for sg in (1, -1): flagbag(B, sg*4.5, B2, 33.0 if False else 35.6, .9) if False else None; voicepipes(B, sg*1.0, B2, 41.2, 0, 3, 1.1); phone(B, sg*3.78, B2+1.3, 33.4, sg*pi/2); jbox(B, sg*3.78, B2+.7, 32.4, sg*pi/2); B.locker(sg*4.3, B2, 33.2, .8, .7, .42, sg*pi/2, 'grey'); extinguisher(B, sg*3.78, B2+.8, 30.2, sg*pi/2); B.stairs((sg*2.9, B2, 28.0), (sg*2.9, B3, 26.2), .5) if False else None


def compass_bridge(out):
    """Her compass bridge: shut in forward, a row of square windows all round its head; behind it an open deck, her chart house in the middle; the roof over it is the next deck."""
    B = P('Compass_Bridge'); out.append(B); flat(B, O3, B3, 1.12, mid=TZ); w = W3B; o = whole(w)
    B.prism(mirror([(4.62, 33.2)]+w[1:]), B3, B4-.1, 'grey', top=False, bottom=False); windows(B, o, B3+1.72, .7, .56, .6, .2); B.tube([(x*1.004, B3+1.22, TZ+(z-TZ)*1.004) for x, z in o], .03, 5, 'grey'); lit(B, w[0], w[1], B3+.75, 1.5, .13)
    for x in (-3.6, 3.6): B.push(T(x, B3+.12, 33.2) @ RY(pi)); B.door(0, 0, 0, 'z+', .7, 1.62); B.pop(); B.push(T(x*.62, B3+1.5, 33.2) @ RY(pi)); B.port(0, 0, 0, 'z+', .15); B.pop()
    c = [(2.75, 28.4), (3.5, 29.0), (3.5, 33.2)]; B.prism(mirror(c), B3, B4-.1, 'grey', top=False, bottom=False); doors(B, c[1], c[2], B3+.12, (.28,), .66, 1.6); lit(B, c[1], c[2], B3+1.5, 1.3, skip=(0, 1)); plated(B, o, B3+.1, B3+1.2, 1.5)
    flat(B, O4, B4, .82, mid=TZ, rail=True, wind=34.5); scoop(B, O4[:5], B4-.1, 1.3, 1.35, lambda x, z: (3.48, min(max(z, 29.0), 33.0)))
    # the open deck on its roof: sights for her light guns, rangefinders, glasses, compass, signalling lamps, and a spotting house round the foot of the mast
    h = [(1.95, 35.2), (2.5, 35.8), (2.5, 38.2), (1.4, 39.5)]; house(B, mirror(h), B4, B4+2.0, lip=.14); windows(B, whole(h[1:]), B4+1.35, .66, .5, .44, .16); doors(B, h[1], h[2], B4+.1, (.2,), .6, 1.0) if False else None
    watch(B, B4, ((4.2, 37.0, .8),), sight95); watch(B, B4, ((5.1, 31.0, 1.57),), sight95); watch(B, B4, ((4.9, 34.0, 1.4),), rf15); watch(B, B4, ((2.2, 41.0, .2), (3.5, 40.0, .6), (5.2, 28.8, 2.1), (3.2, 26.8, 2.8))); LAMPS.extend([('sl_jpn60', 4.9, B4+.02, 27.4, 1), ('sl_jpn60', -4.9, B4+.02, 27.4, -1)])
    B.lathe([(.3, 0), (.3, .06), (.18, .14), (.18, .9), (.26, .96), (.26, 1.2), (.18, 1.32), (0, 1.34)], 0, B4, 41.2, 'y', 18, 'grey')
    for sg in (1, -1): voicepipes(B, sg*1.0, B4, 41.6, 0, 3, 1.0); jbox(B, sg*2.4, B4+.8, 31.4, sg*pi/2); speaker(B, sg*2.45, B4+1.7, 32.6, sg*pi/2) if False else None; B.rungs(sg*3.5, B3+.1, B4+.0, 31.6, 'x+' if sg > 0 else 'x-', .4, .33, .1); stand_box(B, sg*4.2, B3, 30.6, sg*pi/2, 1); glasses(B, sg*4.4, B3, 32.0, sg*1.57); glasses(B, sg*4.2, B3, 29.2, sg*2.2)


def pagoda(out):
    B = P('Pagoda'); out.append(B); legs(B, B4, B7-.1); shaft(B, B4, B8-.7)
    # the flat-plated box abaft the shaft, her signalmen's shelter, four floors of it, its rows of scuttles
    q = [(2.45, 27.9), (2.75, 28.2), (2.75, 31.4)]; B.prism(mirror(q), 23.1, B7-.1, 'grey', top=False); B.prism(mirror(q), 23.0, 23.1, 'grey', top=False)
    for v in (25.9, 27.4, 29.8): [(B.push(T(x, v, 27.9) @ RY(pi)), B.port(0, 0, 0, 'z+', .15), B.pop()) for x in (-1.5, 0, 1.5)]; lit(B, q[1], q[2], v, 1.5)
    for v in (24.6, 26.6, 28.2, 30.7): B.tube([(x*1.004, v, TZ+(z-TZ)*1.004) for x, z in mirror(q)], .025, 5, 'grey', closed=True)
    rungs_(B, .8, 27.88, 23.4, B7-.3, .38)
    flat(B, O5, B5, 1.02, skirt=1.0, k=.56, mid=33.6, rail=True); flat(B, O6, B6, 1.3, skirt=1.35, k=.5, mid=33.2, wind=34); flat(B, O7, B7, 1.12, skirt=.9, k=.58, mid=33.6, rail=True)
    # rooms round the shaft on each floor, and what stands on them
    for y0, y1, c in ((B4, B5-1.0, [(2.6, 31.0), (3.2, 31.6), (3.2, 34.4), (2.4, 35.4)]), (B5, B6-1.35, [(2.76, 31.2), (3.3, 31.7), (3.3, 35.0), (2.2, 36.4)]), (B6, B7-.9, [(2.76, 31.2), (3.4, 31.8), (3.4, 35.2), (2.0, 36.6)])):
        B.prism(mirror(c), y0, y1+.35, 'grey', top=False, bottom=False); doors(B, c[1], c[2], y0+.1, (.28,), .62, 1.55); lit(B, c[1], c[2], y0+1.4, 1.1, .15, skip=(0,)); [phone(B, s*(c[1][0]+.02), y0+1.2, c[2][1]-.35, s*pi/2) for s in (1, -1)]
    watch(B, B5, ((4.5, 31.0, 1.57), (4.6, 34.0, 1.3), (3.9, 36.8, .8), (2.4, 38.2, .3), (3.7, 29.4, 2.3))); watch(B, B5, ((4.35, 32.6, 1.57),), lamp60)
    watch(B, B6, ((5.2, 30.0, 1.7), (4.9, 35.7, 1.1), (3.6, 37.7, .6), (1.6, 38.8, .15), (4.0, 28.2, 2.4))); watch(B, B6, ((5.1, 32.7, 1.4),), sight95)
    watch(B, B7, ((4.3, 30.6, 1.7), (4.3, 33.0, 1.5), (3.9, 36.4, .9))); 
    for sg in (1, -1):
        # the sponsons on the bows of the fifth level for her night sights: a drum on a bracket, its glasses looking ahead
        x, z, v = 5.3, 36.6, B5+.3; B.lathe([(0, -.72), (.5, -.7), (.9, -.2), (.9, 0), (0, 0)], sg*x, v, z, 'y', 26, 'grey'); B.lathe([(.74, 0), (.74, 1.25), (.62, 1.4), (0, 1.42)], sg*x, v, z, 'y', 26, 'grey'); B.lathe([(.2, .6), (.2, 1.02), (.15, 1.0), (0, .98)], sg*(x+.2), v+.82, z, 'z', 16, 'grey'); B.lathe([(.2, .6), (.2, 1.02), (.15, 1.0), (0, .98)], sg*(x-.25), v+.82, z, 'z', 16, 'grey'); B.beam((sg*4.2, v-.2, 36.2), (sg*5.0, v-.2, 36.5), .3, .2, 'grey')
        # the horns of her surface search sets on the wings of the seventh
        x, z = 5.35, 35.6; B.lathe([(0, -.52), (.34, -.5), (.62, -.14), (.62, 0), (0, 0)], sg*x, B7, z, 'y', 22, 'grey'); B.beam((sg*4.6, B7-.25, 35.2), (sg*5.3, B7-.25, 35.6), .3, .22, 'grey'); horn22(B, sg*x, B7, z, sg*.25)
        # the after lookout's basket on the same wing, the signal yard that springs from it
        x, z = 4.7, 27.4; B.lathe([(0, -.6), (.4, -.58), (.78, -.14), (.78, 0), (0, 0)], sg*x, B7, z, 'y', 22, 'grey'); shield(B, ring_of(sg*x, z, .78, 0, 2*pi, 18)[:-1], B7-.05, B7+.95, closed=True, every=.8); glasses(B, sg*x, B7, z, sg*2.0); B.beam((sg*3.9, B7-.2, 28.0), (sg*4.6, B7-.2, 27.5), .3, .2, 'grey')
        a, b = (sg*5.3, B7+.2, 27.6), (sg*11.6, B7+1.0, 25.6); B.tube([a, b], .09, 9, 'grey'); [B.lathe([(.12, 0), (.12, .3), (.05, .4), (0, .42)], lerp(a[0], b[0], t), lerp(a[1], b[1], t)+.08, lerp(a[2], b[2], t), 'y', 10, 'dark') for t in (.5, .72)]; B.rod((sg*4.7, B7+1.0, 27.4), (lerp(a[0], b[0], .6), lerp(a[1], b[1], .6), lerp(a[2], b[2], .6)), .016, 4, 'rail')
        for t in (.3, .46, .62, .78, .94): B.lathe([(.03, 0), (.06, -.05), (.06, -.13), (0, -.18)], lerp(a[0], b[0], t), lerp(a[1], b[1], t)-.08, lerp(a[2], b[2], t), 'y', 8, 'dark')
        B.tube([(sg*4.2, B7+.0, 37.9), (sg*9.2, B7+.35, 39.0)], .06, 8, 'grey'); [B.lathe([(.03, 0), (.055, -.05), (.055, -.12), (0, -.16)], sg*lerp(4.2, 9.2, t), B7+.35*t-.06, lerp(37.9, 39.0, t), 'y', 8, 'dark') for t in (.35, .55, .75, .95)]
        for v in (B5-1.1, B6-1.4, B7-1.0): bracket(B, (sg*1.5, 37.3), (sg*2.0, 38.6), v+.95, .9, .05)
        for v0, v1 in ((B4+.2, B5), (B5+.2, B6), (B6+.2, B7)): B.rungs(sg*2.35, v0, v1, 29.9, 'x+' if sg > 0 else 'x-', .4, .33, .1) if v0 < 23 else B.rungs(sg*2.75, v0, v1, 30.6, 'x+' if sg > 0 else 'x-', .4, .33, .1)
    for v in (22.6, 23.6, 26.6, 27.2, 30.2): B.ring(1.735, .028, 0, v, 36.9, 'y', 34, 5, 'grey')
    for a in (-.9, -.3, .3, .9): B.push(T(0, 0, 36.9) @ RY(a)); [B.box(.12, h, .03, 0, v, 1.725, .008, 'grey') for v, h in ((22.9, 1.7), (26.6, 1.0), (30.2, 1.0))]; B.pop()
    for a in (-.6, 0, .6): B.push(T(0, 26.45, 36.9) @ RY(a)); B.port(0, 0, 1.72, 'z+', .16); B.pop(); B.push(T(0, 30.0, 36.9) @ RY(a)); B.port(0, 0, 1.72, 'z+', .16); B.pop()


def foretop(out):
    """The head of her tower: the ten-metre rangefinder on its ring, the foretop over it, her main director and her air search set on the roof."""
    B = P('Foretop'); out.append(B); z = 36.4
    B.lathe([(1.7, 0), (1.7, .1), (1.45, .2), (1.45, .9), (1.6, 1.0), (1.6, 1.15), (0, 1.15)], 0, B7, z, 'y', 36, 'grey'); arm_rf(B, 0, B7+1.95, z+.25, 10.4, .38); B.box(1.5, .5, 1.3, 0, B7+1.3, z+.1, .05, 'grey')
    B.lathe([(1.3, B7), (1.3, B8-.9)], 0, 0, 31.6, 'y', 30, 'grey'); [B.lathe([(.22, B7), (.22, B8-.6)], s*2.0, 0, 30.6, 'y', 12, 'grey') for s in (1, -1)]
    IN = [(x-.16, z_-(.14 if z_ > 36 else -.1 if z_ < 30 else 0)) for x, z_ in O8]; q = [(x*.62, TZ+.8+(z_-TZ-.8)*.62) for x, z_ in O8]; r = lambda o, y: [(x, y, z_) for x, z_ in mirror(o)]
    B.loft([r(q, B8-1.02), r(O8, B8-.12), r(O8, B8+1.12), r(IN, B8+1.14)], 'grey', caps=False); B.prism(mirror(q), B8-1.06, B8-1.0, 'grey'); B.prism(mirror(IN), B8+.0, B8+.06, 'deck')
    for y in (B8-.1, B8+.5, B8+1.12): B.tube([(x*1.003, y, z_) for x, z_ in mirror(O8)], .035 if y != B8+.5 else .022, 5, 'grey', closed=True)
    plated(B, whole(O8), B8-.05, B8+1.06, 1.2)
    i = IN; B.prism(mirror(i), B8+1.1, B8+2.42, 'grey', top=False, bottom=False); f = whole(i); windows(B, f, B8+1.66, .72, .58, .62, .16); B.push(T(0, B8+.3, i[0][1]-.0) @ RY(pi)); B.door(0, .85, .02, 'z+', .62, 1.2) if False else None; B.pop()
    R = [(x+.18, z_+(.16 if z_ > 36 else -.16 if z_ < 30 else 0)) for x, z_ in O8]; y = B8+2.5; deck_plate(B, mirror(R), y, .1); lines_on(B, whole(R), y, every=1.2); lines_on(B, [(-R[0][0], R[0][1]), (R[0][0], R[0][1])], y, every=1.1)
    main_director(B, 0, y, 34.4); B.rod((-1.2, y+2.3, 33.6), (-1.2, y+2.75, 33.6), .04, 5, 'grey'); B.box(3.0, .12, .5, 0, y+2.36, 34.9, .03, 'grey'); [B.rod((s*1.0, y+2.2, 34.8), (s*1.0, y+2.6, 34.95), .05, 6, 'grey') for s in (1, -1)]; radar21(B, 0, y+2.5, 35.0, 3.3, 1.75)
    # the light yard across the foretop, her commission pennant's staff, glasses for the lookouts
    for s in (1, -1):
        B.tube([(s*3.6, B8+2.1, 31.4), (s*8.0, B8+2.3, 31.0)], .055, 8, 'grey'); B.rod((s*2.6, y+1.0, 31.0), (s*6.6, B8+2.25, 31.15), .012, 4, 'rail'); [B.lathe([(.03, 0), (.055, -.05), (.055, -.12), (0, -.16)], s*x, B8+2.18, 31.15, 'y', 8, 'dark') for x in (5.0, 6.4, 7.7)]
        glasses(B, s*2.7, y, 31.6, s*1.7); glasses(B, s*2.4, y, 36.4, s*.6); glasses(B, s*.9, B8+.06, 37.6, s*.2) if False else None; rf15(B, s*3.6, B7, 28.9 if False else 29.2, s*1.8) if False else None
    B.tube([(0, y, 30.6), (0, y+4.4, 30.4)], .06, 8, 'grey'); B.rod((-.5, y+3.4, 30.45), (.5, y+3.4, 30.45), .03, 5, 'grey')


# ---- her funnel, and the platforms that stand round it -------------------------------------------------------------------------------------
FZ, FW, FL, FT_ = 2.6, 2.45, 3.3, 26.0
def fov(k, v, dz=0.0, e=0.0): return [(x*k+e*x/FW, v, FZ+dz+q*k+e*q/FL) for x, q in oval(FW, FL, 52, .34)]


def funnel(out):
    A = P('Funnel'); out.append(A); ring = lambda hw, z0, z1, v: [(x, v, (z0+z1)/2+q) for x, q in oval(hw, (z1-z0)/2, 52, .3)]
    # the casing over her uptakes: a long low trunk that climbs forward into the funnel's foot
    A.loft([ring(3.35, -7.4, 7.3, AM-.02), ring(3.35, -7.3, 7.3, AM+.5), ring(3.2, -6.4, 7.2, 9.5), ring(2.9, -3.2, 6.6, 11.3), ring(2.55, -.95, 6.0, 12.7), fov(1.0, 13.2), fov(1.0, 21.6)], 'grey', caps=False)
    for (hw, a, b, v) in ((3.37, -7.42, 7.32, AM+.1), (3.22, -6.42, 7.22, 9.5), (2.57, -.97, 6.02, 12.7)): A.tube(ring(hw, a, b, v), .04, 5, 'grey', closed=True)
    A.loft([fov(1.0, 21.6), fov(1.012, 21.62), fov(1.012, FT_-.3), fov(1.045, FT_-.22), fov(1.045, FT_), fov(.985, FT_+.02), fov(.96, FT_-.1), fov(.95, 21.0)], 'black', caps=False); A.prism([(x*.96, FZ+(z-FZ)*.96) for x, _, z in fov(1.0, 0)], 21.0, 21.05, 'black')
    for v in (14.6, 16.2, 17.8, 19.4, 21.0): A.tube(fov(1.0, v, 0, .008), .024, 5, 'grey', closed=True)
    for v in (22.8, 24.2): A.tube(fov(1.012, v, 0, .008), .026, 5, 'black', closed=True)
    N = 52; base = oval(FW, FL, N, .34)
    for i in range(0, N, 4): x, q = base[i]; n = math.atan2(x/FW, q/FL); A.push(T(x, 0, FZ+q) @ RY(n)); A.cube(.12, 8.2, .02, 0, 17.3, .004, 'grey'); A.pop()
    for e in [lerp(-2.7, 2.7, i/8) for i in range(9)]: w = FW*max(0, 1-(abs(e)/FL)**2.4)**(1/2.4)*.94; A.beam((-w, FT_-.35, FZ+e), (w, FT_-.35, FZ+e), .05, .18, 'black')
    for x in (-1.5, -.5, .5, 1.5): w = FL*max(0, 1-(abs(x)/FW)**2.4)**(1/2.4)*.94; A.beam((x, FT_-.35, FZ-w), (x, FT_-.35, FZ+w), .05, .18, 'black')
    # steam pipes up its sides, tall ones fore and aft, the sirens, the stays' collar
    for t, rr, tp in ((.42, .16, 27.0), (-.42, .16, 27.0), (1.25, .13, 21.2), (-1.25, .13, 21.2), (1.62, .17, 22.0), (-1.62, .17, 22.0), (2.0, .13, 20.8), (-2.0, .13, 20.8), (2.75, .2, 27.6), (-2.75, .2, 27.6)):
        i = min(range(N), key=lambda i: abs((math.atan2(base[i][0]/FW, base[i][1]/FL)-t+pi) % (2*pi)-pi)); x, q = base[i]; nx, nz = math.sin(t), math.cos(t); X, Z_ = x*1.04+nx*(rr+.06), FZ+q*1.03+nz*(rr+.06); y0 = 12.4 if abs(t) < 2.3 else 10.6
        A.tube([(X, y0, Z_), (X, 17, Z_), (X, tp, Z_)], rr, 10, 'grey' if tp < 25 else 'black'); A.ring(rr+.01, .025, X, tp, Z_, 'y', 10, 4, 'black' if tp > 25 else 'grey'); [A.box(rr*2+.1, .07, rr*2+.16, X-nx*.05, v, Z_-nz*.05, .01, 'grey', RY(t)) for v in (14.2, 16.6, 19.0)]
    v = 20.4; A.loft([[(x, v, z) for x, _, z in fov(1.0, v, 0, .02)], [(x, v, z) for x, _, z in fov(1.0, v, 0, .68)], [(x, v-.05, z) for x, _, z in fov(1.0, v, 0, .68)], [(x, v-.05, z) for x, _, z in fov(1.0, v, 0, .02)]], 'grey', caps=False); q_ = fov(1.0, v, 0, .64); lines_on(A, [(x, z) for x, _, z in q_]+[(q_[0][0], q_[0][2])], v, h=.95, wires=3, every=1.4)
    for i in range(0, N, 5): x, q = base[i]; A.rod((x, v-.7, FZ+q), (x+.6*x/FW, v-.06, FZ+q+.6*q/FL), .028, 5, 'grey')
    for s in (1, -1): A.lathe([(.13, 0), (.13, .4), (.2, .66), (.2, .76), (0, .76)], s*.55, 17.4, FZ+FL+.3, 'y', 14, 'brass'); A.tube([(s*.55, 16.0, FZ+FL+.1), (s*.55, 17.4, FZ+FL+.3)], .05, 7, 'grey'); A.rungs(s*FW, 13.0, 20.3, FZ+.2, 'x+' if s > 0 else 'x-', .42, .33, .12)
    for s in (1, -1):                                                                # intakes along the casing's walls, ventilators beside it
        for z in (-4.6, -2.2, .4, 3.0, 5.2): A.push(T(s*(3.36 if z < 6 else 3.3), AM+.68, z) @ RY(s*pi/2)); A.box(1.6, .72, .1, 0, .1, .0, .03, 'grey'); [A.cube(1.42, .04, .05, 0, -.14+.12*k, .07, 'dark') for k in range(5)]; A.pop()
        mushroom(A, s*4.1, AM, -8.2, .5, 1.5); cowl(A, s*1.7, AM, -8.9, pi, .36, 2.0); mushroom(A, s*4.0, AM, 7.4, .42, 1.3)


LPO = [(2.6, -.9), (4.4, -.5), (6.4, 1.6), (9.4, 3.5), (10.5, 4.7), (10.5, 7.1), (9.4, 8.3), (6.6, 9.4), (6.4, 11.8), (5.2, 13.0), (1.8, 13.5)]


def lamps(out):
    """The great platform round the funnel's fore side with her light guns on its arms, the searchlights' ring over it, the control tower ahead."""
    A = P('Searchlight_Platforms'); out.append(A); f = whole(LPO); deck_plate(A, mirror(LPO), LP, .12); shield(A, LPO[1:], LP-.1, LP+1.0, every=1.2); shield(A, side(LPO[1:], -1), LP-.1, LP+1.0, every=1.2); shield(A, [LPO[-1], (-LPO[-1][0], LPO[-1][1])], LP-.1, LP+1.0, every=1.2); plated(A, LPO[1:], LP-.05, LP+.94, 1.6); plated(A, side(LPO[1:], -1), LP-.05, LP+.94, 1.6)
    for s in (1, -1):
        for (x, z, y0) in ((9.6, 4.4, AM), (9.6, 7.6, AM), (5.4, 12.2, 10.95), (2.4, 13.0, 10.95), (4.9, 8.9, 10.95 if False else D2), (4.0, .1, AM)): A.beam((s*x, y0, z), (s*x, LP-.12, z), .18, .18, 'grey'); A.lathe([(.24, 0), (.24, .05), (.14, .1)], s*x, y0, z, 'y', 12, 'grey'); [A.side([(z+e*.09, LP-.13), (z+e*.7, LP-.13), (z+e*.09, LP-.85)], .035, s*x, mat='grey') for e in (-1, 1)]
        for a, b in (((9.6, 4.4), (9.6, 7.6)),): A.rod((s*a[0], AM+.3, a[1]), (s*b[0], LP-.4, b[1]), .04, 6, 'grey'); A.rod((s*b[0], AM+.3, b[1]), (s*a[0], LP-.4, a[1]), .04, 6, 'grey')
        for z, x0, x1 in ((4.4, 2.6, 10.3), (7.6, 2.3, 9.9), (11.6, .2, 6.3)): A.beam((s*x0, LP-.3, z), (s*x1, LP-.24, z), .12, .34, 'grey')
        for x, z in ((A3[1][0], A3[1][2]), (A2G[4][0], A2G[4][2])): A.lathe([(1.02 if x > 6 else .8, -.02), (1.02 if x > 6 else .8, .035), (.6, .04)], s*x, LP, z, 'y', 28, 'grey')
        for x, z, a in ((9.9, 7.2, 1.0), (7.0, 8.9, .3), (5.7, 12.0, .8), (6.7, 2.4, 2.4)): A.locker(s*x, LP, z, .85, .72, .42, s*a, 'grey')
        A.stairs((s*3.6, AM, 9.0), (s*3.6, LP, 12.6), .6) if False else A.rungs(s*5.9 if False else s*4.9, D2+.2, LP-.1, 8.8, 'z-', .42, .33, .12)
        # the searchlights: round pans two a side, out from the funnel on webs
        for z in (.1, 5.3):
            x, R = 4.35, 1.42; A.lathe([(.55, -.62), (.75, -.6), (R-.05, -.14), (R, -.1), (R, .0), (0, 0)], s*x, SLY, z, 'y', 34, 'grey'); A.lathe([(R-.04, .004), (0, .004)], s*x, SLY, z, 'y', 30, 'deck'); A.prism(side([(2.2, z-.75), (3.6, z-.75), (3.6, z+.75), (2.2, z+.75)], s), SLY-.12, SLY-.004, 'grey')
            shield(A, ring_of(s*x, z, R, *((.55, 2*pi-3.6) if False else ((-1.2, pi+1.2) if s > 0 else (pi-1.2, 2*pi+1.2))), 22), SLY-.05, SLY+.42, every=.9); lines_on(A, ring_of(s*x, z, R-.03, *((-1.2, pi+1.2) if s > 0 else (pi-1.2, 2*pi+1.2)), 22), SLY+.35, h=.6, wires=2, every=1.0)
            for e in (-.6, .6): A.push(T(0, 0, z+e)); A.front([(s*2.3, SLY-.12), (s*4.6, SLY-.12), (s*2.3, SLY-1.9)] if s < 0 else [(2.3, SLY-1.9), (4.6, SLY-.12), (2.3, SLY-.12)], .06, 0, mat='grey'); A.pop()
            LAMPS.append(('sl_jpn110', s*x, SLY+.02, z, s))
        A.prism(side([(2.5, 1.3), (3.2, 1.3), (3.2, 4.1), (2.5, 4.1)], s), SLY-.06, SLY-.01, 'dark'); lines_on(A, side([(3.17, 1.4), (3.17, 4.0)], s), SLY, every=1.2); A.rungs(s*2.6, LP+.1, SLY, 2.7, 'x+' if s > 0 else 'x-', .4, .33, .1)
    # the control tower ahead of it: a drum, its deck with the sights for the light guns
    z = 10.4; A.lathe([(1.35, 10.9), (1.35, 17.0), (1.5, 17.3)], 0, 0, z, 'y', 34, 'grey'); [A.ring(1.362, .025, 0, v, z, 'y', 34, 5, 'grey') for v in (12.4, 15.0, 16.2)]; A.push(T(0, LP+.08, z) @ RY(pi*.75)); A.door(0, 0, 1.33, 'z+', .64, 1.6); A.pop()
    for a in (-.9, 0, .9, 2.0, -2.0): A.push(T(0, 16.55, z) @ RY(a)); A.port(0, 0, 1.36, 'z+', .16); A.pop()
    o = [(1.0, z-2.0), (2.7, z-1.6), (3.0, z), (2.4, z+1.9), (1.0, z+2.6)]; flat(A, o, 17.4, .95, skirt=1.2, k=.5, mid=z, rail=True)
    for s in (1, -1): sight95(A, s*2.0, 17.4, z+.4, s*.9); glasses(A, s*1.0, 17.4, z+2.1, s*.2); glasses(A, s*1.6, 17.4, z-1.3, s*2.0)
    lamp60(A, 0, 17.4, z, 0)
    A.stairs((-3.4, D2, 8.6), (-3.4, LP, 8.6), .5) if False else None


# ---- her after tower --------------------------------------------------------------------------------------------------------------------------
ATZ = -19.4
P1O = [(1.8, -24.9), (3.9, -24.3), (5.5, -22.2), (5.5, -19.4), (4.3, -16.6), (2.9, -15.2), (1.3, -14.7)]
P2O = [(1.6, -25.4), (3.4, -25.0), (5.1, -22.8), (5.1, -19.6), (3.9, -17.3), (2.4, -16.2), (1.2, -15.9)]


def after_tower(out):
    A = P('After_Tower'); out.append(A); ov = lambda hw, hl, v, n=44: [(x, v, ATZ+q) for x, q in oval(hw, hl, n, .3)]
    A.loft([ov(3.7, 4.2, FC(0)-.05), ov(3.65, 4.15, 9.4), ov(3.3, 3.8, 11.2), ov(3.25, 3.75, A1-.1)], 'grey', caps=False); A.loft([ov(2.55, 3.1, A1), ov(2.55, 3.1, A2-.1)], 'grey', caps=False)
    for hw, hl, v in ((3.72, 4.22, FC(0)+.06), (3.67, 4.17, 9.4), (3.32, 3.82, 11.2), (3.27, 3.77, 13.0), (2.57, 3.12, A1+.05), (2.57, 3.12, 16.6), (2.57, 3.12, 18.0)): A.tube(ov(hw, hl, v), .035, 5, 'grey', closed=True)
    def at(a, v, hw, hl, o=0.0): q = min(oval(hw, hl, 88, .3), key=lambda q: abs((math.atan2(q[0]/hw, q[1]/hl)-a+pi) % (2*pi)-pi)); return T(q[0], v, ATZ+q[1]) @ RY(math.atan2(q[0]/hw**1.4, q[1]/hl**1.4)) @ T(0, 0, o)
    for s in (1, -1):
        for a in (.5, 1.1, 1.75, 2.45):
            for v, hw, hl in ((8.2, 3.68, 4.18), (12.1, 3.28, 3.78), (13.4, 3.26, 3.76)): A.push(at(s*a, v, hw, hl)); A.port(0, 0, 0, 'z+', .16); A.pop()
        for a in (.7, 1.6, 2.5): A.push(at(s*a, 17.3, 2.55, 3.1)); A.port(0, 0, 0, 'z+', .15); A.pop()
        for a, v, hw, hl in ((1.45, FC(0)+.12, 3.7, 4.2), (2.1, A1+.1, 2.55, 3.1)): A.push(at(s*a, v, hw, hl)); A.door(0, 0, 0, 'z+', .7, 1.62); A.pop()
        for v0, v1, hw, hl, a in ((FC(0)+.3, A1-.2, 3.72, 4.22, 2.85), (A1+.2, A2-.1, 2.55, 3.1, 2.7)): A.push(at(s*a, 0, hw, hl, .02)); A.rungs(0, v0, v1, 0, 'z+', .42, .33, .11); A.pop()
        for a, hw, hl, v in ((.8, 3.27, 3.77, 12.4), (1.9, 3.27, 3.77, 12.6), (1.2, 2.56, 3.11, 15.8)): A.push(at(s*a, v, hw, hl)); jbox(A, 0, 0, 0, 0, .28, .36, .8); A.pop()
    flat(A, P1O, A1, 1.05, skirt=1.7, k=.6, mid=ATZ); flat(A, P2O, A2, 1.1, skirt=1.5, k=.52, mid=ATZ, rail=True)
    for s in (1, -1):
        x, z = 3.35, -20.6; A.lathe([(1.62, 0), (1.62, .1), (1.3, .2), (1.3, .85), (1.55, .95), (1.55, 1.05), (0, 1.05)], s*x, A2, z, 'y', 36, 'grey'); ha_director(A, s*x, A2+1.05, z, s*2.2); glasses(A, s*3.4, A2, -17.6, s*.9); glasses(A, s*4.5, A2, -22.8, s*2.0)
        A.lathe([(.85, -.02), (.85, .035), (.6, .04)], s*A2G[3][0], A1, A2G[3][2], 'y', 26, 'grey'); A.locker(s*3.6, A1, -23.3, .85, .72, .42, s*2.2, 'grey'); glasses(A, s*3.7, A1, -16.8, s*1.0); sight95(A, s*2.6, A1, -23.6, s*2.6) if False else None; hosecoil(A, s*2.62, A1+1.3, -18.0, s*pi/2)
        # the 12.7 cm guns' stand each side, a drum corbelled out, its screen
        x, v, z = HAG[1]; R = 2.95; A.lathe([(1.9, FC(0)-v-.05), (1.9, -1.9), (R-.03, -.35), (R, -.3), (R, 0), (0, 0)], s*x, v, z, 'y', 48, 'grey'); A.lathe([(R-.05, .005), (0, .005)], s*x, v, z, 'y', 44, 'deck'); A.lathe([(1.75, .0), (1.75, .04), (1.6, .05)], s*x, v, z, 'y', 40, 'grey')
        shield(A, ring_of(s*x, z, R, *((-.7, pi+.9) if s > 0 else (pi-.9, 2*pi+.7)), 30), v-.05, v+.95, every=1.1); A.push(T(s*x, FC(0)+.12, z) @ RY(s*1.9)); A.door(0, 0, 1.88, 'z+', .68, 1.6); A.pop(); A.push(T(s*x, 0, z) @ RY(s*.6)); A.rungs(0, FC(0)+.2, v-1.8, 1.9, 'z+', .4, .33, .1); [A.port(0, 8.4, 1.88, 'z+', .16)]; A.pop()
        for a in (.6, 1.3, 2.0, 2.7): A.locker(s*x+s*(R-.42)*math.sin(a), v, z-(R-.42)*math.cos(a), .8, .8, .42, s*(pi-a), 'grey')
    A.lathe([(1.5, 0), (1.5, .1), (1.25, .2), (1.25, 1.4), (1.62, 1.55), (1.62, 1.65), (0, 1.65)], 0, A2, -23.3, 'y', 36, 'grey'); main_director(A, 0, A2+1.65, -23.3, pi)


MZ = -15.75
def mainmast(out):
    M_ = P('Mainmast'); out.append(M_); H = 31.0; us.pole(M_, (0, FC(0)-.1, MZ), (0, H, MZ), table([(6, .46), (18, .4), (H, .3)]), 22); [M_.ring(.47-.006*(v-8), .03, 0, v, MZ, 'y', 20, 5, 'grey') for v in (9, 12, 20.6, 23.2, 25.8, 28.4)]
    for s in (1, -1): us.pole(M_, (s*2.5, A2, -19.2), (s*.26, H-1.0, MZ-.35), table([(A2, .3), (H, .24)]), 16); M_.lathe([(.5, 0), (.5, .06), (.36, .16), (.32, .3)], s*2.5, A2, -19.2, 'y', 18, 'grey')
    for t in (.32, .64): y, z, x = lerp(A2, H-1, t), lerp(-19.2, MZ-.35, t), lerp(2.5, .26, t); M_.rod((-x, y, z), (x, y, z), .09, 8, 'grey'); [M_.rod((s*x, y, z), (0, y, MZ), .08, 8, 'grey') for s in (1, -1)]
    # the head of it: the star of light spars that spreads her aerials, the control platform's plates, the pole mast stepped abaft
    y = H; M_.lathe([(.34, -2.0), (.62, -1.0), (.72, -.4), (.72, .3), (.5, .5), (0, .55)], 0, y, MZ-.2, 'y', 22, 'grey'); f = [(1.0, MZ-1.5), (1.35, MZ-.6), (1.35, MZ+.6), (.9, MZ+1.2)]; deck_plate(M_, mirror(f), 27.6, .07); lines_on(M_, whole(f)+[f[0]], 27.6, every=.9)
    for s in (1, -1):
        M_.lathe([(0, 0), (.13, 0), (.11, 5.0), (.05, 9.2), (0, 9.2)], 0, y-.1, MZ, 'x' if s > 0 else '-x', 12, 'grey')
        for a, l in ((.75, 3.4), (2.4, 3.4)): e = (s*l*math.sin(a), y+1.4, MZ+l*math.cos(a)); M_.tube([(0, y, MZ-.1), e], .05, 7, 'grey'); M_.rod(e, (s*4.0, y-.1, MZ), .018, 4, 'rail'); M_.lathe([(.1, -.12), (.1, .12), (0, .12)], *e, 'y', 10, 'dark'); M_.rod(e, (0, y+3.2, MZ-1.1), .012, 4, 'rail')
        for x in (2.2, 4.4, 6.6): M_.rod((s*x, y-.15, MZ), (0, y-1.6-.12*x, MZ), .03, 5, 'grey')
        for x in (3.2, 5.0, 6.8, 8.6): M_.lathe([(.03, 0), (.065, -.05), (.065, -.14), (0, -.19)], s*x, y-.2, MZ, 'y', 8, 'dark')
        M_.beam((s*.3, 26.3, MZ+.1), (s*1.9, 26.3, MZ+.1), .08, .08, 'grey'); M_.beam((s*.3, 22.2, MZ+.1), (s*1.9, 22.2, MZ+.1), .08, .08, 'grey'); ladder13(M_, s*1.8, 21.9, MZ+.2, 4.8, 1.0, 0 if s > 0 else 0)
    zt = lambda v: -17.15+.02*(v-28); us.pole(M_, (0, 28.0, zt(28)), (0, 41.6, zt(41.6)), table([(28, .15), (34, .11), (41.6, .05)]), 14); [M_.box(.4, .18, 1.3, 0, v, (MZ+zt(v))/2, .02, 'grey') for v in (28.4, 30.6)]; us.yard_on(M_, 36.6, zt(36.6), 4.4, .06, (.35, .6, .85)); [M_.lathe([(.13, 0), (.13, .22), (.05, .3), (0, .31)], 0, v, zt(v)+.16, 'y', 10, 'dark') for v in (33.6, 38.8)]
    v = A2+.4
    while v < H-1.5: M_.tube([(-.2, v, MZ+.3), (-.2, v, MZ+.54), (.2, v, MZ+.54), (.2, v, MZ+.3)], .014, 4, 'rail'); v += .36
    M_.tube([(0, 24.4, MZ-.2), (0, 28.2, MZ-6.4)], .07, 8, 'grey'); M_.rod((0, 30.2, MZ-.3), (0, 28.2, MZ-6.3), .014, 4, 'rail')                               # her ensign's gaff
    # her boats' boom, laid down forward beside the funnel on its crutch, its lifts up the mast
    a, b = Vector((-.5, 12.6, MZ+.6)), Vector((-5.6, 12.5, .6)); M_.tube([a, a.lerp(b, .5), b], .22, 12, 'grey'); M_.lathe([(.5, 0), (.5, .1), (.3, .2), (.3, .9), (0, .9)], -.5, 12.0, MZ+.6, 'y', 16, 'grey'); [M_.ring(.24, .03, *a.lerp(b, t), 'z', 14, 5, 'grey') for t in (.2, .5, .8)]
    for t in (.62, .97): c = a.lerp(b, t); M_.rod((-.1, 26.4, MZ+.2), tuple(c+Vector((0, .2, 0))), .018, 4, 'rail')
    c = a.lerp(b, .88); [M_.beam((c.x+e, AM, c.z), (c.x+e*.35, 12.3, c.z), .1, .1, 'grey') for e in (-.8, .8)]; M_.box(.8, .14, .3, c.x, 12.24, c.z, .02, 'wood')


# ---- her boats ------------------------------------------------------------------------------------------------------------------------------------
def boats(out):
    A = P('Boats'); out.append(A)
    for s, cab in ((1, True), (-1, False)): cradle(A, s*6.55, AM, -1.0, 11.6, .55); (seabee(A, s*6.55, AM+.55, -1.0, 11.8, 2.9, 1.55) if cab else us.launch(A, s*6.55, AM+.55, -1.0, 11.8, 2.95, 1.55, cover=True))
    for s in (1, -1): K_.davit_boat(A, s, fr(-53.6), True, 9.0, -.35)
    # rafts and floats lashed along the casemates' deck, spare spars, fenders
    for s in (1, -1):
        raft_flat(A, s*12.3, FCD(12, 0)+.24, -5.0, 1.5, 2.7, .18) if False else None; raft_flat(A, s*7.4, FCD(7, -38)+.24, -39.6, 1.5, 2.7, .18)
        q = [(s*11.2, FCD(11, z)+.35, z) for z in (-4.0, 4.0)]
        for z in (8.0, -10.4): mushroom(A, s*11.6, FCD(11.6, z), z, .32, .9)
        for x, z, r in ((3.2, -28.6, .4), (10.6, -23.6, .34)): mushroom(A, s*x, FCD(x, z), z, r, 1.0)
        lines_on(A, side([(x-.12, z) for x, z in D1E if -44 < z < 10], s), lambda x, z: FCD(x, z)-.02, every=2.0); lines_on(A, side([(x-.12, z) for x, z in D1E if 14 < z < 36.0 and x > 13.9] , s), lambda x, z: FCD(x, z)-.02, every=2.0) if False else None
        for x, z, _ in AG1[4:7]+AG1[11:13]: A.lathe([(.78, 0), (.78, .05), (.7, .07)], s*x, FCD(x, z)-.05, z, 'y', 26, 'grey'); ready_box(A, s*(x-1.3), FCD(x, z)-.02, z-.2, .8, .62, .45, s*pi/2)
        x, v, z = A3[2][:3]; A.lathe([(1.1, 0), (1.1, .05), (1.0, .07)], s*x, v-.0, z, 'y', 30, 'grey'); shield(A, ring_of(s*x, z, 1.95, *((-.4, 2.6) if s > 0 else (2*pi-2.6, 2*pi+.4)), 18), v-.05, v+1.02, every=.95)
        for x, z, _ in (AG1[13], AG1[14]): v = sg1y(x, z); A.lathe([(.78, 0), (.78, .05), (.7, .07)], s*x, v-.05, z, 'y', 26, 'grey')
        hatch(A, s*4.6, FCD(4.6, -42.6), -42.4, .95, 1.4); hosereel(A, s*11.8, FCD(11.8, -9.6), -9.0, s*pi/2, .42, .66)


def catapult(out):
    """What stands about her catapult: the column it turns on, the rails her aeroplanes are wheeled along, their turntable, her crane laid down along her port side."""
    A = P('Aircraft_Deck'); out.append(A); x, z = CP[0], CP[2]; b = FCD(x, z); A.lathe([(1.6, -.05), (1.6, .08), (1.35, .18), (1.3, CP[1]-b-.35), (1.45, CP[1]-b-.22), (1.45, CP[1]-b), (0, CP[1]-b)], x, b, z, 'y', 42, 'grey'); A.bolts(24, 1.5, x, b+.08, z, r=.026)
    for e in (-.62, .62): A.beam((e-4.6, FCD(5, -30)+.06, -42.0), (e-4.6, FCD(5, -30)+.06, -26.0), .1, .1, 'dark'); A.beam((e*1.0-1.0, FCD(1, -33)+.06, -40.0), (e-1.0, FCD(1, -33)+.06, -26.0), .1, .1, 'dark')
    A.lathe([(1.5, 0), (1.5, .07), (1.4, .1), (0, .1)], -2.8, FCD(3, -34), -34.0, 'y', 40, 'grey'); A.ring(1.2, .04, -2.8, FCD(3, -34)+.1, -34.0, 'y', 40, 5, 'dark')
    for z in (-37.2, -30.4): A.beam((-5.7, FCD(5, -30)+.16, z), (-3.5, FCD(5, -30)+.16, z), .18, .16, 'grey')
    # the crane, folded: its post hinged down aft over its base, the lattice jib along her side on two rests
    sx = ME(-47)-1.55; b = MD(sx, -44); A.lathe([(.9, 0), (.9, .1), (.7, .18), (.65, 1.1), (.8, 1.18), (.8, 1.3), (0, 1.3)], sx, b, -43.0, 'y', 28, 'grey'); A.box(.9, .8, .8, sx, b+1.65, -43.0, .05, 'grey'); n = 13; L_ = 13.6; c = lambda i, u, v: (sx-.0-(i/n)*1.55+u*w(i), b+1.55-.1*i/n+v*w(i), -43.4-L_*i/n); w = lambda i: .34 if 2 < i < n-3 else .22
    R_ = [[c(i, u, v) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for i in range(n+1)]
    for k in range(4): A.tube([r[k] for r in R_], .05, 6, 'grey')
    for i in range(n):
        for k in range(4): A.rod(R_[i][k if (i+k) % 2 else (k+1) % 4], R_[i+1][(k+1) % 4 if (i+k) % 2 else k], .024, 4, 'grey'); A.rod(R_[i][k], R_[i][(k+1) % 4], .024, 4, 'grey')
    A.box(.5, .5, .5, *c(n, 0, 0), .05, 'grey')
    for i in (4, 10): q = c(i, 0, 0); v = MD(q[0], q[2]); [A.beam((q[0]+e*.7, v, q[2]), (q[0]+e*.38, q[1]-w(i), q[2]), .09, .09, 'grey') for e in (-1, 1)]; A.beam((q[0]-.55, q[1]-w(i)-.05, q[2]), (q[0]+.55, q[1]-w(i)-.05, q[2]), .12, .1, 'wood')


CP = (5.5, 8.35, -32.4)                                                                # the head of the catapult's column


# ---- her quarterdeck ----------------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F); r = 5.05
    for (z, y1), y0 in ((TT[2], MD(0, -46.7)), (TT[3], MD(0, -61.0))):
        F.lathe([(r, y0-.4), (r, y1-.12), (r+.07, y1-.09), (r+.07, y1-.02), (r-.15, y1), (0, y1)], 0, 0, z, 'y', 72, 'grey'); F.ring(r+.02, .05, 0, y0+.05, z, 'y', 72, 5, 'grey'); [F.beam(((r+.005)*math.sin(a), y0+.05, z+(r+.005)*math.cos(a)), ((r+.005)*math.sin(a), y1-.14, z+(r+.005)*math.cos(a)), .2, .02, 'grey') for a in [2*pi*(i+.5)/10 for i in range(10)]]
    for sg in (1, -1):
        for z, w, r_, hh in ((-51.0, 8.6, .4, 1.05), (-55.2, 7.4, .42, 1.1), (-66.6, 6.4, .38, 1.0), (-70.6, 4.4, .36, .95), (-77.4, 5.6, .36, .95), (-83.0, 4.4, .32, .9), (-90.0, 5.4, .32, .9), (-98.0, 3.2, .3, .85), (-59.4, 8.8, .34, .95)): mushroom(F, sg*w, MD(w, z), z, r_, hh)
        cowl(F, sg*7.6, MD(7.6, -62.0), -62.2, pi, .3, 1.5); cowl(F, sg*4.6, MD(4.6, -95.0), -95.0, pi, .26, 1.35); hatch(F, sg*7.4, MD(7.4, -65.6), -64.8, .95, 1.4); hatch(F, sg*3.0, MD(3, -79.4), -79.4, .95, 1.4); hatch(F, sg*2.8, MD(2.8, -94.0), -92.4, .9, 1.3); hatch(F, sg*9.4, MD(9.4, -56.6), -56.6, .9, 1.3)
        F.box(1.2, .9, 1.4, sg*8.6, MD(8.6, -48.2)+.45, -48.2, .05, 'grey'); hosereel(F, sg*6.6, MD(6.6, -72.0), -72.0, sg*pi/2, .42, .66); hosereel(F, sg*4.4, MD(4.4, -88.6), -89.0, sg*pi/2, .42, .66); us.paravane(F, sg*9.6, MD(9.6, -61)+.5, -60.8, 0)
        x, v, z = A3[5][:3]; F.lathe([(1.1, 0), (1.1, .05), (1.0, .07)], sg*x, v-.02, z, 'y', 30, 'grey'); shield(F, ring_of(sg*x, z, 1.9, *((-.6, 2.2) if sg > 0 else (2*pi-2.2, 2*pi+.6)), 18), v-.05, v+1.0, every=.95); ready_box(F, sg*1.1, MD(1, -85.0), -84.8, 1.0, .8, .5, 0)
        for x, z, _ in AG1[7:11]: F.lathe([(.78, 0), (.78, .05), (.7, .07)], sg*x, MD(x, z)-.04, z, 'y', 26, 'grey'); ready_box(F, sg*(x-1.35), MD(x, z), z-.2, .8, .62, .45, sg*pi/2)
        # depth charge rails are none of hers: the smoke floats at her quarter
        for z in (-101.4, -103.0): e, a = K_.at_edge(fr(z)); x = e-.8; F.push(T(sg*x, MD(x, z), z) @ RY(-sg*a)); F.lathe([(.36, -.55), (.38, -.5), (.38, .5), (.36, .55), (0, .56)], 0, .55, 0, 'z', 18, 'grey'); F.lathe([(0, -.56), (.36, -.55)], 0, .55, 0, 'z', 18, 'grey'); [F.beam((-.4, .1, k), (.4, .1, k), .08, .2, 'grey') for k in (-.35, .35)]; F.pop()
        # her stern walk's place is plated over; her accommodation ladder triced up at her quarter
        z0, z1 = -73.5, -68.0; x, w = sg*(ME(-70.8)+.5), L.main_y(-70.8)-.5; F.stairs((x, w-.05, z0), (x, w+.02, z1), .82); [F.beam((sg*(ME(e)-.3), w-.2, e), (x+sg*.44, w-.16, e), .09, .11, 'grey') for e in (z0+.4, (z0+z1)/2, z1-.4)]; F.box(1.0, .08, 1.3, sg*(ME(-67.2)+.45), L.main_y(-67.2), -67.2, .02, 'grey')
    for x, z in ((0, -97.0), (0, -74.8)):
        v = MD(x, z); F.lathe([(.86, -.03), (.86, .07), (.68, .13), (.54, .24), (.42, .36), (.38, .72), (.44, .94), (.62, 1.08), (.62, 1.2), (.5, 1.3), (0, 1.32)], x, v, z, 'y', 30, 'grey'); [F.beam((x+.41*math.cos(a), v+.32, z+.41*math.sin(a)), (x+.47*math.cos(a), v+.92, z+.47*math.sin(a)), .07, .07, 'grey') for a in [2*pi*i/8 for i in range(8)]]
        F.lathe([(.12, 0), (.09, .76), (0, .78)], x+1.2, MD(1, z), z, 'y', 12, 'grey'); F.handwheel(.24, x+1.2, MD(1, z)+.86, z, ax='y', mat='dark', knob=False)
    for z in (-78.8, -83.2):                                                          # the skylights over her admiral's cabins
        v = MD(0, z); F.prism([(1.0, z-1.5), (1.0, z+1.5), (-1.0, z+1.5), (-1.0, z-1.5)], v-.05, v+.42, 'grey', bottom=False, top=False); F.front([(-1.08, v+.42), (1.08, v+.42), (0, v+.86)], 3.1, z, mat='grey')
        for q in (-1, 1):
            for e in (-.95, 0, .95):
                with F.at(T(q*.54, v+.655, z+e) @ RZ(-q*.385)): F.cube(.62, .03, .62, 0, .02, 0, 'glass')
    for z, w, l in ((-69.4, 1.0, 1.5), (-90.4, .95, 1.3), (-101.6, .85, 1.0)): hatch(F, 0, MD(0, z), z, w, l)
    K_.lines(F, fr(-44.4), fr(-108.4), 1.8); o = [(ME(z)-.12, z) for z in (-108.8, -110.0, -111.0, -111.6)]+[(.9, -112.0)]; lines_on(F, (o+[(-x, z) for x, z in o[::-1]])[::-1], lambda x, z: MD(x, z)-.01, every=1.4)
    K_.gear(F, tuple(fr(z) for z in (-48.0, -62.4, -76.6, -90.0, -104.6)), tuple(fr(z) for z in (-58.2, -84.4, -99.4)), (), nets=(), rafts=())
    z = -109.6; v = MD(0, z); F.tube([(0, v, z), (0, v+6.8, z-2.7)], .055, 8, 'grey'); F.lathe([(.1, 0), (.1, .09), (0, .13)], 0, v+6.8, z-2.7, 'y', 10, 'grey'); [F.rod((q*.7, v, z+.9), (0, v+2.5, z-1.0), .028, 5, 'grey') for q in (-1, 1)]


def rigging(out):
    w = P('Rigging'); out.append(w)
    def aerial(A, B, sag=1.0, n=14, ins=(.05, .95)):
        A, B = Vector(A), Vector(B); pt = lambda t: A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.tube([pt(i/n) for i in range(n+1)], .013, 4, 'rail')
        for t in ins:
            c = pt(t); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.28), (.055, -.22), (.035, -.12), (.055, -.03), (.035, .05), (.055, .14), (0, .28)], ax='y', seg=8, mat='dark'); w.pop()
    for s in (1, -1):
        for x0, x1 in ((7.6, 8.6), (6.2, 6.4), (5.0, 4.2)): aerial((s*x0, B8+2.25, 31.05), (s*x1, 30.9, MZ), .9)
        aerial((s*3.0, 32.4, -15.4), (s*7.2, AM+1.2, -12.6), .3, 8, (.1,)); w.rod((s*.3, 30.2, MZ-.4), (s*9.6, AM, -12.9), .018, 4, 'rail')
        w.rod((s*1.2, B8+.1, 29.4), (s*8.9, HA+.1, 22.8), .014, 4, 'rail') if False else None
        for t in (.3, .46, .62, .78, .94): x, y, z = lerp(5.3, 11.6, t), lerp(B7+.2, B7+1.0, t), lerp(27.6, 25.6, t); w.rod((s*x, y-.2, z), (s*(5.0+1.6*t), B4+.9, 26.4), .009, 3, 'rail')
        w.rod((s*.08, 40.2, -16.9), (s*9.8, AM+.1, -12.4), .012, 4, 'rail')
    w.tube([(0, 41.0, -16.9)]+[(0, lerp(41.0, 11.0, t)-4.0*t*(1-t), lerp(-16.9, -111.6, t)) for t in (.25, .5, .75)]+[(0, 10.4, -111.9)], .012, 4, 'rail'); w.tube([(0, 41.8, 30.4)]+[(0, lerp(41.8, 15.4, t)-3.6*t*(1-t), lerp(30.4, 110.8, t)) for t in (.25, .5, .75)]+[(0, 15.3, 110.9)], .012, 4, 'rail')
